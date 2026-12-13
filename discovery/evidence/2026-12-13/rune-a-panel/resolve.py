"""Resolve only the four passages from already qualified synthetic ArtCraft outputs."""
import hashlib
from pathlib import Path

PHRASE = "quindici giorni"
BINDINGS = {
    "word": ("revisions.docx", "c5ef8879a00120bedb6210d7fe87778c8e4e13c20a5249ad6cbecbc76decc3da",
             "word.log", "578cad77316e637d005a8517e15df2e6ed8bfa2719d70331d865b019ad899e52",
             "craft-docx@4d175476c6d1f5edc677553509cf88e5178de228:story-projection"),
    "pdf": ("source.pdf", "22f7f3307b8441a6f7d334b3143ab697a7fb3a8611f243d2e6e223ebf6fe506f",
            "pdf.tsv", "1d0918297df406597d00944120dcf1b4e2fe23a906d2c90445cc911289c0c2f8",
            "pdfcraft@48e99a2f6ba1c27626429a0589dc7c504a3ab8a4+craft-libs@9888a585552d872ec94734daf064f96a0a25c41e:glyphs"),
}
TABLE = {"word-corpo": ("word", "body/0/after"),
         "word-nota": ("word", "body/0/linked-footnote/0"),
         "pdf-1": ("pdf", "1"), "pdf-2": ("pdf", "2")}
METHOD = {"revision": "m1", "section": "Introduzione",
          "instruction": "Non modificare la sezione approvata."}
SCOPE = ("fittizia", "r1")


def checked(root, filename, digest):
    with (root / filename).open("rb") as file:
        data = file.read(65537)
    if len(data) > 65536 or hashlib.sha256(data).hexdigest() != digest:
        raise ValueError("impronta non corrispondente")
    return data


def resolve(root, practice, revision, source_id):
    if (practice, revision) != SCOPE or source_id not in TABLE:
        raise ValueError("pratica, revisione o identificativo non ammesso")
    document, origin = TABLE[source_id]
    original, digest, projection, pdigest, reader = BINDINGS[document]
    checked(root, original, digest)
    lines = checked(root, projection, pdigest).decode("utf-8").splitlines()
    if document == "word":
        prefix = f"R33_STORY {origin}\t"
        hits = [line[len(prefix):] for line in lines if line.startswith(prefix)]
        if len(hits) != 1 or hits[0].count(PHRASE) != 1:
            raise ValueError("passo Word non univoco")
        raw, match = hits[0].encode("utf-8"), PHRASE.encode("utf-8")
        start = raw.index(match)
        end = start + len(match)
        locus = dict(kind="docx-story", story=origin, unit="utf8-byte", start=start, end=end)
        literal = raw[start:end].decode("utf-8")
    else:
        hits = [line.split("\t") for line in lines if line.startswith(f"SPAN\t{origin}\t")]
        if len(hits) != 1:
            raise ValueError("passo PDF non univoco")
        _, _, span, literal = hits[0]
        start, end = map(int, span.split(".."))
        locus = dict(kind="pdf-page", page=int(origin), unit="glyph", start=start, end=end)
    if literal != PHRASE:
        raise ValueError("citazione letterale non corrispondente")
    return dict(practice=practice, revision=revision, id=source_id, document=document,
                original_sha256=digest, projection_sha256=pdigest, extractor=reader,
                locus=locus, literal=literal, method=dict(METHOD))


if __name__ == "__main__":
    import argparse
    import json
    parser = argparse.ArgumentParser()
    parser.add_argument("fixtures", type=Path)
    parser.add_argument("practice")
    parser.add_argument("revision")
    parser.add_argument("source_id")
    args = parser.parse_args()
    try:
        print(json.dumps(resolve(args.fixtures, args.practice, args.revision, args.source_id), ensure_ascii=False))
    except (OSError, ValueError):
        parser.exit(2, "Fonte non verificata\n")
