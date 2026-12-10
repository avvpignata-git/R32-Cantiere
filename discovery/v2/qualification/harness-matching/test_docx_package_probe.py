from hashlib import sha256
from io import BytesIO
import unittest
from unittest.mock import patch
from zipfile import ZipFile

from docx_package_example import RELS, TYPES, assessment, doc, package
from docx_package_probe import main_part, selected_text
from docx_quote_example import PLAIN, REVISIONS


class DocxPackageProbeTests(unittest.TestCase):
    def test_reads_fixed_main_part_without_opening_optional_header(self):
        blob = package(extra=(("word/header1.xml", "non parte del corpo"),))
        opened = []
        real_open = ZipFile.open

        def track(z, info, *args, **kw):
            opened.append(info.filename)
            return real_open(z, info, *args, **kw)

        with patch.object(ZipFile, "open", track):
            self.assertEqual(main_part(blob), doc(PLAIN + REVISIONS))
        self.assertEqual(opened, ["[Content_Types].xml", "_rels/.rels", "word/document.xml"])

    def test_from_package_to_scoped_source_in_both_revision_views(self):
        blob = package()
        before_hash = sha256(blob).hexdigest()
        self.assertEqual(assessment(blob, 0, "after").status, "exact")
        self.assertEqual(assessment(blob, 1, "before").status, "not-identical")
        self.assertEqual(assessment(blob, 1, "after").status, "exact")
        self.assertEqual(sha256(blob).hexdigest(), before_hash)

    def test_only_direct_paragraphs_and_explicit_selection(self):
        blob = package()
        for index in (-1, 2, True, 32):
            with self.assertRaises(ValueError):
                selected_text(blob, paragraph=index, view="after")
        with self.assertRaises(ValueError):
            selected_text(package(body=PLAIN + b'<w:tbl/>'), paragraph=0, view="after")
        with self.assertRaises(ValueError):
            selected_text(blob, paragraph=0, view="auto")

    def test_relationship_is_checked_but_never_followed(self):
        bad = (RELS.replace(b'Target="word/document.xml"', b'TargetMode="External" Target="https://example.invalid/a"'),
               RELS.replace(b'Target="word/document.xml"', b'Target="../document.xml"'),
               RELS.replace(b'Target="word/document.xml"', b'Target="word/header1.xml"'))
        for xml in bad:
            with self.assertRaisesRegex(ValueError, "relationship"):
                main_part(package(rels=xml))

    def test_wrong_content_type_not_accepted(self):
        types = TYPES.replace(b"wordprocessingml.document.main+xml", b"wordprocessingml.template.main+xml")
        with self.assertRaisesRegex(ValueError, "content type"):
            main_part(package(types=types))

    def test_bad_zip_duplicate_missing_and_limits_are_rejected(self):
        from warnings import catch_warnings, simplefilter
        with catch_warnings():
            simplefilter("ignore", UserWarning)
            duplicate = package(extra=(("word/document.xml", b"duplicate"),))
        empty = BytesIO()
        with ZipFile(empty, "w") as archive:
            archive.writestr("word/document.xml", doc(PLAIN))
        for bad in (b"not a zip", package()[:-8], duplicate, empty.getvalue(),
                    package(body=PLAIN * 100), package() + b"K" * 65536,
                    package(extra=(("word/header1.xml", b"x" * 8193),)),
                    package(extra=(("other.xml", b"x"),))):
            with self.assertRaises(ValueError):
                main_part(bad)
