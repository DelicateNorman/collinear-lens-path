# An affine algebra of length twelve

Return to arbitrary parameters in the chamber. Write $D(z)=(z-a)(z-b)$, $U(z)=D(z)P(z)$, $\beta=1-1/d$, $J_i=(w-i)D(z)-U(z)$, and use the cleared polynomial of [part I, p. 5](https://github.com/DelicateNorman/collinear-lens-path/blob/f51820809d0120d351cf8115c835d8c78a1fa6d9/algebra.md) in slightly different notation:
$$
 G(z,w)=(zD(w)-U(w)/\beta)J_cJ_e
       -D(w)D(z)(pJ_e+qJ_c)/(d-1).
$$
For $u=z+w,\ v=zw$, write $G(z,w)=zA(u,v)+B(u,v)$ by reducing $w=u-z,\ z^2=uz-v$. Both polynomials have degree at most four: for $z^i w^j$ factor $v^{\min(i,j)}$, then reduce the remaining power. A positive power $k$ of $z$ needs degree at most $k-1$ in the two coefficients; for $w^k$ at most $k$. Here $i\le5,\ j\le4$.

The homogeneous degree-four parts at $(1,w)$ are
$$
 A_4(1,w)=D(w)(w-c)(w-e),\qquad
 B_4(1,w)=wD(w)^2-w A_4(1,w).
$$
Indeed compare the coefficients of $z^5$ in $G(z,w)$ and $z^4$ in $G(w,z)$. The two quartics have only $w=a,b$ in common at infinity ($A_4(0,1)=1$). At either, write $s=1/z$. The local chart $(1/u,v/u)=(s,w)/(1+sw)$ is invertible near $s=0$. The homogenizations evaluated at $(1+sw,w,s)$ transform into $s^5G(z,w),s^4G(w,z)$ by the matrix with rows $(1,s),(w,1)$, invertible there. Thus both lengths are two by part I: on the smooth first branch $w-a_i=M_i s+O(s^2)$, the second vanishes to order two since its initial part is proportional to $(w-a_i-\beta M_i s)^2$, $M_i=U(a_i)/(\beta D'(a_i))>0$.

No common curve is possible since it would reach infinity. Plane Bézout gives affine length $16-4=12$, including any diagonal or multiple points. Off the diagonal the map to $(u,v)$ is locally invertible and the equations $G(z,w)=G(w,z)=0$ are equivalent, also in local algebras, to $A=B=0$.
