# Two certified segments

Let $X_0,X_1$ be Jung's Table 2 rows normalized as in [part I, p. 2](https://github.com/DelicateNorman/collinear-lens-path/blob/f51820809d0120d351cf8115c835d8c78a1fa6d9/path.md): divide the four positions by the old $c$ and the four masses by its square. Our paths are simply
$$
                (1-t)X_j+tH,\qquad j=0,1,\qquad 0\le t\le1.
$$
Use the [disk test](https://github.com/DelicateNorman/collinear-lens-path/blob/f51820809d0120d351cf8115c835d8c78a1fa6d9/disks.md) and [panel bounds](https://github.com/DelicateNorman/collinear-lens-path/blob/f51820809d0120d351cf8115c835d8c78a1fa6d9/panels.md) of part I. For each line use consecutive endpoints from
$$
  (0,1,2,4,8,16)/1024,\quad (1,2,\ldots,32)/32 .
$$
On each closed panel $[l,r]$ substitute $t=(l+r)/2+s(r-l)/2$ for $-1\le s\le1$. The supplied data **line0.json** and **line1.json** give the 20 center polynomials per panel as pairs of integers divided by $10^{15}$, in increasing powers of $s$. The first nine are real and the last eleven have height above $1/2$. Reflect the latter.

**verify.py** checks the strict chamber conditions, pairwise separation and the same contracting disks of radius $10^{-6}$ as in part I. It certifies one regular image per disk, within half the radius. The full residual numerator is bounded by the sum of coefficient moduli before interval subdivision. The two runs certify 740 center pieces each, taking 9,528 and 9,651 interval leaves. Thus Theorem 9 of Jung gives exactly 31 everywhere on both segments. Both endpoint lists agree in order by the half-radius bounds and uniqueness.

At $H$, number the upper entries from zero. Applying $z\mapsto\overline{h y}$ gives $(0\ 5)(1\ 3)(4\ 6)(8\ 9)$, fixing $2,7,10$. To verify this, enclose each initial point in the square of half-side $10^{-6}$ about its final center. Interval evaluation places its transform in the upper half-plane away from all but the indicated target enclosure. It is already known to be an image. Finally, the component containing $H$ is preserved by the homeomorphism $\mathcal J$ since $\mathcal J(H)=H$. In particular it contains the reversed witnesses too.
