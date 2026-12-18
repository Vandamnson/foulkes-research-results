# Several high coordinates under the dimension measure

Local draft for review. Write $r=b-1$ and let $\rho$ be a partition of size at most $r^2$. Use the mean $\xi$, variance parameter $x$, normalized width $F$ and $w=x/F^2$ of [Levels](Levels.md). Define
\[
    h=\sqrt{w/\log b},\qquad \alpha=\sqrt{\log b/x}=\frac1{Fh}.
\]
We assume $h\to\infty$. Let $(X_1,\ldots,X_r)$ be the diagonal weight of $\mathbf S_\rho\mathbb C^r$ sampled proportionally to its multiplicity. Assume an integer cap $a$ with $0\le a-\xi\le D\sqrt{x\log b}$ for a fixed $D$. Put $p=\Pr(X_1>a)$ and $p_j=\Pr(\min_{1\le i\le j}X_i>a)$, including $p_0=1$.

**Lemma.** There is a constant $c_D>0$ such that uniformly for $0\le j\le c_D h$,
\[
                          p_j=p^j\exp(O_D(j^2/h)).                  \tag{1}
\]
No symmetric group averaging is involved here. The coordinates are orthogonal directions for the diagonal action. The lemma follows by controlling a single marginal after an arbitrary interlacing deletion.

## 1. Sensitivity to a shift in the cap

For the initial label, and uniformly on every row reached by at most $h$ interlacing steps, let $Q(t)$ be the probability that one coordinate is greater than the integer $t$. Then, for all integers $d\ge0$,
\[
    Q(a-d)\le e^{C_D\alpha d} Q(a),\qquad
    Q(a+d)\ge(1-C_D\alpha d) Q(a).                                \tag{2}
\]

Here are the parameter checks for these rows. We have $w\le Cr$, so their ranks $s$ are $(1-o(1))r$. The spread is at most $2rF$, the parts are at most $2rF$ and each deleted degree lies in the interval of the original parts. Thus the mean changes by at most $C F$ per step. The variance changes by at most $C F^2$ per step, by the numerator argument of [Window, Section 2](Window.md) and the denominator change $O(x_s/s)=O(F^2)$, where $x_s$ denotes the current variance. Consequently the new mean differs by $O(hF)=O(1/\alpha)$, the variance is $(1+o(1))x$ and the normalized width is at most $C F$. The new size is at most $r^2\le 2s^2$. The proof of Levels holds unchanged with this last bound in place of $s^2$ since it uses only $x_s\le C s F_s$ and $\sqrt{x_s}=O(s)$, with $F_s$ the current width.

On an interval of radius $(D+5)\sqrt{x\log b}$ around the current mean, the recurrence (2)–(3) of Levels gives successive ratios of the **cross-term masses** $f_t$ equal to $1+O_D(\alpha)$. Indeed both coefficients in that recurrence differ from 1 by $O_D(\sqrt{\log b/x})$, and all additive errors can be made negligible relative to the entries by the polynomial lower bound in Levels, taking its $M$ sufficiently large. The factors relating the coordinate masses to $f_t$ are between $1/2$ and 2, uniformly. We use these factors at the two endpoints only. In particular for an integer $s_0$ within $(D+3)\sqrt{x\log b}$ of the current mean the next $\lfloor1/\alpha\rfloor$ atoms are each at least a fixed positive multiple of the atom at $s_0$. Therefore
\[
                         \Pr(X=s_0)\le C_D\alpha Q(s_0).           \tag{3}
\]
This argument avoids multiplying an $O(1/h)$ error once for each lattice step.

For $0\le d\le\sqrt{x\log b}$ iterate (3) for downward shifts and sum the bounds $C_D\alpha Q(a)$ for the atoms removed by upward shifts. This proves (2) in this range. For larger $d$, the second inequality is automatic. Since $Q(a)\ge b^{-C_D}$ by Levels, the first also follows after increasing $C_D$, using $\alpha\sqrt{x\log b}=\log b$.

## 2. One interlacing step

Take a current label $\nu$ of rank $s$ and any interlacing child $\mu$. Write $\nu^+$ for the label dropping the last part and $\nu^-$ for the one dropping the first part. The coordinate laws on $\nu^-,\mu,\nu^+$ are stochastically increasing in this order. In fact the real flag formula of [Flow](../balanced-flags/Flow.md) at one variable gives a useful sampling procedure. Sample uniform proportions on the $s$-simplex of nonnegative entries summing to one, that is, a Dirichlet vector with $s$ parameters all equal to one. Given those proportions, each column of height $l$ contributes an independent Bernoulli variable with success probability the sum of the first $l$ entries. This proves monotonicity in the label at equal rank, by common uniforms and zero-height columns.

There are couplings for the parent coordinate $X$ and coordinates $X^\pm$ of the extreme children satisfying
\[
                  X^-\le X\le X^-+Z,\qquad X^+-Z\le X\le X^+,       \tag{4}
\]
where the two couplings need not coincide. In each, $Z$ is independent of the child coordinate and is binomial with $\nu_1$ trials conditional on a success parameter $y\sim\operatorname{Beta}(1,s-1)$. For the first coupling, separate the first proportion $y$. The remaining proportions normalized to sum one are independent of $y$. For each child failure, grant the parent a success if the extra Bernoulli trial of parameter $y$ succeeds. The number of all extra successes, even on columns where unnecessary, is $Z$. For the second coupling separate the last proportion. Thin successes of the upper child by extra Bernoulli trials with parameter $y$, except in columns of full parent height where success is certain. The independent upper bound on losses has the same law.

Write $Q_\eta$ for the tail of a coordinate of label $\eta$. By (2) applied on the children and (4),
\[
  (1-C_D\alpha\mathbb E Z)\,Q_{\nu^+}(a)
        \le Q_\nu(a)\le Q_{\nu^-}(a)\,\mathbb E e^{C_D\alpha Z}.   \tag{5}
\]
Here $\mathbb E Z=\nu_1/s\le C F$, and the exponential moment is at most $1+O_D(1/h)$. Indeed use $(1+y(e^{C_D\alpha}-1))^{\nu_1}\le\exp(\nu_1 y(e^{C_D\alpha}-1))$ and $\mathbb E y^k\le k!/s^k$ to sum a geometric series. Thus uniformly on every allowed interlacing step
\[
                          Q_\mu(a)=Q_\nu(a)(1+O_D(1/h)).           \tag{6}
\]
The two one-sided bounds in (5) suffice since every interlacing child lies between the two extremes.

## 3. Iteration

After $i$ steps the next high-coordinate probability is $p\exp(O_D(i/h))$ for every possible current label. This holds even when all preceding coordinates were required to exceed $a$, since the bound is uniform and branching only changes the mixture of labels. Multiplying the successive bounds gives (1).

The same argument also gives $p_j\le p^j$ for all $j\le r$ by a separate monotonicity argument. Under the dimension law on $\mu\prec\nu$ the first-coordinate event is decreasing in $\mu$ and the probability of all remaining marked coordinates being high is increasing in $\mu$. For the latter assertion, adding one box to a label couples its entire weight vector with the old one by adding one coordinate unit. Indeed embed the new Schur module isometrically in the old one tensored with the defining space by Pieri. The normalized projection onto that summand has partial trace equal to the normalized identity on the old module by unitary equivariance and irreducibility. Joint measurement of the diagonal weights on both factors gives the claimed coupling because the total weight projectors preserve the summand. The same coupling iterated handles diagram containment. Positive association of the interlacing law in [Chain, Section 3](../balanced-flags/Chain.md) now gives $p_j\le p p_{j-1}$ by conditioning on the first deletion. This last bound is independent of the moderate-range hypotheses.

