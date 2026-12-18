# Uniform inverse-function disks

At a trial center $z$ let $A=\bar z-a$, $B=\bar z-b$, $C=\bar y-c$, $D=\bar y-e$. Use $r=10^{-6}$. Define
$$
 u=m/A^2+n/B^2,\qquad v=p/C^2+q/D^2.
$$
The real derivative maps $h$ to $f h+g\bar h$ where
$$
 f=d-1+v\bar u,\qquad g=d u+v.
$$
It has determinant $|f|^2-|g|^2$ and least singular value $\sigma=\big||f|-|g|\big|$, by aligning or opposing the two summands.

Set $A_0=|A|-r$, $B_0=|B|-r$ and
$$
 W=1+m/A_0^2+n/B_0^2,\qquad
 C_0=|C|-rW,\qquad D_0=|D|-rW .
$$
Require all four lower bounds strictly positive. Then the entire closed disk avoids both sets of poles: $W$ bounds the norm of the derivative of the first map, so the intermediate ray moves by at most $rW$. By the chain rule a Lipschitz bound on the derivative of $F$ on this disk is
$$
 L=2\left[
 (d+p/C_0^2+q/D_0^2)(m/A_0^3+n/B_0^3)
 +W^2(p/C_0^3+q/D_0^3)\right].
$$
Indeed the second derivative of an inverse conjugate difference has bilinear norm twice the inverse cubed distance; the first term uses the inner map's second derivative, the other the outer map's.

Given a residual bound $|F(z)|\le E_0$, test
$$
 \sigma>2E_0/r+r L.                                             \tag{1}
$$
The map $x\mapsto x-DF(z)^{-1}F(x)$ has Lipschitz constant at most $rL/\sigma<1$ and moves the center by at most $E_0/\sigma$. Hence it maps the disk into itself, has exactly one fixed point there, and this point is at distance at most $E_0/(\sigma-rL)<r/2$ from the center. Every derivative in the disk is nonsingular and has the center's orientation. These are pointwise assertions for every parameter in an interval satisfying the tests; the inverse used here may depend on that parameter.
