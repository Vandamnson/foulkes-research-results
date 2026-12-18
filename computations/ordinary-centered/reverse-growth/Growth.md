# Reversing both alphabets above the average row length

Local research draft for independent review, 15 December 2026. Characteristic zero. We use the notation
\[
          b=a+q,\quad S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
\]
Fix $q\ge1$ and a bound on the number of padded rows of $\lambda\vdash ab$ whose length differs from a common length $c>b$. Set
\[
 j=c-b,\quad d=c-a=j+q,\quad
 \alpha=(\lambda_i-c:\lambda_i>c),\quad
 \beta=(c-\lambda_i:\lambda_i<c)\text{ in reverse order},\quad
 M=|\alpha|.
\]
Include the zeros of $\lambda$ among the $a$ padded rows. Then $|\beta|=ja+M$. Since $\beta_i\le c$, with $l=\ell(\beta)$ we have $j(a-l)\le l(a+q)$. We may pass to fixed $j,l$ and fixed length of $\alpha$. In particular $j\ge1$, $d\ge2$ are bounded, $M=O(a)$ and at least $j$ entries of $\beta$ are of order $a$.

**Proposition for review.** If $M\to\infty$ then $S\le T$ eventually. In fact for even $c$ the target is eventually positive and $S/T\to0$. For odd $c$ the source vanishes eventually even at bounded $M$.

In the notation of [the reversed mixed identity](../unequal-rows/Reverse.md), put $\gamma=(c^q,\beta)$. At even $c$ we have
\[
          S=M_a^+(\beta,\alpha)\text{ in degree }j,\qquad
          T=M_b^+(\gamma,\alpha)\text{ in degree }d .
\]
At odd $c$ the source requires $a$ distinct modes of degree difference $j$ with total deficit $M=O(a)$. A fixed bound on deficit then applies to at least half of them, giving a contradiction since there are boundedly many such modes. For even $c$ and $M\gtrsim a$, [the earlier estimate, Section 4](../unequal-rows/Reverse.md) suffices. Thus assume $M\to\infty$ and $M=o(a)$.

## 1. A smaller comparison scale

In the target alphabet of $q+l$ positive letters, use the ground multipliers from [Algebra, Sections 2 and 4](../harmonic-products/Algebra.md) at fixed degree $d\ge2$. There is a common step $J$ such that each partition of this length with all entries divisible by $J$ occurs in the ground polynomial algebra
$\operatorname{Sym}(\operatorname{Sym}^d\mathbb C^{q+l})$. We may increase $J$ by any fixed multiple.

Choose $t$ so that
\[
                  \sum_i\min(\gamma_i,t)=M+d M.
\]
This is possible since $M=o(a)$, and $t\asymp M$. For the partition of excesses $(\gamma_i-t)_+$ round each successive difference down to a multiple of $J$. The resulting partition $\rho$ leaves a partition $A=\gamma-\rho$ with $A_i=\min(\gamma_i,t)+O(1)$ and $A_i=\gamma_i$ if $\gamma_i\le t$. The residual site count is $m=(|A|-M)/d=M+O(1)$. Multiplication by a ground highest vector of label $\rho$ gives
\[
                            T\ge M_m^+(A,\alpha).
\]
This uses the product rule in the domain of harmonic highest vectors. We may also multiply a single nonzero residual vector by a whole space of ground highest vectors of weight $\rho$, obtaining at least the dimension of that space in the target.

Apply [Few](../unequal-rows/Few.md) with its size parameter equal to $M$. The degree $d$ is fixed, $m/M\to1$, $|\alpha|=M$, and all positive parts are $O(M)$, so all hypotheses hold. For the solution $L$ in that result put $N=M/L$. We have $\log T\ge\kappa N$ for some fixed $\kappa>0$ on the chosen subsequence, and
\[
 N\asymp L^{q-1}\prod_{i=1}^l(1+\min(\beta_i,M)/N)
                       \prod_i(1+\alpha_i/N),\qquad L\to\infty.    \tag{1}
\]
Indeed the $q$ new parts have residual size comparable to $M$ and the first is omitted in the product of Few. Each old part gives a factor comparable to the one displayed. There are at least $j$ large old parts and at least one $\alpha_i\asymp M$, so $N\gtrsim L^d$.

## 2. The source

Work in the symmetric algebra on modes $x^u y^v$ of degree difference $j$, with the $x$ totals $\beta$, $y$ totals $\alpha$. Separate the ground modes, those with $v=0$. For the others choose the $s$ indices with $\beta_i\ge M$ to have zero price. There are at least $j$ such indices eventually. Give each remaining positive coordinate of total $h$ and every deficit coordinate of total $h$ price $1/(K(1+h/N))$ for a fixed $K\ge1$.

The log number of choices of nonground factors with totals bounded by the prescribed ones is $o(N)$. To see this, ignore the site limit and restore the priced totals at log cost $O(N/K)$. Every nonground factor has a nonzero priced vector. At such a vector with price $v_*$, the number of choices of the $s$ remaining exponents is at most $C_K L^{s-1}(1+v_*)^{s-1}$ by compositions of the remaining positive degree, since the deficit degree is $O_K(L v_*)$. Thus the log product is at most
\[
 C_K L^{s-1}\prod_{\beta_i<M}(1+\beta_i/N)
                     \prod_i(1+\alpha_i/N)=O_K(N/L^q).
\]
Here we used [the elementary sum bound (2)](../unequal-rows/Source.md) and (1). Letting $K$ increase after taking the limit proves the claim.

If $j=1$ or $2$, each choice of nonground factors costs at most one further ground choice for the purpose of bounding **highest** multiplicities. More precisely on the highest space restrict the ground generators to zero except for the pure powers $x_i^j$. This is injective. For $j=2$ a generic symmetric form can be put in diagonal form by the unitriangular group, by successive elimination with nonzero leading pivots. In the dual generator coordinates the group is the one adding earlier rows to later rows. The same elimination for a linear form at $j=1$ needs no restriction, since the pure powers are all the modes. A highest vector is invariant under the group, which may also change the nonground variables freely as part of the same action. Its vanishing on the indicated slice would imply vanishing on a dense open set. The slice is torus stable, and each remaining pure-power exponent is determined by the desired total. This proves $\log(1+S)=o(N)$ for these $j$. The same reasoning at bounded $M$ shows $S=O(1)$ for $j=1,2$.

For $j\ge3$, use the elementary upper bound on the ground choices
\[
            \prod_{h=1}^l(1+\beta_h)^{H_h-H_{h-1}},\qquad
                   H_h=\binom{h+j-1}j,\quad H_0=0.                \tag{2}
\]
Indeed a ground mode whose last nonzero coordinate is $h$ has multiplicity at most $\beta_h$. In particular $\log(1+S)\le O(\log a)+o(N)$, proving the comparison at $N/\log a\to\infty$. It remains to consider $j\ge3$ and $N=O(\log a)$. By (1), $M=O((\log a)^{1+1/d})=a^{o(1)}$.

## 3. Paying for all the ground modes

Take limits $\tau_h=\lim\log(1+\beta_h)/\log a$, putting $\tau_{l+1}=0$. They are nonincreasing with $\tau_j=1$. Use heights $h$ where $\tau_h>\tau_{h+1}$. Then $h\ge j$, and the rounded partition $\rho$ in Section 1 has
\[
                  \rho_{q+h}-\rho_{q+h+1}=a^{\tau_h+o(1)}
\]
at every such height because $t=O(M)=a^{o(1)}$. Thus [the independent multiplier bound](Multipliers.md) applied to $\rho$ gives, by multiplying one nonzero residual vector,
\[
 \liminf\frac{\log T}{\log a}
       >\sum_h(\tau_h-\tau_{h+1})H_h
       \ \ge\ \limsup\frac{\log(1+S)}{\log a}.
\]
The upper bound uses (2) and $o(N)=o(\log a)$. This proves the proposition.

The ground comparison in this section also applies at bounded $M$ if a nonzero residual label can be found after removing suitable multiples of the same rectangles. The existence of that label is separate from the dimension count.
