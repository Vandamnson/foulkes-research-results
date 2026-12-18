# Allowing the gap and the changes to grow

Local research draft, 15 December 2026. Use the notation of [Comparison](Comparison.md) with $\rho,\beta$ omitting zero parts and with odd $c\ge1$. The data can vary with $a$. Set
\[
               D=2(p+e)+2qc-q-c+1
                =2(p+e)+(q-1)(c-1)+qc .
\]
This is the target tensor degree $D_T$ in that note. In particular $q,c,p,e\le D$.

**Proposition.** There is an absolute constant $C$ such that the ordinary comparison holds whenever
\[
                            a\ge (D+2)^{CD}.                       \tag{1}
\]
The proof does not evaluate $C$. In particular it suffices along any sequence that
\[
                q c+\sum_{i=3}^{a}|\lambda_i-c|
                           =o\!\left(\frac{\log a}{\log\log a}\right)
\]
with $c$ odd and $\lambda_2\ge c$ in the notation of Comparison. For this last assertion the lower rows are sorted, so their positive and negative changes give precisely $p,e$. In fact the bound on the sum alone forces $\lambda_2\ge c$ eventually, since otherwise all $a-2$ rows differ from $c$.

In this note a factor denoted by $L$ is bounded by $(D+2)^{C_0D}$ with an absolute constant $C_0$ which may increase finitely many times. Its reciprocal in a lower bound uses a positive such factor at least one. All estimates below are valid for $a$ larger than an absolute constant times $(D+2)^3$, increasing this polynomial if needed. The stronger requirement (1) is used for domination at the end.

## 1. Size of the character expansion

The virtual expansion in [Comparison, Section 3](Comparison.md) has total absolute scalar cost at most $L$ on both sides. We explain the bound to account also for a varying number of letters.

* Use the normalized Weyl factors to take the two small-alphabet Schur coefficients. They contribute at most $r!(q+l)!$ monomials. The prefactor in (1) of Comparison has $O((D+2)^2)$ binary or scalar factors, linear or bilinear in small letters. At most $D$ nonconstant choices can contribute by total small degree. Thus the number of selected terms, including their bounded binary weight monomials, is at most $L$. Keep symmetry of the binary character by grouping opposite weights.
* Each nonzero color is a nonzero vector of exponents in the small alphabets. An ordered list of at most $D$ colors has at most $O((D+2)^2)$ entries and their sum is at most $D$. The number of lists is at most $L$ by weak composition counting. This overcounts multisets, which suffices. At each color use its exterior power, and on the zero color use the complementary exterior power. The total degree of these exterior powers is at most $D$. All degrees of the underlying $U_j$ are $a+O(D+1)$. Every permutation expansion is a sum of normalized signed cycle characters with absolute scalar sum at most one for an exterior power. This gives the bound also when keeping all terms before cancellation.
* For the leading term (2) of Comparison one may instead use the Schur-functor formula directly. The absolute trace of a permutation in a representation of dimension $f^\tau$ is at most $f^\tau\le|\tau|!$, so this still costs at most $L$. The coefficient $C_{n,f,\eta}$ in (4) of Comparison is at least $1/L$. If $c=1$ and $p>0$, the positive difference $C_T-C_S$ in (5) is also at least $1/L$ by the integer numerators and factorial denominators.

All terms on a side of degree $D'$ have largest binary weight at most $D'a+O((D+2)^2)$. Lower terms have the bound $(D'-2)a+O((D+2)^2)$. The source is zero for $h_S<0$. Otherwise it is bounded above by $L a^{D_S}$, since each product of at most $D_S$ large characters has at most $(a+O(D+1))^{D_S}$ terms with multiplicities. This estimate includes the bounded weights from the prefactor.

## 2. Uniform binary estimate

For $D\ge4$ in the cases covered by [Bulk](Bulk.md), and $0\le k\le(D-1)a$ of the correct parity, the target multiplicity divided by $(k+1)a^{D-3}$ is
\[
                     C_T b_D(k/a)+O(L/a),                          \tag{2}
\]
where the coefficient and function are those of Comparison and Bulk. For the source at $c=1$ the same estimate holds with $C_S$. All constants in the error can be absorbed into $L$.

To verify the error size, take the second differences in [Bulk, (1)](Bulk.md). In the identity product there are at most $2^D$ numerator shifts. Each shifted input differs by $O((D+2)^2)$ from $s-|I|a$ before scaling to the variable $s/a$. On the relevant interval $|s|\le (D+2)a$ the cut-off binomial of degree $D-3$ differs from its rescaled leading truncated power by at most $L a^{D-4}$. Indeed telescope the product of the $D-3$ linear factors using bounds $O((D+2)a)$ on the factors and $O((D+2)^2)$ on each change. Across the cutoff, if just one side vanishes the remaining factors are $O((D+2)^2)$ and give the same bound. The density second derivative $F_D''$ is Lipschitz on the needed interval with constant at most $L$ by its truncated-power expression, also for $D=4$. The equally weighted grid of $k+1$ points in the average of Bulk is within $O((D+2)^2/a)$ of the corresponding uniform interval, pairing its points with consecutive subintervals of equal mass. This includes $k=0$ with a point interval. The uniform integral average gives $b_D(k/a)$ exactly, so the resulting error is $O(L/a)$.

For every other term the pole orders are at most $D-3$ as in Bulk. To see the uniform constant in partial fractions, factor the denominator over roots of unity, counting repetitions. The total degree is at most $D$, and distinct roots of orders at most $D$ have separation at least an absolute positive constant times $(D+2)^{-2}$, by separating the rational arguments modulo one. On a circle of a sufficiently small fixed multiple of this radius about a given root every linear factor has modulus at least a constant times $(D+2)^{-2}$. The leading scalar of the denominator has modulus one. The rational function with numerator $(1-t)^2$ is bounded by $L$ on these circles. Integrating for the principal parts therefore costs at most $L$ in each coefficient. If a polynomial part is needed its degree is at most two and its coefficients have the same bound, for example by the Laurent expansion at infinity. Restoring at most $2^D$ numerator shifts and at most $L$ bounded weights, each second difference is $O(L a^{D-4})$ by the pole orders and the binomial formula for each pole. These estimates prove (2).

## 3. A uniform lower bound at the center and away from the edge

For $0\le u\le D-1$ we have $b_D(u)\ge 1/L$. An explicit elementary estimate follows from the density recursion. Define $g_j(v)=F_j'((j-v)/2)$ on $v\ge0$ and use zero beyond the support. Then $g_2(v)=1$ on $0<v<2$ and for $j\ge3$,
\[
                     g_j(v)=\frac12\int_{|v-1|}^{v+1}
                                               g_{j-1}(w)\,dw .
\]
Indeed use the derivative of the convolution with one uniform density, then reflect about the center. Endpoint values of $g_2$ are immaterial.

For $0<u\le1$ restrict the first integral to $[1-u/4,1+u/4]$, and each subsequent integration to $[3/4,5/4]$. These intervals are contained in the required ones. This gives $g_D(u)\ge u/L$. For $1\le u\le D-1$ use the points
\[
              v_j=\tfrac32+\frac{j-2}{D-2}(u-\tfrac32),
                        \qquad j=2,\ldots,D .
\]
Each is at least one, and the step has absolute value at most $1-1/(2(D-2))$ for $D\ge4$. Restrict each successive integration down to $j=2$ to the interval of radius $1/(8D)$ about $v_j$. The step bound gives the required difference less than one, and consecutive values have sum greater than one. These two conditions are exactly the triangle inequalities for the integration range. The final interval lies in $(0,2)$. Hence $g_D(u)\ge 1/L$. Divide by $u\le D$ and use continuity at $u=0$. This proves the claimed lower bound.

## 4. Domination and the last strip

If $c\ge3$ and $S>0$, (3) of Comparison implies $D\ge5$ and $k\le (D-4)a+O((D+2)^2)\le(D-1)a$. By (2) and Section 3, for $a$ as in (1) with sufficiently large absolute $C$, the target is at least $a^{D-3}/L$. This strictly exceeds the source bound $L a^{D_S}$.

If $c=1$ and $p=0$ or $D=3$, use the exact results in [Edge](Edge.md). For $p>0,D\ge4$ and $k\le(D-1)a$, subtract the two estimates (2). The normalized leading difference is at least $1/L$ by Sections 1 and 3, and dominates $O(L/a)$ under (1). For $D=4$ the special cycle restriction was verified in Comparison.

Finally suppose $k>(D-1)a$ at $c=1,p>0$. No lower term reaches this weight by Section 1. With $M_S=M_T$ from Edge, a nonnegative index $j_0=(M_S-k)/2$ is at most $a/2+O((D+2)^2)$. Every discarded numerator in that calculation first occurs at degree at least $a-O(D+1)$, including the specialized Schur factor. Thus the exact coefficient comparison in [Edge, (1)](Edge.md) applies throughout this last strip under (1). This completes the proof.

