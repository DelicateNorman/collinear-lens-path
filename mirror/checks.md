# Reproduction notes

[Output](check_output.txt) · [Guide](README.md)

**Component.** The [disk computation](verify.py) uses the analytic bound and FLINT interval routines of part I at 200 bits. The [Fourier comparison](independent.py) separately enters the two endpoints and the fixed point, evaluates the original rational expression with clearance and transforms at 128 roots of unity per center. The degree bound 92 in part I still holds with linear parameter dependence. There are 94,720 complex evaluations per line; each discrepancy upper bound is below $6\cdot10^{-84}$. These two checks share FLINT and the polynomial data. [Negative controls](reject.py) test the other line, panel counts, order, missing rows, shifted centers and duplicate centers. All 40 damaged inputs fail.

**Fixed cycles.** A separate check of the cubic at $H$: use the three intervals with endpoints $(293,294),(484,485),(591,592)$ divided by 100. The endpoint signs are respectively $(+,-),(-,+),(+,-)$. For $[l,r]$ in that order the direct lower bounds
$$
  \frac{m(b-a)}{A_*(b-l)}-\left((h+1)r/2-a\right)^2
$$
are $27427252434/1441015625$, $124685779/18375000$, $982520407/626171875$. These positive lower bounds use $x(l)>a$ in every interval. The resulting three pairs agree with the number fixed in the endpoint enclosure test.

**Quartics.** The independent inclined Sturm count works with the ordered doubled coordinates, not the 12-dimensional quotient. [cross.py](cross.py) compares both calculations on the two examples, their reversals, the new fixed point, the original quadratic midpoint, the old straight midpoint and five samples on a different line starting at another fixed point. In all 12 cases the inclined resultant is squarefree and degree 33. In that situation the axial images are regular, the quotient has 12 simple points and no zero weight. Every nonreal conjugate pair contributes one positive and one negative direction to each form, so the image count is $9+2(n_+(T)-n_-(H))$ with the notation of p. 7. The values are 23, 27 or 31. The criterion using $T$ alone in the proof applies even when no such projection check has been done.

**Limits.** This is a fixed pair of path certificates plus an analytic membership criterion, not a decomposition of the space of all lenses. The diagnostic samples are not evidence that a continuum between successful samples is certified.
