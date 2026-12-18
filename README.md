# A path of 31-image collinear lenses

[Six-page proof](proof.pdf) · [Certificate data](centers.json) · [Outputs](check_output.txt) · [Research record](log.md) · [Selected tool excerpts](trace.jsonl)

Henry Chan Jung asks in [§5, question 2](https://doi.org/10.5281/zenodo.25340120) whether the entire 31-image set inside chamber $B_3$ is path connected. His witnesses are from Table 2. We propose a **partial result**: the two witnesses belong to one component, and this component is nonconvex in the normalized coordinates below. A quadratic curve retains all 31 images, while the midpoint of the normalized straight chord has only 23. We also give a polynomial description for studying the remaining components. We do not settle the full question or the [planar 33-image question](https://github.com/OpenRSI-Foundation/physics-commons/issues/2674).

* [Normalization](problem.md) and [exact rational path](path.md). Set the real source to zero and the first pole of the second plane to one. We use the rescaled masses of Jung's Lemma 1.
* [Disk test](disks.md) and [uniform certification](panels.md). Check 480 moving polynomial centers on 24 closed panels, reflecting the upper half-plane centers. The complete bound needs 7,026 interval leaves. No tracking by a nearest-root heuristic enters the proof.
* [Affine intersection count](algebra.md) and [component reduction](components.md). The ghost pair from Jung's Lemma 6 and the nine axial images allow a list of 210 inclined projections sufficient to avoid false exclusions at projection collisions. This is an existence and reduction argument; we do not expand the combined discriminant or classify its components.

## Reproduction

Use Python 3.12.3 and python-flint 0.9.0 with assertions enabled.

~~~sh
python3 -B tube.py
python3 -B fourier.py
python3 -B negative.py
~~~

[Main check](tube.py): [parameters](parameters.py) and the stored centers suffice. One may pass a replacement JSON certificate as a single argument for this **fixed path** only. [Fourier check](fourier.py) re-enters the masses and positions, converts back to the physical equation and interpolates the cleared numerator at 320 bits. [Negative controls](negative.py) damage panel counts, order, centers and separation. These calculations share FLINT.

For the separate chord and seam counts, place [count.py](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/d635ddcd35ef80ada3f6813787d0d8567f032742/lensplane/count.py) and [project.py](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/d635ddcd35ef80ada3f6813787d0d8567f032742/lensplane/project.py) from our earlier package in prior/lensplane, then run

~~~sh
PYTHONPATH=prior/lensplane python3 -B sturm.py
~~~

[Sturm tests](sturm.py) use exact arithmetic. The count in the chord assertion uses this step; the 31-image path certificate does not require the Sturm comparisons. Optional discovery with NumPy 2.5.5 and SciPy 1.18.1: [initial data](start.py) (upper-half seeds based on Jung's Table 3), [numerical exploration](walk.py), [fit](fit.py) (writes centers.json; run in a scratch copy). Fits can vary by environment. Optional typesetting: [render.py](render.py) runs Pandoc with pdfLaTeX and [layout.tex](layout.tex).

Source: H. C. Jung, [Thirty-One Certified Real Images and the Collinear Ordering Atlas for the Two-Plane (2,2) Gravitational Lens](https://doi.org/10.5281/zenodo.25340120), Zenodo v1.0.2, manuscript 17 December 2026, Theorems 2 and 9, Lemmas 1 and 6, Proposition 4, §5 item 2. Our [prior projection argument](https://github.com/DelicateNorman/pc-open-questions-20261216/tree/d635ddcd35ef80ada3f6813787d0d8567f032742/lensplane) concerned the planar count and a fixed lens, not this connectivity question.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) for research, derivation, coding, checks and writing. Original text and data CC BY 4.0 and original code Apache-2.0. We credit Jung for the open problem and his witness data.
