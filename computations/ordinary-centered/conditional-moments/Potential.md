# A corrected potential on a block of balanced restrictions

Local research draft. The inputs are [Correction](Correction.md) and the estimates developed for [Block](../logarithmic-traces/Block.md). Write $d$ for the integral mean of a label of rank $n$, $D_n$ for its dimension, $p_n$ for its balanced multiplicity divided by dimension, $x=v_n$, $F\ge B_n$, $w=x/F^2$. Use $R$ from Correction and put
\[
                   P_n=G_n(x)\exp(nR).
\]
This note concerns the identity permutation only.

**Proposition.** For $H\ge\log(2+n+F)$ sufficiently large, if $w\ge A H^{4/3}$ with an absolute sufficiently large $A$, then
\[
     \left|\log p_n+\tfrac n2\log(2\pi x)-nR\right|
                        \le C\left(n/H^2+w/H^{1/6}\right).          \tag{1}
\]
The powers are chosen to allow the dyadic argument of Block with a corrected one-step estimate.

## 1. Change of the correction in one restriction

Use primes on child statistics, calculated about the child's own mean. For $q=3,4$ let $c_q=K^{(q)}(0)$ be the parent's cumulants. The contour series in [Contour, Section 1](../logarithmic-traces/Contour.md) and Section 2 there gives, with $a_i=\lambda_i-d+(n+1-2i)/2$, $S_q=\sum_i a_i^q$ and $S_q^0$ for the staircase,
\[
 \begin{split}
    c_3&=2 S_3/(n)_3,\\
    c_4&=6(S_4-S_4^0)/(n)_4+
           3(S_2^2-(S_2^0)^2)\big(1/(n)_4-1/(n)_2^2\big).
 \end{split}
\]
Here $(n)_k$ denotes a rising factorial. Indeed $24 h_4=6 S_4+3 S_2^2$ on the centered list, and one subtracts three times the second moment squared in each log.

Every interlacing child has width at most $3F$, $|x'-x|\le C F^2$ and $x/2\le x'\le2x$. The unit-step Lipschitz bounds on the interlacing box for $x',c_3',c_4'$ are respectively
\[
                     C F/n,\qquad C F^2/n,\qquad C F^3/n.
\]
The first follows from the variance formula. For the other two, one box changes the centered list by a vector of $\ell^1$ norm at most two. Its maximum absolute entry before and after is at most $C nF$, and $|(m)_4^{-1}-(m)_2^{-2}|\le C n^{-5}$ for $m=n-1$. Apply the formulas above. By the cumulant bounds $|c'_q|\le C x F^{q-2}$ this gives
\[
              \text{unit-step difference of } nR'
                          \ \le\ C/(F w^2).                       \tag{2}
\]

The ordinary expectation changes of these cumulants are much smaller than their individual sizes. To see this, let $X$ be the removed degree minus $d$ and $Z$ the next such degree. By exchangeability $\mathbb E(Z\mid X)=-X/m$, and also $\mathbb E(X\mid Z)=-Z/m$. Conditional on the child the centered second variable is $Z+X/m$. On expanding the powers, we obtain
\[
       \mathbb E c_3'=(1-3/m^2-2/m^3)c_3,\qquad
                    \mathbb E c_4'=c_4+O(x^2/n^2).
\]
In detail, the fourth raw moment of $Z+X/m$ differs from $\mathbb E Z^4$ by $O(\mathbb E Z^4/m^2)$ by exchangeability and Cauchy–Schwarz. Here $\mathbb E Z^4\le C x^2$. For the squared variance term use $\mathbb E x'=x$, $\operatorname{Var} x'\le C x F^2/n^2$ by [Chain, (5)](../balanced-flags/Chain.md), and $(1-1/m)^2-(1-1/n)^2=O(n^{-2})$.

The standard deviations of $c_3',c_4'$ are at most $C\sqrt x F^2/n,C\sqrt x F^3/n$, by the same concentration inequality. In replacing $x'$ by $x$ in the denominators of $R'$ the expected cost is at most $(C/w)\mathbb E|x'/x-1|\le C/(n w^{3/2})$. Applying the cumulant estimates in the numerators yields
\[
                     \mathbb E|n(R'-R)|\le C(w^{-3/2}+1/n).        \tag{3}
\]

## 2. The same scale after conditioning

Set $U=n(R'-\mathbb E R')$ and $s=w^{-3/2}$. For each fixed $C_0$,
\[
             \mathbb E[U^2 e^{C_0|U|}\mid X=0]\le C s^2.           \tag{4}
\]
Here is a general form of the conditioning argument in [Transfer, Section 2](../logarithmic-traces/Transfer.md). From (2) and Chain (5), $\mathbb E e^{uU}\le e^{C u^2 s^2}$ for $|u|\le c w^2$ and in particular $\mathbb E[|U|^4 e^{2C_0|U|}]\le C s^4$ by testing both signs at $1/s$ for large $w$. On $|Y|>1/4$ use Cauchy–Schwarz, the exponential tail from Transfer (3) and the cost $1/\Pr(X=0)\le C\sqrt x$. Since $w\ge A H^{4/3}$ this contribution is $o(s^2)$ even after conditioning.

For $|Y|\le1/4$ at level zero, start with labels having $|U|>v$ for $v\ge C' s$. Under the adjacent-level maps in Transfer each edge changes $U$ by at most $C/(F w^2)$, so over $\lfloor\sqrt x\rfloor$ steps the total change is at most $C s$. Similarly the change of $Y$ is at most $C/\sqrt w$. On every propagated label $|U|>v/2$ and $|Y|\le1/2$. The same incoming and outgoing trace inequalities of Transfer show that the starting dimension times $c\sqrt x$ is bounded by the full dimension with $|U|>v/2$. Divide by the level-zero dimension to obtain the conditional tail estimate $C\Pr(|U|>v/2)$ on this initial set. Integration gives (4).

Using the conditional exponential moments for $Y$ from Correction, (3)–(4) and Cauchy–Schwarz show that insertion of $\exp((n-1)(R'-R))$ into the last expectation in (1) of Correction changes it by $O(w^{-3/2}+1/n)$. In fact the ratio of Gaussian factors after extracting $\sqrt{2\pi x}$ is at most $e^{C|Y|}$ on the truncation, and $\Pr(X=0)\sqrt{2\pi x}$ stays bounded. Multiplication by $e^{-R}$ cancels the first-order term. We have proved
\[
          \mathbb E\left[\mathbf1_{X=0,\ |Y|\le n/2}
                     P_{n-1}/P_n\right]=1+O(w^{-3/2}+1/n).         \tag{5}
\]

## 3. Coarse bounds at the lower threshold

Under the hypothesis of (1) we have
\[
                   |\log(p_n/P_n)|\le C n/H^{1/6}.                 \tag{6}
\]
For the lower estimate [Lower](../logarithmic-traces/Lower.md) gives the stronger $O(n/\sqrt w)$ error relative to $G_n(x)$. Also $|R|\le C/w$. For the upper estimate adapt [Upper](../logarithmic-traces/Upper.md) at the identity as follows.

In Section 2 of Upper take the arc radius at most $1/(F H^{1/12})$. The Gaussian coefficient changes by $O(H^{-1/6})$ from the even character estimate and the stopped variance moment. In Section 3 take the small radius $1/(4F H^{1/12})$. With no such arc containing three quarters of the phases, the bound of [Pairwise](../logarithmic-traces/Pairwise.md) has exponent at most $-c n w/H^{1/6}$, which absorbs the entire Gaussian normalization. Otherwise its exponent for $l$ discarded phases is at most $-c l w/H^{1/6}$. Give that bound weight $H^{-1/6}$ in the geometric mean with the Gaussian estimate on the retained phases. The current cost for discarding $l$ phases is at most $C(l+1)H$ in logarithms, including the choices of phases and the loss of the common rotation. The saving $c l w/H^{1/3}$ absorbs the part proportional to $l$ when $A$ is sufficiently large. The remaining $O(H)$ fits in $C n/H^{1/6}$ since $n\ge c w$. This proves (6).

## 4. Iterating a short block of restrictions

Here are the changes to the proof of [Block](../logarithmic-traces/Block.md). At a splitting parent write $j$ for the current rank, $v$ for its variance, $B$ for its working width bound and $u=v/B^2$. Assume $u\ge A_1 H^{4/3}$ and $\log(2+j+3B)\le2H$ with sufficient margin for (6) at parent and children. Replace all Gaussian ratios there by $P$ ratios. In the first half block keep both half-variance windows of that proof. At each retained step the error in the row sum is at most $C(u^{-3/2}+1/j)$ by (5). The same stopped exit probability of Upper, times the telescoping cost $e^{CjH}$, is negligible. Thus the new measure $Q$ on these paths has total between $\exp(\pm C(j/u^{3/2}+1))$. Failure of either window under actual balanced restriction also has exponentially small probability by the same argument.

At the endpoint split into two groups as in Block. For variance deviations larger than $v/H^{1/6}$ for either group use the dimension concentration exponent $-c j u/H^{1/3}$ with the inverse balanced probability cost $C j H$ in logarithms. This suffices for large $A_1$. On both variance windows the density of the balanced pair relative to dimension is at most $e^{Cj/H^{1/6}}$ by (6) and the Gaussian factors. With $\eta=D_0(H^{-1/12}+(u/j)^{1/3})$ and $j>C_1 u$ the width bound of Section 2 of Block discards probability at most $e^{-L j/H^{1/6}}$ under balanced restriction for any fixed $L$, after choosing $D_0$ and then $C_1$ large enough. This works also for $Q$ by increasing $L$, as on the retained paths its density relative to balanced restriction is $\exp(f_j-f_l)$ where $l=\lfloor j/2\rfloor$ and $f_i=\log(p_i/P_i)$ for this paragraph. By (6) its logarithm is at most $C' j/H^{1/6}$. Consequently
\[
              |f_j|\le C(j/u^{3/2}+1)+\max_{\rm good}|f_l|.
\]

Iterate with the new bound $(1+\eta)B$ until $j\le n/H^{11/6}$ or $j\le C_1 u$. As in Block, over the $O(\log H)$ steps the width changes by a bounded factor since $H^{-1/12}\log H=O(1)$ and the terms $(u/j)^{1/3}$ sum geometrically. The variance changes by a bounded factor as well. This permits choosing the initial $A$ sufficiently large for all the stated margins. The sum of the errors is $O(n/w^{3/2}+\log H)$ and the endpoint error from (6) is $O(n/H^2+w/H^{1/6})$. This proves (1).

## Limit of this argument

The iteration above has $O(\log H)$ steps. A proof for traces of permutations of very small support can require order $H$ steps. In particular the factor $j$ times a relative change in variance in the logarithm of a two-group density still needs attention at that scale. Estimate (1) alone does not reduce the hypothesis in the ordinary comparison.

