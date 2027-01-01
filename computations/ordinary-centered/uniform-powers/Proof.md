# Transferring a coordinate degree before interpolation

Work in characteristic zero. Write $\lambda=(A,B,\nu)\vdash ab$ and
$$
 \begin{gathered}
  S_b=[s_\lambda]h_a[h_b],\quad T_b=[s_\lambda]h_b[h_a],
        \qquad q=\nu_1,\quad l=\ell(\nu),\\
  D=B+q-2a,\qquad K=B-a-1,\quad N=a-1,\quad E=N-q=K-D .
 \end{gathered}
$$
Use zero for missing parts. As $b$ varies keep $a,B,\nu$ fixed, with zero multiplicity at an illegal label.

**Theorem.** For $b\ge a\ge524289$, a sufficient condition at every height for $T_b\ge S_b$ is
$$
       \boxed{\qquad 2q\le a-1,\qquad
                    17B+18q\le35a-1 .\qquad}                       \tag{1}
$$
In particular this permits $B+q\le2a+\lfloor(a-1)/34\rfloor$ throughout the indicated range of third rows.

**Area criterion.** For $b\ge a\ge4$, assume
$$
       q\ge D\ge2,\qquad E\ge\max(2^{18},9D),\qquad
       \left\lfloor\frac{|\nu|}{N-1}\right\rfloor+3D-3
               \le\min\big(\lfloor9K/10\rfloor,2(N-l-1)\big).       \tag{2}
$$
Then $T_b\ge S_b$. This includes some third rows above the halfway point.

The proof uses an $\mathfrak{sl}_2$ transfer between an extra coordinate and a single old coordinate. It allows the high degrees in the extra coordinate to be read by interpolation on a smaller set of labels. The same set controls the support of the expressions obtained when inverting the interpolation. This is a proposed proof for independent review. The unrestricted ordinary conjecture remains open here.

## 1. The adjacent estimate

Assume (2) and put
$$
     d=\left\lfloor\frac{|\nu|}{N-1}\right\rfloor,\quad
     H=d+3D-3,\quad f=\lfloor K/5\rfloor .
$$
Then $K\ge\max(10D,2^{18})$, $N\ge K$ and $l\le N-1$. Let $V_m$ be the sum-zero representation on $m$ labels, $U_m$ the permutation module, $R_j(m)=\operatorname{Sym}^j V_m^*$ and $P_j(m)=\operatorname{Sym}^j U_m$. We use the support filtration $F_e(m)$ of $S_\nu V_m^*$ by the number of coordinate labels used before centering, and $A_e(m)=F_e(m)/F_{e-1}(m)$. Set
$$
   X=S_\nu V_{N+1}^*/F_E(N+1),\qquad Z=S_\nu V_N^*/F_f(N).
$$
Use the scalar modules $R,L,C_e$ of [the support argument](../retaining-support/Scalar.md), with the formula for $C_e$ extended up to $e=E$. Write $\langle M,Y\rangle_m=\dim(M\otimes Y)^{\mathfrak S_m}$.

The last cost in [equation (4) of the support argument](../retaining-support/Proof.md#1-starting-the-scalar-filtration-at-four) is the dimension of
$$
       \mathcal X=\bigoplus_{\substack{u,v\ge0\\2u+v\le D-1}}
                            (R_v(N)\otimes X)^{\mathfrak S_N},       \tag{3}
$$
where the extra label of $X$ is fixed. We will show that this dimension is at most
$$
                   (K+1)\langle U_N\otimes P_H(N), Z\rangle_N .     \tag{4}
$$

Here are the details showing why this suffices for
$$
          T_{a+1}\ge S_a+I_N(K,\nu),\qquad
          I_N(K,\nu)=\langle R_K(N),S_\nu V_N^*\rangle_N .         \tag{5}
$$

* The two inequalities of the cited equation (4) still hold for $q>2D$. Their proof needs $q\ge2$, $K\ge10D$ and $N=K+q-D\ge0.9K$. Indeed $a^2-2B-|\nu|\ge a(E-1)+2q-2K-2>0$, and the string and outside counts use only $N\ge0.9K$ and $E=K-D$. The bound $l\le K-3D$ in that draft enters only at its interpolation step, which we replace.
* At $1\le e\le f$, the scalar comparison of [Sections 1–5](../retaining-support/Scalar.md) applies separately at each support, after combining the column deficit with its companions there. That proof uses $q\ge2$, $e+q\le N$, $e+c\le N$ for $c\le e$, and $N\ge K-D$ in the estimate on first-row errors. The larger $q$ leaves all these inequalities valid. The smaller cutoff here is allowed because the pairing is within a single support.
* For $f<e\le E$, [deletion](../retaining-support/Deletion.md) bounds the pairing of $C_e$ with $A_e(N+1)$ by that of $A_e(N)$ with a sum of $(\mathbf1\oplus U_N)\otimes P_j(N)$ in distinct degrees $j=K-2u-e-1$ from $0$ to $\lfloor9K/10\rfloor$. A second such sum pays for $L$ in degrees $D-2-2u$. On the quotient above $E$ only $L$ is required. Thus the [matching lemma](Matching.md) allows the additional cost (4) on all of $Z$, from the supply $R\simeq P_{K-1}(N)$ paired with that space.

Summing these estimates gives (5) from the two inequalities cited above.

## 2. Retaining a low coordinate degree

Put $W=V_N^*$ and split $V_{N+1}^*=W\oplus\mathbb C w$, with $w$ the extra coordinate. Here $W$ is the old centered space, spanned by the centered coordinates $e_i$ of the $N$ old labels. In $V_{N+1}^*$ the covector $e_i$ is represented by the $i$-th raw coordinate plus $w/N$. Use the permutation metric and induced unitary tensor metric throughout. Lift $X$ by the orthogonal complement of $F_E(N+1)$. This is an equivariant section.

Decompose the transverse tensor by the degree $r$ of $w$. For one old label $i$ use the orthogonal splitting $W=\mathbb C e_i\oplus e_i^\perp$, and let $\beta$ be the degree of $e_i$ relative to this splitting. Keep only $\beta\le d$.

These retained degrees at one fixed $i$ detect the invariant inputs. If they vanish they vanish for every $i$. Let $A_i$ be the orthogonal projection onto $\mathbb C e_i$ inside $W$, extended by zero on $w$. Then
$$
                       \sum_i A_i=\frac N{N-1}\operatorname{id}_W
$$
on $W$, since the centered coordinates have norm squared $(N-1)/N$ and sum of outer products equal to the identity. On the Schur module the infinitesimal actions are self-adjoint and count the respective degrees $\beta$. At fixed $r$ their sum is $N(|\nu|-r)/(N-1)$ times the identity. The scalar factor is left untouched. If all retained degrees vanish, the expectation of the sum is at least $N(d+1)$ times the squared norm. This is impossible for a nonzero tensor by the choice of $d$.

Keep the label $i$ fixed and $\beta$ as an external index. On the part of degrees $(r,\beta)$ apply the derivation sending $w$ to $e_i$ and killing $W$, to power $(r-d)_+$. This is injective on that weight space. If $r>d$ the two-line $\mathfrak{sl}_2$ strings contain the current weight $r-\beta$ for this transfer and $r-d\le r-\beta$, giving injectivity. For $r\le d$ the map is the identity. The new degrees are
$$
                         r'=\min(r,d),\qquad
                         \beta'=\beta+(r-d)_+ .
$$
At fixed $\beta$ these degrees recover $r$. Hence we may sum over $r$ without losing information. The map commutes with the subgroup fixing $i$.

## 3. Cubic interpolation on a subset of labels

Let $p=l+1+\lceil H/2\rceil$. By (2), $p\le N$. If $l\le f$, we also have
$$
                    p+f+1\le 2f+2+\lceil H/2\rceil\le E,            \tag{6}
$$
since $2f\le0.4K$, $H\le0.9K$ and $E\ge0.9K$. In this case $p<N$.

We use this interpolation fact. Suppose $p$ vectors in a space of dimension $l+2$ have every $l+2$ independent. A polynomial of degree at most $H$ on that space is determined by its values at combinations of these vectors whose coefficients range independently over the cube roots of prescribed nonzero numbers. Indeed, pull the polynomial back to the coefficient variables. If it vanishes on the grid, its reduction modulo the cube equations is zero by ordinary interpolation. At the original top degree $j>0$ this kills every coefficient having all individual degrees at most two, since any actual reduction lowers degree. Thus the symmetric polarization of the top form vanishes on all lists of $j$ column vectors with each index used at most twice. Fix $j-1$ such indices. At most $\lfloor(j-1)/2\rfloor$ are used twice. The remaining vectors span since
$$
                     p-\lfloor(j-1)/2\rfloor\ge l+2.
$$
This gives vanishing in the last argument without restriction, and repeating gives the result in every argument. A constant is immediate. The same proof works after adjoining rational functions as coefficients or tensoring by a vector space.

For fixed $\beta$ write $P_{\beta,u,v,r'}$ for the transferred inputs grouped by $u,v,r'$. The part $r'=d$ includes the sum over original degrees $r\ge d$. Let $y$ be $N$ scalar variables, $\pi$ the projection onto the old centered representation, and put
$$
                  t=\sum_i y_i,\qquad s=\sum_i y_i^4 .
$$
Use the following map into $(P_H(N)\otimes S_\nu W)^{\mathfrak S_{N-1}}$ and then take the quotient by $F_f(N)$. The map is
$$
       \sum_{u,v,r'}s^u t^{H-4u-3v-r'}\,
           P_{\beta,u,v,r'}\big(\pi(y^3),\ w\mapsto\pi y\big).     \tag{7}
$$
All powers on vectors are componentwise. The exponent of $t$ is nonnegative as $4u+3v\le3(D-1)$.

Realize the Schur factor by products of initial minors on $l$ rows. Write $X_0$ for the matrix of these rows on $W$, viewed as $l$ rows of length $N$ of sum zero, and $z$ for the column of their values on $w$. Thus substituting for $w$ means putting $z=X_0 y$.

Fix any set $I$ of $p$ labels containing $i$ and put $y=0$ outside $I$. Fix generic $c_j=y_j^3\ne0$ on $I$, writing $c=0$ elsewhere. For these fixed values, (7) on the grid uses the $l+2$ linear forms
$$
                     X_0 y,\qquad \sum y_j,\qquad\sum c_j y_j .
$$
Any $l+2$ of their coefficient columns in $I$ are independent for generic $X_0$. The entries of $X_0$ on any such subset are freely assignable by compensating on an unused coordinate, since $l+2<p\le N$ by $H\ge3$. The last two forms are independent on each such subset when the $c_j$ are distinct, so the other rows can complete them simultaneously on all these finitely many subsets.

The interpolation recovers the polynomial in $z,t,s$ of degree at most $H$ obtained by evaluating the scalar factor of $P_{\beta,u,v,r'}$ at $\pi c$ and leaving $z$ free. In particular the degree in $z$ gives $r'$, and the exponents of $s$ and $t$ then give $u,v$. The interpolation matrix uses only $c$ and the entries of $X_0$ at labels of $I$. Its inverse on the image may be chosen over the field of rational functions in those entries of $X_0$ alone, with the grid constants fixed.

## 4. Passing through the transverse quotient

Suppose (7) vanishes after projection to $Z$. If $l>f$ then $F_f(N)=0$, so the recovered evaluations in Section 3 vanish identically. We give the additional argument when $l\le f$.

Use the splitting of $W$ into the span $W_I$ of the coordinates indexed by $I$ and the centered representation $W_O$ of the complementary labels $O$. Thus the polynomial variables on $I$ in $X_0$ are independent of the centered variables on $O$. A coordinate of an outside label is its centered coordinate on $O$ minus the sum of the coordinates on $I$ divided by $|O|$. Write $\mathcal F_f(O)$ for the span of all row polynomials in centered $O$ coordinates using at most $f$ distinct labels before imposing their sum relations. There is no degree restriction in this definition.

Every polynomial in the flag realization of $F_f(N)$ lies in
$$
                           \mathbb C[X_I]\otimes\mathcal F_f(O),     \tag{8}
$$
where $X_I$ denotes the entries of $X_0$ on $I$. For each grid value, (7) is in this space by assumption. Invert the interpolation over $\mathbb C(X_I)$ as in Section 3. Each coefficient of the recovered polynomial in $z,t,s$ lies in $\mathbb C(X_I)\otimes\mathcal F_f(O)$. Since these coefficients are themselves polynomials, they lie in (8). Indeed reduce modulo $\mathcal F_f(O)$ in the outside polynomial vector space. A polynomial over this quotient vector space vanishes if it vanishes after extension to the rational function field.

It follows that every $P_{\beta,u,v,r'}(\pi c)$ has a representative on at most $p+f+1$ labels, using $I$, the extra label of $w$, and at most $f$ outside labels. To see this, lift the centered outside coordinates using those same labels and $I$, then lift $W$ to $V_{N+1}^*$ by adding $w/N$ to the old coordinates. The variable $z$ also uses only $w$. The flag representation is faithful. Applying the row highest projection if necessary preserves the indicated support spaces because each is defined by the row variables on its own span of site coordinates.

Recover the individual original $r$-components using the two-line weight projections and the inverse of the transfer in Section 2. They preserve the same support bound with $I$ and the extra label allowed. Indeed all the spans involved contain $w,e_i$ and are invariant under the two-line group acting on those directions and fixing $e_i^\perp$ inside $W$. For an explicit inverse, with transfer $L$ on its specified weight space, use $(L^*L)^{-1}L^*$. The inverse on that weight space is a polynomial in the invertible endomorphism $L^*L$, and all these operations preserve the indicated spans. Therefore every retained original $(r,\beta)$-component evaluated at $\pi c$ is in $F_E(N+1)$ by (6). In the case $l>f$ these components were already zero.

The vectors $c$ supported on sets $I$ as above suffice to test every scalar polynomial of degree $v\le D-1$. In fact $p\ge D+1$, and any at most $v$ labels together with $i$ fit in such a set. Each scalar monomial on the full permutation space has at most $v$ labels, so a polynomial vanishing on all these coordinate subspaces vanishes identically. Apply this to the pullback along the surjective $\pi$, after projecting the transverse coefficient modulo $F_E(N+1)$. We conclude that each retained orthogonal weight projection of the original input lies in $R_v(N)\otimes F_E(N+1)$.

But the original lift was taken perpendicular to this space. The inner product of the original tensor with an orthogonal projection of itself is the squared norm of that projection. Thus all retained projections vanish. Section 2 now gives vanishing of the input. This proves that the sum of (7) over the external index $\beta$ in distinct copies is injective into $Z$ after including scalar factors. There are $d+1\le K+1$ copies. Frobenius reciprocity gives precisely the payment by (4), proving (5).

## 5. All gaps and heights

Assume (2). For $i=a+1+j\le B$ take $j\ge0$ and replace $B,K,D$ by $B'=B-j$, $K'=K-j$, $D'=D-j$. If $D'\le1$ then $K'+q\le a$ and [the earlier first-difference theorem](../last-power/Proof.md) applies. Otherwise $N,E,l,d$ stay fixed, $q\ge D'$, $E\ge 9D'$ and $H'=H-3j$ still satisfies both upper bounds in (2) with $K'$ in place of $K$. Hence (5) applies at this adjacent tail. By [positive-site propagation](../growing-row-sum/Proof.md#4-propagating-the-difference), multiplication by $j$ copies of the first linear bracket gives
$$
          T_i-T_{i-1}\ge I_N(K',\nu)\ge S_i-S_{i-1}.
$$
The first-gap check follows from $2B'+|\nu|\le a^2$ at the adjacent comparison and $a\ge2$ at each further step. For $i>B$ the source stays constant and the target is nondecreasing. This proves (2) by summing from equality at the diagonal.

Finally assume (1), equivalently $q\le E$ and $17D\le E$. Then $E\ge 2^{18}$. We can take $D\ge3$ and $q\ge2$ by [the two powers](../double-power/Proof.md) and [the column comparison](../polarized-quotient/Comparison.md#5-endpoints). If $q<D$, the [earlier support theorem](../retaining-support/Proof.md) applies since $K=E+D\ge18D$. For $q\ge D$, the source vanishes at $l>N-1$. If $2l>K+2q$, then
$$
                B+q+\nu_2\le 2a+D+q\le a+2l
$$
and the [sum of three rows](../three-row-sum/Proof.md) proves the result. Thus assume $l\le K/2+q$.

We have $K\le18E/17$. By monotonicity in $q$ at fixed $E$,
$$
       \frac{|\nu|}{N-1}\le\frac{q(9E/17+q)}{E+q-1}
            \le\frac{26E^2}{17(2E-1)}<\frac{13E}{17}+1.
$$
On the other hand,
$$
 \begin{aligned}
     2(N-l-1)-3D+3 &\ge E-4D+1\ge13E/17+1,\\
     \lfloor9K/10\rfloor-3D+3
                        &\ge0.9E-2.1D+2\ge13E/17+1 .
 \end{aligned}
$$
This gives (2) and proves (1). $\square$

## 6. A consequence at smaller third rows

For use in combining the argument with a different construction, suppose $b\ge a\ge4$ and
$$
               E\ge\max(2^{18},9D),\qquad 3q\le2K.                 \tag{9}
$$
Then $T_b\ge S_b$ at every height. The earlier support theorem covers $2\le q<D$ since $K\ge10D$ and $K-D=E\ge2^{18}$. With the other reductions of Section 5 the only remaining case has $q\ge D\ge3$ and $l\le K/2+q$. Here $K\ge10D$ and $N\ge 0.9K+q$. Hence
$$
 \frac{|\nu|}{N-1}\le\frac{q(K/2+q)}{0.9K+q-1}
   \le\frac{(2/3)(7/6)K^2}{(9/10+2/3)K-1}
   <\frac{70K}{141}+1 .
$$
The middle inequality uses monotonicity in $q$. In particular $H<0.8K-2$ while $2(N-l-1)\ge K-2D-2\ge0.8K-2$. This gives (2).
