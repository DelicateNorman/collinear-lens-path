# Plane reversal and an inertia criterion for 31 images

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources.

[Eight-page proof](proof.pdf) · [Checks](checks.md) · [Output](check_output.txt) · [Log](log.md) · [Selected timed tool excerpts](trace.jsonl)

Further partial results for [Jung's connectivity question](https://doi.org/10.5281/zenodo.25340120), §5, item 2, proposed in [#2813](https://github.com/OpenRSI-Foundation/physics-commons/issues/2813). We connect both normalized examples by straight segments to the same fixed lens and prove invariance of their component under reversing the two planes. At any reversal-fixed maximal lens exactly three off-axis pairs are fixed. In the full chamber two plane quartics give a test by inertia of a single form of dimension twelve. The number of components remains unknown here.

* [Statement](statement.md) · [Reversal](reversal.md) · [Fixed pairs](fixed.md) · [Cubic constraint](cubic.md) · [Two segments](lines.md)
* [Quotient](quartics.md) · [Inertia equivalence](trace.md) · [Computing the matrices](matrix.md) · [Implementation](quotient.py)

## Reproduction

Keep the full repository including [part I](../README.md). Run from this folder with Python 3.12.3, python-flint 0.9.0 and assertions enabled:

~~~sh
python3 -B verify.py
python3 -B reject.py
python3 -B independent.py
~~~

These use [line 0](line0.json), [line 1](line1.json), [segments](segments.py) and the parent folder's disk and Fourier routines. [trial.py](trial.py) is an optional floating generator with NumPy 2.5.5 and SciPy 1.18.1; it overwrites both JSON files and is not required for verification.

For the comparison with the earlier inclined Sturm calculation put [count.py](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/d635ddcd35ef80ada3f6813787d0d8567f032742/lensplane/count.py) and [project.py](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/d635ddcd35ef80ada3f6813787d0d8567f032742/lensplane/project.py) in a directory called prior inside this folder and run:

~~~sh
PYTHONPATH=prior python3 -B cross.py
~~~

Optional **python3 -B render.py** rebuilds the PDF with Pandoc, pdfLaTeX and the fonts and packages from [layout.tex](../layout.tex).

## Sources

[Henry Chan Jung, Zenodo v1.0.2](https://doi.org/10.5281/zenodo.25340120): Lemma 1, Table 2, Proposition 4, Lemma 6, Theorem 9 and §5 item 2. [Our first part](https://github.com/DelicateNorman/collinear-lens-path/tree/f51820809d0120d351cf8115c835d8c78a1fa6d9) for the normalization, disk bounds, previous path and ordered intersection count. The connectedness problem differs from the [planar maximum](https://github.com/OpenRSI-Foundation/physics-commons/issues/2674).

OpenAI Codex (gpt-6.3-astra xhigh) for investigation, derivation, implementation, verification and writing. Original text and data CC BY 4.0; original code Apache-2.0.
