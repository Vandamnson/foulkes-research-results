# Traces using the corrected potential

Local research draft. Let $\lambda$ in rank $n$ have integral mean $d$, $x=v_n(\lambda)$ and $F\ge B_n(\lambda)$. Put $w=x/F^2$. Assume $H$ sufficiently large, $H\ge\log(2+n+F)$ and $w\ge A H^{4/3}$ for a sufficiently large absolute $A$. Let $K_n$ be the multiplicity of $(d^n)$ in the full label and $\chi_n$ the coordinate permutation trace on that weight.

**Theorem.** For an absolute $c>0$,
\[
              |\chi_n(\pi)|/K_n\le e^{-c k w},
                  \qquad k=|\operatorname{supp}\pi|\ge2.            \tag{1}
\]
Consequently the site invariant multiplicity equals $(1+O(e^{-c' w}))K_n/n!$.

## 1. A half block with a stopped comparison law

Use $n,x,F,w$ temporarily for a parent with $\log(2+n+3F)\le2H$, $w\ge A_* H^{4/3}$ for a sufficiently large $A_*$. For $D_0/H\le\eta\le1/5$ with sufficiently large $D_0$ and $n\eta^3\ge C_0 w$ with sufficiently large $C_0$, restrict by the balanced path law to $l=\lfloor n/2\rfloor$ coordinates. We claim that except with balanced probability at most $e^{-c n\eta^2}$,
\[
                  |x_l/x-1|\le\eta,\qquad B_l\le(1+\eta)F,          \tag{2}
\]
provided $n\eta^2\ge w$ and $w/H^{1/6}=o(n\eta^2)$ uniformly in the application. We make the comparison of constants explicit below.

At each step use the positive unnormalized measure $Q$ of [Potential](Potential.md). It is ordinary dimension restriction with $X=0$, $|Y|\le j/2$ and multiplier $P_{j-1}/P_j$ at current rank $j$. Stop on first variance or width exit from the bands in (2), including the exit step. The true balanced probability of a first exit with an increment excluded by the truncation is at most $e^{-c n w}$ by the ordinary variance bound of [Upper, Section 1](../logarithmic-traces/Upper.md) and the initial inverse probability cost $e^{C nH}$. Indeed a jump of relative size above $1/2$ from within the bands forces at least one of the two ranks to differ from the initial variance by more than $x/6$. A union bound over ranks suffices.

On every remaining prefix through its possible exit step the variance stays between $x/3$ and $2x$ and the width at most $3F$ by interlacing. The actual balanced density relative to $Q$ at the endpoint of rank $s$ is exactly
\[
                \frac{p_s/P_s}{p_n/P_n}
                 \le \exp(C(n/H^2+w/H^{1/6})).                     \tag{3}
\]
Here $p_j$ denotes balanced weight probability. This uses (1) of Potential with $3F$ at the endpoint and $F$ initially and a common parameter $3H$. The identity follows by telescoping, so (3) applies to disjoint first-exit prefixes. There is no factor proportional to $n|x_s/x-1|$ in the exponent.

## 2. Variance under the comparison law

While within the bands normalize each outgoing step of $Q$ to probability. Its row sum is $1+O(w^{-3/2}+1/n)$ by (5) of Potential. The outgoing variable $Y=j(x_{j-1}-x_j)/x_j$ under this probability has
\[
             |\mathbb E_Q Y|\le C/w,\qquad
               \mathbb E_Q Y^2 e^{c\sqrt w |Y|}\le C/w .           \tag{4}
\]
For detail, before including the multiplier, the law conditional on $X=0$ has mean $O(1/w)$ and tails $C e^{-c w\min(v^2,v)}$ at $|Y|>v$ by [Correction](Correction.md). The density change up to normalization and truncation is
\[
          (1+Y/j)^{-(j-1)/2}\exp((j-1)(R'-R)).
\]
The first factor is at most $e^{C|Y|}$ and differs from one by at most $C|Y| e^{C|Y|}$ on the truncation. By (3)–(4) of Potential, the log of the second factor has second moment, even multiplied by any fixed exponential of its absolute value, at most $C(w^{-3}+1/n^2)$. These estimates and Cauchy–Schwarz prove (4). The normalizing denominator stays bounded below by (5) of Potential and the first line of (1) of Correction. All applications here permit fixed factors of loss in $w$ since the parent is within (2).

The stopped relative increment with denominator **initial** $x$ equals $(x_j/x)Y/j$. The total drift is $O(1/w)=o(\eta)$. The sum of conditional log moment bounds for the centered increments is at most $C u^2/(nw)$ for $|u|\le c n\sqrt w$ by (4) and Taylor's formula. At both signs of a sufficiently small constant times $n\min(w\eta,\sqrt w)$ this gives variance exit probability at most $2\exp(-c n\min(w\eta^2,\sqrt w\eta))$ before any width exit, including simultaneous exits. In passing to unnormalized $Q$ the cost is at most $\exp(C(n/w^{3/2}+1))$ by the row sum estimate.

## 3. Width under the comparison law

Choose a fixed test $t$ with $e^t-1=(1-\eta/4)/F$ and use also its negative. Because the mean stays $d$, the endpoint moments at the current rank use that same center. While the parent is within (2), the hypotheses of [Test-moment](Test-moment.md) hold, with reference width $F$ and local variance between $(1-\eta)x$ and $(1+\eta)x$. Indeed the actual width is at most $(1+\eta)F$ and $j\eta^3\ge x_j/F^2$ by the choice of $C_0$. By (1) there, the sum of outgoing masses times the new moment is at most the old moment times
\[
                     \exp(C(w^{-3/2}+1/n+\eta/w)).
\]
This holds for the negative test by taking the dual and an integral determinant twist, which preserves $x$ and $R$. The bound includes the step crossing the width threshold. Iterating and freezing stopped prefixes, the integral of each terminal moment under the stopped $Q$ is at most
\[
                   \exp(C w/\eta+C(n/w^{3/2}+1+n\eta/w)).
\]
The first term uses the initial moment bound of [Chain, (2)](../balanced-flags/Chain.md) where the width really is at most $F$. At a width exit the matching moment is at least $e^{c n\eta^2-C}$ by the conditional Jensen calculation in Section 2 there, using rank at least $l$. Thus the $Q$-mass of width exits is bounded by
\[
                  C\exp(-c n\eta^2+C w/\eta+
                                  C(n/w^{3/2}+1+n\eta/w)).
\]
The $w/\eta$ cost is absorbed by $n\eta^3\ge C_0 w$. The $n\eta/w$ cost is $o(n\eta^2)$ since $w\eta\to\infty$.

In Sections 2 and 3 and after (3), the remaining logarithmic costs are at most $C_2(n/H^2+w/H^{1/6}+1)$. For (2) take $\eta\ge D_0/H$ with $D_0$ sufficiently large compared to these absolute constants, and $n\eta^2\ge w$. The latter implies $w/H^{1/6}=o(n\eta^2)$ and absorbs the constant term. These are the requirements used below. With them the two estimates prove (2).

## 4. Successive restrictions

For the preliminary bound, Section 3 of Potential applies also in the presence of a permutation of support $k$, giving
\[
                 |\chi_n|/K_n\le e^{C n/H^{1/6}-c_0 k w}.          \tag{5}
\]
Indeed the argument of [Upper](../logarithmic-traces/Upper.md) retains the support term of the even character bound and uses the global bound for large supports. The loss $C k H$ in the torus integration is covered by $c k w$ since $w\gg H$. The changes in radius and geometric mean weights are exactly those in Potential, and the lower bound on $p_n$ there controls the denominator.

Fix a small $\theta>0$ so that (5) gives $e^{-c_0 k w/2}$ when $n\le\theta k w H^{1/6}$. Otherwise apply the half block at
\[
             \eta=D_1(H^{-1}+\sqrt{k w/n}+(w/n)^{1/3}).
\]
Take $D_1$ large enough for (2) with the constants above. At splitting ranks $\eta\le1/5$ for large $H$. All moved sites fit in the retained half. Keep only (2) and set $F'=(1+\eta)F$. The sum of $\eta$ is bounded over all splits, since there are at most $2H$ splits, $w/n<1/(\theta k H^{1/6})$ and the successive ratios of $w/n$ grow geometrically. For the latter assertion use $w'/w\ge(1-\eta)/(1+\eta)^2\ge5/9$. Thus $F$ and the variance remain within fixed factors of their initial values, so $w$ stays above a fixed multiple of the initial $w$. Choose the initial absolute $A$ large enough to ensure all these applications with the margin $A_*$, also using $\log(2+n+3F)\le2H$ on every prefix. This justifies the induction.

By balanced branching the normalized trace is the expectation of its value on the remaining sites at each step. See [Trace, Section 1](../logarithmic-traces/Trace.md). All discarded masses are at most $e^{-c n\eta^2}\le e^{-c' k w}$ with $w$ at the original rank after adjusting constants. Their sum and the terminal estimate give (1). Site averaging over at most $n^k$ permutations of support $k$ gives the final assertion.

