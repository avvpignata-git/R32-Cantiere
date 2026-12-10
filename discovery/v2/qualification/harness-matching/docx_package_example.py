from io import BytesIO
from zipfile import ZIP_DEFLATED, ZipFile

from citation_wording import QuoteClaim, render_quote
from docx_package_probe import assess_package
from docx_quote_example import NS, PLAIN, REVISIONS
from specialist_review_example import example

TYPES = (b'<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
         b'<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
         b'<Default Extension="xml" ContentType="application/xml"/>'
         b'<Override PartName="/word/document.xml" '
         b'ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
         b'</Types>')
RELS = (b'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        b'<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/'
        b'2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>')


def doc(body):
    return b'<w:document xmlns:w="' + NS + b'"><w:body>' + body + b'</w:body></w:document>'


def package(*, body=PLAIN + REVISIONS, types=TYPES, rels=RELS, extra=()):
    output = BytesIO()
    with ZipFile(output, "w", compression=ZIP_DEFLATED) as archive:
        for path, content in (("[Content_Types].xml", types), ("_rels/.rels", rels),
                              ("word/document.xml", doc(body)), *extra):
            archive.writestr(path, content)
    return output.getvalue()


def assessment(blob, paragraph, view):
    f = example()
    args = {k: f[k] for k in ("state", "records", "associations", "allowed", "snapshots")}
    s = f["state"]
    q = QuoteClaim(s.project, s.root, s.active, s.selection_version, "verbale", "")
    return assess_package(blob, paragraph=paragraph, view=view, claim=q, **args)


if __name__ == "__main__":
    blob = package()
    for title, index, view in (("PRIMO PARAGRAFO", 0, "after"),
                               ("SECONDO PARAGRAFO, PRIMA", 1, "before"),
                               ("SECONDO PARAGRAFO, DOPO", 1, "after")):
        print(title)
        print(render_quote(assessment(blob, index, view)))
