# A sign criterion for Foulkes corrections and a tableau classification

Research draft, 28 December 2026. Work over the complex numbers. The proposed proof includes exact finite checks. Independent review and formal verification are pending.

## 1. Ordinary comparison

Use $\lambda=(A,B,\nu)\vdash ab$ with $b>a\ge1$ and $A\ge B\ge q=\nu_1\ge3$. Write $m=\ell(\nu)$, $L=m+2$, $p=|\nu|$. We compare the ordinary Schur multiplicities
$$
                       [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].               \tag{1}
$$
Here are two consequences of the sign theorem below.

**Theorem 1.** Suppose $b-a$ is even. Then (1) holds if either of the following applies.

1. The tail consists of threes followed by twos, with each present.
2. We have $q\le L-1$, either
$$
       q+\sum_i(\nu_i-2)_+\le L-1\qquad\text{or}\qquad
                        p+q+\binom q2<3(L-1),
$$
and the list below has at most one entry. More generally the separation condition in Section 2 suffices in place of the last requirement.

For the list put $\nu_{m+1}=0$. Take all
$$
 \begin{gathered}
     1\le t\le m,\qquad \nu_{t+1}\le h\le \nu_t-1,\qquad
     \rho=(\nu_1-1,\ldots,\nu_t-1,h,\nu_{t+1},\ldots,\nu_m),\\
                         |\rho|\ge2\ell(\rho)+f(\rho),                         \tag{2}
 \end{gathered}
$$
where $f(\rho)$ counts ones. Delete zeros before taking lengths.

**Corollary.** At every even gap (1) holds through third part three with the possible exception of $\nu=(3^v)$, $v\ge2$.

Indeed, use [the comparison through third part two](../hook-reflection/Proof.md), [the mixed case](../hook-generators/Proof.md), [threes and ones](../hook-coefficients/Proof.md) and [the single three](../three-with-ones/Proof.md). The diagonal itself is equality. The unrestricted ordinary conjecture remains open here.

The conclusion on **corrections** in Section 2 has no parity assumption. For example at arbitrary gaps with $\nu=(3^v,2^w)$, $v,w\ge1$, that part is settled and only the occupied comparison is needed.

## 2. The criterion at every gap

Use binary special linear characters, writing $[j]=U_{j-1}=\operatorname{Sym}^{j-1}\mathbb C^2$ for $j>0$ and $G(d,j)=\operatorname{Sym}^j U_d$ with negative powers zero. Write $V\succeq W$ when $V-W$ is genuine, that is, its irreducible multiplicities are nonnegative. Put
$$
 C(H,W,r)=G(W,H-r)G(r,W-r-1)-G(H,W-r)G(r,H-r-1)
                       \qquad(W>H\ge r\ge2).
$$

**Theorem 2.** For every $E\ge2$, $[E] C(H,W,r)$ is genuine, except exactly when
$$
                   E=r=3,\qquad (H,W)=(6,7)\text{ or }(7,8).                  \tag{3}
$$
Each exception has trivial multiplicity $-1$.

Here is the application, with the proof of Theorem 2 in the subsequent sections. Take $a\ge L$ since otherwise the source vanishes by Pieri. We assume $q\le L-1$. Recall the binary characters $K_{n,c}$ and $Y_{n,c}$ of [the exact correction argument, (8)](../third-width-transfer/Proof.md#3-the-part-generated-by-occupied-sites). The former collects the multiplicities at $(A,B,\nu)$ with $A+B=nc-p$ in $h_n[h_c]$ on $U_{A-B}$. The latter sums $G(c,n-s)P_{s,c}$ over $L\le s\le\min(p,n)$, where $P_{s,c}$ keeps the image of the highest space after retaining just fully occupied terms.

For each entry of (2) put $r=t+1$, $\beta=-p-2(h-t)=-|\rho|+t-h$. Let $I_M$ be the dimension of the invariant space under the symmetric group on $M$ letters in $\mathbf S_\rho$ of the sum-zero representation on $M$ coordinates, with $I_0=0$. Write $e_M=I_M-I_{M-1}$. By [the shear cohomology calculation](../third-width-transfer/Proof.md#4-positive-shear-cohomology), $e_M\ge0$ and it can be nonzero only for $M\ge\ell(\rho)+1$.

Use the following **separation condition** if there is more than one entry. For distinct entries $(t,h)$, $(t',h')$, and positive increments at $M,M'$ respectively, there must be no equality
$$
                  M+t+1=M'+t'\le b                                         \tag{4}
$$
with either $t>t'$ or $t=t'$ and $h<h'$.

**Proposition 3.** Under this condition, at either parity of $b-a$,
$$
                         K_{b,a}-K_{a,b}\ \succeq\ Y_{b,a}-Y_{a,b}.          \tag{5}
$$

**Proof.** We first justify adding the separate corrections under (4). With zero or one entry this is [Proposition 6 of the exact correction calculation](../third-width-transfer/Proof.md#5-the-exact-formula). For more entries take $c=a$ or $b$, $s\le b$. Use the quotient complex $\mathcal R$ of [Section 5.1 there](../third-width-transfer/Proof.md#51-which-part-of-the-koszul-resolution-contributes). By (14) there the extra term before convolution with $G(c,n-s)$ is precisely
$$
                         \sum_{i<0}(-1)^{i+1}H^i(\mathcal R).
$$
In computing such a sum by a spectral sequence only differentials from degree $-1$ to zero can change it. Other differentials are either outside it or cancel their images with opposite signs.

Take shear cohomology first. In a row of height $t$ filter by the second binary highest part $h-t$, taking subspaces with this part at least a given value. This is a filtration by outer modules, since multiplication by $U_c$ cannot decrease that part by Pieri. At fixed $h$ the associated quotient has the ordinary binary multiplication action in each chain of increments. Indeed the maximal first-letter slice and the injections of full highest multiplicities in [Lemma 5 there](../third-width-transfer/Proof.md#4-positive-shear-cohomology) apply on that quotient. The output of the same second part is the top binary summand. Other outputs have strictly larger second part and vanish on passage to the quotient. Choosing complements in the nested highest multiplicities thus gives $e_M$ copies starting at each $M$, as in that lemma.

The homology on such a graded piece is supported in column $-J$ for $J=s-M$, $0\le J\le c$, with value
$$
                     \bigwedge^J U_{c-1}\otimes U_{Mc+\beta-J}
$$
by the exterior evaluation sequence used in that same Section 5.1. Its total degree is $M+t-s$. In the spectral sequence for this filtration within a row, a differential crossing from $-1$ to zero has strictly increasing $h$, and would require (4). On the subsequent pages of the shear spectral sequence the outgoing differential strictly decreases $t$, and its source and target must be supported on positions already present in the row calculations. A crossing again requires (4). The extra term is therefore the sum of the separate alternating contributions. This argument makes no assertion that all higher differentials vanish.

Convolving and subtracting the two orientations, [the rectangle calculation, Section 5.2](../third-width-transfer/Proof.md#52-keeping-both-ends-of-each-string) now gives the difference between the two sides of (5) as the sum over (2) and $e_M>0$ of
$$
  e_M \sum_{H=\max(a-M+1,r)}^{\min(a,b-M)}
         [E] C(H,W,r),\qquad W=a+b-M+1-H,\quad E=ab+\beta+1-HW.               \tag{6}
$$
Here $W>H$ and $HW\le a(b-M+1)$. Consequently
$$
   E\ge (M-1)a-|\rho|+t-h+1\ge 2\ell(\rho)+t-h+1 ,
$$
since $\rho_1\le q-1$ and $a\ge q+1$. When $h=0$, $\ell(\rho)\ge1$ since $q\ge3$, giving $E\ge4$. When $h>0$, $\ell(\rho)=m+1$ and $h\le q-1\le m$, again sufficient. Thus (3) is excluded. Theorem 2 proves (5). $\square$

**Completion of Theorem 1.** Under the generation inequalities use [Lemma 4 of the exact correction calculation](../third-width-transfer/Proof.md#3-the-part-generated-by-occupied-sites) to compare $Y$ at even gaps. For threes followed by twos the list consists of just $(t,h)=(v,2)$ where $v$ counts the threes, by [the width-three table](../third-width-transfer/Proof.md#6-positivity-and-the-families-in-section-1). At least two twos give the first generation inequality. With one two use [Proposition 6 for the one-short tail](../one-short/Proof.md#7-cancellation-and-return-to-ordinary-multiplicities) for $Y$. This proves (1).

## 3. Classification of the drops

Write $t=r-1$, $x=H-r$, $y=W-r$. The case $x=0$ is immediate. Take $x,t\ge1$, $y>x$, and put
$$
 N=x+y+t+1,\quad d=y-x,\quad D=xy+d-1+t(x+y-1).
$$
For a tableau of shape $(y,x+1,1^t)$ let $c_j$ count the standard tableaux of major index $j$ above the minimum. By [the hook calculation](../hook-coefficients/Proof.md#1-ordinary-comparison) these are the weight coefficients of $C$ at exponents $-D+2j$. Thus the drops $c_j<c_{j-1}$ through $j\le D/2$ are exactly the negative multiplicities $\mu_{D-2j}$ of $C$.

**Theorem 4.** For $x,t\ge1$, $y>x$, the following is the full list of negative multiplicities. Each indicated shape has just the indicated negative entry.

| Condition | Entry |
|---|---|
| $x=1$, and either $y\in\{2,4\}$ with even $t$, or $t=2$ with even $y$, or $(t,y)=(4,6)$ | $\mu_0=-1$ |
| $(x,y)=(2,3)$ and $t\notin\{1,3\}$ | $\mu_0=-\lfloor(t+2)/6\rfloor-\mathbf1_{t\equiv2\bmod6}$ |
| $t=2$, $x\in\{3,4\}$, $y=x+1$ | $\mu_2=-1$ |
| $t=2$, $x\in\{5,6\}$, $y=x+1$ | $\mu_0=-x$ |
| $(t,x,y)=(4,5,6)$ | $\mu_0=-1$ |

In all rows with $\mu_0<0$, $\mu_2\ge-\mu_0$. In the row with $\mu_2<0$ both $\mu_0$ and $\mu_4$ are at least one.

**Deduction of Theorem 2.** A loss at zero can be grouped with a copy at two for each missing scalar. The tensor product of $U_2-U_0$ with $U_e$ is genuine for every $e\ge1$. A loss at two leaves a genuine remainder after removing $U_0-U_2+U_4$. Its tensor product with $U_e$ is $U_5$ at $e=1$, $U_6+U_2-U_0$ at $e=2$, and $U_{e+4}+U_e+U_{e-4}$ at $e\ge3$ with $U_{-1}=0$. For $e=2$ no scalar can come from the remainder since its $U_2$ multiplicity is zero. This proves exactly (3).

## 4. The large ranges in Theorem 4

Even $d$ follows by [exterior transfer](../even-gap-transfer/Proof.md#3-one-map-at-all-twists). At $t=1$ the [hook recurrence (3)](../hook-recurrence/Proof.md#2-reducing-the-gap-by-one) has left multiplier $[1]$ and reduces odd $d$ to even $d-1$ plus a Gaussian product. This covers every $t=1$. Use [the preceding coefficient theorem](../hook-coefficients/Proof.md#1-ordinary-comparison) for $x,t\ge3$.

For $N\le400$, $d$ odd, $\min(x,t)\le2$, the [recurrence check](thin.py) verifies the exact list including the size of each drop. The [output](thin.txt) covers 117,020 triples and 809,836,472 coefficients. We specialize the [same fixed precision recurrence](../hook-coefficients/check.cpp) to start with $N=5$, $t=1$, end at $t=N-4$, and use only $x=1,2$ at $t>2$. The representation bound is unchanged. When an entry decreases, the program checks that the difference fits in one word and compares the complete list with the table. The supplementary neighboring values in the finite isolated cases are [calculated from the two Gaussian products](residues.txt).

Now take $N\ge401$. Use local symbols $L=\max(y,t)$, $B=\min(y,t)$, $m=N-L$. For $m\ge30$ the proof of [Sections 3 and 4](../hook-coefficients/Proof.md#3-reduction-to-an-integral) applies with the modifications below.

- Both denominator prefixes have positive length. This is sufficient for the two copies of $1-q$, the mean estimate and $L\ge N/3$. For [the central angle](../hook-coefficients/Center.md) the pair $1,d$ when $L=y$ needs just a single 1, and after deleting one index the bound $b_i\le i+1$ still holds. The [remaining angles](../hook-coefficients/Outside.md) use the total length and the upper cap of the prefixes only. The bound on the sum of sine squares applies also at length one.
- In [the large tilt estimate](../hook-coefficients/Edge.md) the only changed estimates are for $u\ge1$. For $s\ge1/200$ take the minimum over subprefixes of lengths at least **one**, from $\max(1,h-M)$ through $\lfloor h/2\rfloor$ for the shorter length. The [modified calculation](prefix.py) gives an upper bound $0.130$ for the absolute integral.
- For $s\le1/200$ the preliminary bound $A_0\ge0.08R$ is unchanged. For the rest keep prefixes of total length 29 with each positive. Thus $j\le28$. At $\theta\le0.1$ use $\operatorname{sinc}(1.4)>0.70$ and $\lambda(0.14)>0.998$, replacing $0.54$ by $0.48$. In $0.1\le\theta\le0.3$ ten terms with $j\le10$ still exist. Beyond $0.3$ the exponent from the two sine sums is at least $0.8(15-0.5/\sin(0.15))>9.3$. Thus the power bound is $(14s)^{9.3}\le0.46(14s)^9$. The [upper bound](prefix.txt) is $0.186$, still below $1/5$.

For $m<30$ apply [the polynomial certificate](../hook-coefficients/Proof.md#2-finite-range-and-two-small-parameters) when $L=y$ and $5\le m\le29$, or $L=t$ and $7\le m\le29$. The hypotheses for the calculation are unchanged. When removing $B-x$ at $L=t$ at least one copy of 1 remains. The [additional checks](strips.py) cover [96 choices](strips.txt). Here $B=1$ could only give $t=1$. At $L=t$ and $m\le6$ we have $x+y$ odd and at most five, giving $(1,2),(1,4),(2,3)$. At $L=y$ and $m\le4$ we only need $(x,t)=(1,2)$.

## 5. The small quotients

Throughout this step $d$ is odd. At $(x,y)=(1,2)$ the polynomial of the preceding proof reduces to
$$
          \frac{(1-q^{t+1})(1-q^{t+4})}{(1-q)(1-q^2)} .
$$
Multiply by $1-q$. Through the middle $t+1$ the differences are the indicators of even indices, with one subtracted at $t+1$. This proves the claim, with $\mu_2=1$ when $t$ is even. For $(x,t)=(1,2)$ and $y\ge4$ transpose the shape. This gives $(4,2,1^{y-2})$ and the same normalized polynomial, since the hook multiset is unchanged.

For the two remaining pairs the difference series is
$$
           (1-q)F(q)=
             \frac{\prod_{a\in I}(1-q^{t+a})}{\prod_{b\in B_*}(1-q^b)}.
$$

| $(x,y)$ | $I$ | $B_*$ |
|---|---|---|
| $(1,4)$ | $1,3,4,6$ | $1,2,4$ |
| $(2,3)$ | $1,2,5,6$ | $2,2,3$ |

The middle is $2t+3$. Write $h(n)$ for the coefficient at $n$ in the reciprocal denominator, zero at negative indices. For positive $u\le t+3$ the difference at $t+u$ is
$$
                 h(t+u)-\sum_{a\in I}h(u-a)+\mathbf1_{x=2,\ u=t+3}.           \tag{7}
$$
Earlier differences are nonnegative. The indicator is the only possible two-factor contribution.

Here are details for [the residue check](residues.py). Multiplying by $(1-q^{12})^3$ gives a polynomial of degree less than 36 for the reciprocal denominator. Therefore $h(n)$ is quadratic or lower on each residue class of nonnegative $n$. For a numerator coefficient at $j\equiv n\bmod12$ the polynomial multiplier is $\binom{(n-j)/12+2}{2}$, which also vanishes at the possible negative quotients $-1,-2$.

At $t\ge8$, use $t=8+r+12b$, $0\le r<12$, and check the formulas at the middle and its neighbor by three evaluations $b=0,1,2$ per class. At the middle the result is $-\mathbf1_{2\mid t}$ for $x=1$ and the entry of the table, including its zero values, for $x=2$. The neighbor has $\mu_2=\lfloor t/2\rfloor+1$ in both cases. For $1\le u\le5$ use the same parametrization of $t$. For $6\le u\le t+2$ take
$$
             u=6+r+12a,\quad t=u-2+j+12b,\qquad 0\le r,j<12 .
$$
The polynomial in $a,b$ has total degree at most two. Its forward differences at the origin through total order two are nonnegative, so its coefficients in $\binom ai\binom bk$ are nonnegative. These checks and direct verification at small $t$ give Theorem 4. $\square$

## 6. Width four and width five

**Corollary 5.** Assume the numerical hypotheses on $q,p,\nu$ in part 2 of Theorem 1. At every even gap the ordinary inequality (1) holds in the following cases, without having to check (2) or (4).

* $q=4$.
* $q=5$ and at least one of the parts $1,3,4$ occurs at least twice in $\nu$.
* $\nu=(5,4,3,2^w,1)$ with $w\ge6$.

For these families the correction inequality (5) holds at every gap.

**Proof.** We compute the increments of Section 2 when $2\le\rho_1\le4$. Use four variables $X=(x_1,\ldots,x_4)$, $D=x_1x_2x_3x_4$, and $E(u)=\prod_i(1+u x_i)$. Then
$$
 \sum_{M\ge1} e_M u^M
   =[s_{\rho'}]\,
     \frac{E(u)}{E(1)}
     \prod_{i<j}(1-u x_i x_j)^{-1}
     \frac{\prod_i(1+u D/x_i)}{1-uD}.                                         \tag{8}
$$
For a proof use the symmetric algebra on the permutation representation tensored with an auxiliary space. The permutation invariants on $M$ sites are the $M$th symmetric power of the symmetric algebra on the auxiliary space. The constant monomial accounts for a factor $(1-u)^{-1}$ in the series over $M$. For $M\ge1$ remove the symmetric algebra on the mean. This leaves the centered algebra whose Schur multiplicities are $I_M$ by Cauchy. The factor $1-u$ for first differences cancels the constant contribution. Extending division by the mean to $M=0$ does not affect our coefficients, since the reciprocal of its character has only single columns.

Apply the involution transposing Schur functions and specialize to four letters. Under transposition the contributions from degree $d$ site monomials become symmetric powers of $\bigwedge^d X$ for even $d$ and exterior powers for odd $d$. Indeed in the multilinear component tensoring by sign restricts to sign within each block of size $d$, and exchanging two blocks acts by $(-1)^d$. This gives (8), with division by $E(1)$ for the mean.

The series in (8) at each fixed Schur label is polynomial in $u$. Its value at 1 computes the eventual invariant dimension. At this value there is no factor from the first fraction. The quadratic product at general $u$ expands as
$$
                  \sum_{i\ge j\ge0}u^{i+j}s_{(i,i,j,j)}.
$$
Indeed symmetric powers of a symmetric square have precisely the even-row labels with multiplicity one. Restriction of highest polynomials on symmetric matrices to diagonal matrices proves the upper bound by triangular elimination. Products of successive leading principal minors give existence. Transposing gives the displayed identity. In the numerator of the last fraction the term of degree $a$ in $u$ is $D^a e_a(X^{-1})$, with $e_a$ here an elementary symmetric function. It adds $a$ full columns then removes a vertical strip of size $a$, by the dual Pieri rule. Thus for nonzero eventual multiplicity the two differences
$$
                       \rho'_1-\rho'_2,\qquad \rho'_3-\rho'_4
$$
are each at most one. As the increments are nonnegative, the same necessity holds at every $M$. With only three variables the quadratic product uses just $(i,i)$, and the cubic factor is $1+u x_1x_2x_3$. Thus for $\rho_1\le3$ there can be no ones and at most one three in $\rho$.

In (2), $t$ must include all initial parts equal to $q$. For $q=4$ a surviving entry must therefore have precisely one initial four in $\nu$. If $h>0$ it must equal 2, since inserting a three would give a second three and inserting a one is impossible. The position $t$ is then fixed as the number of parts greater than 2. Also $\nu$ has no ones. An entry with $h=0$ needs $t=m$ and no twos in $\nu$. Both possibilities together would leave just fours and threes, which violate both numerical generation inequalities. Hence at most one entry has any positive increments.

For $q=5$ put $\nu=(5^d,4^k,3^l,2^w,1^f)$. The numerical hypotheses give $w+f\ge2d+k+4$ or $w+2f>2d+k+12$. When $f\ge2$, $h>0$ leaves all the ones and is impossible. Otherwise $w\ge2$, so $h=0,1$ both give at least two ones. For $h=4$ the $l$ threes survive. For $h=3$ there are $k+l+1$ threes. For $h=2$ there are $k$ threes. Each $h$ fixes $t$. This proves the second assertion of the corollary since $k\ge2$ or $l\ge2$ leaves at most one choice.

Finally let $d=k=l=f=1$. To compute (8) write $\gamma=\rho'$ and first remove $b$ full columns and the factor $D^a e_a(X^{-1})$. This gives
$$
    \delta_i=\gamma_i-b-a+\mathbf1_{i\in S},
       \qquad S\subseteq\{1,2,3,4\},\quad |S|=a.
$$
Then remove a vertical strip $\epsilon\in\{0,1\}^4$ from $E(u)$ and put $\eta=\delta-\epsilon$. Require both $\delta,\eta$ to be nonnegative partitions. The coefficient of $s_\eta$ in the quadratic product divided by $E(1)$ is $(-1)^{|\eta|}u^{\eta_2+\eta_4}$. In fact $1/E(1)=\sum_{j\ge0}(-1)^j h_j(X)$, and the unique inner shape for a horizontal strip is $(\eta_2,\eta_2,\eta_4,\eta_4)$. Thus sum
$$
           (-1)^{|\eta|}u^{b+a+|\epsilon|+\eta_2+\eta_4}
$$
over these choices with $0\le b\le\gamma_4$. Increasing the number of twos in $\rho$ by one once there are at least two multiplies this sum by $u$. Indeed only the top two parts increase. The inequalities across positions 2 and 3 are automatic on both removals since at most two units of difference can be lost, and nonnegativity follows from the bottom pair.

With $m=w+4$ this gives the following table. The [finite sum](separation.py) needs only $w=2$, followed by the shift just proved.

| $(t,h)$ | $\rho$ | $\sum_M e_M u^M$ |
|---|---|---|
| $(1,4)$ | $(4^3,3,2^w,1)$ | $u^{m+3}(1+u+u^2)$ |
| $(2,3)$ | $(4,3^3,2^w,1)$ | $0$ |
| $(3,2)$ | $(4,3,2^{w+1},1)$ | $u^{m+3}$ |

A crossing from the last row to the first would need $M'=m+6$. This is outside the support. Thus Proposition 3 applies, and Theorem 1 gives the even-gap conclusion. $\square$
