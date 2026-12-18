# A finite range for the ordinary Foulkes inequality near two leading rows

Research draft for independent review, 15 December 2026. Characteristic zero. This note gives the argument in one place. The only mixed character input is recalled below with a link to its determinant proof.

## 1. The result

Let $2\le a<b$, $q=b-a$, and let $\lambda$ be a partition of $ab$ into at most $a$ parts, padded by zeros. Write
\[
                  S=[s_\lambda]h_a[h_b],\qquad
                  T=[s_\lambda]h_b[h_a].
\]
Suppose $\lambda_3\ge2$. Let $l$ count the zero rows, and form $\rho$ by subtracting one from each nonzero row below the second and dropping zero differences. Set
\[
 \begin{gathered}
     p=|\rho|,\quad w=\rho_1,\quad R=a-p-l,\qquad
     W=\max(w,2w-3),\\
     J=\lambda_2-1-\binom R2-\sum_i\binom{\rho_i}2 .
 \end{gathered}
\]

**Theorem for review.** Suppose
\[
                           R\ge W,\qquad J\le a-p-1.               \tag{1}
\]
Then $T\ge S$, with equality exactly when $J\le l$. More precisely set
\[
  Q_j=\prod_{i=1}^j(1-t^i),\qquad
  P_\nu=\prod_{x\in\nu}(1-t^{\operatorname{hook}_\nu(x)})^{-1},
  \qquad
  G_{r,d}=\frac{1}{Q_{r+d}Q_{d+q}}-\frac{1}{Q_{r+d+q}Q_d},
\]
where $Q_0=1$ and a reciprocal with a negative index means zero. The quantitative lower bound is
\[
                   T-S\ \ge\ [t^J]\,(1-t)P_{\rho'}G_{p,l}.         \tag{2}
\]
A negative index gives zero. There is no restriction on the growth of the gap. When $\lambda_3\le1$ the [separate binary column identity](../binary-holes/Edge.md) gives equality, including the two-row case by Hermite reciprocity.

As an example take $a=15,b=16$ and $\lambda=(161,60,7,1^{12})$ with the first row determined by area. Then $p=w=6$, $R=W=9$, $J=8$ at the upper endpoint. The lower bound gives $107$ and the full gap is $328$. The full interval in (1) generally requires terms besides the one giving (2).

## 2. A binary expansion

Write $X=(z,z^{-1})$ for binary $SL_2$ letters and $U_j=\operatorname{Sym}^j\mathbb C^2$. Let $P$ be a positive alphabet of length $\ell(\rho)$, and $Y$ a deficit alphabet of length $y$. We use the following two data sets:
\[
       (n,f,y)=(a,b-1,l)\quad\text{or}\quad (b,a-1,l+q)
\]
for $S,T$, respectively. Set $k=\lambda_1-\lambda_2$. In the two cases the required number is the $U_k$ multiplicity in
\[
 \begin{split}
 [s_\rho(P)s_{(1^y)}(Y)]\
    &\prod_{x\in X,i}(1-P_i/x)
       \prod_{x\in X,j}(1-xY_j)\prod_{i,j}(1-P_i Y_j)\\
    &\quad\cdot \bigwedge^n
       \left(\bigoplus_{i,j\ge0}
            U_{f-i+j}\otimes\operatorname{Sym}^i P
                      \otimes\operatorname{Sym}^jY\right).           \tag{3}
 \end{split}
\]
Omit negative binary degrees. To recall why, the polynomial label on $n$ sites, twisted down by the determinant, has rational positive list $(\lambda_1-1,\lambda_2-1,\rho)$ and negative list $(1^y)$. The determinant restricted to permutations contributes the sign. The rational Cauchy identity, proved by clearing the Weyl numerator in [Mixed, Section 1](../mixed-center/Mixed.md), realizes the two auxiliary alphabets using positive and dual site variables with contraction multiplier $\prod(1-V_iY_j)$, $V=X+P$. At site weight $f$ the positive degree is $f$ plus the deficit degree. Sign extraction across sites gives the exterior power in (3). The dimension condition is $2+\ell(\rho)+y\le n$ and holds here. The first product in (3) is the remaining positive Weyl crossing between $X$ and $P$. Total binary degree before specializing is $nf+y-p=\lambda_1+\lambda_2-2$, so the difference $k$ recovers the correct two-row label.

Use $t=z^{-2}$. For a binary character with maximum weight $M$, normalized polynomial means the character divided by $z^M$. The $U_k$ multiplicity is the coefficient of $t^{(M-k)/2}$ after multiplication by $1-t$. This convention works also for signed sums measured from a common reference weight. A Schur factor $\mathbf S_\tau U_j$ has top weight $j|\tau|-2n(\tau)$ with $n(\tau)=\sum_i(i-1)\tau_i$. Its normalized polynomial is
\[
        P_\tau(t)\prod_{(i,h)\in\tau}(1-t^{j+1+h-i}).                \tag{4}
\]
This follows by principal specialization of the Weyl determinant at $1,t,\ldots,t^j$. Equivalently its normalized series in the infinite alphabet $Z=1+t+t^2+\cdots$ is $P_\tau$, counting semistandard tableaux by the sum of entries minus their zero-based row indices, with entries starting at zero.

Call a site colored if $i+j>0$ in (3). Write $E=p+y$, $H=f+1-n+E$. Then $n-E=f+1-H=R$. At most $E$ sites are colored. At $E-v$ colored sites the uncolored factor is
\[
              \bigwedge^{R+v} U_f \simeq \bigwedge^{H-v} U_f
\]
by self-duality and trivial binary determinant. A negative complementary index means zero. At $v=0$ the prefactor in (3) is constant and every colored site uses one letter. Exterior Cauchy gives the binary character
\[
       \bigwedge^H U_f\otimes\mathbf S_{\rho'}U_{f-1}
                                \otimes\operatorname{Sym}^y U_{f+1}.
\]
Both sides have the same maximum
\[
     M=H R+Ef-p+y-2n(\rho')
       =(2(p+l)+q)a-(p+l)^2-2p-2n(\rho').
\]
In particular $(M-k)/2=J$ by the area equation.

## 3. Pairing the two sides

Fix the degrees $i_P,i_Y,d_0$ taken from the three products in (3), in the order displayed, where $d_0$ counts a letter of each kind. In any product contributing to a deficit column, each group of sites or prefactor must contribute a column on $Y$. Conversely multiplying such columns contributes to the total column once by vertical Pieri. No site can use $j\ge2$, since the site contains a symmetric factor on $Y$. Specify the number of sites of every type $(i,0),(i,1)$ for $i\ge1$, and put
\[
          r=\#\{\text{sites with }i\ge1\},\qquad
          u=i_Y+d_0+\#\{\text{sites with }i\ge1,\ j=1\}.
\]
The remaining $y-u$ colored sites are pure deficit sites. Hence $v=p-r+u$. A group of $m$ sites of type $(i,0)$ gives the exterior power of $U_{f-i}\otimes\operatorname{Sym}^i P$, and a group of type $(i,1)$ gives the symmetric power of $U_{f-i+1}\otimes\operatorname{Sym}^i P$, by exterior Cauchy and the column extraction. Decompose each of these at a binary Schur label $\kappa$ of size $m$. The associated small positive characters are independent of $f,y$. Write $\delta$ for the positive label of the $(1,0)$ group, so its binary label is $\delta'$.

At given choices the complementary exterior and pure deficit powers have indices
\[
 \begin{array}{c|cc}
       &H-v&y-u\\ \hline
   S &r+l+q-u&l-u\\
   T &r+l-u&l+q-u.
 \end{array}
\]
When $u\le l$ both exist. Otherwise only the target can occur, with the negative-index convention above. The top binary weight in the prefactor is at most $i_P+i_Y$. Measure its polynomial from this upper bound, keeping its sign. The displacement before that polynomial and after all binary Schur factors are measured from their own maxima is
\[
          vR+\binom v2-i_P-n(\rho')+\sum_\kappa n(\kappa).          \tag{5}
\]
Indeed the uncolored maximum changes from $HR$ to $(H-v)(R+v)$. The colored maximum before Schur corrections, including the prefactor bound, is $(E-v)f-p+y+2i_P$. Formula (5) is half the difference from $M$ after including the corrections. It is identical for the two sides.

To bound (5), use the term $n(\delta')$ in the sum. Every other positive group adds to $\delta$ by horizontal strips of $i$ boxes, since it embeds in a product of the site symmetric powers. Prefactor boxes can be added last. A strip adds at most $iw-i(i+1)/2$ to $n(\rho')=\sum\binom{\rho_i}2$, since its columns are distinct. Each prefactor box adds at most $w-1$. For $i\ge2$ the strip bound is at most $(i-1)W$, using $i\le w$ and $W\ge2w-3$.

Here are the resulting costs **after subtracting $u$** from the displacement. Each item is counted with its multiplicity.
\[
 \begin{array}{c|c|c}
  \text{item}&\text{loss }v\text{ per item}&\text{cost}\\\hline
  i_P &1&R-w\\
  i_Y &1&R-1\\
  d_0 &2&2R-w\\
  (i,0),\ i\ge2&i-1&(i-1)R-iw+i(i+1)/2\\
  (i,1),\ i\ge1&i&iR-iw+i(i+1)/2-1 .
 \end{array}                                                       \tag{6}
\]
Thus (5) is at least $u+\binom v2$ plus the sum of costs. All costs are nonnegative.

We may now work through degree $a-p-1=R+l-1$. The numerator factors of a positive group in (4) cannot intervene, since $m\le p-i+1$ gives first possible degree $f-i+j+2-\ell(\kappa)\ge a-p$. The pure deficit numerator begins at $f+2$. The complementary exterior numerator is $\prod_{j=1}^{H-v}(1-t^{R+v+j})$, identical on the two sides through degree $a$ since the first extra source factor starts at $a+1$. The difference of the corresponding denominator products is exactly $G_{r,l-u}$. It starts no earlier than $l-u+1$ by reciprocal expansion if $u\le l$, and this bound is automatic otherwise. Consequently the difference at these data starts at least in degree
\[
                         l+1+\binom v2+\sum\text{costs}.            \tag{7}
\]
The common complementary numerator can be replaced by one, since its nonconstant terms cost at least $R+v+1$ more. These conclusions apply also to a target-only term using (5) and $u\ge l+1$. This proves the reductions without assuming a termwise sign for the whole expansion.

## 4. Locating the possible negative terms

For $d\ge0$ there is a telescoping formula
\[
       G_{r,d}=\sum_{j=0}^{\min(r,q)-1}
       \frac{t^{d+1+j}(1-t^{r+q-1-2j})}{Q_{d+1+j}Q_{d+r+q-j}} .     \tag{8}
\]
Indeed move from the pair $(d,d+r+q)$ to the sorted pair $(d+r,d+q)$ one unit at a time, increasing the smaller index and decreasing the larger. The formula holds also at $d=-1,r\ge1$ by starting from a zero reciprocal, with first step $1/Q_{r+q-2}$. At $d\ge0$ multiplication by $1-t$ leaves nonnegative coefficients by cancelling the two numerator factors against the two denominators. The case $v=0$ therefore gives precisely the nonnegative lower bound in (2). It is positive in every degree at least $l+1$, since $p,q>0$ and $P_{\rho'}$ contains a factor $1/(1-t)$.

For $v\ge1$, the cost in (7) including $\binom v2$ must be at most $R-2$. This excludes $i_Y,d_0$ and every $(i,1)$ with $i\ge2$, each of which costs at least $R-1$. The only remaining possible negative sign comes from $i_P$. Call a positive crossing unit or a site $(1,1)$ a mark. Both have cost $R-w$. With no mark left there is no prefactor and the difference contains $(1-t)G_{r,l}$ times genuine nonnegative factors. We first treat two marks, then one mark, in the second case reserving some of these unmarked terms for the proof at $l=0$.

With at least two marks,
\[
                     2(R-w)+\binom v2\le R-2.
\]
Since $R\ge2w-3$, this forces $v=2$, $R=2w-3$, $w\ge3$. The only possible degree is the endpoint $R+l-1$. All other sites with small positive letters are singletons. To reach the upper bound on $n(\rho')-n(\delta')$, both boxes added to $\delta$ must be in column $w$. If this is possible the pair is vertical and $\delta$ is unique, with $p\ge2w$. At two crossing units the highest binary weight of the exterior prefactor selects $\bigwedge^2 P$, so the vertical pair occurs once with positive sign. At one crossing and one $(1,1)$ site the selected character is $P\otimes P$, giving the same pair once with negative sign. Two $(1,1)$ sites have top character $\operatorname{Sym}^2 P$ and give no vertical pair. The two surviving denominator differences $G_{p-2,l}$ and $G_{p-1,l-1}$ start with coefficient one in degrees $l+1,l$ respectively, including $l=0$ by (8). Their displacements in (5) differ by one in the opposite direction. Hence the two contributions cancel at the only relevant degree.

For one mark fix all unmarked site groups. If they contain $r$ sites with positive colors, the two possible choices of the mark give the same additional small factor $P$. The crossing contributes $-(1+t)$ and the site contributes $1/(1-t)$ at one degree higher displacement. Thus after multiplying by the binary Weyl factor, and with the common displacement taken from the crossing term, the bracket to compare is
\[
                          tG_{r+1,l-1}-(1-t^2)G_{r,l}.            \tag{9}
\]
The omitted factors are common and nonnegative.

## 5. Two reciprocal inequalities

The following bounds are coefficientwise:
\[
 \begin{array}{ll}
     tG_{r+1,l-1}\ge(1-t^2)G_{r,l},&l\ge1,\\
     tG_{r+1,l-1}\ge(1-t)G_{r,l},&l\ge0 .
 \end{array}                                                       \tag{10}
\]
Apply (8) to the two series. At a common step $j$ put $i=l+1+j$, $s=l+r+q-j$ and $L=r+q-1-2j$, so $L\ge1$ and $s\ge L+1$. Over $Q_i Q_s$ extract the common $t^{l+1+j}$. With $h=2$ or $1$ respectively, the numerator difference is
\[
     (1-t^i)(1-t^{L+1})-(1-t^h)(1-t^L)
             =(t^h-t^i)(1-t^{L+1})+(1-t^h)t^L(1-t).
\]
Since $i\ge h$, the first term vanishes or cancels factors of degrees $i-h,L+1$ in the respective denominator products. In the second term cancel degrees $h,1$. Any unpaired step of the first series is also nonnegative. This proves (10). Its first line settles (9) for $l\ge1$. The second line will reduce the full-height case to one more comparison.

## 6. A shift for full-height partitions

Suppose $l=0$. A configuration with one mark cannot also contain a site $(i,0)$ with $i\ge3$. Its cost is increasing for $i\ge3$ and even at three the combined cost with the mark is $3R-4w+6\ge R$. Hence the remaining positive groups consist of $h$ ordinary pairs of type $(2,0)$ and $m$ singletons. We have
\[
                  p=m+2h+1,\qquad v=h+1,\qquad r=m+h .
\]
Let
\[
 B_h=\bigwedge^h(\operatorname{Sym}^2 P\otimes Z),\quad
 A_m=\bigwedge^m(P\otimes Z),\quad F_r=(1-t)G_{r,0},\qquad
                       L_0=vR+\binom v2-n(\rho').
\]
Here $Z$ is the infinite graded alphabet of (4), with a one-dimensional component in each nonnegative degree. In particular
\[
                  A_m=\sum_{\delta\vdash m}
                               s_\delta(P)t^{n(\delta')}P_{\delta'}.
\]
Section 3 justified ignoring finite numerators in the required interval. With the Schur extraction at $\rho$ understood, the marked terms are $t^{L_0-1}B_h A_m h_1(P)$ times (9). By (10) the negative part is bounded above, coefficient by coefficient, by
\[
                          t^{L_0} B_h A_m h_1(P)F_r .               \tag{11}
\]
We bound (11) in the required degree by the unmarked contribution with $h+1$ pairs and $m-1$ singletons,
\[
                          t^{L_0} B_{h+1}A_{m-1} F_r .              \tag{12}
\]
This use of (12) will require $m\ge1$, verified below. Different $h$ use disjoint unmarked groups.

In $B_{h+1}$ select the summand with exactly one pair in degree zero of $Z$. The other $h$ pairs use strictly positive degrees. This supplies $t^h B_h h_2(P)$ as a direct summand, by subtracting one from the degree of each old pair. In both (11) and this part of (12), fix a constituent $t^d s_\kappa(P)$ of $B_h$, with $d$ its nonnegative degree index. Group the remaining Schur factors at a common $\tau$ of size $m+1$ with $c^\rho_{\kappa,\tau}>0$. All common multiplicities are kept. For (11) the Pieri rule removes a corner of $\tau$ in column $i$, leaving $\delta$. Its contribution is
\[
          [t^L]\, P_{\delta'} F_r,\qquad L=J-L_0-d-n(\delta').
\]
We have
\[
                          L\le i-2-\binom{h+1}2.                   \tag{13}
\]
Indeed $n(\rho')-n(\tau')\le h(2w-3)$ since $\rho$ can be obtained from $\tau$ by $h$ horizontal pairs. This follows by embedding $B_h$ in a tensor product and using Pieri. The difference $n(\tau')-n(\delta')$ is $i-1$. Now substitute $J\le R-1$ and $R\ge2w-3$.

If $L<0$ nothing is required. Otherwise $i\ge2$, so $m\ge1$. After the deletion, $\delta$ has a row of length $i-1$. Delete its corner in that column, leaving $\epsilon$. The two deleted boxes are a horizontal strip in $\tau$ and hence select a term of $A_{m-1}h_2(P)$. Different initial corners give different strips, with column sets $\{i,i-1\}$. Since $n(\delta')-n(\epsilon')=i-2$, the available coefficient from the chosen summand of (12) is
\[
                      [t^{L+s}]\,P_{\epsilon'}F_r,\qquad
                            s=i-2-h\ge L.                          \tag{14}
\]
There is no reuse of a summand in these assignments, including the choice of $\tau$ and of multiplicity copies.

For the normalized tableau series $P_{\delta'}\le_{\rm coeff}P_{\epsilon'}/(1-t)$. Delete the specified corner and record its entry minus the zero-based row index. That entry is nonnegative after normalization and together with the remaining tableau determines the original. It suffices to prove
\[
           [t^L]\frac{P_{\epsilon'}}{1-t}F_r
                            \ \le\ [t^{L+s}] P_{\epsilon'} F_r.     \tag{15}
\]
Use (8) with $d=0$ and cancel $1-t$ in $Q_{j+1}$ and $1-t^{r+q-1-2j}$ in $Q_{r+q-j}$. For $j+1\le L$ put $b_0=L-j-1$. The second product still permits every part size from $1$ to $b_0+1$. In fact the removed size exceeds $b_0+1$ by $r+q-1-j-L\ge r-L>0$, using $r=m+h\ge i-1+h$ and (13).

Keep all factors other than this second product and the extra $1/(1-t)$ fixed. For a total degree $b'\le b_0$ in those two factors on the left, a choice consists of a partition of $d\le b'$ and the forced extra exponent $b'-d$. Conjugate that partition, adjoin the largest part $s+b'-d$, and conjugate back. The adjoined part is at least $s\ge L>b'$. Before the final conjugation the number of parts is at most $d+1\le b_0+1$. The result is therefore a permitted partition of $s+b'$, and the operation is injective by removing the largest part after conjugation. This proves (15).

Consequently (12) pays for (11). The remaining unmarked groups have nonnegative coefficients as established in Section 4. The leading expression in (2) remains available, since every use of (12) has at least one pair. Together with (7) this proves (2) and gives equality exactly in the stated range.

