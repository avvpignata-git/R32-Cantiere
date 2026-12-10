"""Initial single local synthetic path: Word quotation plus independent opinions."""
from citation_wording import render_quote
from docx_package_example import assessment, package
from specialist_review import render_opinions
from specialist_review_example import example


def dossier_demo():
    blob = package()
    quote = assessment(blob, 1, "before")
    return ("Dossier di collaudo: pratica fittizia\n"
            "Stato della bozza: non approvata\n\n"
            + render_quote(quote) + "\n"
            + render_opinions(**example()))


if __name__ == "__main__":
    print(dossier_demo(), end="")
