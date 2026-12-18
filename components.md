# An explicit reduction of the general question

Set $z=h-jv+iv$, $w=h-jv-iv$ for a positive integer slope $j$. Take the resultant $T_j(h)$ in $v$ of $(G(z,w)+G(w,z))/2$ and $(G(z,w)-G(w,z))/(2i)$. These have real coefficients and constant leading coefficients in $v$ equal to $-j(1+j^2)^4$ and $(1+j^2)^4$, from the degree-nine terms.

The resultant has degree 33. Indeed quotient by the first polynomial, normalized to be monic in $v$. Over $\mathbb C[h]$ this module is free of rank nine. Multiplication by the second polynomial has determinant equal to the resultant up to a nonzero constant. Its cokernel is the finite coordinate algebra of the two equations. By Smith form the order at any $h_0$ equals the sum of local lengths over that fiber, by splitting the generalized $h_0$ space further by $v$. Thus a squarefree $T_j$ separates all 33 points. Its real roots count physical images exactly: each has just one preimage, which must be real in $(h,v)$ by conjugation, and length one implies independent linear parts.

Clear positive parameter denominators in $T_j$ and put
$$
 \Delta=\sum_{j=1}^{210} \operatorname{disc}_h(T_j)^2 .
$$
At 31 images the two extra real doubled points of §5 have nonreal, mutually conjugate $h$ for every $j>0$. There are nine axial images by Jung, Proposition 4 (on each primary interval $x-\beta P(x)$ increases onto the line; each of the three secondary intervals gives one zero by monotonicity and the endpoint limits). The other 22 form 11 reflected pairs.

For positive slopes the nine axial images never collide with one another in projection. An axial image and a reflected pair exclude at most one positive slope. The members of one pair are separated. Two different reflected pairs exclude at most two positive slopes: the four candidate equalities come in opposite-slope pairs, and equal heights with different abscissae add no exception. Hence at most $9\cdot11+2\binom{11}2=209$ positive slopes fail. In particular $\Delta>0$.

On the open chamber with $\Delta>0$ at least one projection is squarefree locally, so the image count is locally constant. The 31-image set is **exactly a union of connected components** of this polynomial open set. It is path connected iff exactly one component has count 31, since open connected sets in Euclidean space are polygonally connected. This formulation does not delete a wall just because one projection has a collision. For any rational polygonal candidate path starting in the set, chamber inequalities and positivity of $\Delta$ on each segment suffice and are univariate polynomial tests. Existence of a path between rational endpoints implies existence of such a rational polygonal path by openness and compactness of a given path.
