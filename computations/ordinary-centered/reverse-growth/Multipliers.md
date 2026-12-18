# Independent highest vectors at several rectangular heights

Use $d=j+q$ with fixed $q\ge1$ and $j\ge3$ except where stated. We need a lower bound in the polynomial algebra on $\operatorname{Sym}^d\mathbb C^{q+l}$ with highest weights in the positive alphabet.

## 1. A dimension bound

For $t\ge2$, $d\ge2$, the ring of $SL_t$ invariants in $\operatorname{Sym}(\operatorname{Sym}^d\mathbb C^t)$ has transcendence degree at least
\[
                        E(t,d)=\binom{t+d-1}d-t^2.
\]
Here the deliberately unused parameter in the count of matrices is harmless. We give the argument since we need several independent elements. It expands the [single invariant argument](../harmonic-products/Degree-one.md).

Let $D=\binom{t+d-1}d$ and $z$ denote $D$ independent coordinates of a generic point of the dual space of forms. For each integer $K$ evaluate all monomials through degree $K$ at $g z$ as functions of $g\in SL_t$, over the field $\mathbb C(z)$. The dimension of their span is $O((1+K)^{t^2})$ because the matrix entries on the dual are polynomials of bounded degree in $t^2$ parameters. This also follows by using cofactors for $g^{-1}$. Choose a maximal linearly independent subset and express all other functions in it. The rational coefficients are invariant functions of $z$, since changing $z$ by a fixed group element changes the argument $g$ by right translation and preserves the unique linear relations.

Let $F$ be the subfield of $\mathbb C(z)$ generated over $\mathbb C$ by these coefficients for every $K$. Evaluation at the identity shows that the span of all coordinate monomials of degree at most $K$ over $F$ has dimension $O((1+K)^{t^2})$. Any algebraically independent subset of the coordinates over $F$ has size at most $t^2$ by monomial counting. A maximal subset generates a field over which all other coordinates are algebraic, so $\operatorname{trdeg}_{\mathbb C}F\ge D-t^2$.

Numerator and denominator of a reduced invariant fraction are semi-invariants with the same scalar by unique factorization. On each elementary one-parameter subgroup that scalar is polynomial, everywhere nonzero, and one at zero, hence identically one. Those subgroups generate $SL_t$, so both polynomials are invariant. Their homogeneous components are invariant too. This proves the bound with homogeneous polynomial generators available for selection, without needing finite generation.

Each nonconstant homogeneous invariant is a highest vector of weight $(B^t)$ with $tB$ equal to $d$ times its polynomial degree. This also holds upon inclusion as a polynomial in the first $t$ coordinates of a larger alphabet.

## 2. Column lengths for simultaneous multiplication

Write $H_h=\binom{h+j-1}j$ and $E_h=E(q+h,d)$ for $h\ge j$. Then
\[
                        E_h-h>H_h .                               \tag{1}
\]
Indeed $E(t,d)$ is increasing in either argument for $t,d\ge4$, using $\binom{t+d-1}{d-1}>2t+1$ for the $t$ increment. Thus it suffices to take $q=1$. By Pascal,
\[
          \binom{h+j+1}{j+1}-\binom{h+j-1}j
                         \ge \binom{h+j}j
                         \ge \binom{h+3}3>(h+1)^2+h
\]
for $h\ge3$, by expansion. This also shows there are more than enough vectors to pay for choosing a fixed total degree in each height.

Take any increasing sequence of heights $h_1<\cdots<h_s$ from $[j,l]$. At the first height choose $E_{h_1}$ algebraically independent homogeneous invariants on $q+h_1$ letters. At the next extend this set by $E_{h_2}-E_{h_1}$ homogeneous invariants on $q+h_2$ letters, and continue. At each step this is possible in the common polynomial algebra because the invariant subring at the new height alone has transcendence degree at least the required combined size. If all its homogeneous elements were algebraic over the field generated so far, this would be impossible. The earlier elements need not be invariants of the larger group.

By raising chosen polynomials to fixed positive powers, make their widths $B$ equal to a common step $J$ also divisible by the step of [Algebra, Section 4](../harmonic-products/Algebra.md). Powers preserve algebraic independence by distinct monomials. We can fix $J$ before selecting the sequence of heights by taking a common multiple over the finitely many possible sequences.

Suppose a partition $\rho$ of length at most $q+l$ has entries divisible by $J$, and at each selected height has difference $\rho_{q+h_i}-\rho_{q+h_i+1}=a^{\tau_{h_i}+o(1)}$ with $\tau_{h_i}>0$. Write $e_i=E_{h_i}-E_{h_{i-1}}$ with the initial subtracted value zero. Form products using exactly $n_i=(\rho_{q+h_i}-\rho_{q+h_i+1})/J$ factors from that height. These products are linearly independent by construction. Multiply by a fixed nonzero vector supplying the other columns, using the domain property. The ground multiplicity of $\rho$ is thus at least
\[
                          \prod_i\binom{n_i+e_i-1}{e_i-1}.
\]
At the steps of the limiting sequence $\tau_h$ in [Growth](Growth.md), this gives exponent of $a$ at least
\[
 \sum_i\tau_{h_i}(e_i-1)
   =\sum_i(\tau_{h_i}-\tau_{h_{i+1}})(E_{h_i}-i)
   >\sum_h(\tau_h-\tau_{h+1})H_h .
\]
Here the final $\tau_{h_{s+1}}$ means zero. Use $i\le h_i$ and (1) at every positive step. The proof only requires the prescribed asymptotic differences at these heights.
