# One inertia test for the whole chamber

Let $\mathcal B=\mathbb R[u,v]/(A,B)$, and let $M_f$ denote multiplication by $f$. In any real basis use the two trace forms
$$
 H(f,g)=\operatorname{tr} M_{fg},\qquad
 T(f,g)=\operatorname{tr} M_{(4v-u^2)fg}.
$$
Only $T$ is needed for the membership test. Inertia here lists positive and negative dimensions in that order.

To see what is counted, split the complex algebra into local algebras at the distinct points. Equivalently use simultaneous generalized eigenspaces of the two commuting multiplication matrices. On a piece of length $l$ the trace of multiplication by $f$ is $l f(u,v)$ at its point: the difference from scalar multiplication is nilpotent. Evaluations at distinct points are independent by interpolation. Thus the two forms vanish on the nilpotent directions. Each real point contributes one positive square to $H$ and contributes the sign of $4v-u^2$ to $T$, or nothing when this is zero. Each nonreal conjugate pair contributes one square of each sign for a nonzero weight, since on its two real evaluation coordinates the form is a nonzero multiple of $\operatorname{Re}(\lambda x^2)$ with $\lambda\ne0$.

**Criterion.** We have $X\in\mathcal R$ if and only if $T$ has inertia $(11,1)$.

Indeed, at 31 images there are nine axial ones and eleven off-axis pairs. Each pair contributes a distinct real point with $4v-u^2>0$; the real ghost pair of Jung's Lemma 6 contributes one with $4v-u^2<0$. These exhaust the twelve dimensions. Conversely a negative direction is already used by the real ghost pair, present throughout the chamber. If the inertia is $(11,1)$ there can be no nonreal pair, multiple point or zero weight. The eleven other real points give eleven conjugate pairs by the quadratic formula. At physical points clearance is harmless as in part I. The off-diagonal equivalence on p. 6 proves simplicity; doubling is the complexification of the real equations after an invertible linear change.

Finally the nine axial zeros are regular too. Along the axis the derivative is strictly positive by the monotone branch calculation of Jung, Proposition 4. At $z=w=x$ the derivative in the imaginary direction of $G(x+it,x-it)$ at $t=0$ is $iA(2x,x^2)$, and the axial value is $x A+B$. Failure of regularity would give a zero-weight point, excluded above.
