# A fixed interval at the rectangle uniformly in the gap

Research draft of 25 December 2026, developed with OpenAI Codex. The proposed proof and earlier project inputs await independent review and formal verification. Work in characteristic zero over $\mathbb C$.

## 1. Statement

For $b>a$, $\lambda\vdash ab$ and $\ell(\lambda)\le a$, pad to $a$ rows and put
$$
 \begin{aligned}
       g&=b-a,\qquad S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\\
       C_{r,K}&=\sum_{i\le a-r}\big((b-\lambda_i)_+
                                            +(\lambda_i-b-K)_+\big).
 \end{aligned}
$$
Longer partitions have $S=0$.

**Theorem 1.** For every fixed $r,K\ge0$ there exist a positive integer $B$, a positive constant $\eta$ and an onset depending only on $r,K$ such that for every sufficiently large $a$ and **every** $b>a$,
$$
     \boxed{\quad
       C_{r,K}\ \le\ \frac{\eta a}{(1+\min(g,\log a))^B}
                       \quad\Longrightarrow\quad S\le T .\quad}             \tag{1}
$$
In particular it suffices that every row through $a-r$ lie in $[b,b+K]$. For each fixed $\epsilon>0$ the condition $C_{r,K}\le a^{1-\epsilon}$ also suffices eventually, uniformly in $b$. The constants, including $B$, are nonexplicit. The unrestricted ordinary conjecture remains open.

**Stronger statement.** [Theorem 3](Uniform.md#1-result) removes the denominator in (1) using a separate lift. The proof here also supplies the estimates used for [the logarithmic multiplicity law](Limit.md#1-the-formula).

For fixed $g$ we rely on [the fixed interval for all fixed gaps](../adjacent-window/Proof.md#5-consequence-for-fixed-gaps-and-a-positive-example). Here we treat growing gaps by using core invariant polynomials on several different numbers of variables. We separately realize the small remaining labels by [tuple interpolation](../odd-bottom/Interpolation.md#2-growing-dimensions). The cost of the equations is allowed to be polynomial in the growing dimension per exceptional letter.

## 2. Passing to separated sizes

If (1) fails choose failures with $a\ge n$, exponent $n$ and allowance $1/n$ for $n\to\infty$. The [large-gap reduction](../odd-dual/Proof.md#2-choosing-the-bottom-rows) only needs total deficit from $b$ through $a-r$ at most $2a$, so $g\le2\exp(280)\log b$, $b\sim a$, $g=O(\log a)$. The fixed-gap comparison excludes every bounded subsequence. Thus $g\to\infty$.

For this sequence call a nonnegative quantity **negligible** if it is $o(a/g^D)$ for every fixed $D>0$. The initial cost is negligible, since $1+\min(g,\log a)\ge\sqrt g$ eventually. A polynomial in $g$ times a negligible quantity is still negligible, as is any polynomial in $g$ alone. After taking subsequences any fixed finite list of nonnegative quantities can be split into negligible ones and ones at least $a/g^D$ for some common fixed $D$. Indeed whenever negligibility fails take a subsequence with such a lower bound, increasing $D$ to absorb constant factors. We use this only finitely many times. Below, replacing $g$ by $f=g+O(1)$ in these conventions makes no difference.

Move the leading bottom rows with negligible deficit from $b$ into the counted rows. Their excess above $b+K$ is negligible by order. Let $t$ be the number remaining with lengths $\delta$ and total $\Delta$. We may suppose $t\ge2$, since otherwise the total deficit is at most $b+o(a)$ and [the uniform increment](../directional-lift/Directions.md#1-a-common-bound-at-both-parities) applies. We have $b-\delta_1\ge a/g^D$. Raise the reference $b$ through all leading columns among the next $K$ with negligibly many missing positions in the counted rows. This gives
$$
         p=b+m,\quad 0\le m\le K,\qquad s=p-a=g+m,\quad f=g+t .
$$
Pass to fixed $t,m$ and parity of $p$. In the counted rows let $\alpha,\beta$ list the excesses and deficits at $p$ in decreasing order. Put
$$
   J=|\alpha|,\quad E=|\beta|,\quad
            \alpha'=(\gamma,\sigma),\quad |\sigma|=H,\quad \ell(\gamma)=k,
$$
retaining exactly the nonnegligible columns. Then $E+H$ is negligible and every retained $\gamma_i$ and $a-\gamma_i$ is at least $a/f^D$ for a fixed $D$ enlarged if necessary. In fact only $K-m$ columns need be tested. The degree identities are
$$
                  ma+J-E+\Delta=tp,\qquad sb+J-E+\Delta=fp.               \tag{2}
$$

## 3. Classification of the retained columns

Use [the transposed site model](../fixed-window/Proof.md#3-the-parity-inequalities) with these parameters. The core dimension and shift are $(t,m)$ in the source and $(f,s)$ in the target. Initial sites use only the core and the row space $U=\mathbb C^k$ for $\gamma$. The other sites have at least one letter from the later row or deficit alphabets $V,W$ for $\sigma,\beta$. Their source count and letter cost are negligible since at most $k$ initial letters occur at any site. The pure initial exterior sites have bounded count in the source since $t,m,k$ are fixed. All remaining sites are commuting and carry subsets of parity $p$. The core label in dimension $v$ is $\mu_v=(p-\delta_v,\ldots,p-\delta_1)$, padding with zeros.

For each subset $A$ of opposite parity let
$$
             d(A)=\sum_{i\in A}(a-\gamma_i)+\sum_{i\notin A}\gamma_i .
$$
On any source weight monomial summing the Hamming distances from $A$ gives $d(A)\ge a$ up to a negligible error, since every retained commuting site has distance at least one. This also rules out $k=1$ and $k=0$ at odd $p$. Pass to separated sizes of $|d(A)-a|$.

**Strict inequalities.** When $k\ge3$ and every $d(A)-a$ is at least $a/f^D$, retain the whole initial polynomial algebra in the target,
$$
     \mathcal P=\operatorname{Sym}\bigg(\bigoplus_{0\le i\le k,\ i\equiv p\ (2)}
                 \operatorname{Sym}^{s+i}F\otimes\bigwedge^i U\bigg),
                       \qquad F=\mathbb C^f.                              \tag{3}
$$
At $k=0$ and even $p$ retain just the empty sector $\operatorname{Sym}^s F$ as generators. At $k=2$ some opposite-parity distance must be tight since the two such distances sum to $2a$.

**Tight inequalities.** If $d(A)-a$ is negligible in absolute value, choose a tight initial segment of the same size $j$ by monotonicity and the lower bound. Give $j=0$ priority in ties. At the odd width $p+j$ the total absolute deviation in the counted rows differs negligibly from $a$, by [the shift identity](../fixed-window/Proof.md#4-all-equality-cases). Use the following retained matrices. Each generator has site count one.

| Case | Core degrees | Row labels or counts |
| --- | --- | --- |
| $j=0$ | $s+1$ | $\gamma$ |
| $j=1$ | $s,\ s+2$ | empty count and $\zeta=(\gamma_2,\ldots,\gamma_k)$ |
| $j\ge2$ | $s+j-1,\ s+j+1$ | first $j$ deficit columns and remaining $k-j$ excess columns at $p+j$ |

For $j=0$ keep just the pure initial singles. The cost of all other source sites apart from bounded exterior empties is negligible, by counting the excess of row degree over one. For $j=1$ stay at $p$ and use the [two-family description](../fixed-window/Edges.md#3-even-width-and-one-shift). The slack $J-2\gamma_1$ is negligible in absolute value. Apart from negligible cost we have empty sites and pairs containing the first letter $y$, with counts $a-\gamma_1$ and $\gamma_1$ up to negligible errors.

For $j\ge2$ change reference to $p'=p+j$ and use [the two transpositions](../odd-dual/Proof.md#3-two-transpositions), with shifts $m+j,s+j$. Write $I,D'$ for the new total excess and deficit, and use the bottom complement $\mu'_v$ at $p'$. The initial deficit columns have lengths $a-t-\gamma_j,\ldots,a-t-\gamma_1$ and the retained excess columns have lengths $\gamma_{j+1},\ldots,\gamma_k$. The later sizes are negligible. All these lengths are at least $a/f^D$ after increasing $D$. Omit the excess matrix when $j=k$. At $j=2$ it is present since otherwise shift zero would also be tight. The source cost outside pure initial singles is negligible, by counting all letters and using $I+D'=a$ up to negligible error with bounded empty count.

## 4. Comparison

At every step take $N$ to be the largest free dimension of the source residual at the counts and degrees specified in [the lifting argument](Lift.md). The residual keeps the prescribed later highest types. Forget the core condition after using its complementary label. Since all retained source spaces have fixed dimension and the number of count choices is polynomial in $a$, the free bound is
$$
                              S\le N a^{O_{r,K}(1)}.                       \tag{4}
$$
Indeed there are at most polynomially many monomials on the retained commutative variables and only boundedly many choices on the recorded initial exterior entries. We only consider failures so $N>0$.

The [lifting argument](Lift.md) gives a torsion-free leading module on the retained target algebra. It contains $N$ vectors independent over its polynomial field in one homogeneous subrepresentation with negligible site count, row degrees and core degree. Its components lift to solutions. At a tight inequality or with no columns apply [the matrix completion](Completion.md#4-the-matrix-cases). At strict inequalities use [the parity completion](Completion.md#5-all-sectors-of-one-parity). The required congruences are given in the lifting argument. In either case the target satisfies
$$
                              T\ge N a^{f^3}
$$
eventually along the chosen sequence. This contradicts (4) and proves Theorem 1. $\square$
