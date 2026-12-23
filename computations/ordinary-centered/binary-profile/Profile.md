# A profile of column heights for the ordinary Foulkes comparison

Research draft of 23 December 2026. The proof and its inputs await independent mathematical review. We work over $\mathbb C$.

## 1. A finite criterion

For $b>a$ and $\lambda=(A,B,\nu)\vdash ab$ put
$$
 L=\ell(\lambda),\qquad q=\lambda_3,\qquad p=|\nu|,\qquad
 S=[s_\lambda]h_a[h_b],\quad T=[s_\lambda]h_b[h_a].
$$
Suppose $4\le L\le a$ and $3\le q<L$. Truncate the first two rows to length $q$ and call the resulting diagram $\tau=(q,q,\nu)$. For $0\le d\le q$ let
$$
        R_d=\sum_{l=1}^L(\tau_l-d)_+=\sum_{j=d+1}^q\lambda'_j,
        \qquad V=L-q .
$$
Thus $R_d$ counts the boxes in columns $d+1$ through $q$, including those in the first two rows.

**Theorem 1.** The ordinary inequality $T\ge S$ holds if
$$
         \boxed{\qquad 2B\le \Phi(\lambda):=
             \min_{0\le d\le q}\big((L-d)^2-2R_d\big).\qquad}                   \tag{1}
$$
The minimum uses integers. In particular the comparison holds under the following pair of inequalities.
$$
                    2B\le (L-q)^2,\qquad p+2q\le q(L-q).                       \tag{2}
$$
No additional hypothesis is imposed on the lengths of the lower rows or on $b-a$. The proof also gives the quantitative lower bound [M (19)](../binary-all-rows/AllRows.md#8-the-ordinary-comparison), with M denoting the preceding arbitrary-lower-rows argument. We do not infer anything about injectivity of the canonical map.

Indeed $R_d\le L(q-d)$ gives
$$
            L(L-2q)\le\Phi(\lambda)\le V^2 .
$$
Thus (1) contains the whole numerical range of M. For (2), each part $x\le q$ satisfies $(x-d)_+\le x(q-d)/q$. Consequently
$$
 \Phi(\lambda)\ \ge\ V^2-\left(\frac{p+2q}{q}-V\right)_+^2,                    \tag{3}
$$
by setting $z=q-d$ and minimizing $V^2+2(V-(p+2q)/q)z+z^2$ over $z\ge0$. In (2) the minimum in (1) is attained at $q$. It can be internal in general. For example, at $L=16$, $\nu=(8^8,2^6)$, it is $60$ at $d=6$ and the two endpoint values are $72,64$.

**Corollary 2.** Fix $\epsilon>0$. For all sufficiently large $a$ and all $b>a$, the comparison holds when $L-\lambda_3\ge\epsilon a$. The onset is unspecified. Section 6 gives a second version in terms of $\sqrt{2B}$.

The previous estimate in M used at most $q$ boxes in each slot. We keep the dominance condition on the full list of slot weights before making any estimates. When $q$ exceeds $L/2$, several other estimates in that proof also need to change. We give these checks explicitly. The example in Section 5 has positive source and $q/L\to1$.

## 2. The incidence calculation on the invariant row

Use [M, Section 2](../binary-all-rows/AllRows.md#2-reduction-and-notation) with the same $V$, and write R for [the repeated-root argument](../binary-veronese/Veronese.md). For $L\le s\le a$ take
$$
 \begin{aligned}
    u&=a-s,\quad k'=b-s,\quad 1\le i\le\min(s,k'),\\
    T_i&=(u+i)(k'-i),\quad t_0=ab-p-2B,\quad D=a+b-s,\quad \Delta=u+k'+i.
 \end{aligned}
$$
By the two endpoint tests of (1),
$$
         2B+2p+4q\le L^2,\qquad 2B\le V^2 .                                   \tag{4}
$$
In particular $V\ge3$, since $B\ge q\ge3$. We have $ab-T_i\ge s^2\ge L^2>p+2B$. The comparison functional of M is therefore nonnegative and uses only highest weights $w'$ with $|w'-t_0|\le T_i$, by the binary character argument in [R, Section 7](../binary-veronese/Veronese.md#7-the-ordinary-inequality).

**Lemma 3.** For every binary highest weight $w'$ in positive total cohomology of the invariant complex $\mathcal A_i$ of [R, Section 2](../binary-veronese/Veronese.md#2-the-two-complexes),
$$
                            ab-p-w'-T_i>\Phi(\lambda).                        \tag{5}
$$
Here $\mathcal A_i$ is the incidence complex on the outer complex of shear invariants, before passing to the quotient by those invariants.

**Proof.** Apply the ordered resolution and the resolution of the diagonal in [R, Section 3](../binary-veronese/Veronese.md#3-positive-degrees). The section calculations are valid since $q<L\le a$. We recall the numerical inputs to track the change in the weight estimate. At resolution position $-r$ the ordered slot weights $\gamma$ have sum $p+2q+r$, with additional binary weight at most $r$. They are weights of a slot representation of shape $(q,q,\eta)$, padded with zeros at the exterior sites, where $\eta$ comes from $\nu$ by adding $r$ boxes and $\eta_1\le q$. In particular for every $0\le d\le q$,
$$
                         \sum_j(\gamma_j-d)_+\le R_d+r .                     \tag{6}
$$
Indeed the sum of any $k$ coordinates of a weight is at most the sum of the first $k$ row lengths. This follows by the column rule, counting how often the $k$ chosen letters can occur in each column. Subtract $kd$ and maximize over $k$. Adding the $r$ boxes increases the resulting sum by at most $r$.

At diagonal order $h=0$, put $d=s-i$. The ordered line degrees are $d-\gamma_j$. In positive total degree the number $v$ of line degrees at most $-2$ must exceed $r$, and $0\le d\le q-2$. In the weight estimate the excess over the signed degrees is $2\sum_j(\gamma_j-d-1)_+\le2(R_d+r-v)$. Thus the loss from $ab-p$ in $w'+T_i$ is at least
$$
                  2q+2i(u+i)-2(R_d+r-v)>(L-d)^2-2R_d,
$$
since $i=s-d\ge L-d$.

At order $h>0$ only $i<h\le\Delta$ can contribute. At order $l$ of the exterior quotient resolution put $x=h-i-1$, $d=s-h-l$, $Z=h+l=s-d$. The ordered line degrees are $d+x-\gamma_j$. As in [the diagonal calculation (15)](../binary-diagonal/Diagonal.md#5-the-diagonal-calculation), positive degree requires
$$
            i+v>Z+r,\qquad v\ge x+r+2,\qquad 0\le d\le q-x-2,
$$
where $v$ again counts degrees at most $-2$. The outer degree is nonpositive, so ignoring it only weakens the necessary condition. A degree $-1$ gives no cohomology. Put $E=\sum_j(\gamma_j-d-x-1)_+$. Then
$$
                         E\le R_d+r-v(x+1).
$$
For clarity, the weight bound before this substitution is
$$
 \begin{aligned}
 w'+T_i
 &\le r+(s-i)(u+k'-1-x)+ix+d(s-d+1)\\
 &\hspace{20mm}{}+s(d+x)-(p+2q+r)+2E+T_i\\
 &=ab-p-2q-Z(Z+1)+2E+i(1-2u-i+2x).
 \end{aligned}
$$
The integer quadratic in $i$ is at most $x(x+1)$. But $2v(x+1)-2r>x(x+1)$ by the lower bound on $v$. Hence
$$
        ab-p-w'-T_i> Z^2-2R_d\ge (L-d)^2-2R_d .
$$
This proves (5) in both cases. $\square$

It follows that all positive cohomology on the invariant row is outside the required interval. Thus the signed reduction [M (5)](../binary-all-rows/AllRows.md#2-reduction-and-notation) applies before truncation, including the positive sign at total degree $-1$. For $a<s\le b$ there is no incidence, and the invariant complex has only nonpositive degrees.

## 3. Truncation and the finite boundary

We retain shear cohomology degrees $1\le v\le V$ in the quotient by invariants. The following checks replace the uses of $q<L/2$ in M.

**Truncation.** Consider shear degree $v>0$, $m$ symmetric sites, $j$ free sites, $s=m+j$. Write $d_0$ for the second offset in [R (13)–(14)](../binary-veronese/Veronese.md#4-how-negative-degrees-arise). We have $-v\le d_0\le q$ and $p+2d_0\le mq$. Indeed $c\ge L>q$ suffices in the shuffle argument for $m>0$, including the last crossing. The case $m=0$ cannot occur for $q\ge3$, since the zero partition would give first transverse entry at most two.

At $s\le a$ apply the [word filtration R (19)–(20)](../binary-veronese/Veronese.md#6-divisors-of-a-form-with-a-repeated-root). Its section model has nonnegative twists since $c\ge a$, $s\le a$ and $p+2d_0\le mq$. A word contributes cohomology only when it takes at most one root of the free factor. If its line degree $e$ is nonnegative, the loss $ab-p-w'-T_i$ is at least $j(j-1)+2d_0$. Degree $-1$ gives no cohomology. When $e\le-2$, R gives $e\ge m(s-i)-p-2d_0$ and loss at least
$$
 \begin{aligned}
 j(j-1)+2d_0+2i^2+2e+2
    &\ge j(j-1)-2p-2d_0+2ms-\tfrac12 m^2+2\\
    &=s^2+\tfrac12m^2-j-2p-2d_0+2.                                          \tag{7}
 \end{aligned}
$$
Here $2i^2-2mi\ge-m^2/2$.

If $q\ge L/2$, (7) exceeds $2B$ by (4), since $s^2-j\ge L^2-L$ and $2q\ge L$. If $q<L/2$, we can use the earlier bound $j(j-1)+2d_0$ even when $e\le-2$. Indeed $-e-1\le m(q-s+i)\le s(q-s+i)\le i^2$ by $q\le s/2$ and $i(s-i)\le s^2/4$. At $s>a$ the same bound $j(j-1)+2d_0$ holds directly with $a(b-s)$ in place of $T_i$ by the exterior weights. In strictly negative total degree $j\ge v+1$. Thus at $v>V$ the last bound is at least $V(V+1)>2B$. All required negative cohomology is therefore unchanged by good truncation through degree $V$.

For future use, at $m\ge L$ the right side of (7) exceeds $2B$ for **all** $q$ here, since $s^2-j\ge L^2-L$ and $m^2/2\ge L$. This proves vanishing of positive incidence degrees on the retained first-page terms of M on the required weight interval. Such positive degrees require $e\le-2$.

**The transferred insertion.** All retained vertical degrees are internal since $V\le L-3$. The offset formula M (4) holds without change. Its proof uses $c\ge L>q$, the internal length $L-1$ of the shifted tail and the bound on its individual parts by $q$, so $m\ge L$. In particular the primitive string at offset $d_0$ has $1-v\le d_0\le q-1-v$. The arguments of [M, Sections 3–5](../binary-all-rows/AllRows.md#3-initial-components-and-transfer-of-the-differential) apply with precisely the same thresholds. For the boundary the threshold is
$$
                K=q+\min(m-L,V-v+1),\qquad m\ge L+1 .
$$
It satisfies $K+v\le L+1$ and $m-K\ge V$. The insertion error with $r$ old arguments absorbed has at least $q+r$ brackets on the slots used in the final symmetric component, which excludes all offsets of the output at degree $v-r$. The cutoff proofs use only these thresholds and the allowed offset interval.

**Primitive comparison.** For the finite-to-affine step [M (15)](../binary-all-rows/AllRows.md#6-from-the-affine-cutoff-to-finite-degree), at $c,m\ge L$ and $j\le v+1$,
$$
 \begin{aligned}
 (m-j)c-p-2d_0
 &\ge (L-v-1)L-p-2q+2+2v\\
 &\ge(q-1)L-p-2q+2+2V .
 \end{aligned}
$$
The last expression is at least $L-2q+2$ by $p\le(L-2)q$ and at least $(L-2)(q-L/2)+B+2$ by (4). One of these lower bounds is positive on each side of $q=L/2$. The primitive identification follows, and so do the degree recurrence M (13) and boundary filtration M (14). The terminal degree check there uses $\sigma\le tL$ since $K+t-1\le L$. It does not require $q<L/2$.

## 4. The rank after incidence and the comparison

We verify the boundary vanishing of [M, Lemma 6](../binary-all-rows/AllRows.md#7-the-boundary-after-incidence). Use a factor of M (14) with
$$
       M_0=m+t,\quad r=v-t,\quad k=K+t,\quad s=M_0+r,\quad w=d_0+\sigma .
$$
We have $m\ge L+1$, $K\ge q+1$, $m-K\ge V$, $p+2d_0\le Lq-2v-2$ and $2\sigma\le2t(K-1)+t(t+1)$. The two section degrees are nonnegative. The line degree at resolution order zero in the [simultaneous incidence resolution](../binary-incidence/Incidence.md#3-eliminating-the-free-factor) is at least
$$
          M_0(k-1)-p-2w\ge m(K-1)-Lq+2v+2+t(m-K)>0 .
$$
As in M, the middle projective twist at resolution order $z$ is at least $i+1-k\ge-(s-i)$. Positive degree requires $y_0=M_0-z\le k-2$ and $i\ge z\ge M_0-k+2\ge V+2$. The same increasing quadratic in $i$ from M gives the signed loss at least
$$
                2(1-v)+2z(M_0-k+2)\ge 2(1-V)+2(V+2)^2>V^2 .
$$
This suffices in nonnegative line degree. In line degree at most $-2$ use the corrected expression from M. The terms involving $F$ and $2M_0(k-2)$ there have sum at least $M_0^2-M_0$. The other numerical terms after removing $-2(p+w)$ satisfy
$$
     (s-y_0)^2+z-r+2(r+1)y_0+2-M_0
       =(z+r)^2-r+(2r+1)y_0+2>0 .
$$
Thus the loss is greater than $M_0^2-2(p+w)\ge L^2-2p-2q>2B$ using $\sigma\le tL$ and (4). This check avoids needing $z>L/2$. At line degree $-1$ there is no contribution.

We have proved both vanishings needed for the injection of the leading boundary after incidence into incidence degree zero of the leading boundary. Thus the rank comparison M (16) holds. Its use of the common-root identity needs only the section degrees just verified. To apply [M, Section 8](../binary-all-rows/AllRows.md#8-the-ordinary-comparison), the requested highest weight $nc-p-2B$ is nonnegative for $n,c\ge L$, and the other endpoint of any string after subtraction starts at least at
$$
                          Lc-p-q+v+2>B
$$
by (4). The free complex at degree $L$ and the marked rectangle argument use $s\ge L$ and the degree recurrence already checked. They give M (19) for the present parameters, proving Theorem 1. $\square$

## 5. Positive source at the boundary

Let $n\ge2$ be an integer. Take
$$
 \begin{gathered}
       L=4n^2,\qquad q=L-4n,\qquad a=L+4n,\qquad b>a,\\
       \nu=(q,4,2^{L-4}),\quad B=2L,\quad A=ab-p-B .
 \end{gathered}
$$
Here $V=4n$ and $2B=V^2$. Also $p+2q=3q+2L-4\le qV$, since $V\ge8$ and $q\ge L/2$. Hence (2) holds, and $A\ge B$ follows from (4). We have $q/L=1-1/n$ and $q/a=(n-1)/(n+1)$. The criterion $2B\le L(L-2q)$ fails for every $n$ in this family.

For completeness the source is positive. On $a$ column variables let $X_i$ denote the first letter and $[I]$ the minor on the first $|I|$ letters and columns $I$. Use the symmetric highest polynomials of [R, Section 8](../binary-veronese/Veronese.md#8-examples-and-limits-of-the-argument),
$$
 H_j=\sum_{|I|=j}[I]^2\prod_{i\notin I}X_i^2,\qquad
 F=\sum_{\text{perfect matchings}}\prod_{\{i,l\}}[\{i,l\}]^2 .
$$
They have degree two in every site. The matching polynomial exists since $a$ is even. All are positive on real Vandermonde columns with distinct parameters. The product
$$
                 H_L H_4 H_3^{(q-4)/2} F\left(\prod_i X_i\right)^{b-q-2}
$$
is therefore nonzero and symmetric of degree $b$ in every site. Each $H_j$ adds two to rows $2,\ldots,j$, and $F$ adds $a$ to row two. Thus the third row is $q$ and the second is $q+a=2L$. The lower entries have the stated lengths, proving $T\ge S>0$. At $n=2,b=25$ the [ordinary calculation](ordinary.txt) gives $S=78982634030$ and $T=90081693410$. We make no strictness assertion in general.

## 6. The height of a possible failure

**Proof of Corollary 2.** Suppose failures form a sequence with $a\to\infty$ and $L-q\ge\epsilon a$. Take $L\le a$ by Pieri. By the [fixed-width theorem](../fixed-columns/Fixed.md#1-results) we can take $q\ge3$. The [quadratic second-row result](../quadratic-second/Second.md#1-result-and-outline) gives $B=o(a^2)$. As $q\le(1-\epsilon)a$, we have $p\le(1-\epsilon)a^2$ and $A\ge\epsilon a^2/2$ eventually. The [first-row estimate](../binary-minors/Minors.md#1-the-first-row) now gives $p<a^{9/5}(\log a)^5=o(a^2)$ eventually. But
$$
                  \Phi(\lambda)\ge (L-q)^2-2(p+2q)>2B
$$
eventually, contradicting Theorem 1. $\square$

**Corollary 4.** On any sequence of failures with $a\to\infty$ and $q\le(1-\delta)a$ for some fixed $\delta>0$,
$$
                   \limsup\frac{L-q}{\sqrt{2B}}\le1 .                         \tag{8}
$$
If also $q\ge\eta a$ for fixed $\eta>0$, then $L-q<\sqrt{2B}$ eventually.

**Proof.** The same argument gives $p<a^{9/5}(\log a)^5$. By the [distributed shear estimate](../distributed-shear/Comparison.md#1-the-result), a failure must have
$$
                   q+64\lceil80\sqrt B\log a\rceil+1>a,
$$
so $\sqrt B\ge\delta a/(10^4\log a)$ eventually. In particular $p+2q=o(B)$. On indices with $L>q$ the failure of (1) gives $(L-q)^2<2B+2(p+2q)$, proving (8). If $q\ge\eta a$ and $L-q\ge\sqrt{2B}$, then $q(L-q)\ge\eta a\sqrt{2B}$ eventually dominates $p+2q$, contradicting (2). $\square$

The finite test (1) uses no asymptotic estimates. It does not apply to $q\ge L$. In particular neither corollary rules out a failure with a short diagram and large third part. The unrestricted ordinary conjecture remains open in this work.
