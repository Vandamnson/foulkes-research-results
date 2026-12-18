# Ordinary Foulkes on all rectangular labels for large parameters

Local research draft, 14 December 2026. Awaiting independent review.

**Theorem.** In characteristic zero, for all sufficiently large $b$, all $1\le a\le b$, and **every** rectangle $\lambda=(L^r)$ with $Lr=ab$,
\[
                   [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].     \tag{1}
\]
The cutoff is uniform in $a,r,L$ and has not been made explicit. This is an asymptotic result. It does not settle every finite instance or the conjecture for arbitrary partitions.

## 1. Reductions

Write $S,T$ for the left and right sides. For $a=b$ there is equality. For $r>a$ the source vanishes by Pieri. For $r=1$ both multiplicities are one. For $r=2$ equality follows from Hermite reciprocity. Directly, in two letters the weight lists of $\operatorname{Sym}^a(\operatorname{Sym}^b)$ and $\operatorname{Sym}^b(\operatorname{Sym}^a)$ agree by transposing partitions fitting in the $a$ by $b$ box, which gives equality of all multiplicities of length at most two.

For $a=1$ the comparison is equality, and for $a\ge2$ and $b\ge a(a-1)$ we use [OpenAI, quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex), which gives the ordinary inequality via surjectivity in the reverse direction. Thus we can assume $a<b<a^2$, so $a>\sqrt b$ tends to infinity. The only use of the canonical comparison here is the stated known large-degree range.

## 2. Short and intermediate heights

For $3\le r\le a^{1/100}$ use [Central](Central.md). It remains to consider $r>a^{1/100}$. Pad the rectangle to $b$ parts and write
\[
       w_0=\frac{\sum_i(\lambda_i-a)^2+\sum_{i<j}(\lambda_i-\lambda_j)}
                     {(b^2-1)\max(1,(L-a)/b)^2}.
\]
The quadratic and linear terms in the numerator are respectively $a^2 b(b-r)/r$ and $ab(b-r)$. If $r\le b/2$, the denominator is at most $b^2(a/r)^2$, giving $w_0\ge r/2$. If $r>b/2$, the maximum in the denominator is one since $(L-a)/b=a(b-r)/(br)\le1$. Hence $w_0\ge (b-r)/2$.

Suppose $b/2<r<a$. The integrality of the rectangular width implies $r\mid (a-r)(b-r)$. Both factors are positive, so $(b-r)^2\ge r$. Therefore in both cases with $r<a$, $w_0/\log b$ tends to infinity uniformly since $a>\sqrt b$. In fact $w_0\ge c b^{1/200}$, so even the earlier [balanced trace comparison](../balanced-flags/Comparison.md) with threshold $(\log b)^{801}$ gives (1). The later [logarithmic variation comparison](../logarithmic-bound/Comparison.md) also suffices. Only heights equal to the source rank still need attention.

## 3. Full source height

Here $r=a$, $L=b$. The balanced-weight realization in rank $a$ for the source is the one-dimensional character $\det^b$, so $S=0$ for odd $b$ and $a\ge2$, and $S=1$ for even $b$. For even $b$ we need
\[
                          [s_{(b^a)}]h_b[h_a]>0 .
\]
We recall the rectangular input from the earlier mixed tensor argument, including its citations so this part is independent of those notes.

For each $t\ge1$ and even $m\ge t$ we have
\[
                          [s_{(m^t)}]h_m[h_t]>0.                  \tag{2}
\]
For $t=1$ it is immediate. For even $t$ this is the [even-partition theorem of Bürgisser, Christandl and Ikenmeyer](https://arxiv.org/pdf/1003.4474#page=1), since $m$ is even and the height is at most the outer degree. We can first work in dimension at least $m$ and then specialize to $t$ variables.

For odd $t>1$ proceed by induction on $t$ and, for that $t$, on even $m\ge t$. If $t<m<2t$, the rectangular coefficient equals the corresponding one with $t$ replaced by $m-t<t$. Indeed by Cauchy decomposition it is the dimension of permutation invariants on weight $(t^m)$ of the rank $m$ Schur module of label $(m^t)$. Complementing in the $m$ by $m$ square takes the dual and twists by $\det^m$. It changes the balanced content to $((m-t)^m)$ and the twist on permutations is trivial. This proves the equality. At $m=2t$, use [Bürgisser and Ikenmeyer, Proposition 3.24(2)](https://arxiv.org/pdf/1511.02927#page=15) with $t$ variables and degree $t$, where $2t\le\binom{2t}{t}$. It gives a degree-$2t$ invariant on forms of degree $t$ nonzero on the power sum. The invariant in the dual space gives the same multiplicity of the trivial special-linear representation by duality. For $m>2t$ multiply nonzero invariants of degrees $t+1$ and $m-t-1$, both even, smaller than $m$ and at least $t+1$. This works in the symmetric algebra of $\operatorname{Sym}^t\mathbb C^t$, which has no zero divisors. Scalar weight forces the resulting rectangular type. Thus (2) holds by induction and gives (1) with $m=b$, $t=a$.

## 4. Scope and dependencies

The height gap argument uses the exact divisibility $r\mid ab$. Rounding $ab/r$ to obtain two adjacent row lengths can destroy that step. Likewise the small-height calculation uses a central region in highest-weight space, and includes a uniform absolute error which is too large for general shapes outside that region. There is no inference here of surjectivity for the canonical map below its proved range.

The large-height input in Section 2 is itself a local proof draft. Its dependencies, including the disjoint-pair argument for ordered growth, are included in the archive. The proof for $r\le a^{1/100}$ in the range $a<b\le a^2$ is independent of that input.

