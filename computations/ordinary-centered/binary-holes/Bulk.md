# Multiplicities inside a bounded tensor product of large binary forms

Use the expansion in [Comparison](Comparison.md). Fix $D\ge5$, or take $D=4$ and assume every degree-four term apart from the identity permutation has at most one even cycle. Suppose $k\ge0$ has the prescribed parity and $k/a\to u\in[0,D)$. Then the $U_k$ multiplicity in (1) there is
\[
       (k+1)a^{D-3}\left(C_{n,f,\eta}\,b_D(u)+o(1)\right) ,
\]
where $b_D$ is positive and independent of all shifts and partitions. This estimate includes bounded $k$ and exact ties.

## 1. A second difference

Let $F_j$ be the probability density for the sum of $j$ independent uniforms on $[0,1]$. For $D\ge4$ put
\[
 b_D(u)=
 \begin{cases}
     F_D'((D-u)/2)/u,&0<u<D,\\
     -F_D''(D/2)/2,& u=0.
 \end{cases}
\]
These numbers are positive. The density $F_2$ is triangular and strictly increasing up to its center. Inductively $F_j'(x)=F_{j-1}(x)-F_{j-1}(x-1)$ gives strict positivity on $(0,j/2)$ by symmetry, the strict increase on the left half of the support and vanishing outside. In addition $F_D''(D/2)=-2F_{D-1}'(D/2-1)<0$.

For the identity product of $D$ binary factors of degrees $a+t_i$, the largest weight is $M=Da+\sum t_i$. Let $P(s)$ be the weight count at $M-2s$, defined as zero outside the range. Its generating polynomial is
\[
                     \prod_{i=1}^D (1-t^{a+t_i+1})/(1-t)^D ,
\]
where the entire numerator product is divided by $(1-t)^D$. Symmetry gives $P(s)=P(M-s)$. Set $j=(M-k)/2$. The Weyl difference is exactly
\[
 P(j)-P(j-1)
       =-\tfrac12\sum_{s=j}^{M-j}
                    \big(P(s+1)-2P(s)+P(s-1)\big).                 \tag{1}
\]
All $k+1$ terms are retained. Uniformly for $s=O(a)$ the summand is
\[
 a^{D-3} F_D''(s/a) + O(a^{D-4}).
\]
Indeed take $[t^{s+1}]$ after multiplying the polynomial by $(1-t)^2$. Each subset $I$ in the numerator gives, with sign $(-1)^{|I|}$, a shifted binomial coefficient of degree $D-3$ cut off at zero. Its leading expression is $a^{D-3}((s/a-|I|)_+)^{D-3}/(D-3)!$, with error $O(a^{D-4})$ even at a cutoff since the shifts are bounded. Their sum is the asserted second derivative by the inclusion-exclusion formula for the volume below a coordinate sum in the unit cube. That formula follows from the simplex volume $x_+^D/D!$ by subtracting coordinates above one and translating them down by one, then differentiating three times. The resulting $F_D''$ is continuous for $D\ge4$.

If $u=0$ all arguments of the summands in (1) tend uniformly to $D/2$. Otherwise their average converges to the integral average on $[(D-u)/2,(D+u)/2]$. By symmetry the factor $-1/2$ converts that integral average into $b_D(u)$. This proves the asserted main term.

## 2. Every other term

A cycle term of lengths $j_1,\ldots,j_s$ in the large factors, and a symmetric bounded binary character, has a weight polynomial that is a bounded polynomial times
\[
                \prod_{\ell=1}^s
               \frac{1-t^{j_\ell(a+t_\ell+1)}}{1-t^{j_\ell}} .
\]
Use a separate largest weight for this term. The fixed binary factors can be expanded into symmetry pairs if necessary, preserving parity. The second difference in (1) multiplies by $(1-t)^2$ up to a shift. At $t=1$ the remaining pole order of the fixed denominator is at most $s-2\le D-3$ for a nonidentity term. At any other root of unity of order $h>1$ the pole order is at most the number of lengths divisible by $h$, at most $\lfloor D/2\rfloor\le D-3$ for $D\ge5$. For $D=4$ the additional hypothesis gives the bound one. In lower tensor degree at most $D-2$, the same bounds hold without any further hypothesis. Fixed bounded polynomials and the finitely many numerator shifts do not increase these estimates.

Partial fractions thus give $O(a^{D-4})$ for the second difference at every index of absolute value $O(a)$, including cutoffs. A pole of order $h$ contributes a polynomially bounded sequence of order $h-1$ times a root of unity, and a polynomial part contributes finitely many coefficients. Formula (1) applies also when the requested weight exceeds this particular term's largest weight, by zero extension. The total error is $O((k+1)a^{D-4})$ since only boundedly many terms occur. This proves the estimate.

