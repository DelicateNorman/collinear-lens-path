# Three fixed conjugate pairs

At a fixed lens let $h=\sqrt d$. Reversal acts by $z'=h y$. On pairs it fixes the pair of a nonreal image $z$ precisely when $h y=\bar z$. This is equivalent to the conjugate two-cycle relation
$$
  w=g(z),\quad z=g(w),\quad w=\bar z,\qquad g(x)=x/h+P(x).
$$
Indeed $Q(x)=h P(hx)$, so the first and second lens equations both follow.

Over $\mathbb C$ the rational map $g$ has degree three, with both finite poles genuine. Its second iterate has degree nine (generic values have three preimages at each step). Hence it has ten fixed points with multiplicity by the homogeneous fixed-point equation, including infinity. Four are fixed by $g$ itself: infinity, simple also for the second iterate since the multiplier there is $h$, and three distinct real solutions of $P(x)=(1-1/h)x$, one per primary interval by strict monotonicity.

To verify simplicity and identify the other six, double the lens variables, replacing $\bar z$ by an independent $w$. Write $Y=z-P(w)$, $W=w-P(z)$. The residuals are $dY-z-Q(W)$ and $dW-w-Q(Y)$. A solution of the two-cycle equations (including a finite fixed point) gives $hY=w,\ hW=z$, so is pole-free and solves the doubled system. A tangent to those cycle equations is a tangent to the doubled equations by the same substitutions to first order. At 31 images **all** affine doubled intersections are simple by the first part, p. 5: the 31 regular images and the two real ghosts exhaust length 33. Thus there is no nonzero cycle tangent. Equivalently $1-g'(w)g'(z)\ne0$; every finite fixed point of the second iterate is simple.

The two real ghosts cannot be a two-cycle. In the order $a<z<b<w$, [Jung, Lemma 6](https://doi.org/10.5281/zenodo.25340120) gives $W>e$. But a cycle would have $hW=z<b=he$. Therefore the remaining six points must be physical off-axis points, proving the three-pair assertion. Reversal on the other eight pairs consists of four transpositions.
