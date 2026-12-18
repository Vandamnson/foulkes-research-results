# Keeping the cap in the signed integral

Local research draft, 15 December 2026. We extend [Relative](Relative.md) from $\beta_1=O(n)$ to
\[
             \sum_i\beta_i^2=O(n^3),\qquad P=o(\sqrt n),
                               \quad \omega=n^2/B=O(\sqrt n).    \tag{1}
\]
The other hypotheses are as in [Integral](../signed-integral/Integral.md), including $d\asymp n$, $D=d-\mu\asymp n$, a fixed number $r$ of upper parts, $1\le h<r$ macroscopic ones, and $\ell(\beta)\le N=n-r$. We prove [Fourier, (1)](../signed-integral/Fourier.md) under (1).

## 1. Capped fixed factors

For fixed letters change $q_k(t)$ of Integral (3) to
\[
        \widehat q_k(t)=
        H^{-1}e^{-a_0(k-\mu)}h_{d-k}(X)
                            -\sum_j t_j e^{(k-\mu)b_j},            \tag{2}
\]
where $h_{d-k}=0$ for $k>d$. Keep the original moved factors $g_l(k)$, which already include the cap. The approximation in Integral (4) with these factors has additive error $O(e^{-c n})$ in its normalization.

Here is the modification of that proof. Expand each fixed point into its extended rule and an error
\[
       \Delta(k)=h_{d-k}(X)-\mathcal D(e^{(k-\mu)y})
\]
where $\mathcal D$ is [the contour functional](../intermediate-rows/Contour.md). Thus $\Delta(k)=0$ for $k\le d$ and $|\Delta(k)|/|H|\le C e^{C P v_i}$ when $k=K_i>d$. Mark the sites at which we use this error. As in [Lower, Section 2](../intermediate-rows/Lower.md) take $f$ moved points and $s_0$ marked ones, $p=f+s_0$, $F=n-p$, $M=N-p$. Treat the marked sites as extra ordinary variables together with the moved cycles in the skew alphabet, to be evaluated on their powers by $\Delta$. Apply the exact Taylor identity of Integral only to the $F$ extended sites. On the simplex side the twist now reads
\[
     e^{a_0(|\rho|-\mu M)}
         =e^{a_0 r\mu}\exp\left(-a_0\sum_{\rm moved\ or\ marked}
                                                      (K_i-\mu)\right).
\]
Each marked site therefore costs $H^{-1}e^{-a_0(K_i-\mu)}\Delta(K_i)$ in the integrand. The ratio counting placements of the moved profile and the marked subset in rank $n$ versus rank $N$ is $n^{\underline p}/N^{\underline p}$. The factor $F!/M!$ gives $n!/N!$ after multiplication for **every** $p\le N$. The trace on the remaining letters is unchanged since the marked singletons are fixed by the permutation. Summing over all subsets of the fixed coordinates therefore changes $q$ to (2).

We justify the extensions of these sums. In the original rank-$n$ expression when $F<n/2$, the absolute bound of Lower, Section 3 is
\[
          B^{j-f}\exp(C n-c s_0\sqrt n)
\]
per specified permutation with $j$ nontrivial cycles and per marked subset. It holds under (1) since the rank-$n$ positive diagrams after removing the subtracted alphabet differ from $\beta$ by at most $rn$ boxes, and [Lower, (2)](../intermediate-rows/Lower.md) applies. At least one of $f,s_0$ is then at least $n/4$. The profile tail for $f\ge n/4$ has cost $e^{-c n\log n}$ by [Integral, Section 4](../signed-integral/Integral.md), and the total otherwise is $e^{O(1+\omega)}$. These pay the $2^n$ subsets and remaining $e^{C n}$ when combined with the savings on marked sites if $s_0\ge n/4$. On the rank-$N$ simplex side use exactly the same bound for $p>n/2$ in the expansion into marked sites. Indeed each marked site contributes at most $C e^{C P v_i}\mathbf1_{v_i>c'}$, each remaining fixed site costs $C e^{C P v_i}$, and $|g_l(k)|\le C^l B^{1-l}$. For the latter bound nonzero values have $k\le d$ so $|k-\mu|\le C n$. The absolute trace is at most $\dim V_K$. The subset exponential bound of Lower in rank $N$ covers the product and leaves a saving $e^{-c s_0\sqrt n}$ because $P=o(\sqrt n)$. Polynomial normalizing factors are harmless. This also accounts for $p>N$ on the original side, where no simplex formula was used.

For $F\ge n/2$, apply the Taylor identity through $M$ with $M\ge n/3$. Above this degree use the large circle $|x|=R_0$ in Lower, Section 3 on the original side. On the simplex side the $M$ factors give at most $C^n\exp(C R_0 P\sum v_i)$. Marked sites cost at most $C e^{C P v_i}$ each, with the moved factors bounded as above. Taking dimension-law expectation costs $e^{C' n}$ with $C'$ independent of fixed $R_0$ for all sufficiently large $n$, again by $P=o(\sqrt n)$ and Lower (2). Cauchy's bound yields $e^{-A n}$ for any fixed $A$ eventually by taking $R_0$ large. This pays every subset and the profile total. All estimates are uniform on the fixed complex neighborhood used in Integral. This proves the approximation with (2). No separate estimate against the full profile total is required for a single cap error.

## 2. Absolute estimates with the new fixed factor

Write $y_*=\sum t_j$, $v_i=|K_i-\mu|/n$, $S_0=\sum_i\min(v_i^2,v_i)$ and $b_i^*=e^{C_2 P v_i}-1$. In a neighborhood $v_i\le\epsilon_0$ for small fixed $\epsilon_0>0$ the cap is inactive because $D\asymp n$, so $\widehat q_{K_i}=q_{K_i}$ exactly. The positive term of (2) has uniformly bounded modulus at every $k$, by the ordinary geometric bound $|h_{d-k}(X)|\le C B$ and the cap. Consequently
\[
      |\widehat q_{K_i}(t)|\le(1-y_*/2)
       \exp(C\min(v_i^2,v_i))(1+2 y_* b_i^*)                        \tag{3}
\]
by the proof of [Trace, (6)](../signed-integral/Trace.md) with $C_2$ sufficiently large. By [Concentration, (3)](../square-sum/Concentration.md), $\mathbb E_0 e^{C S_0}=O_C(1)$ for any fixed $C$. The subset bound [Square, (7)](Square.md) and the proof of [Transfers, (7)](Transfers.md), now using Hölder with three factors, give
\[
 \mathbb E_0\!\left[\mathbf1_{\mathcal E} e^{C S_0}
                       \prod_i(1+2 y_* b_i^*)\right]
      \le C\Pr_0(\mathcal E)^{1/3}\exp(C n y_* P/\sqrt n) .          \tag{4}
\]

For $f<n/4$ the fixed sites give an additional $e^{-c n y_*}$ by (3), and $\exp(C n y_* P/\sqrt n)$ is absorbed in half this decay. Sum absolute values over permutations, dropping the stabilizer constraint if necessary. The moved factor bound gives a profile total $\le e^{C(1+\omega)}$. The factorial factor of order $n^r$ is paid by integrating in $y_*$ with density $y_*^{r-1}/(r-1)!$. At $f\ge n/4$ take the profile tail which pays even $e^{C n}$. Thus we may discard both $y_*>n^{-3/8}$ and any event of dimension probability $\le e^{-A\sqrt n}$ for a sufficiently large constant $A$. The discarded cost divided by $J$ in $\mathcal F$ is $o(n^{-L}e^{-C'\omega})$ for every fixed $L$, with $C'$ chosen in advance large enough to compare with $Z_N(\operatorname{Re}z)/J$.

## 3. Two possible largest lower scales

Take any subsequence and pass to one on which $\beta_1/n^{3/2}$ converges. Write $s=\operatorname{Re}z(w)$.

If the limit is zero, [Square, Sections 1 and 3](Square.md) allow any fixed exponent $A$ for the events $\sum v_i^2>L_0$ and $\max v_i>\epsilon_0$, on taking $L_0$ large. Discard these by Section 2. In the remaining set we can use [Relative, Sections 2 and 3](Relative.md) verbatim with $\max v_i\le\epsilon_0$ in place of $n^{-1/8}$. In detail, the only smallness required of that maximum is for the centered expansion, the cap and the lower bound $|q|\ge1/2$ after restricting $y_* b_i^*$ on ordinary groups. Choose $\epsilon_0$ small enough for all three. The sum of squares gives $\sum v_i=O(\sqrt n)$ in Relative (4). All tilted product estimates of Transfers hold by Square (2). Thus the decomposition Relative (6) and Fourier extraction apply.

If the limit is positive, first discard the event in [Square, (5)](Square.md) by Section 2 with $M_A$ sufficiently large. On the remaining weights the **absolute** sum of the moved profile factors at any weight, restricted to its stabilizer, is bounded by a constant. Indeed, writing $m_j$ for its equal-content group sizes, apply the profile bound group by group. The cost is
\[
           \exp(C\sum_j m_j^2/B)
                     \le\exp(C N M_A\sqrt n/B)=O_A(1).
\]
This is the only modification needed in (4) when estimating a smaller event on these weights. The terms with $f\ge n/4$ still have the previous negligible bound. In particular the cost of any such event divided by $J$ is at most $C_A\Pr_0(\mathcal E)^{1/3}$ up to the large-support tail. Here $Z_N(s)\asymp J$ by Square (6).

We can now discard $\max v_i>\epsilon_0$ and $\sum v_i^2>L_0$ by Square, Section 3 in the ordinary law with its fixed $c_1>0$. Their cost is superpolynomially small. The same applies to violations of the two $b_i^*$ restrictions of Relative (5) by Square, Section 3. All remaining $\widehat q$ are the original $q$. The proof of Relative (6) applies on these weights since $\epsilon_0$ is small, the class estimates are unchanged and $Z_N(s)\asymp J$. The omitted share of the reference trace is superpolynomially small by (6) of Square on the retained group sizes, and by the global $e^{C\sqrt n}$ times the small probability on the discarded sizes. This proves the same local decomposition and estimate in this case as well.

In both cases the exterior estimates of [Fourier, Section 1](../signed-integral/Fourier.md) follow directly from [the original exterior proof](../intermediate-rows/Fourier.md) for the square-sum hypothesis. The profile total $e^{O(1+\omega)}$ and the cost $J/Z_N(s)\le e^{C\omega}$ are subexponential. Single cap errors need only the estimate $e^{-c\sqrt n}$ of Lower (8) on the compact exterior since the factor $(1-\eta)^n e^{\epsilon n}$ already gives exponential decay for small $\epsilon$. Larger angles use the actual rules. The local integration and error division of Relative now prove the claimed formula, along either type of subsequence.
