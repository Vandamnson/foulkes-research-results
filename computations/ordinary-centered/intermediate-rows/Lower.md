# Removing the lower partition with several upper scales

Use [Contour](Contour.md), in particular $P=o(\sqrt n)$, and the notation
\[
       R(X)=[s_\beta(Y)]\prod_{i,j}(1-Y_j/X_i)\ h_n[h_d(X,Y)] .
\]
We prove, on the indicated complex neighborhoods,
\[
      R(X)=\frac{H^n J}{n!}\left(\prod_i X_i^\mu\right)\mathcal A(w),
       \qquad |\mathcal A(w)|\le C,\quad
                   \mathcal A(h')\ge c>0\quad(h'\text{ real}).     \tag{1}
\]
Fractional powers use the local log coordinates. The factor is an artifact of the extraction and is used only locally. The original $R$ is Laurent of integral degree $nd-m$.

## 1. Bounds for subsets of the full content

Let $K$ be the content of the ordinary rank-$N$ tableau of $\beta$, $v_i=|K_i-\mu|/n$, $S=\sum\min(v_i^2,v_i)$. By [Concentration](../square-sum/Concentration.md) with bounded $G$ and $D\asymp n$, for any fixed $C$ and some small $c_1>0$,
\[
       \mathbb E e^{C S}\le C',\qquad
       \mathbb E e^{c_1\sqrt n\sum_{i\in I} v_i}\le C_1^{1+|I|}     \tag{2}
\]
for every subset $I$. For the second bound sum the estimates (2) there over all choices of signs on $I$. The shift from $m/N$ to $\mu$ is $O(1)$ and costs at most $e^{O(|I|/\sqrt n)}$. In rank $n$ the subset estimate also holds for every $\nu\subseteq\beta$ with $m-|\nu|\le rn$, since its mean differs from $\mu$ by $O(1)$.

For any fixed $\epsilon,C>0$ put $Z_\epsilon=\sum_{v_i>\epsilon}v_i$. Then
\[
                         \mathbb E e^{C P Z_\epsilon}\le C'.        \tag{3}
\]
Indeed expand a product bounding the exponential by $\prod_i(1+e^{CPv_i}\mathbf1_{v_i>\epsilon})$. On a chosen subset $I$ the summand is bounded in expectation by $C_1^{1+|I|}\exp(-c_1\epsilon\sqrt n |I|/2)$ from (2) and $P=o(\sqrt n)$. Sum the binomial series. These estimates hold for every larger fixed multiplier of $S$ or $P Z_\epsilon$ as well.

## 2. Centering, the cap and the signed assignments

Use the [cycle expansion and splitting](../square-sum/Cycles.md) with $f$ moved letters in $j$ cycles, $s$ error letters, $p=f+s$, $F=n-p$, $M=N-p$. On a fixed point use [Contour, (2)](Contour.md), with $a_0=L(y)$ and $V=L((y-a_0)^2)$. Then $|a_0|=O(1/n)$, $|V|=O(1/n^2)$ by (5) there. On $z^k$ the error divided by $B$ is bounded by
\[
                C e^{C P |k-\mu|/n}\mathbf1_{k>d}.                \tag{4}
\]
The actual rule is zero for $k>d$ and agrees with the contour for $k\le d$. For a moved cycle of length $l$, the ordinary rule $h_{d-k}(X^l)$ is bounded by $C^l B$ by summing the intermediate letters geometrically and using the dimension bound on the first $h$ letters. This holds at arbitrary phases at the fixed real radii.

For $F\ge n/2$ normalize by $H^F B^{j+s}J\prod X_i^\mu$. Write $b_i'=-\log X_i$ for the subtracted logs. The identity for the twist is
\[
     e^{-\mu\sum y_i}
       = e^{-\mu\sum b_i'} e^{-\mu(\sum y_i-\sum b_i')}.
\]
Thus the first factor is precisely $\prod X_i^\mu$. As in Section 2 of [Cycles](../square-sum/Cycles.md) the remaining expression, before evaluating the other $p$ letters in $A$, uses
\[
   \sum_{\rho\subseteq\beta} e^{a_0(|\rho|-\mu M)}
        s_{\beta/\rho}(A)\,
        L^{\otimes F}
          \left[e^{-\mu x p_1(Y_0)}s_\rho(e^{xY_0})\right]_{x=1},     \tag{5}
\]
where the positive logs in $Y_0$ are $y_i-a_0$ and the subtracted ones are $b_i'-a_0$. The logarithmic signed translation through degree $M$ from [Translation](../linear-tails/Translation.md) therefore applies. As there, $\ell(\rho)>M$ makes all these terms zero. The normalized positive comparison measure through degree $M$ is the full tableau law in (2) split at its first $M$ letters. Each positive upper assignment uses a **distinct** one of the $F$ log variables. Any subtracted log can be reused with its multiplicity factorial.

Here are the needed changes to [the deterministic moment bound](../square-sum/Moments.md). In the symmetrized coefficient with $l$ used indices the unsigned assignment count for $k$ specified subtracted indices, divided by $M^{\underline l}$, is at most $C^l k!/M^k$. Absorb $C^l$ in the power series by scaling arguments by a fixed constant. For each positive assignment with exponent $i\ge1$ use the absolute moment $|L((y-a_0)^i)|$ against $(C n v_t)^i/i!$ at index $t$. The first moment is zero. For $v_t\le\epsilon$ sufficiently small the sum over $i\ge2$ is at most $C' v_t^2$ by the absolute exponential moment (5) of Contour. For $v_t>\epsilon$ use $C'e^{C' P v_t}$ by the support bound there. Including unused choices, the whole positive cost is at most
\[
                          e^{C S+C P Z_\epsilon}.                 \tag{6}
\]
These arguments still hold if every Taylor term of degree $i$ is multiplied by $2^i$, by decreasing $\epsilon$ once. Without a vanishing first moment one can use the same bound times $e^{C\sum v_i}$ provided $|L(1)|\le1$.

On a subtracted assignment at index $t$ the cost is at most
\[
                  e^{C P v_t}-1
                     \le C'(P/\sqrt n)e^{c_2\sqrt n v_t},          \tag{7}
\]
where $c_2>0$ is arbitrarily small and fixed, since $P/\sqrt n\to0$. Instead of using a worst-case content here, sum the assignments **after** taking expectations. The prefactor in (5) costs at most $e^{C+C\sum_{i>M}v_i}$ since $|\rho|-\mu M=r\mu-\sum_{i>M}(K_i-\mu)$. Each error letter additionally costs (4), supported at $v_i\ge c>0$ because $D\asymp n$.

For a specified set $I$ of $k$ subtracted assignments among the first $M$ content coordinates, bound the factors from (7), the prefactor and the error letters together in expectation against (6). Cauchy–Schwarz, (2) and (3) give the bound
\[
          C^{1+p}\left(C P/\sqrt n\right)^k e^{-c_3 s\sqrt n}.     \tag{8}
\]
Indeed use a fixed small fraction of the coefficient $c_1\sqrt n$ from (2) on each coordinate of $I$ and on each of the other $p$ letters. This covers the factors with coefficients $C P$ or constants and (7) even after squaring. Each error letter leaves a fixed fraction of that coefficient for the tail saving. The two sets of indices are disjoint. The exponential in (6) has bounded second moment by (2)–(3). Root phases can be dropped after summing rotations to discard noninteger exponents, as in the earlier argument. Finally $\binom M k k!/M^k\le1$. Thus (8) is summable over assignments and its entire $k\ge1$ part gains a factor $O(P/\sqrt n)=o(1)$. This proves the required bounded low-degree estimate with exponential decay in $s$.


## 3. High degrees and large supports

For $F\ge n/2$ the high-degree cost in the same normalization is at most $e^{-A_0 n}$ with any fixed $A_0>0$ eventually. To see this, recombine (5) before taking absolute values as in [Cycles, Section 3](../square-sum/Cycles.md). On $|x|=R_0>1$ the positive logs are $a_0+x(y_i-a_0)$ and the subtracted logs are $a_0+x(b_i'-a_0)$, all of modulus at most $C R_0 P/n$. The combined character has the signed centering twist with those logs. Expand the negative alphabet last, leaving ordinary rank-$n$ positive shapes $\nu\subseteq\beta$ with $m-|\nu|\le rn$. The subtracted factors and their twist have cost at most $e^{C R_0 P}$ times the unsigned skew dimensions. On all positive letters, after retaining the twist for the first $F$, the absolute value on a weight is bounded by
\[
                        C^p e^{C R_0 P\sum_i v_i}.
\]
Indeed (4) controls the error letters, the moved letters cost $C^f$ after normalization, and the positive part of the twist centers the contour logs at $\mu$. By the rank-$n$ subset estimate (2) the expectation is at most $e^{C_4 n}$ for large $n$, with $C_4$ **independent of $R_0$**, since $R_0$ is fixed and $P=o(\sqrt n)$. The total contour variations and the sum of unsigned dimensions divided by $J$ cost at most $e^{C_5 n}$ independently of $R_0$, by (5) of Contour and [the dual Pieri estimate](../square-sum/Cycles.md). Taking $R_0$ sufficiently large and using $M\ge n/3$ in the Cauchy bound above degree $M$ proves the assertion.

With normalization $H^n J\prod X_i^\mu$, multiply the preceding estimates by at most $C^p B^{j-f}$. As in [Cycles, Section 4](../square-sum/Cycles.md), the number of permutations of a moved profile $(c_l)$ times $C^f B^{j-f}$ is at most
\[
              \prod_{l\ge2}\frac{1}{c_l!}
                      \left(\frac{C^l n^l}{l B^{l-1}}\right)^{c_l}. \tag{9}
\]
Now $n^2/B=o(1)$ since $h\ge3$ and at least one $A_i\to\infty$. Thus the sum over all nonidentity profiles is $o(1)$, and the tail at $f\ge n/4$ is $e^{-c n\log n}$ by inserting $n^{f/8}$. Choose $A_0$ large enough to pay all subsets in the high-degree bound. For the low-degree terms (8) summed over $s\ge1$ contributes $o(1)$ by the binomial series.

If $F<n/2$ drop all signs before translation as in the large-support part of the same reference. In each ordinary rank-$n$ shape $\nu$ the extended fixed letters and the errors now cost at most $e^{C n+C P\sum_i v_i}$ after extracting their powers of $B$. The real modulus of the inverse factor $\prod X_i^{-\mu}$ is at most $e^{C P}$. Apply (2) on all coordinates, using the remaining exponent budget to save $e^{-c s\sqrt n}$ on error events. Including the unsigned dimensions gives $B^{j-f} e^{C n-c s\sqrt n}$ in the final normalization. Either $s\ge n/4$ or $f\ge n/4$ so all such terms are negligible even after summing subsets.

## 4. The main term

Only the identity profile with $s=0$ remains, where $M=N$, $\rho=\beta$, and the prefactor in (5) is $e^{a_0 r\mu}$. By (8) all subtracted assignments cost $o(1)$. For the positive assignments the ratio to the ordinary independent sum at $l$ used indices is $n^{\underline l}/N^{\underline l}\to1$ for each fixed $l$. The doubled degree bound in (6) has bounded expectation and pays for truncation uniformly. Hence one may replace the ratio by one and sum all degrees, with $o(1)$ normalized error. This gives
\[
 \begin{split}
     \mathcal A(w)
        &=e^{a_0 r\mu}\,\mathbb E_K
              \prod_{i=1}^N L\left(e^{(K_i-\mu)(y-a_0)}\right)+o(1)\\
        &=e^{a_0 r\mu}\,\mathbb E_K e^{n^2 V S/2}+o(1).             \tag{10}
 \end{split}
\]
For the second line, (2) gives $\max v_i\to0$ in probability. On this event the log expansion of the product has error $O(\sum v_i^3)\le O(S\max v_i)$ by the absolute exponential moment of the contours. This tends to zero in probability by (2). The absolute bounds in (2), (3) and (6) give uniform integrability, including for the expression with the truncated square. This proves (10) uniformly on the chosen compact complex neighborhoods. On the real locus $a_0,V$ are real by conjugation of (2) of Contour. The second line is bounded below by a positive constant by Jensen, $|a_0|=O(1/n)$, $|V|=O(1/n^2)$ and $\mathbb E S=O(1)$. This proves (1).

