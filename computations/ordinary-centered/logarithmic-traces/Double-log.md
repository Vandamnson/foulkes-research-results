# A sufficient first-row gap with a double logarithm

Research draft. Keep the notation of [Separated](Separated.md). The following trace result applies to $n\le b$, cap $a\le b$, $\lambda=(L,\rho)\vdash an$, and normalized width $F=B$ at the starting tail. Let $H=\log b$.

**Theorem.** There are absolute $A,c>0$ such that for sufficiently large $b$, if
\[
                   w\ge A H,\qquad G\ge A\sqrt{x\log H},           \tag{1}
\]
then $|\chi(\pi)|\le K e^{-c k w}$ for every permutation moving $k\ge2$ sites. Consequently $[s_\lambda]h_n[h_a]=(1+O(e^{-c' w}))K/n!$.

**Ordinary comparison.** In particular if $a<b$, $n=b$, $\ell(\lambda)\le a$ and (1) holds, then
\[
              T=[s_\lambda]h_b[h_a]\ge b^{100(b-a)}S,\qquad
              S=[s_\lambda]h_a[h_b],\qquad T>0.                   \tag{2}
\]
For the comparison we will sharpen the bound on the loss in (3) of Separated when necessary. A loss of order $b/H^3$ can be too large for a single added slot. The proof of the trace statement itself does not need that sharpening.

## 1. Ordinary restriction on a tail

Use current variables $n,r=n-1,x,\xi,F,w=x/F^2,G=a-\xi$ with $F$ an upper bound on the normalized width. Let $m=\lfloor n/2\rfloor$ and $l=m-1$. We work with ordinary dimension restriction of the tail to rank $l$, which is between $r/3$ and $2r/3$ at the large ranks used here. Let $x',\xi',B'$ be the child variance, mean and normalized width. For $0<\eta\le1/4$ the following estimates hold with absolute constants:
\[
\begin{split}
 \Pr(|x'-x|>\eta x)&\le 4e^{-c n w\eta^2},\\
 \Pr(|\xi'-\xi|>\eta\sqrt x)&\le C e^{-c n\eta^2},\\
 \Pr(B'>(1+\eta)F,\ |\xi'-\xi|\le\eta\sqrt x)
              &\le C\exp(-c n\eta^2+C w/\eta).
\end{split}                                                       \tag{3}
\]
Here $w\ge1$ is assumed. The first estimate is (3) of [Upper](Upper.md), whose proof in Section 1 uses no logarithmic hypothesis. For the second, the successive mean increments at rank $s$ are $(\xi_s-X_s)/(s-1)$, with $X_s$ the removed degree. Stop if the variance changes by more than $x/2$. By [Chain, (2)](../balanced-flags/Chain.md) and interlacing, the stopped sum has logarithmic moment at most $C t^2x/n$ for $|t|\le c n/F$. Take $|t|=c_0 n\eta/\sqrt x$, using both signs. Add the exit bound of (2) of Upper.

For the third estimate use the proof of the extreme part estimate in Section 2 of Chain with $e^t-1=(1-\eta/4)/F$. The rank $r$ moment centered at the original mean is at most $\exp(C w/\eta)$. A smaller label with upper deviation above $(1+\eta)F l$ from its **own** mean has the one-coordinate moment centered at that mean at least $\exp(c l\eta^2-C)$, by the same conditional Jensen calculation (4) there. Replacing its mean by the original mean costs at most $e^{t\eta\sqrt x}\le e^{\eta\sqrt w}$. This is covered by the term $C w/\eta$. Branching preserves the uncentered moment in dimension expectation. Apply the argument also to the dual label for the lower extreme. The mean constraint in the original estimate is thus unnecessary here.

## 2. One split on the balanced space

Keep all $k$ moved slots. Shrink $n$ to $m$ while
\[
                            n> k w H^2 .                           \tag{4}
\]
On retained paths the hypotheses of (3) of Separated will be valid with the original $H$ and current variables, as justified below. Thus $m\ge k$ whenever a split is made. Take
\[
              \eta=D_0(H^{-1}+\sqrt{k w/n}+(w/n)^{1/3}).
\]
Here $D_0$ is a sufficiently large fixed constant. Under (4) this is at most $1/4$ for large $H$. By (3), the dimension probability of failure of any of the three requirements
\[
            |x'-x|\le\eta x,\quad |\xi'-\xi|\le\eta\sqrt x,\quad
                                B'\le(1+\eta)F                     \tag{5}
\]
is at most $C e^{-c n\eta^2}$, using $n\eta^3\ge D_0^3 w$. Under balanced branching this is at most $e^{-c' n\eta^2}$ by (2)–(3) of Separated, since the inverse probability of survival costs at most $e^{C n/H^3}$ and $n\eta^2\ge D_0^2 n/H^2$. On retained steps take $F'=(1+\eta)F$.

## 3. Accumulation

Use subscripts 0 for the original values in this paragraph. The current $w/n$ grows by a factor at least $6/5$ at each retained split, since
\[
              \frac{w'}{w}\ge\frac{1-\eta}{(1+\eta)^2}
\]
and $\eta=o(1)$ uniformly in splitting parents. Also $w/n<1/(kH^2)$ at such parents. The geometric sums of $\sqrt{k w/n}$ and $(w/n)^{1/3}$ are $O(1/H)$ and $O(H^{-2/3})$, respectively. With at most $2H$ halvings, $\sum\eta\le 2D_0+o(1)$. Therefore $x$ stays between fixed positive multiples of $x_0$, $F\le C F_0$, and $w\ge c_* w_0$. The accumulated mean change is at most $C_*\sqrt{x_0}$ by (5). In particular $G$ stays large enough for (3) of Separated when the initial $A$ in (1) is sufficiently large. The constants can be chosen in order, first the absolute bounds of Separated and (3), then $D_0$, then the original $A$. These estimates apply inductively to every prefix.

At the first rank where (4) fails, (5) of Separated bounds the normalized trace by $\exp(C k w/H-c k w)\le\exp(-c'' k w_0)$. On preceding splits the total balanced probability of discarded paths is at most $2H e^{-c''' k w_0}$ since $n\eta^2\ge D_0^2 k w$. Taking the successive expectations of Separated proves the trace bound. Summing over at most $b^k$ permutations of each support proves the invariant estimate, enlarging $A$ once more.

## 4. The ordinary comparison

For $n=b$ and $\ell(\lambda)\le a$, write $q=b-a$, $m_\rho=|\rho|$, $P=1+\rho_1/b$. Then $F=B\asymp P$, since $|\rho|/(b-1)\le a\le b-1$. Section 3 of [Window](Window.md) gives a gain of at least $c q w$ in the logarithm of the dimension when the source can be estimated by $2D_{a-1}(\rho)/a!$. Otherwise it gives at least $c b w$, which covers $b!$ and (2) directly by Separated for large $A$.

In the first case we compare the two **ordered** multiplicities when the dimension loss in (3) of Separated is too large. This step is supplied separately in [Changing rank](Changing-rank.md). It is necessary to control the cost at the source as well when the tail occupies few rows.

