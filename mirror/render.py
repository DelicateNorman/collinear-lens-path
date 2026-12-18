"""Typeset the manuscript with Pandoc and pdfLaTeX."""

from pathlib import Path
from subprocess import run

parts = "statement reversal fixed cubic lines quartics trace matrix".split()
run(
    [
        "pandoc",
        "-f",
        "markdown",
        "-o",
        "proof.pdf",
        "-H",
        "../layout.tex",
        "-V",
        "geometry:margin=22mm",
        "-V",
        "papersize:a4",
        "-V",
        "fontsize=11pt",
        "-V",
        "colorlinks=true",
        "-V",
        "fontfamily:newtxtext",
    ],
    input="\n\n\\clearpage\n\n".join(Path(p + ".md").read_text() for p in parts),
    text=True,
    check=True,
)
