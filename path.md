# A quadratic path and a failed chord

Start with the two rows of [Jung, Table 2](https://doi.org/10.5281/zenodo.25340120) in the order of §1. All decimal data denote exact rationals.
$$
\begin{aligned}
 V_0={}&(1.711,5.361,.704,2.676,\\
       &\quad12.363,2.647,21.903,1.676,5.57),\\
 V_1={}&(2.4843,7.317,1,3.6044,\\
       &\quad21.9315,4.3993,38.6523,2.9679,5.4793).
\end{aligned}
$$
Let $X_0,X_1$ be their $c=1$ normalizations, so $X_1=V_1$. Our path for $0\le t\le1$ is
$$
 \begin{aligned}
 U&=(-2,7,0,6,-85,-10,-147,32,-26)/1000,\\
 X(t)&=(1-t)X_0+tX_1+4t(1-t)U .
 \end{aligned}
$$
The extra scaling to connect $V_0$ to $X_0$ may be made continuously through positive factors, hence the original witnesses are connected as well.

**Claim.** Every $X(t)$ lies in the chamber and has 31 simple images, 16 positive and 15 negative. The midpoint of the straight segment joining $X_0$ and $X_1$ is in the chamber but has only 23 images. Thus in these coordinates even the component containing the witnesses is nonconvex.

The next two pages give a uniform proof of the path assertion with finite interval computations. For the chord midpoint use the inclined resultant in §§5–6. At slope 1 its degree is 33, the last nonzero Sturm remainder has degree zero and the variation difference between minus and plus infinity is 23. The other four test slopes $2,3,17,210$ give the same count. The strict parameter inequalities at the midpoint follow by direct substitution. The 25 path panel endpoints separately give 31 at slope 1.

## Finding the correction

Starting with corresponding off-axis images, we interpolated both lens and image coordinates, then corrected them jointly by least squares on the lens equations. The correction in parameter space at the middle, rounded to thousandths, suggested $U$. The proof uses the exact displayed path. It does not require global convergence of the fit, a unique correspondence of the two lists or a successful floating-point continuation between samples.
