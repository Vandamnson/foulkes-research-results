# Sharing quadratic factors in the ordinary Foulkes comparison

Research draft of 26 December 2026, developed with OpenAI Codex. The proof and its project inputs await independent mathematical review and formal verification.

## 1. Result

Over $\mathbb C$ take $b=a+1$, $a\ge2$, and $\lambda\vdash ab$, padded by zeros if needed. Set
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],
 \qquad g=\sum_{i<a}(b-\lambda_i)_+ .
$$

**Theorem.** At odd $b$,
$$
               \boxed{\qquad 2b\ge9g+20\quad\Longrightarrow\quad S\le T .\qquad}
$$
This also suffices at even $b$ by [the even comparison](../column-derivatives/Proof.md), which only requires $b\ge3g+10$.

The [harmonic lift](../binary-brackets/Proof.md) used $b\ge5g+10$ for odd $b$. Its brackets of negative degree one each use two sites. Several of them can share a direction and a quadratic ground factor because they use positions in the same alternating column. We give two exact divisions, show that enough factors remain for the binary projection, and apply the argument to [a family with a growing gap](#7-a-strict-family-at-the-lower-width). The finite part of the proof uses 6,449 lists of integers. The unrestricted conjecture remains open in this work.

## 2. Data from the harmonic lift

Assume $b$ odd. We may take $\ell(\lambda)\le a$ since Pieri gives $S=0$ for greater length. Apply [four slots](../four-slot-transfer/Four.md#1-statements) for $e=\lambda_a\ge2$ and [one deficit](../one-deficit/Comparison.md#1-moving-boxes-out-of-the-last-row) for $g=0$. Take $e=0,1$ and $g\ge1$.

Put $c=b+1$. Let $\sigma,\theta$ be the decreasing lists of strict deficits and excesses of the first $a-1$ rows from $c$, respectively. Write $\ell=\ell(\sigma)$, $h=|\sigma|=\ell+g$ and $v=|\theta|=h+2-e$. The [limiting source](../binary-brackets/Proof.md#2-the-matrix-model-and-the-one-letter-limit) has dimension $A\ge S$. It has a basis chosen from alternating tensors with columns of $\sigma$ on the positive letters $Z$ and of $\theta$ on the negative letters $X$. Each basis element has a list of $k$ brackets with degrees $(s_i,t_i)$ in $Z,X$. The conditions are
$$
               (s_i,t_i)=(2,1)\quad\text{or}\quad
                  t_i\ge2,\quad 0\le s_i\le t_i+1 .
$$
Call the first kind linear. Two positions in the same alternating column must belong to distinct brackets. With $n$ linear brackets, write
$$
 \begin{aligned}
  x&=k-\ell,\quad y=g-n,\quad R=\sum_i(t_i-2)_+,\\
  2x+R+y&=2g+2-e-\ell,\qquad
  v=3g+4-2e-2x-R-y .                                               \tag{1}
 \end{aligned}
$$
These numbers $x,y,R$ are nonnegative. We may take $A>0$.

Here are the parts of the lift needed below. Each bracket uses $d_i=2$ sites for linear or even $t_i$, and $d_i=3$ for odd $t_i\ge3$. Put $D_0=\sum d_i\le v+n$. A bracket has its own direction $U$ in a two-dimensional space $H$ with basis $u_1,u_2$. Its degree in $U$ is $2d_i+t_i-s_i$. Write
$$
 Q_{ij}=[u_i u_j],\quad Q(U,V)=[UV],\quad Q(U)=Q(U,U),\quad
 G(z)_i=[u_i z],\quad W(z,w)=[zw],\quad\Delta=\det Q .
$$
These are ground expressions, using no $X$ letters. In particular $Q(U)$ uses one site, $\Delta$ two. The linear bracket with negative letter $\xi$ and positive letters $z,w$ on the slice $G=0$ is
$$
               F(z,w)=Q(U)[U z w\xi]-\tfrac13 W(z,w)[U^3\xi] .    \tag{2}
$$

In [the paired substitution](../binary-brackets/Proof.md#6-one-determinant-for-two-singleton-columns) write
$$
              d=\sigma_1,\qquad m=\max(1,\sigma_2),
              \qquad z_0=g+2-d-m\ge0 .
$$
Missing parts are zero. The $d-m$ columns after column $m$ each consist of a single position carrying the first $Z$ letter. Disjoint pairs may be formed among those positions with at most one position per linear bracket participating. A pair adds a correction using the factor $W(z,z')$ and an inverse ground matrix $Q^{-1}$. After reconstructing from $G=0$, if there are $P$ pairs, $\Delta^p$ for $p=d-P$ clears the denominators and gives a harmonic polynomial satisfying the shear equations. All these statements hold for any such choice of pairs, by the pole calculation there.

We will divide this polynomial by several factors $Q(U)$ before extracting the binary determinant. Only the directions of linear brackets will be identified in the divisions. For all other brackets use the earlier construction unchanged.

## 3. Two divisions on the first column

Among the $n$ linear brackets let $N$ meet the first column of $\sigma$ and let $u=n-N$. Since that column uses $\ell$ different brackets, $u\le x$. Call these $N$ linear brackets distinguished. Let $f$ of them have their other position in the $d-m$ singletons. Pair these $f$ positions among themselves, obtaining $j=\lfloor f/2\rfloor$ pairs. Leave any unmatched one aside. Among the other singletons set aside one position from each linear bracket with two of them. The number $t$ so set aside is at most $u$. Pair what remains in this second collection, obtaining $i$ pairs. With $\epsilon,\eta\in\{0,1\}$ the two remainders,
$$
             d-m=2j+\epsilon+t+2i+\eta,\qquad p=d-j-i .            \tag{3}
$$

**Each distinguished pair.** Give its two brackets one common direction $U$. Write $q=Q(U)$, $\mathbf a=Q U$ in coordinates. The remaining positions $w_1,w_2$ belong to the first column. In the term without the correction, (2) gives a factor $q$ except in the product with two factors $W(z,w_l)$. This product is symmetric in $w_1,w_2$, since the singleton $z$ is the same in both. Alternation kills it.

For the correction on $G=0$ write $L_l$ for the column with entries $[U u_s w_l\xi_l]$, $s=1,2$. The replacement (7) of [the lift](../binary-brackets/Proof.md#5-ground-coordinates-in-the-target) gives $qL_l-\mathbf a(U^{\mathsf T}L_l)$. The contraction between the two columns is
$$
 \begin{aligned}
   &(qL_1-\mathbf a(U^{\mathsf T}L_1))^{\mathsf T}
          Q^{-1}(qL_2-\mathbf a(U^{\mathsf T}L_2))\\
   &\hspace{16mm}=q\left(qL_1^{\mathsf T}Q^{-1}L_2-
                     (U^{\mathsf T}L_1)(U^{\mathsf T}L_2)\right).
 \end{aligned}                                                       \tag{4}
$$
Its factor $W(z,z)$ is external. Thus each such pair permits division by one $Q(U)$, leaving one degree-four direction in place of two cubics.

**All other distinguished brackets.** Let $M=N-2j$ and give these $M$ brackets a new common direction $U$. None participates in a pair. Their other positions outside the first column use letters from the first $\sigma'_2$ rows, where $\sigma'_2$ is the height of column two. Indeed each other position belongs to a column at least as far right as column two. Put
$$
                       r=\min(M,\sigma'_2).
$$
Expand (2) for all $M$ brackets. Fix the letters outside the first column in one term of their alternations. More than $r$ choices of the second term in (2) would repeat an outside letter in two factors $W$. Swapping the corresponding two first-column positions kills the term after alternation. This proves divisibility by $Q(U)^{M-r}$. The direction now has degree $M+2r$. If $M=0$ omit it. The argument also gives
$$
                    r\le z_0+2,\quad
                    r\le1\ \text{if }m=1,\quad d+r\le g+3,          \tag{5}
$$
by counting the boxes outside the first column in rows below the second.

**Simultaneous division.** All cancellations just used involve only swaps within the first column, on disjoint groups of positions. They hold with every other position fixed. Formula (4) applies before the substitution for recovering from the slice. That substitution fixes $Q$ and uses denominators that are powers of $\Delta$ alone. After multiplying by $\Delta^p$ the original expression is polynomial by the previous proof. Its divisibility by the indicated product of $Q(U)$ in the localization at $\Delta$ therefore holds in the polynomial ring itself. Indeed $\Delta$ is irreducible and divides none of the direction polynomials $Q(U)$. The directions are still indeterminates. The divisions preserve harmonicity and the shear equations since their factors are killed by these derivations. They also respect simultaneous core substitutions, with $Q(U)$ accounting for two direction degrees per division.

The number of sites before the $\Delta^p$ factor is now
$$
         D=D_0-j-(M-r)=D_0-N+j+r\le v+u+j+r,\qquad D\ge k .        \tag{6}
$$
The last inequality follows because at most one site was removed per distinguished bracket.

## 4. The binary test after division

Include the auxiliary degree $e$, represented by one more direction of degree one if $e=1$. The total direction degree is now $2D+2$. As in [the binary test](../binary-brackets/Proof.md#8-a-binary-contraction-that-detects-the-source), split the directions into two groups of even sums, both at most $C=c-2p$. If $2l$ is the absolute difference of the sums, the larger sum is $D+1+l$. The required condition is
$$
                               D+2p+l\le b .                       \tag{7}
$$
Each group then uses one direction and is padded to degree $C$ with copies of its quadratic $Q(U)$. Pair the groups by the full alternating contraction in degree $C$. Together with $\Delta^p$ this yields $\det^c$ at exactly $b$ sites.

We check that identifying earlier directions and dividing preserves the leading coefficient test. Use [specialization (13)](../binary-brackets/Proof.md#8-a-binary-contraction-that-detects-the-source), with $G=W=0$ and $Q(U)=s^2-t^2$ in direction coordinates $(s,t)$. At the least count of brackets with positive $X$ degree, each distinguished linear bracket before division gives $Q(U)s$ times its original generator. Consequently each distinguished pair gives $Q(U)s^2$ after division. The group of $M$ gives $Q(U)^r s^M$. One may compute with rational functions of the independent directions before canceling these powers. The divisors have zero $X$ degree and are nonzero on this specialization as polynomials in the directions.

Thus each side after padding still gives a form $(s^2-t^2)^{(C-a_i)/2}s^{a_i}$ times the appropriate generators, for some even $a_i$ counting the unpaired coordinates. Each original bracket contributes at most one to the sum $a_1+a_2$, and the auxiliary letter contributes $e$. Hence $a_1+a_2\le k+e\le D+1\le C$. The contraction is nonzero because the supports meet under complementation of the second exponent and all contributing terms have sign $(-1)^{C/2}$. This recovers each original basis product up to a nonzero scalar in its least count. A relation is impossible by reading its least count first.

## 5. The degree estimate

Assume $g\ge7$ and $2b\ge9g+20$. Then $b\ge4g+15$. For $7\le g\le9$ use respectively the first allowable odd widths $43,47,51$, and for $g\ge10$ use the displayed hypothesis.

Begin with the direction of degree $M+2r$ if present. If it is odd, pair it with any other odd degree. Such a degree exists by parity, and it is at most $8+R$ by the formulas of Section 2. Use this first even block as the initial sum on one side, with initial sum zero if absent. By (1), $n+R\le2g+2$ since $n\le\ell+x$. Even for the enlarged first block we have
$$
                 2p+M+2r+8+R\le2(d+r)+n+8+R
                              \le4g+16\le c .                      \tag{8}
$$

Keep even degrees as single blocks and pair the other odd degrees arbitrarily. Reserve $\min(j,2)$ of the degree-four blocks from (4) to the end. All blocks after the initial one are at most $10+2R+2(x-u)$. Indeed an odd original degree is at most $5+2(t_i-2)_++2\mathbf1_{s_i=0}$ and an even one is at most $6+2(t_i-2)_++2\mathbf1_{s_i=0}$. These follow directly from $2d_i+t_i-s_i$. There are at most $x-u$ zero-$s$ brackets since $u$ of the $x$ brackets missing the first column are linear.

Place successive blocks on the smaller side, resolving ties arbitrarily. Call a step a crossing if the block is at least the current difference. If there is no crossing, the larger final sum is the initial one, so (8) suffices. At a crossing the new difference is at most the block just placed. A reserved four changes an absolute difference $a$ to $|a-4|$. Applying this once or twice after a previous crossing, or using the bound four if the first crossing occurs among the reserved blocks, gives
$$
 l\le R+x-u+
 \begin{cases}
      5 & j=0,\\
      3 & j=1,\\
      2 & j\ge2 .
 \end{cases}                                                       \tag{9}
$$

For $j\le1$ insert (1), (3), (6) and (9) in the left side of (7). Use $2d=g+2-z_0+(d-m)$. This gives
$$
 \begin{aligned}
     D+2p+l
      &\le 3g+9-2e-x-y+2d-3j-2i+r\\
      &= 4g+11-2e-x-y-z_0-j+\epsilon+t+\eta+r\\
      &\le4g+15\le b ,
 \end{aligned}
$$
since $t\le x$ and $r\le z_0+2$.

For $j\ge2$ use (3) to estimate
$$
 2d-j-2i
     =\tfrac32 d+\tfrac12 m+\tfrac12(\epsilon+t+\eta)-i
     \le \tfrac32 g+4-m-\tfrac32 z_0+\tfrac12 x .
$$
It follows that
$$
 \begin{aligned}
 D+2p+l
 &\le 3g+6-2e-x-y+2d-j-2i+r\\
 &\le \tfrac92 g+10-2e-\tfrac12 x-y+r-m-\tfrac32 z_0
 \le \tfrac92 g+10\le b .
 \end{aligned}
$$
The penultimate step uses (5), separating $m=1$ from $m\ge2$. This proves (7) for every list in the stated range.

## 6. Small parameters

For $1\le g\le6$ the earlier construction without division suffices with an optimal split. We give the full finite test here and the [reproducible calculation](small.py). For each $e=0,1$ and $1\le\ell\le 2g+2-e$ use $h=\ell+g$, $v=h+2-e$. Enumerate the multisets of pairs from Section 2 summing to $(h,v)$ with at least $\ell$ positive $s$ entries. This is a superset of all required lists.

For clarity, in this finite test use the single collection of eligible singletons from [Section 6 of the earlier construction](../binary-brackets/Proof.md#6-one-determinant-for-two-singleton-columns). It gives $2p\le g+3+x$. Use the original degrees $2d_i+t_i-s_i$ and the auxiliary one if present. Starting with $E=\{0\}$, replace $E$ by $E\cup(E+q)$ for each degree $q$. Let $J$ be the largest even element of $E$ at most $D_0+1$. The smaller group has sum $J$ and the difference is $2(D_0+1-J)$. The table records the maximum of
$$
              2D_0+1-J+2\left\lfloor(g+3+x)/2\right\rfloor
$$
over the indicated lists. This bounds the required width, including the determinant and the padding.

| $g$ | Lists | Maximum | First odd $b$ under the hypothesis |
|---|---|---|---|
| 1 | 16 | 15 | 15 |
| 2 | 63 | 19 | 19 |
| 3 | 205 | 23 | 25 |
| 4 | 596 | 27 | 29 |
| 5 | 1588 | 33 | 33 |
| 6 | 3981 | 37 | 37 |

The recurrence includes the empty subset and every subset obtained by using the next degree, hence accounts for every split. In each row the maximum suffices. This proves the theorem. $\square$

## 7. A strict family at the lower width

Take $g=8s$ with $s\ge1$ and $b=36s+11$, the first odd width under the hypothesis. Put
$$
   e=0,\qquad \sigma=(g+1,1^{2g+1}),\qquad
                   \theta=(g+3,1^{2g+1}).
$$
The shape is determined by these deviations from $c=b+1$ and the final zero row. The two lengths sum to $4g+4\le b-2$ and $v-h=2$. Then
$$
                           S=1,\qquad T\ge s+1 .
$$

Indeed $b\ge4g+6$ gives the source limit. The [one-dimensional calculation](../binary-brackets/Family.md#1-the-source) applies verbatim at this width since it uses only the source limit and these two partitions. Its only contributing list is $(2,1)^g,(1,2)^{g+2}$. Every linear bracket meets the first column. We have $j=g/2$, $M=0$, $2p=g+2$, and $D=3g/2+2(g+2)$. Thus five sites remain after completing the lift.

Use the [binary invariant evaluation](../binary-brackets/Family.md#2-freedom-in-the-binary-contraction) with $Q=uw$, a common linear form $L$ on the linear brackets and a common cubic $V$ on the others. After the division each pair from (4) gives the quartic $QL^2$ times the appropriate generators. Pair these $g/2$ quartics in twos by full alternating contraction. For $L=u+w$ the contraction on one pair is $1/6$, using the ordinary coefficient normalization of [formula (12)](../binary-brackets/Proof.md#8-a-binary-contraction-that-detects-the-source).

The $g+2$ remaining forms are quintics $F=QV$. Use two of them for the nonzero pairing of $F^2$ with $Q^5$ supplied by the remaining sites. For the other $8s$ quintics use $s$ groups of eight with the two invariant choices of the cited evaluation. Their ratio is nonconstant at fixed $Q$, so the $s+1$ products obtained by varying the count of the first choice are independent on the leading restriction. The determinant exponent is
$$
                       g+2+4(g/4)+10+20s=36s+12=c .
$$
This proves the stated lower bound at the smaller width.
