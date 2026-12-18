"""Optional typeset version of the proof, in reading order."""

from pathlib import Path
from subprocess import run

parts = "problem path disks panels algebra components".split()
run(
    [
        "pandoc",
        "-f",
        "markdown",
        "-o",
        "proof.pdf",
        "-H",
        "layout.tex",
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
    input="\n\n\\clearpage\n\n".join(Path(f"{s}.md").read_text() for s in parts),
    text=True,
    check=True,
)
