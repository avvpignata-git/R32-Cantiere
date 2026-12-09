"""Offline one-shot reservation, not an authorization service or a model client."""
from contextlib import closing
from dataclasses import asdict
import json
import os
from pathlib import Path
import re
import secrets
import sqlite3

from smoke_receipt import Receipt, eligible, ROUTES

_VALID = re.compile(r"[0-9a-f]{48}\Z")
_PROFILE = re.compile(r"[a-z0-9-]{1,48}\Z")


def initialize(path):
    # Caller supplies a trusted, private directory. Never point this at a shared DB.
    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    os.close(fd)
    with closing(sqlite3.connect(path)) as con, con:
        con.execute("""CREATE TABLE receipts(
            id TEXT PRIMARY KEY, approval_ref TEXT UNIQUE NOT NULL,
            specification TEXT NOT NULL, consumed_at INTEGER)""")


def _connect(path):
    return sqlite3.connect(Path(path).resolve().as_uri() + "?mode=rw", uri=True, timeout=3)


def issue_after_manual_verification(path, approval_ref, receipt, now):
    """Call only from the trusted owner-side verifier, never from a model/provider input."""
    if (not isinstance(approval_ref, str) or not _VALID.fullmatch(approval_ref)
        or not isinstance(receipt, Receipt) or not isinstance(receipt.profile_ref, str)
        or not _PROFILE.fullmatch(receipt.profile_ref)
        or not eligible(receipt, receipt.provider, receipt.profile_ref, now)):
        raise ValueError("Incomplete owner-side verification")
    ident = secrets.token_hex(24)
    with closing(_connect(path)) as con, con:
        con.execute("INSERT INTO receipts (id, approval_ref, specification) VALUES (?, ?, ?)",
                    (ident, approval_ref, json.dumps(asdict(receipt), sort_keys=True)))
    return ident


def reserve_once(path, ident, provider, profile_ref, now):
    # Provider input can name a stored receipt identifier but cannot edit its specification.
    if not isinstance(ident, str) or not _VALID.fullmatch(ident) or provider not in ROUTES:
        return False
    with closing(_connect(path)) as con, con:
        con.execute("BEGIN IMMEDIATE")
        row = con.execute("SELECT specification,consumed_at FROM receipts WHERE id=?", (ident,)).fetchone()
        if row is None or row[1] is not None:
            return False
        stored = Receipt(**json.loads(row[0]))
        if not eligible(stored, provider, profile_ref, now):
            return False
        # The transaction commits before success is returned. A later crash or unknown result
        # is deliberately not grounds for retrying or refunding this receipt.
        n = con.execute("UPDATE receipts SET consumed_at=? WHERE id=? AND consumed_at IS NULL",
                        (now, ident)).rowcount
        return n == 1
