# A product bound for ordinary Foulkes multiplicities

Research draft of 23 December 2026. The proof and its inputs are awaiting independent mathematical review. We work over $\mathbb C$.

## 1. Two distances from the third row

Suppose $b>a$, $\lambda=(A,B,\nu)\vdash ab$, $4\le L=\ell(\lambda)\le a$, $3\le q=\lambda_3<L$. Put
$$
    p=|\nu|,\qquad P=p+2q,\qquad
    S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Define three integers
$$
           V=\lceil\sqrt{2B}\rceil,\qquad D=\lceil\sqrt P\rceil,
                     \qquad Q=\max(q,V).
$$

**Theorem 1.** The ordinary inequality $T\ge S$ holds under the following conditions.
$$
 \boxed{\begin{gathered}
            L\ge V+3D,\qquad L>q+D,\\
            (L-q-D)(a-Q-D)>B+P .
 \end{gathered}}                                                              \tag{1}
$$
A more precise finite test is given in Section 2. Neither test has an asymptotic hypothesis. The conclusion concerns ordinary multiplicities in characteristic zero.

When $Q=q$, the product before the $D$ corrections is $(L-q)(a-q)$. In the [column-height test](../binary-profile/Profile.md) the upper bound for $2B$ never exceeds $(L-q)^2$. The two distances can have very different sizes. In Section 7 we give a family with positive source where $B/((L-q)(a-q))\to1$ while $B/(L-q)^2\to\infty$. The present test and the column-height test can be used separately.

**Corollary 2.** On any sequence of failures $S>T$ with $a\to\infty$ and $q\le (1-\delta)a$ for fixed $\delta>0$, one has
$$
             L\le \max\left\{\sqrt{2B},\ q+\frac{B}{a-q}\right\}
                                    +o(B/a).                                  \tag{2}
$$
In particular when $L\ge\eta a$ for fixed $\eta>0$, on such a sequence
$$
                      \limsup\frac{(L-q)(a-q)}{B}\le1 .
$$
These assertions use asymptotic results from earlier drafts. They do not give an onset. The unrestricted conjecture remains open.

**Method.** We use [the arbitrary-lower-rows proof](../binary-all-rows/AllRows.md), denoted by M, and [the column-height proof](../binary-profile/Profile.md), denoted by C. Three changes are needed.

1. In the resolution of the diagonal, the two indices measuring the exterior quotient and the negative projective twist can be grouped so that the number of missing rows enters the weight estimate.
2. In the insertion across shear degrees, absorbed old arguments are alternating in the input. This reduces the insertion order needed for widely separated shear degrees. We can retain shear degrees well beyond $L-q$.
3. The rank bound after incidence has the same dependence on the missing rows as the diagonal calculation, once the two insertion thresholds are changed.

## 2. The more precise finite test

Assume
$$
                   2(B+P)\le L^2,\qquad V\le L-3 .                            \tag{3}
$$
Use the first $V$ rows of $\nu$ to define
$$
         H=\max\left\{V+\left\lceil P/L\right\rceil,\
                            \max_{1\le u\le V}(\nu_u+u)\right\}.              \tag{4}
$$
For integer $0\le w\le q-2$, put
$$
 \begin{aligned}
     R_w&=\sum_{j=w+1}^q\lambda'_j=\sum_{t\in(q,q,\nu)}(t-w)_+,\\
     Y_w&=\min\left\{L-w-1,\ \left\lfloor\frac{P}{w+2}\right\rfloor-1\right\},\\
     \Psi_w&=q+\binom{Y_w+2}2+(L-w-Y_w)(a-w)-R_w .
 \end{aligned}
$$
In the first sum over parts, repetitions count with their multiplicities. We have $Y_w\ge0$ since $P\ge3q$.

**Theorem 3.** Under (3), suppose
$$
        \boxed{\qquad H\le L,\qquad
         B<\min\left\{\max(L-H+3,L-q+1)(a-H+1),\ \min_{0\le w\le q-2}\Psi_w\right\} .\qquad}  \tag{5}
$$
Then $T\ge S$. The quantitative lower bound [M (19)](../binary-all-rows/AllRows.md#8-the-ordinary-comparison) holds with $V$ as here and with the cohomologies taken after truncation through this $V$.

**Derivation of Theorem 1 from Theorem 3.** Under (1) we have (3) since $V^2\ge2B$, $D^2\ge P$. Also $H\le Q+D$. Indeed $\lceil P/L\rceil\le D$, and for $u>D$ we have $\nu_u\le p/u\le D$, while for $u\le D$ we use $\nu_u\le q$. This proves the first part of (5) and the product test there, since $L-q+1>L-q-D$ and $a-H+1>a-Q-D>0$.

For $w\ge D$ we have $Y_w\le D$, so $\Psi_w\ge(L-q-D)(a-Q-D)-P>B$. For $w<D$, write $N=L-w$, $y=Y_w$. Since $0\le y\le N-1$ and $a-w\ge N$,
$$
           \binom{y+2}2+(N-y)(a-w)\ge y^2/2+(N-y)N\ge N^2/2.
$$
Hence $\Psi_w\ge q+(L-D)^2/2-P>B$ by $L-D\ge V+2D$. This proves the implication. $\square$

## 3. Retaining the missing rows in the diagonal calculation

As in [C, Section 2](../binary-profile/Profile.md#2-the-incidence-calculation-on-the-invariant-row), take $L\le s\le a$, $u=a-s$, $k'=b-s$, $1\le i\le\min(s,k')$, $T_i=(u+i)(k'-i)$ and $t_0=ab-p-2B$. The incidence construction applies since $a\ge L>q$, and $ab-T_i\ge L^2>p+2B$ by (3). For a binary highest weight $w'$ let its loss be $ab-p-T_i-w'$. A loss $>2B$ excludes the weight from $|w'-t_0|\le T_i$.

**Lemma 4.** On the complex of shear invariants with outer differential and incidence, every highest weight in positive degree has loss at least $2\min_w\Psi_w$.

**Proof.** Use the ordered and diagonal resolutions of C, Lemma 3. Let $r$ be the order of the ordered resolution, $\gamma$ the slot weights and $v$ the number of ordered line degrees at most $-2$. The weights sum to $P+r$ and obey $\sum_j(\gamma_j-w)_+\le R_w+r$ by the column rule. The order $h$ of the diagonal resolution can be zero. We treat both possibilities.

* At $h=0$ put $w=s-i$, $y=0$. The ordered line degrees are $w-\gamma_j$. Positive total degree requires $v\ge r+1$.
* At $h>0$ the exterior quotient resolution has order $l$. Use $x=h-i-1\ge0$, $d=s-h-l\ge0$, $Z=h+l$ as in C. Put $w=d+x$, $y=Z-i$. Again the line degrees are $w-\gamma_j$. Now $v\ge y+r+1$ by the cohomological degree condition in C.

In both cases $0\le w\le q-2$, and
$$
       i\ge\max(1,L-w-y),\qquad
       (y+1)(w+2)\le P,\qquad
       E:=\sum_j(\gamma_j-w-1)_+\le R_w-y-1 .                                \tag{6}
$$
For the first inequality use $i=s-w+x-y$ in the second case. For the next one, $v(w+2)\le P+r$ and $v\ge y+r+1$. For the last, each of the $v$ negative lines saves one in the column bound at $w$.

At $h>0$ the bound on the loss in C before estimating the excess is
$$
 \begin{aligned}
  2q+Z(Z+1)-2E+i(2u+i-1-2x)
        &=2q+y(y+1)+2i(a-w)-2E .
 \end{aligned}                                                                \tag{7}
$$
This follows by substituting $Z=i+y$ and $u+Z-x=a-w$. At $h=0$ the bound is $2q+2i(u+i)-2E$, giving the same right side since $u+i=a-w$ and $y=0$. By (6) half the loss is at least
$$
                q+\binom{y+2}2+\max(1,L-w-y)(a-w)-R_w .
$$
On the integers $0\le y\le L-w-1$ the expression is nonincreasing. Its forward difference up to the endpoint is $y+2-(a-w)\le0$. From $L-w-1$ on it is increasing. The constraint in (6) therefore gives the lower bound $\Psi_w$, proving the lemma. $\square$

In particular under (5) positive cohomology is excluded on the required weight interval. The reduction to the signed strictly negative degrees [M (5)](../binary-all-rows/AllRows.md#2-reduction-and-notation) now applies before truncation. Above $a$ sites one omits incidence as in M.

## 4. Alternation in the transferred insertion

**Truncation.** At $m$ symmetric sites and $j=s-m$ free ones, use the estimates of [C, Section 3](../binary-profile/Profile.md#3-truncation-and-the-finite-boundary). For shear degree $v>0$ and second offset $d_0$, the word calculation gives loss at least $j(j-1)+2d_0$, unless the line has negative degree. At degree $-1$ it contributes nothing. At degree at most $-2$ and $q<L/2$ the same estimate still holds, and for $q\ge L/2$ the loss exceeds $2B$ by C (7) and (3). In fact for $m\ge L$ this last exclusion holds for both ranges of $q$, since
$$
        s^2+m^2/2-j-2p-2d_0+2
                \ge L^2-L+L^2/2-2p-2q+2>2B .
$$
Thus positive incidence degrees on retained first-page terms at $m\ge L$ are excluded. For $s>a$ the exterior weight estimate gives the same $j(j-1)+2d_0$ bound directly. At $v>V$ a strictly negative total degree requires $j\ge v+1$. Since $d_0\ge-v$, we get $j(j-1)+2d_0\ge v(v-1)\ge V(V+1)>2B$. The good truncation through degree $V$ therefore preserves the required negative cohomologies.

**Notation for the differential.** We use [M, Sections 2–4](../binary-all-rows/AllRows.md#3-initial-components-and-transfer-of-the-differential). At degree $c\ge L$ in each site, the vertical complex is the shear cochain complex extracting type $\nu$, modulo the invariants and truncated through $V$. Tensor it with $\bigwedge^j U_c$ at exterior degree $-j$, where $U_c=\operatorname{Sym}^c\mathbb C^2$. The outer differential $d$ absorbs one free binary site into the symmetric ones. At fixed $s$ the first page for the filtration by $m$ has terms
$$
                   N_m^v(c)\otimes\bigwedge^j U_c,\qquad \ell=v-j .
$$
All $1\le v\le V$ are internal by (3). At a nonzero position $m\ge L$ each string in $N_m^v(c)$ is of the form
$$
              U_{mc-p-2d_0},\qquad
              \nu_{v+1}-v\le d_0\le \nu_v-1-v .                              \tag{8}
$$
These are the shuffle bounds in [the repeated-root calculation (14)](../binary-veronese/Veronese.md#4-how-negative-degrees-arise). The offset filtration has the coefficient action of M (4).

Choose binary equivariant splittings in the vertical cochains, independent of the free arguments. Use the transfer of the differential and the maps $I,P_0$ of M (6), writing $P_0$ for the map denoted there by $P$. The insertion $A$ appends a free argument $Y$ with the multiplier
$$
          Y^{b'}\sum_{|J|=l}\prod_{\alpha\in J}(Y-z_\alpha)
$$
in the first-coordinate chart on the $s$ sites, with the alternation and signs of M (8). Take $l\le s$, $b'\ge0$, $l+b'\le c+1$. The output has $s+1$ sites at degree $c+1$. On the first page the transferred operation $P'_0 A I$ has error $P'_0 B_A I$ in anticommuting with the transferred differential, where $B_A$ simply absorbs the new argument. The prime denotes the output complex.

**Lemma 5.** This error is zero at vertical degree $v$ and exterior order $j$ whenever
$$
                           l\ge H-v+j .                                       \tag{9}
$$

**Proof.** In the expansion of $P'_0 B_A I$ let $r_1$ old free arguments be absorbed before $B_A$ and $r_2$ after it. Write $r=r_1+r_2$. The new symmetric count is $m+r+1$ and the output vertical degree is $u=v-r$. We may assume $1\le u\le V$.

We keep the alternating input on the $r$ old arguments together. Here is why this is legitimate even when $r_1,r_2$ are both positive. Realize an exterior product as the unnormalized alternating tensor. The horizontal differential is absorption of the **first tensor position**, with the sign from the cochain degree. Each vertical homotopy acts on the symmetric cochains alone. The multiplier at $B_A$ is symmetric in the remaining old free positions, so their alternation is preserved until their next absorption. Consequently we can take positions $1,\ldots,r_1$ before $B_A$, positions $r_1+1,\ldots,r$ after it, and the last $j-r$ as survivors. Fix coefficients of the input at the survivor positions. The remaining input on the first $r$ positions belongs to $\bigwedge^r U_c$, also across the division at $r_1$. Expanding the multiplier on labelled positions gives linear operations on this alternating input. It does not specify which original exterior vector occupies a position.

There are at least $e\ge l-(j-r)$ brackets with $Y$ on the nonsurviving slots. As in [M, Lemma 2](../binary-all-rows/AllRows.md#4-the-insertion-across-different-shear-degrees), group choices on the $m+r_1$ symmetric slots before expanding the coefficient there. Together with the $r_2$ labelled slots and $Y$, this multiplier has binary highest weight at most $m+r+c+1-2e$. It is an independent input to the equivariant composition on the symmetric cochains and absorbed slots. In particular the first $r_1$ absorptions can be applied before multiplying by this coefficient. The source on the $r$ positions has highest weight at most $rc-r(r-1)$ by alternation. Hence an initial offset $d_0$ can reach only offsets at least
$$
                     d_0+e+\binom r2 .
$$
This is the extra gain over the estimate using $r$ separate copies of $U_c$. By (8) and (9),
$$
 \begin{aligned}
       d_0+e+\binom r2
        &\ge \nu_{v+1}-v+H-v+r+\binom r2\\
        &\ge \nu_u-u+\nu_{v+1}-r+\binom r2
         \ \ge\ \nu_u-u .
 \end{aligned}
$$
Here $H\ge\nu_u+u$, $\nu_{v+1}\ge1$ and $r-\binom r2\le1$. This exceeds the largest offset at degree $u$ in (8). Every term vanishes. $\square$

**Leading spaces.** At fixed $m,v$ take the insertion thresholds for leading cycles and boundaries, respectively, to be
$$
                       K_Z=H-v,\qquad K_D=\min(H-v+1,q+m-L) .                             \tag{10}
$$
Indeed the right side of (9) is $H-\ell$ on an entire cycle of degree $\ell$ and $H-\ell+1$ on an entire preimage of a boundary in that degree. Apply Lemma 5 on the suffix starting at $m$ and on the prefix ending at $m$ respectively, as in M, Corollary 3. For the boundary we have also the second threshold in (10). A nonzero preimage term at $m'\le m$ has $m'\ge L$, hence has at most $j+m-L$ exterior arguments. The error vanishes on that term if $l\ge q+j+m-L$, by the proof of M, Lemma 2 using only $1-v\le d_0\le q-1-v$. Either threshold suffices. The insertion at the original position is the ordinary insertion on vertical cohomology. Thus leading spaces are preserved for $l\ge K+j$ with the indicated $K$. This is valid on every filtration interval.

Both thresholds satisfy $1\le K\le m$ and $K+v\le L+1$. The leading families are still preserved by coefficients, contraction and translation by naturality. All arguments of [M, Section 5](../binary-all-rows/AllRows.md#5-restriction-to-a-bound-on-the-free-degrees) now apply. In particular for $j\le v+1$ the affine filtration is exact at cutoffs $c\ge L$ since $K+j-2\le L$. In lifting the highest free coefficient on cycles we have $c+1\ge K_Z+j-1$. The assertions on affine cohomology and on primitive vectors follow as in M (12).

## 5. The finite comparison and the rank under incidence

**Returning to degree $c$.** The margin needed in [M, Section 6](../binary-all-rows/AllRows.md#6-from-the-affine-cutoff-to-finite-degree) at $m,c\ge L$, $j\le v+1$ is
$$
            (m-j)c-p-2d_0\ge(L-V-1)L-P+2V+2 .
$$
For $V\ge L/2$ this is positive by $(L-V)L\ge P$ from (4)–(5). For $V<L/2$ the expression decreases in $V$ and is positive even at $L/2$ by (3). Thus the primitive comparison gives the recurrence M (13) and the filtration of the finite leading boundary in degree zero. Using $K=K_D$, its factors are
$$
 \begin{gathered}
       U_{Mc-p-2w-kr}\otimes\bigwedge^r U_{c-k},\\
       M=m+t,\quad k=K+t,\quad r=v-t,\quad s=m+v,\quad
       w=d_0+\sigma,\quad 0\le t\le v .
 \end{gathered}                                                               \tag{11}
$$
Here $m\ge L+1$ since the transferred differential strictly raises $m$. The integer $\sigma$ is a sum of $t$ distinct members of $0,\ldots,K+t-1$. In particular $\sigma\le tL$, so the terminal primitive degree check in M holds. When $r=0$ the exterior factor is trivial.

**Positive incidence degrees.** It remains to verify the vanishing on (11) on the weight interval of Section 3. We use [the simultaneous incidence resolution (6)–(8)](../binary-incidence/Incidence.md#3-eliminating-the-free-factor) in the notation of M, Lemma 6. All section degrees at $c\ge s$ are nonnegative by the preceding check. The initial line degree is at least
$$
 \begin{aligned}
      M(k-1)-p-2w
        &\ge m(K-1)-P+2v+2+t(m-K)>0,
 \end{aligned}
$$
since $2\sigma\le2t(K-1)+t(t+1)$ and $K-1\ge\lceil P/L\rceil$. For the second entry in the minimum use $m\ge L+1$ and $P\le Lq$. At resolution order $z$ the middle twist is at least $i+1-k\ge-(s-i)$. Thus positive total degree requires $y=M-z\le k-2$ and
$$
                    i\ge z\ge M-k+2\ge\max(s-H+1,L-q+2).
$$
In the formula for the signed loss,
$$
           2w+(s-y)^2+z+r(2k-1)+F,\qquad
                    F=i(2u+i-2k+3+2y),
$$
the last polynomial is increasing for $i\ge z$ since $M\ge k$. Thus
$$
                        F\ge z(2u+M+y-2k+3).
$$
For nonnegative line degree, keep the term $2uz$. Since $s-y=z+r$, the remaining terms $2zr+r^2+r(2k-1)$ are nonnegative. This gives a lower bound for **half** the loss of
$$
 \begin{aligned}
      1-v+z(M-k+2+u)
        &\ge 1-v+(s-H+1)(a-H+1)\\
        &\ge (L-H+3)(a-H+1) .
 \end{aligned}                                                                \tag{12}
$$
Here $s\ge L+v+1$ and $a-H+1\ge1$. Also the first expression in (12) is at least
$$
    1-v+(L-q+2)(a-H+1)>(L-q+1)(a-H+1)
$$
since $a-H+1\ge s-L+1\ge v+2$. The better of the two bounds exceeds $B$ by (5). Degree $-1$ contributes nothing. For line degree at most $-2$ the corrected loss is greater than $M^2-2(p+w)$ by [C, Section 4](../binary-profile/Profile.md#4-the-rank-after-incidence-and-the-comparison). That calculation needs $M\ge k$ and the lower bound on $F$ even with $2uz$ dropped. By $\sigma\le tL$ the result is at least $L^2-2p-2q>2B$.

**Conclusion.** Section 4 proved the incidence vanishing on the first-page terms. Together with the boundary vanishing, the prefix-kernel argument in [M, Section 7](../binary-all-rows/AllRows.md#7-the-boundary-after-incidence) bounds the rank entering degree zero after incidence and yields M (16). The second endpoint of a string in the character calculation begins at least at $Lc-p-q+v+2>B$ by (3), and $nc-p-2B\ge0$ for $n,c\ge L$. Therefore the fixed-degree injection and marked rectangle comparison in M, Section 8 apply without further numerical restrictions. This gives M (19) with the present truncation and proves Theorem 3. $\square$

## 6. Consequences for a possible sequence of failures

**Proof of Corollary 2.** Follow [C, Section 6](../binary-profile/Profile.md#6-the-height-of-a-possible-failure) on a sequence of failures with $q\le(1-\delta)a$. We may take $q\ge3$, $L\le a$, and have
$$
 B=o(a^2),\qquad p<a^{9/5}(\log a)^5,\qquad
                  \sqrt B\ge\delta a/(10^4\log a)
$$
eventually. Consequently $V=o(a)$, $B/a\to\infty$, $D=o(B/a)$ and $P=o(B)$. In particular $a-Q-D\ge\delta a/2$ eventually.

If $L\le V+3D$ the claim follows. The same is true for $L\le q+D$, including $q\ge L$. Otherwise failure of (1) gives
$$
                  L\le q+D+\frac{B+P}{a-Q-D}=q+\frac{B}{a-q}+o(B/a).
$$
Indeed $0\le Q-q\le V=o(a)$. This proves (2) in all cases. When $L\ge\eta a$, the square-root branch is too small since $B=o(a^2)$. Multiplying the resulting bound for $L-q$ by $(a-q)/B$ gives the last assertion. $\square$

## 7. An unbounded separation with positive source

For every integer $n\ge64$ set
$$
 \begin{gathered}
       L=2^n,\qquad a=2L,\qquad b>a,\qquad
       d=2\left\lfloor\frac L{2n}\right\rfloor,\qquad q=L-d,\\
       \nu=(q,(2n)^{L-3}),\qquad B=q+L d,\qquad A=ab-p-B .
 \end{gathered}                                                               \tag{13}
$$
Then $T\ge S>0$. As $n$ increases we have $p/a\to\infty$ and
$$
       \frac{B}{(L-q)(a-q)}\ \longrightarrow\ 1,\qquad
       \frac{B}{(L-q)^2}\sim n .
$$
In particular the profile test in C does not suffice. The limit describes the scale reached by this argument. It does not assert that the comparison becomes false beyond this range.

**Proof.** We have $L/(2n)\le d\le L/n$, $q\ge3L/4>2n$, $P\le (2n+3)L$ and $B\le L+L^2/n$. Hence $D\le2\sqrt{nL}$ and $V\le L/4$, directly for $n\ge64$. Also
$$
           3LD+P+q\le 7\sqrt n\, L^{3/2}
                        <L^2/(4n^2)\le d^2 ,
$$
using $28 n^{5/2}<2^{n/2}$, true at $64$ and preserved by successive ratios. In particular $D<d/3$, $L\ge V+3D$ and $Q=q<L-D$. The product in (1) is
$$
              (d-D)(L+d-D)\ge Ld+d^2-3LD>B+P.
$$
The shape is a partition by $2B+p<L^2$. Theorem 1 gives the comparison.

For positivity take the polynomials $H_j,F$ in [C, Section 5](../binary-profile/Profile.md#5-positive-source-at-the-boundary) on $a$ sites. They are the symmetric sums of squared leading minors of order $j$ padded to degree two per site, and the sum over perfect matchings of products of squared binary brackets, respectively. They are nonzero simultaneously on real Vandermonde columns with distinct parameters. Let $X_i$ be the first letter of site $i$. Then
$$
          H_L^n H_3^{(q-2n)/2}F^{d/2}\left(\prod_i X_i\right)^{b-L}
$$
is a nonzero symmetric highest vector of degree $b$ in each site. Indeed the first two factors have total degree $q$ per site and add $q$ to rows two and three and $2n$ to rows four through $L$. The matching factors add $a d/2=Ld$ to row two. This gives the required shape. The two limits follow from $d\sim L/n$. $\square$

For a smaller example of the more precise test, take $a=21$, $b=22$, $L=15$, $\nu=(11,4,3,2^{10})$ and $B=40$. Here $V=9$, $H=13$, $\min_w\Psi_w=44$ and the other threshold in (5) is $45$. The [finite ordinary check](ordinary.txt) gives $S=92675832421194$ and $T=162514028085559$. For comparison, the endpoint $(L-q)^2$ of the column-height criterion is only $16$, against $2B=80$.

The argument still requires $q<L$ and more room when $L$ is small compared with $\sqrt{2B}$. It does not resolve the case of general shapes.
