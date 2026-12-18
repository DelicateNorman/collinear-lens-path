# Forming the twelve-dimensional matrices

We describe the exact computation in **quotient.py** to remove any choice of a generic projection. Homogenize the two quartics with the variable $t$. Write $V_j$ for forms of degree $j$ modulo their homogeneous ideal.

For $j\ge6$, $\dim V_j=16$. The two spaces of degree $j-4$ multiples intersect precisely in the multiples of the product because the quartics are coprime. Thus the dimension is
$$
     \binom{j+2}2-2\binom{j-2}2+\binom{j-6}2=16.
$$
In these degrees restriction gives the full projective coordinate data, with multiplicities. To verify this, take a linear form $\ell$ missing all points and divide degree $j$ forms by $\ell^j$. Multiplication by $\ell$ between consecutive degrees is injective: if $\ell R=AS+BT$ in homogeneous notation, reduction modulo $\ell$ gives a syzygy of two coprime binary forms. Subtract a lifted multiple of $(B,-A)$ to make both coefficients divisible by $\ell$, then cancel. The maps are thus isomorphisms from degree six onward. Their direct limit is the dehomogenized algebra in the chart $\ell=1$, since polynomials and ideal relations there can be homogenized after multiplying by powers of $\ell$.

The square of $t/\ell$ vanishes at each length-two infinity piece and is invertible on every affine piece. Select twelve independent columns in $V_9$ from $t^3$ times the monomials of degree six. These give a basis on the affine pieces and vanish on the others. Compute multiplication by $u/t,v/t$ using the same monomials multiplied by $ut^2,vt^2$, respectively. They still vanish at infinity. Thus one works in the 55-dimensional space of degree-nine forms, first factoring out 39 independent quartic multiples. This proves the rank checks and justifies the two matrices, with no need to find $\ell$.

Use ordinary traces of products to build $T$ and $H$. The signs of the eigenvalues with multiplicity can be counted by sign variations of the characteristic polynomial at $x$ and $-x$ (ignore zero coefficients). Indeed Descartes' two bounds sum to at most the degree after removing powers of $x$, and the matrices are symmetric so all roots are real. On any interval where the basis stays valid and $T$ stays nonsingular its inertia is constant; basis changes preserve inertia by congruence.
