from io import BytesIO
import unittest
from zipfile import ZipFile

from docx_package_probe import main_part
from docx_quote_example import NS, PLAIN


class DocxPackageProbeTests(unittest.TestCase):
    def test_reads_fixed_main_part_only_from_synthetic_archive(self):
        doc = b'<w:document xmlns:w="' + NS + b'"><w:body>' + PLAIN + b'</w:body></w:document>'
        data = BytesIO()
        with ZipFile(data, "w") as archive:
            archive.writestr("word/document.xml", doc)
            archive.writestr("word/header1.xml", "non parte del corpo")
        self.assertEqual(main_part(data.getvalue()), doc)
