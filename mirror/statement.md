# A component invariant under lens reversal

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal contributions / Additional partial results for [Jung's connectivity question](https://doi.org/10.5281/zenodo.25340120), §5.2

Take $X=(a,b,c,e,m,n,p,q,d)$ in the chamber
$$
 c=1,\quad 1<a<e<b,\quad a<d<b<de,\qquad m,n,p,q>0 .
$$
An image is a pole-free solution with nonsingular real Jacobian of
$$
 y=z-\frac m{\bar z-a}-\frac n{\bar z-b},\qquad
 F(z)=d y-z-\frac p{\bar y-c}-\frac q{\bar y-e}=0.
$$
Let $\mathcal R$ be the locus of 31 such images. We use [Jung, v1.0.2](https://doi.org/10.5281/zenodo.25340120), Lemmas 1 and 6, Proposition 4 and Theorem 9. See also our [first part, pp. 1–6](https://github.com/DelicateNorman/collinear-lens-path/blob/f51820809d0120d351cf8115c835d8c78a1fa6d9/proof.pdf).

**Results.** There is an explicit involution reversing the planes and preserving this chamber and the regular image count. The component containing both of Jung's Table 2 examples is invariant under reversal. In fact, each normalized example joins the **same fixed point** by a straight segment in $\mathcal R$. Their direct straight chord is known to fail. Every fixed lens in $\mathcal R$ has exactly three of its eleven off-axis pairs fixed under reversal; we give a cubic condition on its parameters.

For general lenses in the chamber we also give a projection-free test:
$$
     X\in\mathcal R\quad\Longleftrightarrow\quad
     \text{a real symmetric trace form of size 12 has inertia }(11,1).
$$
The entries are obtained by rational arithmetic from the parameters, with basis selection by linear algebra. The test permits collisions in individual projections of the images. It uses two quartics in the symmetric coordinates of a doubled ray.

**Scope.** These conclusions neither prove path connectivity of all of $\mathcal R$ nor exclude additional components. They concern collinear parameters only.
