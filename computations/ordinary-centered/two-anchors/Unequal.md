# The two distinguished sites may use different exponents

This is the large-support estimate needed for [Slice](Slice.md). Use its hypothesis (1) and $m>a$, $s\le a-2$. Put $N=a-1$, $J=m-a-1$, $H=\lceil100\sqrt m\log a\rceil$, $d_0=w+3H+6$. Let $B_d,B_d^{[H]},U_d,D$ be as in [Proof, Sections 2–4](Proof.md).

**Lemma.** For sufficiently large $a$,
\[
                        \sum_{d\ge d_0}U_d\ \le\ a^{-10}D.
\]

Choose
\[
     R_1=H+w+2,\qquad R_2=H+2+(w\bmod2),\qquad B=R_1+R_2.
\]
The two exponents have the same parity. Use
\[
                   V'_d=[q^{J+2+d-B}]B_d^{[H]}(q).
\]
We spell out the change to (6) of Proof. As there, multiply at each of the $N-d$ sites of zero transverse degree by one scalar to obtain $F$ of grade $m-B$ with all scalar exponents at most $H+1$. At the two remaining sites $A,C$ in an ordered pair use
\[
        x_A^{R_1}x_C^{R_2}
         F\left(\left(x_i,Y_i-x_iY_A/x_A\right)_{i\ne A,C}\right).
\]
Only $A$ supplies the rank-one correction. Its exponent is still at least $R_1-w=H+2$. The other is at least $H+2$ without paying for $w$ a second time. Sum over the pairs as in Section 3 of Proof. Each site is used in every monomial. The result is highest of weight $(m,\nu)$ and restricts into the kernel counted by $D$.

Set $x_1=T_0$, $Y_1=0$ and eliminate site 2 by centering. Modulo $(x_i^{H+2}:i\ge3)$ the coefficient of $T_0^B$ is
\[
                   \big((-1)^{R_1}+(-1)^{R_2}\big)F.
\]
Indeed if either distinguished site is free its scalar power kills the term. In the ordered pair $(2,1)$ each nonconstant term in the perturbation lowers the degree in $T_0$ by at least one. The displayed multiplier is nonzero by parity. This recovers the whole input on the direct sum over $d$, hence $D\ge\sum_d V'_d$.

For $d\ge d_0$ we have $2+d-B\ge H$ since $B\le w+2H+5$. Also $J+2+d-B\le m$ and $H\le (a-1)/2$. These are the only numerical hypotheses used in the coefficient argument of [Proof, Section 4](Proof.md), together with $H\ge100\sqrt m\log a$ and $m\le a^2$. Explicitly the larger length bound in a pair of partitions is at least $(a-1)/2$, at most $\sqrt{2m}$ descents occur for a tableau contributing through grade $J$, and the grade gained pays for the scalar truncation. Thus its (11) and the following comparison give $U_d\le a^{-10}V'_d$ termwise. Summation proves the lemma.

