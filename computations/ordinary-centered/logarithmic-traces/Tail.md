# Ordinary Foulkes with a condition on the tail alone

Local research draft. This combines the small first-row gap estimate from the full balanced weight space with a different estimate using the partition after deleting its first row. The hypotheses below do not bound the first-row gap from either side.

Let $1\le a<b$, $\lambda=(L,\rho)\vdash ab$ and $\ell(\lambda)\le a$, with $\rho$ padded to $r=b-1$ parts. Put
\[
 \begin{split}
 H&=\log b,\qquad \xi=|\rho|/r,\qquad G=a-\xi,\\
 x&=\frac{\sum_i(\rho_i-\xi)^2+\sum_{i<j}(\rho_i-\rho_j)}{r^2-1},
 \qquad B=\max(1,\max_i|\rho_i-\xi|/r),\quad w=x/B^2 .
 \end{split}
\]
Write $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$ over characteristic zero.

**Theorem.** There is an absolute finite $P>162$ such that for all sufficiently large $b$, if
\[
                         w\ge H^{161},\qquad x\ge H^P,             \tag{1}
\]
then $T>0$ and $T\ge b^{b-a}S$. In particular $w\ge H^P$ alone suffices.

**Corollary.** For every fixed $\epsilon>0$ this holds for all sufficiently large $b$ whenever $w\ge b^\epsilon$. Equivalently, along any unbounded sequence of counterexamples, the tail variance divided by squared normalized width must be smaller than every positive power of $b$ eventually. The theorem leaves tails with small scaled variance untreated.

No explicit numerical value of $P$ or the onset is claimed. The argument is asymptotic and has not been independently reviewed.

## 1. Balanced traces for a separated first row

We first allow an initial rank $n\le b$, degree $d\le b$, and partition $(L,\rho)$ of $nd$ of length at most $n$, with tail statistics computed at $r=n-1$ and $G=d-\xi$. We claim that for $w\ge H^{160+1/2}$, $x\ge H^{A+1}$ and $G/\sqrt x\ge H^{-5/2}$, the balanced trace on the **full** label satisfies
\[
                  |\chi(\pi)|/K\le e^{-k H^2},
                   \qquad k=|\operatorname{supp}\pi|\ge2.          \tag{2}
\]
The constant $A$ is chosen below. Here $K$ is the dimension of the full balanced weight space of content $(d^n)$.

Put $M=H^{160}$. Initially take the width **upper bound** $F_0=\sqrt{x_0/M}$, so the working variance divided by squared width is exactly $M$. Here and below subscript 0 denotes the starting value. We will denote the current working ratio by $v=x/F^2$ to distinguish it from the ratio using the true width. In the notation of [Small-gap](Small-gap.md) it plays the role of $w$.

For a fixed permutation of support $k$, split the rank in half while
\[
                n>N_k=\theta M\max(1,k/H^2).                      \tag{3}
\]
All moved sites fit into the retained group. Use the exact balanced restriction law of [Separated, Section 1](Separated.md). At a split apply (6) of Small-gap with
\[
                         \eta=D_0(H^{-1}+(v/n)^{1/3}).
\]
Choose $D_0$ sufficiently large for the absolute constant there and then $\theta$ sufficiently large that $\eta\le1/5$ for large $H$ at every splitting parent. This is possible because $v\le2M$ on retained prefixes as checked next. Keep the outcomes of (6), taking $F'=(1+\eta)F$ for the retained child. Use the slightly narrower mean window $H^{-15/4}\sqrt x$ at each split. Each split discards balanced probability at most $e^{-c n/H^{23/2}}$.

Indeed the relative change of $x$ at each retained step is at most $H^{-25}$. Over at most $2H$ steps the total relative variation is $O(H^{-24})$, so $v\le2M$ by monotonicity of $F$. In Section 3 of Small-gap this replaces the mean exponent $n/H^{11}$ by $n/H^{23/2}$, taking $|t|=c_0 n H^{-31/4}$. It still absorbs the cost $C n/H^{12}$. Both other estimates are unchanged. With this choice the total mean change is $O(H^{-11/4})\sqrt{x_0}$ and the split error bound is $e^{-c n/H^{23/2}}$. Thus every retained label has standardized gap at least $H^{-3}$. The sum of $\eta$ is bounded by a fixed constant since $v\le2M$ and the sum of $(2M/n)^{1/3}$ over splitting ranks is bounded by a geometric series using (3). Consequently $F\le C F_0$, and $v\ge\delta M$ for a fixed $\delta>0$ on each retained prefix. In particular $v\ge40H^{150}$ eventually. These estimates on prefixes justify all applications of Small-gap without assuming later steps.

Fix the constants in this order, first $D_0$, then $\theta$, then $\delta$, then the exponent $A>162$ from [Terminal, Section 3](Terminal.md). At the terminal label $x\ge x_0/2\ge H^A$ for large $H$. If $k\ge H^2$ use the first terminal bound. For $k\le H^2$, the small-support bound there requires $n\ge\theta M/3$. In this case the initial $n$ is larger than $\theta M$ since the initial true $w\ge H^{160+1/2}$ and $w\le C n$. After the final halving the lower bound on $n$ follows. The terminal bound $e^{-n\log H}$ is then smaller than $e^{-2kH^2}$. The discarded mass over nonterminal ranks is at most $2H e^{-c N_k/H^{23/2}}$, also smaller than $e^{-2kH^2}$. Apply the successive normalized trace identity from Separated to obtain (2). In particular the invariant dimension is $(1+o(1))K/n!$ by summing over supports.

## 2. Crossing the two first-row ranges

Return to $n=b$ and $d=a$. Take $P>A+2$ with $A$ fixed by Section 1. If $G\le\sqrt x/H^2$, then
\[
        (b^2-1)v_b(\lambda)=(r^2-1)x+br(G^2+G)
\]
by [Window, (4)](Window.md). The full normalized width is $\max(1,rG/b)$, so its variance divided by squared width is at least $c\min(x,H^4)$. The hypothesis of [Comparison](Comparison.md) holds for large $b$ and proves the result.

Suppose $G>\sqrt x/H^2$. The target meets all the hypotheses of Section 1. Hence $T=(1+o(1))K_b^*/b!$ and $T>0$. Also $K_b^*/D_r(\rho)\ge e^{-C b\log H}$ by (1)–(2) of Small-gap. For $G>C_0\sqrt{xH}$ the result follows directly from Window for its absolute constant $C_0$. Assume $G\le C_0\sqrt{xH}$ from now on.

Write $l=a-1$, $q=b-a$, $m=|\rho|$. As in Section 3 of Window the log dimension gain is at least $c q m/(rB)\ge c' q w$. If $q\ge b/3$ or the change in the tail variance numerator $qm+m^2 q/(lr)$ is larger than half of $(r^2-1)x$, the gain is at least $c b w$. This pays both for $b!$ and the loss $C b\log H$ with $S\le D_l(\rho)$. We may assume $l\ge2$ since $w\le C a$.

In the remaining cases $a>2b/3$, $x/2\le x_l:=v_l(\rho)\le C x$, and $B_l(\rho)\le C B$. The source gap $(L-b)/(a-1)$ is at least $G$ since $L>a+b-1$ for large $H$. Thus $x_l\ge H^{A+1}$, $x_l/B_l^2\ge H^{160+1/2}$ and the source standardized gap is at least $H^{-5/2}$. Apply Section 1 to get $S=(1+o(1))K_a^*/a!$.

For the full label at every intermediate rank $a\le j<b$, monotonicity of the variance numerator and the first-row splitting at both ends give
\[
                  c x\le v_j(\lambda)\le C x H,\qquad
                        v_j(\lambda)/(ab/j)^2\le C H/w
\]
since $x\le C b B$ and $B\le C b/w$. The hypotheses of [Enlargement](Enlargement.md) are met by (1). Each added coordinate gives $K_{j+1}^*/K_j^*\ge b^{10}$ for large $b$. Now $T/S\ge(1-o(1)) b^{10q}a!/b!$ proves the claim.

## 3. Examples and residual constraints

* If $\rho_1\le C b$ and $\sum_i|\rho_i-\xi|\ge b^{1+\epsilon}$ for some fixed $\epsilon>0$, then $B=O_C(1)$ and $w\ge c_C b^\epsilon$ by the linear sum bound. This includes all first-row separations for such tails.
* For the adjacent example of [Window, Section 4](Window.md) we have $w\sim4\lfloor\sqrt a\rfloor$ for every $2\le t=o(\sqrt a)$. The theorem gives the comparison even at $t$ of order $a^{1/4}$, where neither of the two previous bounds of that section applies.
* A tail with one exceptional row can have $w=O(1)$ even at large size. When the tail is rectangular with a single zero appended, the same parameter can stay bounded. The theorem alone leaves such labels, and therefore the unrestricted conjecture, open.

