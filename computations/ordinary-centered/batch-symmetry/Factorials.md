# Keeping the internal factorials

Local mathematical research draft, 16 December 2026. Independent review pending. Work in characteristic zero. This is the strongest size estimate in this folder. All constants are non-effective here.

Let $\lambda=(ab-m-p,m,\nu)$ be a partition of $ab$ with $b\ge a$, $p=|\nu|$, and set
\[
 s=\ell(\nu),\quad w=\nu_1,\quad u=\#\{i:\nu_i=1\},\qquad
        S=[s_\lambda]h_a[h_b],\quad T=[s_\lambda]h_b[h_a].
\]
Missing parts are zero and all logarithms are natural.

**Theorem for review.** For each $0<\epsilon<1/8$ there exists $c_\epsilon>0$ such that the following conditions along any sequence $a\to\infty$ imply $T\ge S$ eventually:
\[
 \begin{gathered}
     a\le m\le a^{2-2\epsilon},\qquad
     w,s\le a^{1-\epsilon},\qquad
                    p\le c_\epsilon\,a\log a,\\
  \text{either}\qquad
    \frac{u(u+1)}2\le m-a\qquad
  \text{or}\qquad
      u w s^2(\log a)^8=o\big(a^2(m-a+a/\log a)\big).
 \end{gathered}                                                      \tag{1}
\]
For $b>a$ and $p\ge a/200$ the comparison is strict. The relative bound $|T-S-L|\le o(1)L_{a+1}$ of [Theorem, (3)](Theorem.md) holds for $b>a$, $w\ge2$.

In particular, for each $0<\epsilon<1/8$ a simple sufficient range for all sufficiently large $a$ is
\[
  \boxed{\quad b\ge a,\qquad a\le m\le a^{2-2\epsilon},
     \qquad s,w\le a^{3/4-\epsilon},\qquad
                       p\le c_\epsilon\,a\log a .\quad}             \tag{2}
\]
Indeed $uws^2\le ws^3\le a^{3-4\epsilon}$, so the second alternative in (1) holds uniformly. With $u=0$ one can use the full power bound $s,w\le a^{1-\epsilon}$ of (1). If the two alternatives for a sequence alternate, one applies the two arguments on the corresponding subsequences.

## 1. Where the factorials enter

We repeat the argument of [Columns](Columns.md) or [Hooks](Hooks.md). Empty or column tails give equality, as does $b=a$. For $b>a$, $w\ge2$, the few-site estimates of [Theorem, Sections 2–3](Theorem.md) use only $p\le a\log a$ and $m+p\le 2a^{2-2\epsilon}$, replacing the scalar bound $2m$ as in [Range](Range.md). Take $c_\epsilon\le1$. The large-count terms are absent when $p<a/200$. Assume henceforth $p\ge a/200$.

We sharpen the two dimension comparisons to
\[
 \begin{aligned}
      L_{a+1}&\ge f^\nu
                   \exp\{-p\log\log a-C_\epsilon p\},\\
      \text{total many-site error}
          &\le f^\nu\exp\{-p\log\log a+C_\epsilon p
                                         -\gamma_\epsilon a\log a\}.
 \end{aligned}                                                      \tag{3}
\]
Here $f^\nu$ denotes the Specht dimension and $\gamma_\epsilon>0$. These estimates imply (1) by taking $2C_\epsilon c_\epsilon<\gamma_\epsilon/2$. In particular the first line gives strict positivity of the leading term, and the second bound divided by the first tends to zero. The shared term $-p\log\log a$ is important when $p$ is of order $a\log a$.

## 2. Cost in the positive construction

Both [Columns](Columns.md) and [Hooks](Hooks.md) apply [Levels](Levels.md) on the smaller diagram $\nu^-$ and restore boxes afterwards. The bounds $p\le a\log a$, $s\le a^{1-\epsilon}$ still give $|\eta|=o(a/\log a)$ on the restored diagram $\eta$, even in Hooks where $|\eta|\le2s+p/(\log a)^4$. Thus the logarithmic dimension cost of the preliminary deletion is $o(a)$. There are still at least $a/400$ positions in $\nu^-$ for all sufficiently large $a$. The capacity and grade arguments in those drafts are unchanged, including the strict saving from the negative level.

Let $k_i,d_i$ be the chosen block sizes and counts. They satisfy
\[
      \lceil\log a\rceil\le k_i\le H\lceil\log a\rceil,\qquad
                           \sum_i k_i d_i\le p ,
\]
where $H$ is fixed, possibly very large. The cost of the batches in [Batches, (4)](Batches.md) with the improvement in Levels satisfies
\[
 \begin{aligned}
    \sum_i d_i\log(2\,k_i!)
          &\le p\log\log a+C_H p,\\
    \sum_i\log(2\,d_i!)
          &\le (\log 2+\log p)\sum_i d_i=O(p).
 \end{aligned}
\]
The remaining positions cost $O(a^{1-\epsilon/2}\log a)=o(a)$ in [Batches, (7)](Batches.md). Restoring the boxes does not decrease the chosen multiplicity by [Hooks, (3)](Hooks.md), or by the exact translation in Columns. Since $p\ge a/200$, these bounds give the first line of (3).

## 3. A simultaneous projection bound

Write $D=\log a$, $d=\lfloor a^{\epsilon/10}\rfloor$. As in [Batches, Section 1](Batches.md), after any projections on disjoint earlier positions the remaining $n$ free positions carry only shapes contained in $\nu$. Provided $n\ge a^{1-\epsilon/2}$, any subgroup $G$ supported on at most $d D^2$ of the free positions retains at most a fraction $2/|G|$ of the current dimension when we project to its invariants. To see this use [Féray–Śniady](https://annals.math.princeton.edu/2011/173-2/p06) on those constituents. All nonidentity permutations in the group have normalized absolute traces summing to at most
\[
       \sum_{j\ge1}\left((dD^2)^2 C a^{-\epsilon/2}\right)^j=o(1),
\]
since their lengths are at most $dD^2\le a^{1-\epsilon}$ and at most $(dD^2)^{2j}$ of them have length $j$. If a projection gives zero dimension the required upper bound holds immediately.

Fix a single list of occupations and additional inputs from one of the three majorants in [Theorem, Section 4](Theorem.md). Let $N\ge a/200$ be the number of positive-size generators in the symmetric algebra part, with multiplicities. These generators are grouped by type $(j,t)$, size and level. Other inputs consist of at most two exterior factors of total size at most $2s$, or $h-1$ ordered complete symmetric inputs in the mean bound there. The latter have $h=O((m+p)/a)=o(a)$. All sizes together total $p$.

First discard from the list used to count repeated types the generators of size above $D^2$ or level above $a^{1-3\epsilon/2}$. As in Theorem, only $o(a)$ occurrences are discarded and at most $a^{1-\epsilon}$ types remain. Form as many groups of $d$ identical generators within each retained type as possible. This leaves at most $d a^{1-\epsilon}=o(a)$ additional occurrences ungrouped. Thus the groups account for $N-o(a)$ occurrences. **In each complete group of size-$j$ generators impose the whole wreath product $S_j\wr S_d$**, of order $(j!)^d d!$. This uses at most $dD^2$ positions.

We also retain internal permutations on **all** other symmetric inputs, including discarded occurrences, incomplete groups and the ordered complete inputs, as follows. A size $j\le D^2$ is one block with subgroup $S_j$. For $j>D^2$ split the $j$ positions into as few nearly equal blocks as possible of size at most $\lfloor D^2\rfloor$. Each resulting block has size at least $D^2/3$ for large $a$. Use its own symmetric group. Leave the exterior positions free, bounding those factors by the full tensor powers. All imposed symmetries are subgroups of the symmetries required in the given product. Thus the resulting invariant dimension in $[\nu]$ is an upper bound by Schur–Weyl duality.

Perform these group projections on disjoint positions in any fixed order, stopping if fewer than $a^{1-\epsilon/2}$ positions remain free. At most $a^{1-\epsilon/2}$ further positions then go without constraints. The number of completed wreath products times $d$ is still at least $N-o(a)\ge N/2$ eventually. Their external factorials supply
\[
                \sum_{\text{wreath groups}}\log(d!)
                       \ \ge\ \gamma N D,\qquad
                        \gamma=\epsilon/100                         \tag{4}
\]
for large $a$ by $\log(d!)\ge d\log d/2$. The factors 2 per projection together cost $O(p)$ in log dimension.

## 4. Internal factorials in the upper bound

Let $r$ run over individual internal block sizes on which symmetry was retained, including each of the $d$ blocks in every completed wreath product. The sum of $r$ is at least $p-2s-a^{1-\epsilon/2}$. For any fixed $\zeta>0$ there is a constant $C_\zeta$ such that
\[
        \log(r!)\ge r\log D-C_\zeta r
                              -\zeta D\,\mathbf 1_{\{r<D\}}.         \tag{5}
\]
Indeed $\log(r!)\ge r\log r-r$, and $x\log(1/x)\le C'_\zeta x+\zeta$ for $0<x<1$ by continuity at zero. Each block smaller than $D$ comes from a single original occurrence or ordered input, since the split blocks are all larger than $D$. Hence at most $N+o(a)$ of them occur. The missing $2s+a^{1-\epsilon/2}$ positions cost only $o(a)$ after multiplying by $\log D$. Taking $\zeta=\gamma/4$ gives
\[
       \sum_r\log(r!)\ge p\log D-C'_\epsilon p-\frac{\gamma}2 N D
\]
eventually. Combining this with (4) and the projection bounds yields, on each list,
\[
            f^\nu\exp\{-p\log D+C''_\epsilon p-\gamma N D/2\}
\]
as an upper bound.

Finally sum the lists exactly as in [Theorem, Section 4](Theorem.md). Their logarithmic cost is $O(p+a+m/a)=O(p)$ for the occupation lists, $O(\sqrt{m+p}+\log a)=o(a)$ for the scalar partitions and $O((1+(m+p)/a)\log a)=o(a)$ for the extra ordered sizes and scalar exponents. These use $p\ge a/200$ and $m\le a^{2-2\epsilon}$. Since $N\ge a/200$ we obtain the second line of (3), for instance with $\gamma_\epsilon=\gamma/400$ after increasing $C_\epsilon$. This finishes the proof.

## 5. Scope

The argument leaves open tails larger than the specified constant multiple of $a\log a$, shapes with very long or wide tails beyond (1), second rows on the quadratic scale and many finite cases. Other local results apply in parts of these regions. None of these arguments settles the unrestricted conjecture. There is no assertion about a prescribed Foulkes–Howe map or about a numerical threshold for $a$.

