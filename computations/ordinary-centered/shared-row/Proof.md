# Occupied relations for threes followed by ones

Research draft, 28 December 2026. We work over the complex numbers. The comparison uses finite exact checks. Independent mathematical review is pending.

## 1. Ordinary comparison

Fix
$$
     v\ge2,\qquad f\ge2v-1,\qquad
     \nu=(3^v,1^f),\qquad m=v+f,\quad p=3v+f,\quad L=m+2.
$$

**Theorem 1.** Let $b\ge a\ge1$, $\lambda=(A,B,\nu)\vdash ab$, $A\ge B\ge3$. Then
$$
              [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]                     \tag{1}
$$
if either $a<2v+f+2$ or $b-a\equiv v\bmod 2$. At every gap the occupied part of the comparison is nonnegative, as specified in Theorem 2. In particular, odd gaps are included for all odd $v$ and at every $v$ in the indicated range of $a$. No upper bound on $f$ or $b$ is needed.

The [earlier correction argument](../third-width-transfer/Proof.md#1-ordinary-multiplicities) treats even gaps under these alternatives for the larger range $f\ge2$. A [single three](../three-with-ones/Proof.md) has a separate all-gap argument. Here there are relations among the occupied generators, and the argument for [free sites](../occupied-splitting/Proof.md) alone does not suffice. We determine the contribution of those relations and give a positive expansion for its comparison. Section 6 records the outstanding term. The unrestricted ordinary conjecture remains open here.

Use the binary characters $U_j=\operatorname{Sym}^j\mathbb C^2$,
$$
       [j]=\frac{z^j-z^{-j}}{z-z^{-1}},\quad
       G(d,t)=\operatorname{Sym}^t U_d,\qquad
       {n\brack j}=G(j,n-j)=\bigwedge^j U_{n-1}.
$$
In this draft the Gaussian in braces is centered. The bracket $[j]$ equals $U_{j-1}$ for positive $j$, and we allow negative indices in the bracket by the fraction. For $G$ a negative argument gives zero. We write $P\succeq0$ for a genuine character, meaning all irreducible multiplicities are nonnegative.

Let $K_{n,c}$ be the binary character in which the multiplicity of $U_{A-B}$ is the multiplicity of $(A,B,\nu)$ in $h_n[h_c]$, summing over $A+B=nc-p$, $A\ge B\ge3$. Realize it in the shear kernel on $n$ sites with two binary letters and $m$ transverse ones, as in [the occupied construction](../occupied-splitting/Proof.md#2-separating-the-pure-sites). Let $P_{s,c}$ be its image on setting the pure binary generators to zero at $n=s$. For $n,c\ge L$ set
$$
                 Y_{n,c}=\sum_{s=L}^{\min(n,p)}G(c,n-s)P_{s,c}.
$$

**Theorem 2.** For $b>a\ge L$ and $L\le s\le\min(a,p)$,
$$
            G(a,b-s)P_{s,a}\succeq G(b,a-s)P_{s,b}.                          \tag{2}
$$
Thus $Y_{b,a}\succeq Y_{a,b}$.

Put
$$
               M=v+1,\qquad t=m,\qquad r=t+1,\qquad \beta=f-v .
$$
By [Proposition 6 and the row table of the correction argument](../third-width-transfer/Proof.md#5-the-exact-formula),
$$
 \begin{split}
   K_{n,c}&=Y_{n,c}+Z_{n,c},\\
   Z_{n,c}&=\sum_{j=r}^{\min(c,n-M)}(-1)^{j-r}
            [Mc+\beta+1-j]\,{c\brack j}\,G(c,n-M-j).                          \tag{3}
 \end{split}
$$
Empty sums are zero. The proof there also gives $K_{n,c}\succeq Y_{n,c}$ and the exact difference of the two corrections in Section 6 below. If $a<M+r=2v+f+2$ then $Z_{a,b}=0$. If $b-a\equiv v\bmod2$, the inner gaps of the correction are all even, so it has nonnegative difference. Consequently Theorem 2 implies Theorem 1. For $a<L$ the source vanishes by Pieri and the diagonal is equality.

## 2. The occupied character in binary degree

For $L\le s\le p$ let
$$
                \rho=s-m-1,\qquad J=s-M=f+\rho.
$$
Here $1\le\rho\le2v-1$. We use the following decomposition.

**Proposition 3.** For $c\ge1$,
$$
 P_{s,c}=\sum_{g=2}^s F_{s,g}\,G(s,c-g)+
                 {\bf1}_{\rho\le v}\,S_s(c),                                \tag{4}
$$
where all $F_{s,g}$ are genuine and, for $1\le\rho\le v$,
$$
 S_s(c)=\sum_{h=0}^{\rho}(-1)^{\rho-h}{M\brack h}
              [h(J+1)-2v-\rho]\,G(s,c-s+h).                                \tag{5}
$$
Moreover $(U_2-U_0)F_{s,s-1}\succeq0$.

### 2.1. The two cohomology degrees

For the proof through Section 2.3 allow every $f\ge1$. Fix $s$ and take the complex on $(\mathbf P^1)^s$ of [the free decomposition, Section 3](../occupied-splitting/Proof.md#3-a-complex-on-the-product-of-the-binary-lines). Recall its site terms. A transverse degree $i$ at an occupied site carries $\mathcal O(-i)\otimes\operatorname{Sym}^i X$, with $X$ the transverse space. The shear Lie algebra replaces transverse by binary letters, dropping any term creating a pure site. We take its cochains, transverse type $\nu$, and symmetric site invariants, with simultaneous twist $c$ in all line factors. Denote the invariant hypercohomology by $\mathcal H^j_c$.

At $c\le0$ these groups vanish below degree $s$ by line cohomology. At zero they vanish entirely. Indeed every site must have degree two or three. Transposing and taking three transverse variables, triples give determinant powers and pairs an exterior power of the second exterior power of a three-dimensional space. At most $v$ triples and three pairs can occur. Since $s\ge v+3$, the only possibility requires all three pairs and $v$ triples. Those pairs themselves give a positive determinant power, impossible even before the cochain factor is included. At $c=1$ the only possible site degrees are one and three. The singles are now an exterior power of a three-dimensional space, and the same argument applies, even in positive cochain degrees. These are the permutation signs calculated in [Section 3.2 of that proof](../occupied-splitting/Proof.md#32-the-two-smaller-widths).

At $c\ge2$ only the section row occurs. Resolve the occupied quotient by the outer Koszul resolution on the pure generators $U_c$. In the resulting double complex take the subcomplex of shear kernels $\bigwedge^j U_c\otimes K_{s-j,c}$ in degrees $-j$ and then the quotient, as in [the proof of (3)](../third-width-transfer/Proof.md#51-which-part-of-the-koszul-resolution-contributes). We recall the details needed here since we use smaller twists as well.

Only one positive shear row occurs. In the shuffle formula the first position must be fixed since $c\ge2$ and $q=3$. A positive displacement of the second position leaves a centered shape of width at most two after deleting the leading row of the original partition. It must consist entirely of twos. Since $f>0$ this forces displacement $t=m$, selected entry zero, and centered shape $(2^v)$. It has multiplicity one from site count $M=v+1$ onward and zero before that. Indeed the determinant square gives the initial copy on the sum-zero representation and only the quadratic generators can contribute, with multiplicity at most one. The dehomogenization and homogenization are inverse for this shape since every single-site degree is at most two. Thus the row on $n\ge M$ sites is $U_{nc+\beta}$.

The actions raising $n$ by adding a pure generator and raising $c$ by a symmetric multilinear coefficient are both binary multiplication on this row. This is the [maximal-slice argument](../binary-tableaux/Tableaux.md#5-outer-cohomology-of-the-retained-term). The highest generator for the first action injects the multiplicity space, while the product of all first letters for the second preserves the dehomogenized vector. Both respect the cochain complex in maximal first-letter weight. The injections in the site direction are independent of $c$ by symmetrizing the dehomogenized vector. These checks require only the single-site bound two here.

In the quotient complex the outer resolution on this row has cohomology solely in total degree $t-J$ with character
$$
                    B_c=G(J,c-J)U_{Mc+\beta-J}                               \tag{6}
$$
for $c\ge J$, and zero if $c<J$. Indeed the evaluation kernel for $U_c$ on the line is $U_{c-1}\mathcal O(-1)$, and the exterior sequence for the evaluation quotient, of order $J$, gives the answer after twisting by $Mc+\beta$. The terms have nonnegative twists and the surviving kernel does as well when $J\le c$. If $J>c$ the exterior kernel is zero. As a module over $R=\operatorname{Sym}(U_s)$ in binary degree, (6) uses the multiplication map
$$
               (x,W)\longmapsto x^M W,\qquad
                 \mathbf P^1\times\mathbf P^J\longrightarrow\mathbf P^s .
$$
This follows by dividing by the $J$ point brackets with $x$ and the Vandermonde in the $J$ moving points in the exterior kernel, as in [the evaluation construction](../binary-tableaux/Tableaux.md#5-outer-cohomology-of-the-retained-term). The symmetric multilinear coefficient evaluates on $M$ copies of $x$ and those $J$ other points. This calculation uses no size assumption beyond the twist bounds just checked.

The shear kernel subcomplex lies in nonpositive degrees and its image in degree zero of the occupied complex is $P_{s,c}$. The resulting long exact sequence gives the following description for $c\ge1$, setting $B_c=0$ for $c<J$.

- If $J>t$, there is only $\mathcal H^0_c=P_{s,c}$.
- If $J<t$, there are $\mathcal H^0_c=P_{s,c}$ and $\mathcal H^{t-J}_c=B_c$.
- If $J=t$, there is only degree zero, with an exact sequence $0\to P_{s,c}\to\mathcal H^0_c\to B_c\to0$.

At one both sides vanish since $J\ge2$. The descriptions respect the action of $R$ by the multiplication just discussed.

### 2.2. Koszul homology of the repeated-root module

Use $\operatorname{Tor}_i$ over $R$ against its residue field. Write $B=\bigoplus_{c\ge1} B_c$ and put
$$
          D=MJ+\beta-J,\qquad b_i=D+1-i(J+1).
$$
The two possible graded pieces of $\operatorname{Tor}_i B$ are
$$
 \begin{array}{c|c}
 \text{degree}&\text{character}\\ \hline
 J+i & {M\brack i}\,[\max(0,b_i)]\\
 J+i+1 & {M\brack i+1}\,[\max(0,-b_{i+1})].
 \end{array}                                                                \tag{7}
$$
Here and below exterior powers outside the possible range are zero.

To see this, perform the Koszul calculation over the first projective line. The module sheaf there is the symmetric algebra on $U_J\mathcal O(M)$ with a twist by $\mathcal O(D)$ and generators in degree $J$. It has no higher cohomology in any degree since $D\ge0$. The map $U_s\mathcal O\to U_J\mathcal O(M)$ is dual to multiplication by the repeated linear factor $x^M$. Its kernel is $U_{M-1}\mathcal O(-J-1)$. Indeed interpreting the dual as binary polynomials via polarization, the contraction of $M$ slots with $x$ vanishes exactly on polynomials divisible by the $(J+1)$st power of the linear form annihilating $x$. This can be checked in coordinates with $x$ the first basis vector.

By local splitting the Koszul homology sheaf at $i$ has only degree $J+i$ and is $\bigwedge^i U_{M-1}\otimes\mathcal O(D-i(J+1))$. In a fixed internal degree there is thus only one possible homology sheaf. Line cohomology gives (7), with first cohomology moving the homological index down one.

### 2.3. Where the relations occur

Let $P_s=\bigoplus_{c\ge1}P_{s,c}$. Apply the Koszul complex of the symmetric multilinear system $U_s$ to the sheaf complex in Section 2.1, fixing total internal degree $g$. The total complex is acyclic by base-point freeness, as in [the free-site proof](../occupied-splitting/Proof.md#4-freeness-in-the-binary-degree). Column $-j$ has twist $g-j$, with $0\le j\le s+1$. Taking hypercohomology first gives the rows described in Section 2.1 plus possible rows in degrees at least $s$. The latter rows vanish if $g>s$, including at the possible twist zero.

If $J>t$, the bottom row is the only one below $s$. As in the free-site proof, its positive Tor groups vanish, and the generators occur in degrees from two through $s$. In this case take $F_{s,g}=(\operatorname{Tor}_0 P_s)_g$.

Suppose $J\le t$, equivalently $\rho\le v$. Set
$$
                  k=t-J+1=M-\rho .
$$
There are genuine characters $F_{s,g}$ in degrees $2\le g\le s$ for which, as graded characters,
$$
  \operatorname{Tor}_0 P_s=F_s+\operatorname{Tor}_k B,\qquad
  \operatorname{Tor}_i P_s=\operatorname{Tor}_{i+k}B\quad(i\ge1),              \tag{8}
$$
where $F_s$ denotes the graded sum of the $F_{s,g}$.

For $k\ge2$ the rows below $s$ on page two are $\operatorname{Tor}_j P_s$ and $\operatorname{Tor}_j B$ at heights $0,k-1$ in column $-j$. The differential from the latter to the former occurs on page $k$, moving right by $k$. No term in the latter row in a column $-j$ with $j\ge k$ can be hit from height at least $s$, since this would need horizontal travel at least $s-k+2$ from columns no further left than $-(s+1)$. It has no other possible outgoing map. Thus its map on page $k$ is injective by acyclicity. At strictly negative target columns the map is also onto, since the only other possible incoming map to the bottom row ends in column zero. The cokernel at column zero vanishes for $g>s$. This proves (8). For $k=1$ the degree-zero hypercohomology module is free by the same argument as for $J>t$, and its exact sequence in Section 2.1 gives (8) by the long exact sequence of Tor. In all cases vanishing at degree one gives the lower degree bound.

Use the Koszul Euler identity for $P_s$. Equation (8) gives (4) with the following contribution in place of $S_s(c)$,
$$
          \sum_{i\ge k}(-1)^{i-k}
                    \sum_g (\operatorname{Tor}_i B)_g\,G(s,c-g).             \tag{9}
$$
There is no need to split a module isomorphically to conclude this character formula.

### 2.4. The two highest degrees

We first finish the proof of (5) in the desired range $f\ge2v-1$. In (7),
$$
          b_i=(M-i)(J+1)-2v-\rho,\qquad
          b_k=\rho J-2v\ge0.
$$
At each $i>k$ the first row of (7) at homological index $i$ combines with the second row at index $i-1$ with opposite sign, giving the signed bracket $[b_i]$ at internal degree $J+i$. At $i=k$ the absent second term is unnecessary since $b_k\ge0$. Substituting $h=M-i$ gives (5).

For the claim about the free term $F_{s,s-1}$, take the occupied Euler series $Y_0(u),Y_1(u)$ of [the negative twist calculation](../hook-generators/Proof.md#2-evaluating-the-occupied-series-at-two-negative-twists), with transposed partition $(m,v,v)$. These series are unrelated to the occupied sum $Y_{n,c}$ in Section 1. For a fixed $\rho=s-m-1$ put
$$
          V_\rho(f)=[u^s]\big(Y_1(u)-U_s Y_0(u)\big).
$$
We show $V_\rho(f)$ is genuine at **every** $f\ge1$, and equals $F_{s,s-1}$ for $f\ge2v-1$.

Indeed in the case $J>t$ the occupied Euler series in positive degree is just that of the free module. If $J\le t$, its degree-$c$ term is $P_{s,c}+(-1)^{k-1}B_c$. Consequently (9) cancels all indices at least $k$ in the Euler expansion of $B$. The remaining terms, besides the free part, are
$$
     \sum_{i<k}(-1)^{k-1+i}\sum_g
                      (\operatorname{Tor}_i B)_g\,G(s,c-g).
$$
These have shifts at most $J+k=t+1\le s-1$. The negative twist calculation, which uses continuation of the Euler character at large $c$, therefore gives the coefficient of shift $s-1$ as $V_\rho(f)$. Only at $\rho=1$ can the extra sum reach this shift, and then only by the second row of (7) at $i=k-1$, with positive sign. This extra term vanishes when $b_k\ge0$. This proves the claim.

The [moving pole calculation](../neighboring-tails/Proof.md#4-three-twists-and-the-shift-identity) applies to these two Euler coefficients since $m\ge v$ and $s\ge m+2$. It uses no freeness for the shift of the coefficients themselves. We have $[u^s]Y_0$ independent of $f$ and $[u^s]Y_1$ a linear combination of $z^m,z^{-m}$ with coefficients independent of $f$. The same two-power form holds for $V_\rho(f)$ since $s=m+1+\rho$. Hence for $f\ge2v-1\ge3$,
$$
       (U_2-U_0)F_{s,s-1}
          =V_\rho(f-2)+V_\rho(f+2)\succeq0.
$$
This proves Proposition 3.

## 3. Cancelling the alternating sum

The following identity uses arbitrary integers $A$ and nonnegative $R$. Take $0\le d<n\le S$, set $B=S-n+1$ and $K=A+Bd$. Then
$$
 \begin{aligned}
 &\sum_{h=0}^d(-1)^{d-h}{n\brack h}[A+Bh]G(S,R+h)\\
 &\quad=\sum_{j=0}^d[K-d+j(n+R+1)]\,{n-1-j\brack d-j}\,G(S-j,R+d).
 \end{aligned}                                                               \tag{10}
$$
In particular this is positive whenever $K\ge d$.

**Proof.** Replace the bracket on the left by $z^{A+Bh}$ and denote that sum by $T(n,S,d,R,A)$. Recover the bracket by antisymmetrizing and dividing by $z-z^{-1}$. The centered Pascal identity reads
$$
       {n\brack h}=z^{-h}{n-1\brack h}+z^{n-h}{n-1\brack h-1}.
$$
After reindexing the second term, the terms at $h<d$ involve
$$
           G(S,R+h)-z^S G(S,R+h+1)
                   =-z^{S+R+h+1}G(S-1,R+h+1).
$$
This gives
$$
 T(n,S,d,R,A)=
 z^{K-d}{n-1\brack d}G(S,R+d)
        +T(n-1,S-1,d-1,R+1,A+S+R+1),
$$
with the last term omitted at $d=0$. Iteration gives (10), since the leading exponent increases by $n+R+1$ per step. $\square$

## 4. A positive expansion for the comparison

Write $x=a-s$, $y=b-s$, $D=x+y$. For $i\ge1$ put
$$
                Z_i=G(x+i,y-i)-G(y+i,x-i).
$$
For $1\le\rho\le v$ and $K=\rho J-2v$ we get the identity
$$
 \begin{aligned}
    &G(a,y)S_s(a)-G(b,x)S_s(b)\\
    &\quad=\sum_{i=1}^{\min(y,\rho)}{M\brack i} Z_i
       \sum_{j=0}^{\rho-i}
       [K-\rho+i+j(M+D+1)]\,{M-i-1-j\brack\rho-i-j}\,G(s-i-j,D+\rho).
 \end{aligned}                                                               \tag{11}
$$
Indeed in (5) use the [common-root expansion](../two-column-splitting/Proof.md#4-an-odd-width-gaussian-difference) for the comparison at each $h$. Its term at $i$ is $G(s-i,D+h){h\brack i}Z_i$ for $1\le i\le\min(h,y)$. After using
$$
               {M\brack h}{h\brack i}={M\brack i}{M-i\brack h-i},
$$
apply (10) at $n=M-i$, $S=s-i$, $d=\rho-i$, $R=D+i$, $A=i(J+1)-2v-\rho$. In particular the required slope is $B=J+1$.

All brackets in (11) have nonnegative index. Indeed $K-\rho+1=\rho(f+\rho-1)+1-2v\ge0$. We claim that for every indicated $i,j$,
$$
     {M\brack i}G(n,P) Z_i\succeq0,\quad
     n=s-i-j\ge m+1\ge3v,\qquad P=D+\rho.                                   \tag{12}
$$

If $i>x$ the subtraction vanishes. When $D$ is even, $G(x+i,y-i)$ and $G(y+i,x-i)$ are exterior powers at indices $x+i,x-i$ of the symplectic space $U_{D-1}$. The exterior Lefschetz comparison applies by $2x<D$, proving (12). When $D\ge259$ is odd use the [long-string theorem](../long-strings/Proof.md) on every successive exterior difference from index $x-i$ to $\min(x+i,y-i)$. Here $n\ge6$ and $P\ge D+1$.

For $D\le257$ odd and $y-x\ge3$ use the [bounded-width comparison](../two-column-splitting/Proof.md#6-uniform-verification-through-width-257). At $i=1$ it uses a multiplier of any length at least two and the invariant shifts in $G(n,P)$. We have $[M]$ and $n\ge6$. For $i\ge2$ only the Gaussian is needed. Here $D\ge7$ when $i\ge2$ and $i\le x$, and at $i=1$ even the smallest $P$ is at least six. The adjacent case is in Section 5.

Given (12), every summand of (11) is genuine. In (4) the free terms at twist $s-g=0$ give equality. At positive twist and gap at least two use [positive twists](../odd-exterior/Proof.md#1-the-comparison) and [the twist-one comparison](../occupied-splitting/Proof.md#5-the-first-positive-twist). At gap one use [the adjacent theorem](../adjacent-twists/Proof.md#1-the-result), whose only possible loss is a genuine multiple of $U_2-U_0$ at twist one. The last assertion of Proposition 3 covers that factor. This proves Theorem 2 subject to the adjacent case of (12).

## 5. The adjacent products

Here $y=x+1$, $1\le i\le\min(\rho,x)$, $x\le128$. The factor $Z_i$ is the successive exterior difference at index $u=x+1-i$ for width $2x+1$. At $x=1$ the factor is $U_2-U_0$ and $[M]$ is $U_v$, which suffices. For $x\ge2$, $P=2x+1+\rho\ge6$.

We detail the use of [Sections 3.1–3.3 of the adjacent proof](../adjacent-twists/Proof.md#31-a-finite-list-of-small-pieces). In particular, that proof sometimes uses an additional factor $G(i,\rho-i)$ which need not occur in (12).

- At $n+P<280$ use the two inequalities (3) of that proof on the multiplicities of $G(n,P)$. When they hold, its Section 3.2 gives positivity of $G(n,P)Z_i$ except for the endpoint where a three-term block $Q_R$ has $R=nP$. Indeed at $u<x$ the block indices satisfy $R\le2x$, ruling this out. At $u=x$ we have $i=1$. Multiply that block first by $U_v$. In the notation of the adjacent proof, $Q_R=U_{R-2}+U_{R+2}-U_R$ for $R>0$. Its product with $U_v$ is genuine since $0<v<R$ by $n\ge3v$. The other blocks use only the two inequalities, so the full multiplier in (12) works.
- For the [40 unordered pairs outside the inequalities](../adjacent-twists/spectrum.txt) check both orientations with $n\ge6$, $2\le v\le\lfloor n/3\rfloor$, $1\le\rho\le v$, $P=2x+1+\rho$ and $1\le i\le\min(x,\rho)$. The [supplementary computation](hooks.py) uses ordinary Gaussian coefficients and weight subtraction. Of the [339 products](hooks.txt) before the exterior multiplier, 22 have a loss. They all have $i=1$, and multiplication by $U_v$ covers all of them.
- At $n+P\ge280$ use Section 3.3 of that proof. For $u<x$ it only uses the first inequality there. For $u=x$ it uses that inequality and the short-output integral. For the small Gaussian index in the integral, if $\min(n,P)\le8$ then it must be $P$. Otherwise $n\le8$ would force $v\le2$, hence $P\le259$ and $n+P<280$. This verifies the assumption in the tail estimate. The integral argument needs no additional Gaussian multiplier.

This gives (12) at the adjacent gap, finishing Theorem 2.

## 6. The remaining correction

With the notation in Section 1, [the exact correction formula](../third-width-transfer/Proof.md#52-keeping-both-ends-of-each-string) is
$$
       Z_{b,a}-Z_{a,b}
          =\sum_{H=\max(a-v,r)}^{\min(a,b-v-1)}
                       [ab+\beta+1-HW]\,C(H,W,r),
       \quad W=a+b-v-H,
$$
where
$$
     C(H,W,r)=G(W,H-r)G(r,W-r-1)-G(H,W-r)G(r,H-r-1).
$$
The bracket lengths are positive and $W>H$. At $b-a\equiv v\bmod2$, $W-H$ is even and $C$ is genuine by [exterior transfer](../even-gap-transfer/Proof.md#3-one-map-at-all-twists). When $a<M+r$ the source correction is zero as explained in Section 1. This completes Theorem 1. For opposite parity at larger $a$, nonnegativity of the displayed sum would suffice. We have not shown that here.

There is also a positive formula for each individual orientation of (3). For $n\ge M+r$, $c\ge r$,
$$
        Z_{n,c}=\sum_{i=0}^{c-r}[(M-1)c+\beta+1+i(n-M+1)]
                          {c-i-1\brack r-1}G(c-i,n-M-r).                      \tag{13}
$$
To prove it, use (10) on the index $h=c-j$ with its two rank parameters both $c$, $d=c-r$, $R=n-M-c$ and $A=(M-1)c+\beta+1$. If $R$ is negative, (10) still holds since the Pascal step there holds with the zero convention at all negative exponents, including $G(S,-1)-z^S G(S,0)=-z^S G(S-1,0)$. The final $R+d=n-M-r$ is nonnegative. The summands in (13) are genuine. Positivity separately in each orientation is weaker than the needed comparison.
