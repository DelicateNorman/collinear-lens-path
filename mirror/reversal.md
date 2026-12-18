# Reversing the order

Write $P(x)=m/(x-a)+n/(x-b)$ and $Q(x)=p/(x-c)+q/(x-e)$. The two equations say $y=z-P(\bar z)$ and $z=d y-Q(\bar y)$. Put
$$
 \mathcal J(X)=
 (d/a,\ de/a,\ 1,\ b/a,\ dp/a^2,\ dq/a^2,\ dm/a^2,\ dn/a^2,\ d).
$$
The new first and intermediate rays are $z'=dy/a,\ y'=z/a$. Substitution gives the reversed equations, including the pole exclusions. For instance $y'=z'-Q(\bar y)/a$. Before division by $a$ the new pole lists are $(d,de)$ and $(a,b)$, with $a<d<b<de$ and $d<da<de<db$. The chamber is preserved. Applying the transformation twice recovers both the parameters and the two rays.

Regularity can be checked without assuming that $z\mapsto y$ is invertible. Use the four-real-variable equations
$$
 R_1=y-z+P(\bar z)=0,\quad R_2=z-dy+Q(\bar y)=0.
$$
Eliminating $y$ via the identity block in $R_1$ gives $-F$, so the full Jacobian is nonsingular exactly when the physical Jacobian is. Reversal exchanges the residuals up to the factors $1/a,d/a$ respectively and acts invertibly on the variables. It therefore preserves regularity. Hence $\mathcal J$ is a homeomorphism of $\mathcal R$.

Writing $h=\sqrt d$, the fixed parameters are exactly
$$
           a=h,\quad b=h e,\quad m=p,\quad n=q .
$$
For a nonreal solution put $A=m/|z-a|^2+n/|z-b|^2$ and $\alpha=am/|z-a|^2+bn/|z-b|^2$. Define $B,\gamma$ likewise with $p,q,y,c,e$. Thus $y=(1-A)z+\alpha$ and $z=(d-B)y+\gamma$. Imaginary parts give $(1-A)(d-B)=1$ and real parts give $(d-B)\alpha+\gamma=0$. As both offsets are positive, $1-A<0$. Reversal sends the upper half-plane images to lower ones.
