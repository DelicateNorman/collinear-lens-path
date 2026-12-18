# Counting the doubled intersections

Here is the part of our [earlier projection calculation](https://github.com/DelicateNorman/pc-open-questions-20261216/tree/d635ddcd35ef80ada3f6813787d0d8567f032742/lensplane) needed for this chamber. Write $P=U/D$ with $D(z)=(z-a)(z-b)$, $U(z)=(m(z-b)+n(z-a))/\beta$, $\beta=1-1/d$; put $N_1=p/(d-1)$, $N_2=q/(d-1)$, $S(t)=N_1/(t-c)+N_2/(t-e)$. Double the variables, with $w$ now an independent replacement for $\bar z$, **not** the source, which is zero. Set
$$
 R_j=(w-b_j)D(z)-\beta U(z),\qquad(b_1,b_2)=(c,e),
$$
$$
 G(z,w)=(zD(w)-U(w))R_1R_2-D(w)D(z)(N_1R_2+N_2R_1).
$$
Solve $G(z,w)=G(w,z)=0$. On $w=\bar z$ these are the cleared physical equations. At $D(z)=0$ the first polynomial is $-U(w)\beta^2 U(z)^2\ne0$ on that slice. Otherwise at a second-plane pole the other $R_j$ is nonzero and again $G\ne0$. At physical zeros the real Jacobian is multiplied by a nonzero factor by clearance.

On $\mathbb P^1\times\mathbb P^1$ the bidegrees are $(5,4),(4,5)$. At $z=\infty$ the leading coefficients are $D(w)(w-c)(w-e)$ and $wD(w)^2$. The only common points there are $w=a,b$; the double infinity is excluded by the $z^5 w^4$ term. At either point $w=a_i$ put $s=1/z$, $v=w-a_i$, $M_i=U(a_i)/D'(a_i)>0$. The lowest terms of $s^5G(z,w)$ and $s^4 G(w,z)$ are respectively a nonzero multiple of $v-M_i s$ and
$$
 a_i D'(a_i)^2(v-\beta M_i s)^2 .
$$
Restricting the latter equation to the first smooth branch gives order exactly two. By symmetry all four lengths at infinity are two. A common curve would reach an infinity fiber by a nonconstant coordinate projection, contradicting these finite lengths. The affine length is therefore $5^2+4^2-8=33$ by the intersection formula (each fiber class squares to zero and the two classes intersect once).

[Jung, Lemma 6](https://doi.org/10.5281/zenodo.25340120) supplies a real pair $a<z<b<w$ and its transpose in this chamber: $a<e$, source $0<a$, and $K(0)=(dc-b)/(d-1)<0$. Neither is physical. With 31 simple images these two points exhaust the remaining length; **all** 33 intersections are then simple.
