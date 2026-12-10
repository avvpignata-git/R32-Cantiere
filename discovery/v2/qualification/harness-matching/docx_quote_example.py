from citation_wording import QuoteClaim, assess_quote, render_quote
from docx_quote_probe import paragraph_text
from specialist_review_example import example

NS = b'http://schemas.openxmlformats.org/wordprocessingml/2006/main'


def paragraph(inner):
    return b'<w:p xmlns:w="' + NS + b'">' + inner + b'</w:p>'


PLAIN = paragraph(b'<w:r><w:t xml:space="preserve">Nel verbale manca </w:t></w:r>'
                  b'<w:r><w:t>la data della comunicazione.</w:t></w:r>')
REVISIONS = paragraph(b'<w:r><w:t xml:space="preserve">Nel verbale </w:t></w:r>'
                      b'<w:del w:id="1" w:author="Demo"><w:r><w:delText xml:space="preserve">'
                      b'compare </w:delText></w:r></w:del>'
                      b'<w:ins w:id="2" w:author="Demo"><w:r><w:t xml:space="preserve">'
                      b'manca </w:t></w:r></w:ins>'
                      b'<w:r><w:t>la data della comunicazione.</w:t></w:r>')


def claim_for(xml, view):
    f = example()
    args = [f[k] for k in ("state", "records", "associations", "allowed", "snapshots")]
    s = f["state"]
    q = QuoteClaim(s.project, s.root, s.active, s.selection_version,
                   "verbale", paragraph_text(xml, view=view))
    return assess_quote(*args, q)


if __name__ == "__main__":
    for title, view in (("TESTO PRIMA DELLE MODIFICHE", "before"),
                        ("TESTO RISULTANTE DALLE MODIFICHE", "after")):
        print(title)
        print(render_quote(claim_for(REVISIONS, view)), end="\n")
