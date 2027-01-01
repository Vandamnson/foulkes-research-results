# A sharp obstruction in direction $(3,2)$

Use the notation of [Flags](Proof.md). Fix $a=5$. For every even $n\ge8$ let
$$
 b=n+3,\qquad B=\frac{5b-9}{2},\qquad
 \nu=(2),\qquad \lambda=(B+7,B,2).
$$
The second transvectant applies in both orientations from $(b-1,B-2)$ to $(b,B)$, with gaps $6$ and $7$. Nevertheless
$$
 \boxed{\qquad G_2(b,B)-G_2(b-1,B-2)
       =-\frac{n^2-34+18(-1)^{n/2}+16\,{\bf1}_{6\mid n}}{48}<0.\qquad}         \tag{1}
$$
This misses the first gap bound $M_3-1=8$ of Flags by exactly one. The other gap and width bounds hold. In these two individual $G_2$ terms the first-difference spaces admit the one-step operator from [the binary raising operators](../centered-raising/Proof.md) since each output gap is at least $a-1$. The calculation shows that the simultaneous two-box injections on highest vectors cannot simply be used to claim monotonicity on the differences of those primitive spaces.

## 1. Straightening at one shifted label

Use a hat on a multiplicity or difference if Weyl extraction is performed without discarding illegal labels. For either ring $X$, all labels in $F_3^X$ have first gap at least $-1$ except for the full subset. Indeed the first gaps for subsets of size two are $-1,1,3$, and for the full subset the gap is $-2$. Its shifted label is $(B-5,B-3,2)$ and its Weyl value is minus the multiplicity at $(B-4,B-4,2)$ of order $b-3=n$. The sign of the full subset is negative. Thus
$$
               \widehat F_3^X=F_3^X+P_X(n,B-4).
$$
Both Weyl values on the left are zero. For the target, removing the pure binary degrees $0,1,2$ gives the Weyl character of $T/(Q_0,Q_1,Q_2)$. At transverse degree two the lowest possible scalar exponent is at least $3(b-2)$. Using a transverse letter from the Weyl multiplier costs at worst one negative power and requires one more pure binary generator. Here $B<3(b-2)$.

For the source use the formal high-site expansion in Section 2 of Flags, which computes the hatted expression before any dominance test. All terms with fewer than three excluded factors cancel. A term with $r\ge3$ excluded factors and subset size $s$ has total degree in the last two letters at least $r(b-s+1)$ before the positive degree shifts. If $d$ is the sum of the subset, the needed total degree is $B-d+2$. The smallest value of $r(b-s+1)+d$ over these choices is $3b-3$, and $B+2<3b-3$. The transverse width condition allowing the expansion holds throughout. This proves
$$
 G_3(b,B)=-G_0(n,B-4).
$$

## 2. The balanced coefficient

For integers $m,d\ge2$, write $(q)_m=\prod_{i=1}^m(1-q^i)$,
$[d]_q=(1-q^d)/(1-q)$ and
$$
                   C(m,d)=\frac{(q)_{m+d}}{(q)_m(q)_d}.
$$
In $h_m[h_d(1,q,Y)]$ with a single transverse letter $Y$ the first three coefficients in $Y$ are
$$
  C(m,d),\quad [d]_q C(m-1,d),\quad
  [d-1]_q C(m-1,d)+C(2,d-1)C(m-2,d).
$$
This follows by choosing the locations of the transverse letters and enumerating binary monomials by partitions in rectangles. The first two expressions are symmetric in $m,d$, so in the difference between $(m,d)$ and $(d,m)$ the Weyl multiplier $(1-q)(1-Y)(1-Y/q)$ contributes only the factor $1-q$ on the third expression. Subtracting the two orientations gives
$$
             q^d(1-q^{m-d})\,
              \frac{(q)_{m+d-2}}{(q)_{m-2}(q)_{d-2}(1-q^d)(1-q^m)} .
$$
At $m=n,\ d=5$, the desired coefficient at $B-4=(5n-2)/2$ is therefore
$$
  G_0(n,B-4)
     =[q^{5n/2-6}]
       \frac{\prod_{\delta\in D}(1-q^{n+\delta})}
             {(1-q)(1-q^2)(1-q^3)(1-q^5)},\qquad
          D=\{-5,-1,1,2,3\}.                                        \tag{2}
$$

For completeness let $u=n/2$ and let $f(k)$ be the coefficient at $q^k$ of the reciprocal denominator, zero for $k<0$. No triple in the numerator contributes to (2). Thus the answer is
$$
  Lf=f(5u-6)-\sum_{\delta\in D}f(3u-6-\delta)
       +\sum_{\delta<\epsilon\in D} f(u-6-\delta-\epsilon).
$$
Write $[v_0,\ldots,v_{m-1}](k)=v_{k\bmod m}$. Partial fractions give
$$
 \begin{aligned}
 f(k)&=P(k)+[1,-1](k)/16+[1,-1,0](k)/9+[1,0,0,0,-1](k)/5,\\
 P(k)&=\frac{21}{80}+\frac{77(k+1)}{360}+
             \frac{7(k+1)(k+2)}{120}+\frac{(k+1)(k+2)(k+3)}{180}.
 \end{aligned}
$$
The same expression is zero at $-7\le k<0$ by substitution, covering the smallest index $u-11$. The four contributions after applying $L$ are
$$
 \frac{u^2}{12}-\frac{61}{120},\qquad
 \frac38(-1)^u,\qquad \frac13{\bf1}_{3\mid u},\qquad -\frac15.
$$
These identities follow by summing the quadratic and cubic powers and reducing the periodic lists modulo $2,3,5$, respectively. Combining them proves (1), since $n^2\ge64$ while the largest subtracted constant is $52$. $\square$

This obstruction concerns an iterated difference. The ordinary difference appearing on the right of (2) is positive.

## 3. The exact kernel across the first-gap boundary

The obstruction can be seen directly on highest vectors and extends to a strip of gaps for all $a\ge5$. Use $Q=Q_0$, $Q_i=x_0^{a-i}y^i$, $J_j=(Q_0,\ldots,Q_{j-1})$ as in [Geometry](Geometry.md). Write $H_X(c,\eta)$ for the highest space of weight $\eta$ in $X_c$, and use the quotient
$$
 \mathcal P_X(c,\eta)=H_X(c,\eta)/
    \big(QH_X(c-1,\eta-(a,0))+L_1H_X(c-1,\eta-(a-1,1))\big).
$$
Subtracting a pair leaves all further coordinates unchanged. Its dimension is $F_2^X$ when the output gap is at least $a-1$. Indeed $Q_1$ is regular modulo $Q$ in both rings. In $S$ the quotient by $Q$ embeds by setting the first site's $x_1$ equal to zero, since the symmetric kernel is divisible by all the $x_i$. Modulo $Q$ the operator $L_1$ is a nonzero multiple of multiplication by $Q_1$ at the indicated predecessor gap, and its kernel on highest images modulo $Q$ is zero.

Suppose $b\ge3$, $b\ge\nu_1+2$ and
$$
 2a-3\le m\le 3a-8,\qquad r=3a-8-m,\qquad B-4-r\ge\nu_1 .
$$
Let
$$
 \lambda'=(A-a+2,B-2,\nu),\qquad
 \gamma=(B-4,B-4-r,\nu).
$$
Then for both $X=S,T$ there is an exact sequence
$$
 0\longrightarrow H_X(b-3,\gamma)
   \longrightarrow \mathcal P_X(b-1,\lambda')
   \xrightarrow{\ L_2\ }\mathcal P_X(b,\lambda)
   \longrightarrow ((X/J_3)_b^U)_\lambda
   \longrightarrow 0.                                            \tag{3}
$$

To see this, use the Koszul and Lie cohomology calculation of Proposition 1 of Geometry. At $\lambda$ for $J_2$ its hypotheses hold, so $\mathcal P_X(b,\lambda)$ identifies with the actual highest quotient. At $\lambda'$ for $J_2$ and at $\lambda$ for $J_3$, all shifted labels have simple gaps at least $-1$ except the full subset in each case. The common exceptional label is
$$
                (A-3a+3,B-3,\nu).
$$
The first gap there is $-r-2$. Straightening by the simple reflection exchanging the first two shifted coordinates gives exactly $\gamma$, dominant by hypothesis.

Thus the only positive Lie cohomology that can occur among the filtered Koszul terms is in degree one at the full subset. In the total complex this has degree $1-j<0$. As in Geometry, the Koszul homology in positive degrees has no contribution to the selected transverse type. In the spectral sequence taking Lie cohomology first, only the term at Koszul degree zero and Lie degree zero can contribute in total degree zero, and no term occurs in positive total degree. Consequently highest lifting still holds, and the Euler characteristic gives
$$
 \begin{aligned}
 \dim ((X/J_2)_{b-1}^U)_{\lambda'}
       &=F_2^X(b-1,B-2)-\dim H_X(b-3,\gamma),\\
 \dim ((X/J_3)_b^U)_\lambda
       &=F_3^X(b,B)+\dim H_X(b-3,\gamma).
 \end{aligned}                                                     \tag{4}
$$
Multiplication by $Q_2$ on the preceding $J_2$ quotient is injective in this transverse type, by the binary complete intersection argument of Geometry. Modulo $J_2$, $L_2$ acts by a nonzero multiple of this multiplication. It therefore induces the middle arrow in (3). The representations of $\mathcal P_X$ by the actual quotients at the output and by a surjection at the input, together with (4), prove the asserted image and cokernel and give the dimension of its kernel.

Here is the identification of the kernel. Put $\mu=(A-2a+3,B-3,\nu)$. A highest vector of weight $\mu$ in $(X/Q)_{b-2}$ can be multiplied by $Q_1$ to give one of weight $\lambda'$ in $(X/Q)_{b-1}$. This last vector lifts to an honest highest vector since the gap of $\lambda'$ is at least $a+1$. The resulting class in $\mathcal P_X(b-1,\lambda')$ vanishes exactly when the original highest vector of weight $\mu$ lifts, by regularity of $Q_1$ modulo $Q$ and the leading term of $L_1$. All the classes so obtained map to zero in the quotient by $J_2$. The cokernel of lifting at $\mu$ is
$$
             H^1(\mathfrak n,X_{b-3})_{\mu-(a,0)}
                    \simeq H_X(b-3,\gamma)
$$
by the long exact sequence for multiplication by $Q$ and [Kostant's theorem](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/05B04F7EE47628E3EFFD49B04DD152AA/S0010437X0200074Xa.pdf/div-class-title-local-intersection-cohomology-of-baily-borel-compactifications-div.pdf#page=11). Here $\mathfrak n$ is the strictly upper triangular Lie algebra. The label $\mu$ itself is dominant, so the next cohomology group in the sequence is zero. The dimension in (4) now proves that these classes account for the whole kernel. $\square$

For the first missing unit, $r=0$, one can write the injection on the left of (3) without cohomology. With $D$ the first lowering operator, put
$$
                   J=aQ D^2Q-(a-1)(DQ)^2.
$$
It sends a balanced $F$ to the class of $JF$. The polynomial $J$ is highest by direct differentiation. Modulo $Q$ its image is $-(a-1)(DQ)^2$. If a nonzero balanced $F$ gave zero class, regularity modulo $Q$ and the leading term of $L_1$ would force $(DQ)F$ modulo $Q$ to have a highest lift. Applying the first raising operator $E$ to such a lift $(DQ)F+QG$ would give $EG=-aF$. This is impossible because $F$ is highest with binary gap zero and belongs to a trivial $\mathfrak{sl}_2$ summand. These independent classes have the required dimension. In the family of Section 1 both rightmost spaces $((X/J_3)_b^U)_\lambda$ are zero, so the induced $L_2$ is surjective with exactly this kernel.

Finally, the stable and paired slice constructions of Theorem 3 of Geometry still apply in the strip of this section to the genuine quotient by $J_3$. The proof just given supplies highest lifting, and its Euler characteristic is the hatted difference. The stable target computation uses precisely this Weyl value, while the paired construction only uses the slice and the cost bound. Accordingly, whenever either numerical bound in that theorem holds at $j=3$, one obtains
$$
      G_2(b,B)-G_2(b-1,B-2)\ \ge\
             -\big(\dim H_T(b-3,\gamma)-\dim H_S(b-3,\gamma)\big).
$$
The family of Section 1 attains equality.
