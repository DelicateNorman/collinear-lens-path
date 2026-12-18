# Certifying the whole interval

Panel $k=0,\ldots,23$ uses $t=(2k+1+s)/48$ for $s\in[-1,1]$. Each of its 20 centers $Z(s)$ is a polynomial of degree at most ten. The integer pairs in the data are real and imaginary coefficients in increasing powers of $s$, divided by $10^{15}$. The first nine rows are real; the other eleven have imaginary part above $1/2$. Reflect the latter across the real axis to get 31 trials. The distances between centers in the stored list are above $0.04$, checked by subtracting the sum of absolute nonconstant coefficients of each difference from the modulus of its constant coefficient.

## Cancellation before taking bounds

Stars on polynomials conjugate coefficients. Let
$$
 \begin{aligned}
 K&=(Z^*-a)(Z^*-b),&
 Y&=ZK-m(Z^*-b)-n(Z^*-a),\\
 J&=Y^*-cK^*,& R&=Y^*-eK^*,\\
 H&=(dY-ZK)JR-KK^*(pR+qJ).
 \end{aligned}
$$
For real $s$, $F(Z)=H/(KJR)$ since $y=Y/K$. With $H=\sum H_i s^i$ use
$$
 E_0=\frac{\sum_i |H_i|}{|AB|^3 |C| |D|}.
$$
The numerator here is bounded once on the whole panel. For the denominator and (1) the code bisects adaptively within the panel, bounding all quantities by ball arithmetic. It requires strict inequalities, never accepting an uncertain comparison. The chamber and ordering tests use the whole panel. The 200-bit run uses 7,026 accepted subintervals across the 480 center pieces, to depth at most eight.

The nine real disks give real roots by uniqueness under conjugation. The signs in row order are $+,-,+,-,+,+,+,+,-$ and $+,-,+,-,-,+,-,+,-,-,+$; reflections preserve signs. Thus the disks supply the claimed 31 simple images. Consecutive panels' corresponding centers at a shared endpoint differ by less than $10^{-10}$. The half-radius estimate puts the first endpoint root in the next disk, where it is unique. Within each panel continuity follows from the implicit function theorem and the same strict containment.

The separate Fourier calculation evaluates the original two-plane formula at 128 roots of unity in the **panel variable**, using $Z^*(s)=\overline{Z(\bar s)}$. Since $\deg H\le92$, there is no aliasing. This checks the coefficient norm, not just the residual on the real grid.
