# Can all maximal collinear lenses in one chamber be deformed into each other?

**Proposed partial results for the question of Henry Chan Jung, §5, item 2**  
Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions

## Coordinates

Use real parameters $X=(a,b,c,e,m,n,p,q,d)$ with $d>1$, $m,n,p,q>0$ and
$$
 0<c<a<e<b,\qquad a<dc<b<de.
$$
Define
$$
 y=z-\frac{m}{\bar z-a}-\frac{n}{\bar z-b},\qquad
 F(z)=d y-z-\frac{p}{\bar y-c}-\frac{q}{\bar y-e}.
$$
Count distinct zeros in $\mathbb C$ avoiding the poles in both planes with nonsingular real Jacobian. The count is at most 31 by [Jung](https://doi.org/10.5281/zenodo.25340120), Theorem 9. Here we only need his Lemma 6 and the affine count on this open chamber.

These coordinates cover exactly chamber $B_3$ of his Eq. (7) up to translation. Subtract the real source $w$ from all positions. Write $d=1/(1-\beta)$, multiply the primary masses by $\beta$ and the secondary masses by $d-1$ (Jung, Lemma 1). The three strict sign conditions become $a<dc$, $b>dc$, $b<de$; since $a>0$ they also imply $c>0$. The original map in these translated coordinates is $F/(d-1)$. Further divide positions by $c$ and all four rescaled masses by $c^2$. Thus the original parameter set with 31 images is homeomorphic to its normalized slice $c=1$ times $\mathbb R\times(0,\infty)$, recording $w$ and the former $c$.

## Scope

The question is path connectivity of the **whole** normalized 31-image set. We connect the two published witnesses by a single quadratic path, show that their normalized chord is not a path in the set, and reduce the general question to the components of one explicit polynomial nonvanishing locus. This does not decide whether further components exist. It is different from the [global 31 versus 33 problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/2674), where the poles and source may leave the common line.
