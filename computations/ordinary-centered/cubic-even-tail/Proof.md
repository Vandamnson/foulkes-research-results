# Cubic plethysm with an even tail and one prescribed leading row

Research draft of 31 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification are pending.

Work over $\mathbb C$. Write $2\tau$ for the partition formed by doubling each row of $\tau$.

**Theorem.** Let $a\ge 0$ and $\tau\vdash a$, with $2\tau_1\le a+3$ (take $\tau_1=0$ for the empty partition). Then
$$
 [s_{(a+3,2\tau)}]h_{a+1}[h_3]>0
$$
except for $a=2$, $\tau=(2)$, where the multiplicity is zero. In particular the result holds for **every odd** $a$ whenever the displayed label is a partition.

**Corollary.** Suppose $\lambda\vdash 3m$, $\lambda_1>m$ and all parts after the first are even. Then $[s_\lambda]h_m[h_3]>0$ except for the two-row labels $(6j-1,6j-2)$ with $j\ge 1$. All these exceptions have multiplicity zero.

The [boundary proof](Boundary.md) treats $\lambda_1=m$. For one application of the theorem, take the ordinary Foulkes comparison with $a$ odd, $b=a+1$ and $\lambda_1=q=a+3$, padding to $a$ rows when the source is nonzero. By [complementing the whole partition](../full-determinant/First-rows.md), the source is the coefficient of $\sigma=(q-\lambda_a,\ldots,q-\lambda_1)$ in $h_a[h_2]$. This is either zero or one, the latter requiring $\sigma=2\tau$ for $\tau\vdash a$. The target is the coefficient of $(a+3,\sigma)$ in $h_{a+1}[h_3]$, so this gives a direct vector proof of that case.

The proof uses the highest-vector constructions of [Two equal or nearly equal leading rows for cubic plethysm](../full-determinant/Cubics.md), called the companion note below. The numerical checks at the end are optional.

## 1. Bookkeeping and the companion results

For an integer $j\ge0$ and a multiset $C$ of column heights define
$$
 A=\sum_{h\in C}h,\qquad T(C)_i=2\#\{h\in C:h\ge i\},\qquad
 \Lambda_j(C)=(A+3j,T(C)).
$$
Trailing zeros are omitted. Write $P_j(C)$ for the assertion that this is a partition occurring in $h_{A+j}[h_3]$. We use the empty partition in degree zero. A product of nonzero highest vectors in the polynomial ring $\operatorname{Sym}(\operatorname{Sym}^3 V)$ is nonzero, and its weight is the componentwise sum. We may take $V$ large enough for all factors. Hence
$$
 P_i(C),\ P_j(C')\quad\Longrightarrow\quad P_{i+j}(C\sqcup C'). \tag{1}
$$
Here $C\sqcup C'$ retains all repetitions.

Write $C=(h_1,\ldots,h_n,1^q)$ where $h_i\ge 2$, and set $b=\sum_i(h_i-2)$. Then $A=2n+b+q$, and $\Lambda_j(C)$ is a partition precisely when $q\le b+3j$. For $j=1$ and $n=0$ we have $0\le q\le 3$. The cases $q=0,1,3$ give $(3),(4,2),(6,6)$, respectively. The first is immediate and the last two are $L_2(\varnothing),L_4(\varnothing)$ of the companion note. The remaining case $(5,4)$ has multiplicity zero. In rank two this multiplicity is the difference of the weight counts at $(5,4)$ and $(6,3)$. The sorted triples from $\{0,1,2,3\}$ summing to four are $(0,1,3),(0,2,2),(1,1,2)$, and those summing to three are $(0,0,3),(0,1,2),(1,1,1)$.

We use two further conclusions of the companion note.

* $P_1(h,1^{h+1})$ holds for every $h\ge 2$. Its label $(2h+4,2h+4,2^{h-1})$ is $L_4(\{h-1\})$.
* $P_0(h,k,1^{h+k-4})$ holds for $h,k\in\{2,3\}$. Its label is $L_0(\{h-1,k-1\})$, constructed in Section 4 of that note.

## 2. Operators and binary evaluations

Use the companion note's conventions. For the first $d$ basis vectors let $V_d=\langle e_1,\ldots,e_d\rangle$ and $\Delta_d=\det(g|_{V_d})$ for invertible upper triangular $g$. A nonzero vector with character $\prod\Delta_i^{a_i}$ has highest weight with $j$th part $\sum_{i\ge j}a_i$. For $c(u,v,w)=uvw\in\operatorname{Sym}^3 V$ let
$$
\begin{aligned}
 F_d(x)&=c(x,x,x),& M_d(x)&=(c(e_i,e_j,x))_{i,j\le d},&
 b_d(w)&=(c(e_i,w,w))_{i\le d},\\
 D_d(x)&=\det M_d(x),&
 R_d(w,z,x)&=b_d(w)^t\operatorname{adj}(M_d(x))b_d(z),&
 Q_d(w,x)&=R_d(w,w,x).
\end{aligned}
$$
The polynomial $R_d$ is minus the determinant of $M_d$ bordered by the column $b_d(z)$, the row $b_d(w)^t$ and a zero corner. This proves the same transformation rule as for $D_d,Q_d$ by congruence. Acting on coefficients substitutes $g$ on the auxiliary variables and multiplies by $\Delta_d^2$. The degrees in $\operatorname{Sym}(\operatorname{Sym}^3 V)$ of $D_d,R_d$ are $d,d+1$ respectively, and their auxiliary degrees are $d$ and $(2,2,d-1)$.

On binary variables put $F=F_2$, $B=\det(\partial_i\partial_j F)/36$ and $J=(\partial_1F\partial_2 B-\partial_2 F\partial_1 B)/3$. Their coefficient degrees are $1,2,3$, their binary orders are $3,2,3$, and their determinant characters are $1,\Delta_2^2,\Delta_2^3$. Write
$$
 \Omega_{x^{(1)}\cdots x^{(p)}}=
 \det\left(\partial/\partial x_i^{(j)}\right)_{1\le i,j\le p}.
$$
Each application contributes $\Delta_p$ by the chain rule. **In every expression, after all differentiations, set every remaining variable to $e_1$.** Thus each remaining order contributes that power of $\Delta_1$.

For binary evaluations we specialize the cubic in $d$ coordinates to
$$
 z_1^3+z_2^3+3\sum_{i=3}^d z_i^2 A_i(z_1,z_2),\qquad K=\prod_{i=3}^d A_i,
$$
where each $A_i$ is linear. On the binary plane this gives
$$
 F=x_1^3+x_2^3,\quad B=x_1x_2,\quad J=x_1^3-x_2^3,\quad
 D_d=x_1x_2K,\quad Q_d=(w_1^4x_2+w_2^4x_1)K. \tag{2}
$$
In particular any degree-$d$ monomial divisible by $x_1x_2$ is available for $D_d$. For nonnegative integers $p,t$, the binary contraction gives
$$
 \left.\Omega_{xy}^{2t}
 (x_1^{p+t}x_2^t y_1^t y_2^t)\right|_{e_1}
 =(-1)^t(2t)!\frac{(p+t)!\,t!}{p!}. \tag{3}
$$
Indeed the only surviving summand of the binomial expansion of $(\partial_{x_1}\partial_{y_2}-\partial_{x_2}\partial_{y_1})^{2t}$ uses exactly $t$ copies of each operator.

## 3. One column of height $h\ge 2$ and $r$ columns of height one

Set $d=h+1$. The desired character and degree for $P_j(h,1^r)$ are
$$
 \Delta_d^2\Delta_2^{2r}\Delta_1^{h-r+3j-2},
 \qquad h+r+j. \tag{4}
$$

### Type $j=0$ for $2\le r\le h-2$

Put $p=h-r-2\ge0$.

For odd $r=2t+3$, put $l=t+3$ and take
$$
 \Omega_{xy}^{2l}\big(D_d(x)F(y)^2 B(y)^t\big).
$$
The degree is $d+2+2t=h+r$, the extra $\Delta_2$ exponent is $2l+2t=2r$, and the remaining order is $d-2l=p$. Choose $D_d=x_1^{p+l}x_2^l$ in (2). Only the middle term $2y_1^l y_2^l$ of $F^2B^t$ can leave no $x_2$ after evaluation. The value is twice (3) with $t$ replaced by $l$.

For even $r=2t+2$, take
$$
 \Omega_{xy}^{2t}\Omega_{wx}^{4}\big(Q_d(w,x) B(y)^t\big).
$$
The degree is $d+1+2t=h+r$, the extra $\Delta_2$ exponent is $4+4t=2r$, and the remaining order in $x$ is $h-4-2t=p$. Choose $K=x_1^{p+t}x_2^{t+3}$ of degree $d-2$. The first four contractions on $Q_d$ give
$$
 4!\left(\partial_{x_2}^4(x_2K)+\partial_{x_1}^4(x_1K)\right).
$$
The first summand inside the parentheses is $(t+4)!\,x_1^{p+t}x_2^t/t!$. The second is zero or retains $x_2^{t+3}$, of which only $t$ powers can be removed in the final contraction against $B^t$. By (3) the value is
$$
 4!(-1)^t(t+4)!(2t)!\frac{(p+t)!}{p!}\ne0.
$$

### Type $j=1$ for $0\le r\le h+1$

The boundary $r=h+1$ is in Section 1. At $r=0$ use $D_d(e_1)$, which takes value one on $F_d(s,u)=s^3+3s\sum_{i=1}^h u_i^2$ since $M_d(e_1)=I_d$.

For $r=2t>0$ and $r\le h$, take
$$
 \Omega_{xy}^{2t}\big(D_d(x)B(y)^t\big).
$$
The degree is $d+2t=h+r+1$, the $\Delta_2$ exponent is $4t=2r$, and the remaining order is $p=d-2t=h-r+1$. Take $D_d=x_1^{p+t}x_2^t$ in (2) and apply (3).

For $r=2t+1\le h$, put $p=h-r$ and take
$$
 \Omega_{xy}^{2t+2}\big(D_d(x)F(y)B(y)^t\big).
$$
The degree is $d+1+2t=h+r+1$, the $\Delta_2$ exponent is $4t+2=2r$, and the remaining orders are $p$ in $x$ and one in $y$. Choose $D_d=x_1^{p+t}x_2^{t+2}$, possible since $p+t=h-t-1\ge1$. The term $y_1^{t+3}y_2^t$ contributes through $t+2$ derivatives in $x_2$ and $t$ in $x_1$. The other term has too many powers of $y_2$. The result is
$$
 (-1)^{t+2}(2t+2)!\frac{(p+t)!\,(t+3)!}{p!}\ne0.
$$
This finishes (4) in all required cases.

## 4. Two columns of arbitrary heights $h\ge k\ge2$

We prove $P_0(h,k)$. The label is $(h+k,4^k,2^{h-k})$. Put $d=h+1$, let all auxiliary variables belong to $V_{k+1}$, and use
$$
 \Omega_{wzx y_1\cdots y_{k-2}}^{2}
 \left(R_d(w,z,x)\prod_{i=1}^{k-2} F_{k+1}(y_i)\right). \tag{5}
$$
At $k=2$ the product is empty. This has degree $(d+1)+(k-2)=h+k$. The two determinants of derivatives exhaust $w,z$, leave $x$ of order $h-2$ and leave every $y_i$ of order one. Thus the character is $\Delta_d^2\Delta_{k+1}^2\Delta_1^{h+k-4}$, as required.

Specialize to
$$
 F_d(s,u)=s^3+3s\,u\cdot u
$$
using the bilinear dot product. In this section number the first axis by $0$ and the transverse axes by $1,\ldots,h$. Thus $e_1$ in our original notation means $(1,0)$ here. With $x=(s,u)$, $w=(w_0,v)$, $z=(z_0,r)$, $W=w\cdot w$, $Z=z\cdot z$, direct multiplication gives
$$
 M_d(x)=\begin{pmatrix}s&u^t\\u&sI_h\end{pmatrix},\qquad
 b_d(w)=\binom{W}{2w_0v},\qquad
 \operatorname{adj}M_d(x)=
 \begin{pmatrix}
 s^h&-s^{h-1}u^t\\
 -s^{h-1}u&s^hI_h-s^{h-2}((u\cdot u)I_h-uu^t)
 \end{pmatrix}.
$$
In fact the product of the two square matrices is $(s^{h+1}-s^{h-1}u\cdot u)I_d$, and the scalar is the determinant by expansion or the Schur complement. It follows that
$$
\begin{aligned}
 R_d={}&s^h(WZ+4w_0z_0v\cdot r)\\
 &-2s^{h-1}(Zw_0v\cdot u+Wz_0 r\cdot u)\\
 &-4s^{h-2}w_0z_0((u\cdot u)(v\cdot r)-(v\cdot u)(r\cdot u)). \tag{6}
\end{aligned}
$$

At $(1,0)$ the Hessian of each $F_{k+1}(y_i)$ is $6I$. In the two determinant expansions its assigned coordinate must therefore agree in both copies. For any fixed three coordinates left over for $w,z,x$, the other coordinates can be assigned to the $y_i$ in $(k-2)!$ ways. The signs for positioning the same complementary coordinates in the two determinants cancel. We obtain $6^{k-2}(k-2)!$ times the sum of the squared ternary contractions on all triples among the first $k+1$ coordinates. A triple omitting axis 0 gives zero. Indeed the $w,z$ derivatives then see only $s^h WZ$ in (6), and both $x$ derivatives are transverse.

There are $\binom{k}{2}$ triples containing axis 0. By symmetry take the triple $0,1,2$. To compute a term of (6), write $D_{ai}=(e_a\times e_i)\cdot\partial_x$ using the ordered coordinate axes of this triple, temporarily denoted by $e_0,e_1,e_2$. Expanding the two ternary determinants gives
$$
 \Omega_{wzx}^{2}\big(w_a w_b z_i z_j f(x)\big)
 =2(D_{ai}D_{bj}+D_{aj}D_{bi}) f(x). \tag{7}
$$
The two orderings of each repeated differentiation are included even when indices coincide.

* In the first line of (6) both $x$ derivatives must be along axis 0. The terms $w_1^2z_2^2$ and $w_2^2z_1^2$ each contribute $4h(h-1)$, totaling $8h(h-1)$.
* In the second line take $i\in\{1,2\}$ and let $j$ be the other transverse index. Only $w_0w_i z_j^2$ and its $w,z$ interchange contribute for this $i$. Formula (7) gives $-4\partial_{u_i}\partial_s$ on $-2s^{h-1}u_i$. The four terms total $32(h-1)$.
* In the last line the diagonal terms $w_0w_i z_0z_i$ have coefficient $-4s^{h-2}u_j^2$ for $i\ne j$ in $\{1,2\}$. Formula (7) gives $-2\partial_{u_j}^2$, hence $16$ each. The two off-diagonal terms $w_0w_i z_0z_j$ have coefficient $4s^{h-2}u_i u_j$ and operator $2\partial_{u_i}\partial_{u_j}$, hence $8$ each. The sum is $48$.

Thus each contributing triple gives $8h(h-1)+32(h-1)+48=8(h+1)(h+2)$. The exact value of (5) is
$$
 6^{k-2}(k-2)!\binom{k}{2}\,8(h+1)(h+2)>0. \tag{8}
$$

## 5. Two exceptional constructions used by the induction

For $P_1(2,2,1^2)$ the desired label is $(9,8,4)$. Use the binary expression
$$
 \Omega_{xy}^2\Omega_{xz}\Omega_{yz}
 \big(D_3(x)D_3(y)F(z)\big).
$$
It has degree seven and character $\Delta_3^4\Delta_2^4\Delta_1$ since $z$ has one order left. Take $D_3=x_1x_2^2$ in (2). Evaluating $z$ after its two differentiations leaves $6\partial_{x_2}\partial_{y_2}$ on the two determinants. The remaining pairing is $6\Omega_{xy}^2(4x_1x_2y_1y_2)=-48$.

For $P_1(3,3,1^4)$ the desired label is $(13,12,4,4)$. Use
$$
 \Omega_{xy}^2\Omega_{xz}^2\Omega_{yz}
 \big(D_4(x)D_4(y)J(z)\big).
$$
It has degree eleven and character $\Delta_4^4\Delta_2^8\Delta_1$ since $y$ has one order left. Choose $K=x_2(x_1+x_2)$ in (2), so $D_4=x_1x_2^3+x_1^2x_2^2$. In $J(z)=z_1^3-z_2^3$, the $z_2^3$ term differentiates only $x_1,y_1$ and leaves at least four transverse powers for $\Omega_{xy}^2$, so it gives zero. The $z_1^3$ term gives
$$
 -6\Omega_{xy}^2\big((6x_1x_2+2x_1^2)(3y_1y_2^2+2y_1^2y_2)\big).
$$
At $e_1$ the inner contraction is $-48+24=-24$, giving $144$.

## 6. Assembly

We prove $P_1(C)$ for $n\ge1$ and $0\le q\le b+3$ by induction on $n$. Section 3 proves the case $n=1$.

When $q\le1$, for odd $n$ put all the ones with a single height and apply Section 3 with $j=1$. Pair off the other heights using Section 4. For even $n$ pair off all heights and use $P_1(1^q)$ from Section 1.

Suppose $q\ge2$. If any height $h\ge4$ occurs, remove it together with $r=\min(q,h-2)$ ones. This part satisfies $P_0$ by Section 3. At least one column of height two or more remains. The bound on the remaining ones holds since
$$
 q-r=\max(0,q-(h-2))\le b-(h-2)+3.
$$
Apply induction and (1).

All remaining heights lie in $\{2,3\}$. If $n\ge3$, remove any pair $h,k$ together with $h+k-4\le2$ ones. This part satisfies $P_0$ by Section 1 and the removal decreases both $q$ and $b$ by $h+k-4$. Apply induction to the nonempty list of remaining heights.

Finally let $n=2$ with $h,k\in\{2,3\}$ and $2\le q\le b+3$, where $b=h+k-4\in\{0,1,2\}$. The pair together with $b$ ones satisfies $P_0$ by Section 1. If $q-b\in\{0,1,3\}$, append $P_1(1^{q-b})$. The remaining case is $q=b+2$. At $b=1$ use the bare pair from Section 4 and $P_1(1^3)$. At $b=0,2$ use Section 5. This proves the theorem. $\square$

## 7. Larger leading rows

For the corollary write $\lambda=(A+3j,2\tau)$ with $A=|\tau|$, $j=m-A=(\lambda_1-m)/2\ge1$. Use the notation of Section 1. If $n\ge1$, reduce $j$ by one at a time. When $q\ge3$ remove three ones using $P_1(1^3)$, and otherwise use $P_1(\varnothing)$. While $j\ge2$ before the removal, the new number of ones is at most $b+3(j-1)$ in both cases. The theorem settles the final $j=1$ step.

For $n=0$ we need $0\le q\le3j$. All numbers in this interval other than $3j-1$ are sums of $j$ terms in $\{0,1,3\}$. In fact write $q=3u+v$ with $0\le v<3$, use $u$ threes and $v$ ones, and fill out with zeros. The only obstruction to $u+v\le j$ is $q=3j-1$. Equation (1) gives every asserted positive binary case.

At $q=3j-1$, $m=4j-1$ and $\lambda=(6j-1,6j-2)$. To see the zero directly, the binary weight counts at second coordinate $s$ count partitions of $s$ with at most $m$ parts, each at most three. Their generating function is
$$
 G_{m,3}(z)=\prod_{i=1}^3\frac{1-z^{m+i}}{1-z^i}.
$$
Indeed for the analogous rectangle of width $d$, the product with $i\le d$ satisfies $G_{m,d}=G_{m,d-1}+z^dG_{m-1,d}$ with values one at $m=0$ or $d=0$, exactly the recurrence by the presence of a part $d$. The rank-two Schur multiplicity is the coefficient of $z^{6j-2}$ in $(1-z)G_{m,3}(z)$ by the two-variable Weyl formula. Only the constant and the three single shifts of its numerator can contribute. The constant term in the numerator contributes
$$
 [z^{6j-2}]\frac{1}{(1-z^2)(1-z^3)}=j
$$
by counting the even choices $0,2,\ldots,2j-2$ for the number of threes. The three subtractions total
$$
 [z^{2j-2}]\frac{1+z+z^2}{(1-z^2)(1-z^3)}
 =[z^{2j-2}]\frac{1}{(1-z^2)(1-z)}=j.
$$
Their difference is zero, proving the corollary. $\square$

## 8. Reproducible checks

Run the following from this directory with Python 3.10 or later. The first script uses SymPy. The second uses the standard library. The recorded runs used Python 3.13.5 and SymPy 1.14.0.

```sh
python3 -B vectors.py
python3 -B multiplicities.py
```

[The vector checks](vectors.py) compute the matrices from the chosen cubics using their Hessians and gradients. They verify all new single-height evaluations in Section 3 through $h=10$, the pair construction for $2\le h\le6$ and $2\le k\le\min(h,5)$, and both expressions in Section 5. For the pair they expand the two permutations of derivatives independently on the bordered determinant, without using (6) or the reduction to triples. The [recorded values](vectors.txt) agree with the formulas.

[The multiplicity checks](multiplicities.py) cover every label of the corollary through outer degree 13. There are 839 such labels, including 232 with first part $m+2$. The only zeros in this range are $(5,4),(11,10),(17,16)$. The [recorded counts](multiplicities.txt) also include the small pairs used by the induction. These computations use the Newton and Weyl recurrence explained at the end of the companion note. For the 395 labels of length at most four we also compute the weight counts by expanding
$$
 \prod_{1\le i\le j\le k\le d}(1-tx_ix_jx_k)^{-1}
$$
through degree 13 in $t$. The coefficient of $t^m$ is the cubic plethysm in $d$ variables. Multiplying by the Weyl alternant and taking the coefficient at $\lambda+(d-1,\ldots,0)$ gives the same multiplicities.
