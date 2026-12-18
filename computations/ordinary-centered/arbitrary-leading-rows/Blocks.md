# Large gaps and large leading rows

Use [the theorem notation](Theorem.md). We work after the elementary degree and gap reductions there, so $b<a^2$, $p_r=\sum_{i>r}\lambda_i=o(a)$. In this note the aspect ratio $b/a$ tends to infinity, and $\lambda_3\gtrsim b$. Pass to subsequences throughout. Choose $l$ as the number of rows among the first $r$ with positive extended limits of $\lambda_i/a$. Then $3\le l\le r$ and the rest form a partition $\sigma$ of size $p=o(a)$. Use $D_\sigma=f^\sigma/p!$.

## 1. Two estimates with matching smaller factors

First we have
\[
 S\le s_\sigma(1^a)\binom{a+p-1}{p}
        \binom{a+b}{a}\prod_{i=3}^l\binom{a+\lambda_i-1}{a-1}
 \le D_\sigma a^p
     \exp\left(a\log(b/a)+a\sum_{i=3}^l\log(1+\lambda_i/a)+O_r(a)\right).
                                                                    \tag{1}
\]
Indeed restrict to individual weights on the first $l$ variables and to the type $\sigma$ on the remaining variables. Each copy of the requested type contributes at least once by the top-row branching choice. Before symmetrizing the $a$ sites, record the list of exponents of the first $l$ variables at each site. Each orbit contributes at most the multiplicity on one representative, since an invariant vector is determined on that orbit by its component there. The tensor product of the smaller symmetric powers at that representative has multiplicity at most $s_\sigma(1^a)$ by Cauchy. Sort the exponents of the second variable through the sites, choosing a multiset from $0,\ldots,b$. Record each of the exponent lists from the third through the $l$th by weak composition, and the smaller total degrees by another weak composition. The first variable is then determined site by site. This bounds the number of orbits even in the presence of ties. For the second estimate use the hook-content formula $s_\sigma(1^a)\le D_\sigma(a+p)^p$ and elementary binomial estimates.

Second, take an auxiliary label $\gamma$ of area $na$ with $a<n\asymp a$, the same suffix $\sigma$ and first $l$ rows of size at least a fixed multiple of $a$. Set
\[
             P_\gamma=\prod_{i=2}^l\max(1,\gamma_i/n).
\]
If $P_\gamma/n\to\infty$ then
\[
 [s_\gamma] h_n[h_a]\ \ge\
        D_\sigma a^p \exp\{n\log(P_\gamma/n)-O(a)\}.                \tag{2}
\]
Apply [Target, (3)](../large-leading-rows/Target.md) at common length zero. The count radius is comparable to $n/P_\gamma$, and the main spatial radii are at most one. The pure value is at least one. Restoring the $p$ count factors to the marked term gives $(c_1 a)^p e^{-O(p^2/a)}$ as a lower bound before $D_\sigma$, by (2) in Section 3 of that proof. The alternating and Gaussian factors cost at most a power of $a$. This gives (2), including ties.

For all large $a$ and $1\le j\le r$, the rectangle $((2a^2)^j)$ occurs in $h_{2ja}[h_a]$. At $j\ge3$ this follows from (2) with $l=j$ and empty suffix, since $P_\gamma\asymp a^{j-1}$. The one-row case is automatic. At $j=2$ it suffices to exhibit a nonzero quartic invariant of binary forms of degree $a$. If $a$ is even use the square of full contraction of two identical forms with the alternating form. At odd $a\ge3$ contract two copies in $a-1$ places and symmetrize the two remaining entries to obtain a quadratic form, then take its discriminant. Both constructions are invariant and nonzero on $X^a+Y^a$, where the cross contractions survive with equal signs, giving a nonzero constant or a nonzero multiple of $XY$ respectively. They give a copy of $(2a,2a)$ in $h_4[h_a]$ by duality and degree. Raise to the $a$th power. Multiplication by any nonzero highest vector in the symmetric algebra of $\operatorname{Sym}^a V$ is injective and adds the highest weights.

## 2. When $\lambda_2/a^2\to\infty$

Put $g_i=\lambda_i-\lambda_{i+1}$ for $1\le i\le l$, where $\lambda_{l+1}=\sigma_1$ or zero. Let $J\ge2$ be the largest index with $g_J/a^2\to\infty$, taking limits first. This index exists since $\lambda_2/a^2\to\infty$ and $\sigma_1=o(a)$. Fix an integer $K>r+2$. At $i\ne J$ keep $g_i$ if $g_i<2a^2$, and otherwise keep $2a^2$ plus its least nonnegative residue modulo $2a^2$. At $J$ keep $2K a^2$ plus the residue. All changes are decreases eventually. Reconstruct a partition $\gamma$ by these new differences above the unchanged suffix. Each decrease of $2a^2$ at $i$ removes the rectangle $((2a^2)^i)$. Thus $|\gamma|=na$ with
\[
                   2KJ a\le n\le C_{r,K}a,\qquad
                          T\ge [s_\gamma]h_n[h_a].                 \tag{3}
\]
The lower bound follows from the rectangle at $J$ that was retained. The multiplicity bound follows by multiplying back all removed rectangles. This avoids separate divisibility conditions at tied rows.

A changed gap retains at least $2a^2$, so each row is either unchanged or at least $2a^2$. In particular all first $l$ rows satisfy the size hypothesis of (2). If $J\ge3$ then $P_\gamma/n\gtrsim a$ because the second and third rows have size at least $2K a^2$. If $J=2$ then $\lambda_3=O(a^2)$, so $\gamma_3\gtrsim\lambda_3$.

For $J\ge3$, (1) has exponent at most $(2r-3)a\log a+O_r(a)$ because $b<a^2$ and each $\lambda_i<a^3$. By (2)–(3) the target has exponent at least $2KJ a\log a-O(a)$. For $J=2$, write $L=\lambda_3/a\to\infty$. We have $b/a=O(L)$, and $\log(P_\gamma/n)\ge\log L-O(1)$ by the retained second and third rows. The source exponent is at most $(r-1)a\log L+O(a)$, the target exponent at least $4K a\log L-O(a)$. In both cases $T>S$ eventually.

## 3. Bounded $\lambda_2/a^2$ with a large product

Suppose $\lambda_2=O(a^2)$ and $P_a/a\to\infty$ for $P_a=\prod_{i=2}^l\max(1,\lambda_i/a)$. Let $\omega=(\lambda_2,\ldots)$ and choose a fixed integer $K$ so large that $|\omega|+\lambda_2\le(K-1)a^2$ eventually. Put $n=Ka$ and $\gamma=(na-|\omega|,\omega)$. Multiplying by the first pure power gives $T\ge [s_\gamma]h_n[h_a]$. Use the averaged spatial parameters of [Target](../large-leading-rows/Target.md) for this label in (2). Write $x$ for the $l-1$ principal radii, and let $z_0$ be the count radius. Thus $z_0\asymp a/P_a\to0$. The strict separation of $\gamma_1$ from $\gamma_2$ as fractions of $na$ ensures
\[
                  \prod_{i=2}^l (1-x_i)^{-1}=O(P_a).
\]
For each other simplex variable, pairing with the leading coordinate in the limiting tilt gives a strictly negative limiting scaled log by the strict difference of their means. All remaining variables have strictly negative log on their own scales.

With $\mu=(\lambda_2,\ldots,\lambda_l)$ keep the spatial factor in (2). The target is bounded below by
\[
                  D_\sigma a^p z_0^{-n} x^{-\mu} e^{-O(a)} .
\]
For the source use the first-row formula or directly branch to the principal and smaller alphabets, omitting the Weyl factors by positivity before extracting $\sigma$. At count radius $z_0$ and spatial radii $x$, the unrestricted pure product, including the empty mode, costs $\exp(O(z_0 P_a))=\exp(O(a))$. For the marked part use [the disjoint subset formula](../disjoint-cycles/Subsets.md) with no prefactors. The linear normalization is $z_0\prod(1-x_i)^{-1}=O(a)$, or just divide the smaller letters by $a$ as in [Comparison, (6)](../large-leading-rows/Comparison.md). The resulting unused-label factors cost $O(1)$ each, and each size-$k$ activity for $k\ge2$ has norm at most $k! C^k a^{1-k}$. All families together cost $e^{O(p+p^2/a)}$. Dropping the cap only enlarges the unprojected positive character. Thus
\[
                  S\le D_\sigma a^p z_0^{-a}x^{-\mu} e^{O(a)}.
\]
The ratio is at most $z_0^{(K-1)a} e^{O(a)}\to0$, proving the desired strict comparison.

