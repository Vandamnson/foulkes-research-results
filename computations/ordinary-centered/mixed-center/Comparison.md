# Short leading block, constant middle and finitely many shorter rows

Research draft, 14 December 2026. Let $a$ tend to infinity, $b=a+q$ for a fixed integer $q\ge1$, $0<\delta<1$ fixed, and take a fixed nonnegative integer $s$. Write
\[
 \begin{gathered}
   3\le r\le a^{1/100},\qquad 0\le c\le(1-\delta)a,\qquad
          d=a-c,\qquad \ell(\alpha)\le r,\quad\ell(\beta)\le s,\quad
          0\le\beta_s\le\cdots\le\beta_1\le c,\\
   \lambda=(c+\alpha_1,\ldots,c+\alpha_r,c^{a-r-s},
                            c-\beta_s,\ldots,c-\beta_1)\vdash ab.
 \end{gathered}
\]
For $s=0$ ignore conditions on $\beta$. Define
\[
 y_i=\alpha_i-|\alpha|/r+(r+1-2i)/2,\qquad
                           V_T=\frac{b d(d+r)}{r(r+1)}.
\]

**Theorem.** In characteristic zero, for all sufficiently large $a$ depending on $q,s,\delta$, if
\[
                             \|y\|^2\le V_T\log a/100,             \tag{1}
\]
then
\[
        [s_\lambda]h_b[h_a]\ge a^{q/2}[s_\lambda]h_a[h_b],
                       \qquad [s_\lambda]h_a[h_b]>0 .             \tag{2}
\]
Both parities of $c$ are permitted. There are no restrictions on the short rows besides their count and range. The comparison is asymptotic with no explicit onset.

## Proof

Denote the left multiplicity by $T$ and the right one before the factor by $S$. In [Local](Local.md) use the following two sets of parameters.

| | Rank | Positive site degree after subtracting $c$ | Lower partition | Upper partition |
|---|---:|---:|---|---|
| $S$ | $a$ | $d+q$ | $\beta$ | $\alpha$ |
| $T$ | $b$ | $d$ | $\beta'=(c^q,\beta)$ | $\alpha$ |

The extra $q$ zero rows at the target give exactly the $q$ new parts of $\beta'$. Indeed $|\alpha|=a(d+q)+|\beta|=bd+|\beta'|$. All degrees stay between $\delta n/2$ and $2n$ at the respective ranks $n$ eventually, and the lower lengths remain bounded. Write $D(t)=\binom{t+r-1}{r-1}$, $\ell(t)=\sum_{i=1}^{r-1}1/(t+i)$, and $V_S=a(d+q)(d+q+r)/(r(r+1))$. Then
\[
                V_T/V_S\le b/a,\qquad
                 (V_T/V_S)^{(r^2-1)/2}\le 2
\]
eventually. By (1) both Gaussian factors in Local are at least $a^{-1/100}$ eventually. The exponential corrections involving transpositions are bounded above and below by positive constants depending on $\delta$ because $0<A(z)\le1$ and $D(t)\ge t^2/2$. Hence both relative errors tend uniformly to zero in (1) of Local and both multiplicities are positive.

The lower partition dimension $J_{b-r}(\beta')$ is at least $J_{a-r}(\beta)$. Indeed prepending a part $c$ at each increase of the rank by one is a valid reverse interlacing step, so restriction to the original rank contains the original label. Also $\ell(d)|\beta'|\ge\ell(d+q)|\beta|$. The common factor $L_\alpha c_r$ cancels. With a constant $c_0>0$ the formula therefore gives
\[
            T/S\ge c_0 a^{-1/100}
                   \frac{D(d)^b a!}{D(d+q)^a b!}.
\]
The logarithm of the last fraction is at least
\[
       q\big((r-1)\log(d/(r-1))-\log b\big)
                -a(r-1)\log(1+q/d)
              \ge q\big((r-1)(0.99\log a+\log\delta-1/\delta)
                                                  -\log b\big).
\]
Use $d\ge\delta a$, $r-1\le a^{1/100}$ and $D(d+q)/D(d)\le(1+q/d)^{r-1}$. The final quantity is at least $(3/4)q\log a$ for all large $a$ since $r\ge3$. This proves (2).

## Example outside the earlier row and variation conditions

Take $q=1$, $r=\lfloor\sqrt{\log a}\rfloor$, $c=\lfloor a/2\rfloor$ and $s=0$. Divide $a(b-c)$ as evenly as possible among the $r$ parts of $\alpha$. Then (1) holds eventually since $\|y\|^2=O(r^3)$. The shapes have $a$ rows, a constant block of length $a-r$ and a growing number of large parts of order $a^2/r$. Both parities of the constant block occur infinitely often.

For every fixed $\kappa<1/2$ we have
\[
     \max_{m\le a^\kappa}\frac{m^2\lambda_m}{ab}
                              \le C r+C a^{2\kappa-1}=o(\log b).
\]
For the first $r$ indices use the common bound $C a^2/r$ and for later ones use $c$. Thus the [intermediate row condition](../random-corners/Comparison.md) fails. For each fixed number $t$ of leading rows removed, the [variation statistic](../tail-compression/README.md) satisfies $w_t=O(r)$ from the same upper bound on the parts, the total size, and the remaining largest deviation of order $a^2/r$. Hence even the logarithmic full variation threshold is missed. The proof above also allows fixed $s>0$ and arbitrary deficits in those positions by redistributing the corresponding additional boxes evenly across the first $r$ rows.

This is a sufficient condition. Uniformity in an unbounded number of short rows or an unbounded gap, base lengths very close to $a$, and arbitrary spreads of the upper rows remain outside the proof here.

