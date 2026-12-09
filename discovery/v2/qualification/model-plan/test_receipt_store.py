from dataclasses import replace
import multiprocessing as mp
import os
from pathlib import Path
import stat
import sqlite3
import tempfile
import unittest

from receipt_store import initialize, issue_after_manual_verification, reserve_once
from test_smoke_receipt import fixture

PROVIDER, PROFILE = "anthropic", "local-profile-a"
APPROVAL = "a" * 48


def worker(path, ident, barrier, queue):
    barrier.wait(timeout=10)
    queue.put(reserve_once(path, ident, PROVIDER, PROFILE, 1030))


class StoreTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / "probe-receipts.db"
        initialize(self.path)

    def test_consumed_even_after_reopen_and_not_reinitialized(self):
        token = issue_after_manual_verification(self.path, APPROVAL, fixture, 1000)
        self.assertTrue(reserve_once(self.path, token, PROVIDER, PROFILE, 1030))
        self.assertFalse(reserve_once(self.path, token, PROVIDER, PROFILE, 1031))
        self.assertEqual(stat.S_IMODE(os.stat(self.path).st_mode) & 0o077, 0)
        with self.assertRaises(FileExistsError):
            initialize(self.path)

    def test_one_verification_does_not_issue_two_receipts(self):
        issue_after_manual_verification(self.path, APPROVAL, fixture, 1000)
        with self.assertRaises(sqlite3.IntegrityError):
            issue_after_manual_verification(self.path, APPROVAL, fixture, 1001)

    def test_one_of_two_processes_reserves(self):
        token = issue_after_manual_verification(self.path, APPROVAL, fixture, 1000)
        ctx = mp.get_context("spawn")
        barrier, queue = ctx.Barrier(2), ctx.Queue()
        children = [ctx.Process(target=worker, args=(self.path, token, barrier, queue)) for _ in range(2)]
        try:
            for proc in children:
                proc.start()
            self.assertEqual(sorted(queue.get(timeout=15) for _ in children), [False, True])
            for proc in children:
                proc.join(5)
                self.assertEqual(proc.exitcode, 0)
        finally:
            for proc in children:
                if proc.is_alive():
                    proc.kill()
                    proc.join()
            queue.close()
        self.assertFalse(reserve_once(self.path, token, PROVIDER, PROFILE, 1032))

    def test_wrong_provider_profile_or_stale_status_never_consumes(self):
        token = issue_after_manual_verification(self.path, APPROVAL, fixture, 1000)
        for provider, profile, when in [
            ("openai", PROFILE, 1030), (PROVIDER, "local-profile-b", 1030),
            (PROVIDER, PROFILE, 1601), (PROVIDER, PROFILE, 999),
        ]:
            with self.subTest(provider=provider, profile=profile, when=when):
                self.assertFalse(reserve_once(self.path, token, provider, profile, when))
        self.assertTrue(reserve_once(self.path, token, PROVIDER, PROFILE, 1031))

    def test_unknown_identifier_and_incomplete_verification_fail_closed(self):
        for token in ("0" * 48, "garbage"):
            self.assertFalse(reserve_once(self.path, token, PROVIDER, PROFILE, 1030))
        for bad in [
            replace(fixture, evidence_kind="offline-probe"), replace(fixture, extra_charges_disabled=False),
            replace(fixture, consent_for_one_synthetic_turn=False), replace(fixture, profile_ref="email@example.invalid"),
            replace(fixture, included_quota_available=False), replace(fixture, explicit_api_credentials_absent=False),
            replace(fixture, entitlement_verified=False),
        ]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                issue_after_manual_verification(self.path, APPROVAL, bad, 1000)

    def test_uncertain_result_does_not_restore_receipt(self):
        token = issue_after_manual_verification(self.path, APPROVAL, fixture, 1000)
        self.assertTrue(reserve_once(self.path, token, PROVIDER, PROFILE, 1030))
        # Deliberately omit dispatch or acknowledgement. Reopen: no second reservation.
        self.assertFalse(reserve_once(self.path, token, PROVIDER, PROFILE, 1031))


if __name__ == "__main__":
    unittest.main()
