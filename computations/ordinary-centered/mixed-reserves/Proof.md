# A single area bound beyond column $a+2$

Research draft of 31 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending. The threshold in this argument is asymptotic.

## 1. Statement and method

Let $a<b$, $\lambda\vdash ab$, $L=\log(2a)$, and put
$$
        S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],
        \qquad B_j=\sum_{i\ge2}(\lambda_i-a-j)_+ .
$$

**Theorem (proposed).** For all sufficiently large $a$, at every height and gap and for either parity, we have
$$
                       B_2\le 10^{-10}a^{2/3}
                    \quad\Longrightarrow\quad S\le T .           \tag{1}
$$
Rows of length $a+2$ contribute nothing to the bound. More generally, a sufficient condition is the existence of an integer $C$ such that
$$
      a^{1/3}\le C\le\frac{\sqrt a}{10^4L^{5/2}},\qquad
      B_2\le10^{-10}C^2,\qquad
      (\lambda_2-a)C\le10^{-9}a .                                  \tag{2}
$$
Indeed the hypotheses of (1) imply (2) with $C=\lceil a^{1/3}\rceil$ eventually, since $\lambda_2-a\le B_2+2$. The unrestricted comparison remains open.

We use [the mixed comparison](../mixed-cutoff/Proof.md) (M), its [cutoff lemma](../mixed-cutoff/Cutoff.md) and [profile bounds](../mixed-cutoff/Profiles.md). While M permits a linear area in a shorter range of second rows, (1) permits a longer second row when the total area is smaller. The key difference is that the largest exceptional row may exceed both the cutoff and the number of higher sites. We apply branching in a cyclic order to the high degrees so that earlier degrees supply enough room for the next step. When too few different degrees occur we split some sites. A monotone choice of the new degrees controls collisions. One simultaneous transfer deals with all exceptional marks.

## 2. Estimates and notation

Use M §§1–4, including the cited [moving-column comparison](../past-column-two/Proof.md). By (2) we have $B=B_2\le a/200000$ and $\lambda_2-a\le B+2\le2^{-36}a$ eventually. On a supposed failure we have $\ell(\lambda)\le a$, $a$ even,
$$
     g=b-a\in\{1,2\},\qquad s=\lambda_2-a\ge3,
          \qquad B_1>a-a/200000 .
$$
Pad to $a$ rows and put
$$
 \begin{gathered}
  c=a+2,\quad f=s-2,\quad d=2-g,\quad N=\lambda_1-c,\qquad
  \kappa=(c-\lambda_a,\ldots,c-\lambda_2)_+,\quad
  \tau=(\lambda_2-c,\ldots,\lambda_a-c)_+,\\
  H=\ell(\kappa),\qquad \delta=(N,\tau),\qquad v=N+B .
 \end{gathered}
$$
Then $H<a/100000$, $\tau_1=f$, $|\tau|=B$, $|\kappa|=da+v$. As in M, $\lambda_1=O(aL)$, $v>a/20$ and $N>a/21$. Indeed the estimates in M §§2–4 here require only the reductions just listed and the small upper bound on $B/a$.

Use the cutoff $C$ of (2) and set
$$
     D=\frac{a}{10^4 C},\qquad K=\lfloor C/10^4\rfloor.
$$
We have $D\ge\sqrt a L^{5/2}$, $D=o(a)$, $C=o(D)$, $CD=a/10^4$, $s\le D/10^5$, and $KC\ge 10^4(B+1)$ eventually.

The large-profile bound of [M, Profiles §2](../mixed-cutoff/Profiles.md) still holds with this $D$. We give the details of the parameter change. Use $V=\lfloor D/1000\rfloor$, increments based at $\lceil\sqrt a L\rceil$ and lists of length $\lceil L^{5/4}\rceil$. Now $s\le.02 V$ and $s+a^{.2}\le .03V$, which suffice throughout as in [the moving-column argument](../past-column-two/Proof.md), §5. Indeed the donor count and the sum of the larger payment counts are $O(aL/D)$ since every donor has excess at least $9V$. These bounds are no larger than those in M. The initial grouped receivers have size at most $.03V$ and take small increments $o(V)$ or larger increments between $1.25V$ and $2.25V$. The running bounds leave the same final donor intervals, with the mandatory low positions in the first list as before. The total excess bound is still $O(aL)$, the occupied-size count in the reversal is $O(\sqrt a)$, and the small payments per donor still cost $o(V)$. The same final count and centered triple apply.

## 3. The two characters

We recall the input to the comparison in sufficient detail to specify its multiplicities. Let $X,Y$ have dimensions $H+g,\ell(\delta)$, respectively. Write $Y=1+Y_*$ when branching off its first letter and setting that letter equal to one. In the following, products of equal factors at a specified type use symmetric powers. That is, $e$ occurrences of a module $A$ at that type give $\operatorname{Sym}^e A$. Complete functions stand also for the corresponding symmetric powers.

**Source.** After the terms bounded by $o(1)T$ are put aside, M §5 gives an upper bound by summing over multisets on $a-1$ positions with
$$
    i=d+j+m,\qquad 0\le j<D,\quad 0\le m\le f,\quad
    \#\{j>0\}<D,\qquad \sum j=N+d,\quad\sum m=B.                  \tag{3}
$$
We take joint types $\kappa,\tau$ in $X,Y_*$ in the grouped products of
$h_i(X)h_m(Y_*)$, grouped by $(i,m)$. Call $m$ the mark of a position. M §5 obtains (3) by restricting a transposed highest vector to two blocks of letters, then transposing in the two blocks separately. It needs no bound on $f$ relative to $C$.

Let $\gamma$ be the multiset of $i>C$ and write $r$ for its length, $|\gamma|$ for its sum. These positions are called high. We have
$$
            450C<\frac a{22D}<r\le D+B/(C-1)\le 2D .                   \tag{4}
$$
Indeed the lower positions account for at most $CD$ of the sum of $j$, and each high one contributes less than $D$. A high one with $j=0$ has $m\ge C$. Put $U_0=v+d-|\gamma|+dr$. It is the sum of $i-d$ on the lower positions and is at most $B+CD<a/9000$ eventually.

Take a contributing $X$ label $\rho\subseteq\kappa$ on the low positions. At $g=1$ write $\rho=(c-t,\nu)$ and at $g=2$ use $t=0,\nu=\rho$. Split $X=P+Z$ into a binary and a remaining alphabet. The low coefficient is computed at type $\nu$ on $Z$ as in M §6. Besides the high groups there are now the low groups indexed by triples
$$
   (i,u,m),\qquad d+1\le i\le C,\quad 0\le m\le\min(f,i-d),
              \qquad 0\le u\le i\ (g=1),\quad u=i\ (g=2).           \tag{5}
$$
Their factors are $h_u(Z)h_m(Y_*)$. In fact the positions with $i=d$ give the ground power used for the branching in M, and the other low sites give (5). The ground count is determined by the other counts. For this calculation the interlacing cutoff at gap one holds since $a-1-r-U_0>2U_0$, using $r=o(a)$ and $U_0<a/9000$. In particular $t\le3+r+U_0$ and $|\nu|\le2U_0$. The high factors retain the $X$ alphabet. The joint multiplicities in the second alphabet are preserved when the high and low parts are combined.

**Target.** We may use any high multiset $\beta$ of degrees greater than $C$. The summands of different high multisets add, with nonnegative coefficients. Indeed M §6 and [the cutoff lemma](../mixed-cutoff/Cutoff.md) apply with $L^2$ as metric parameter. For all such profiles the total $X$ degree is $O(aL)$, the high count is $O(aL/C)=o(a)$, the cutoff losses are $O(aL/C+aL^2/\sqrt C)=o(a)$, and the dimension sum is at most $a/100000+B+3$.

We will take $|\beta|=|\gamma|$ and $r'= \ell(\beta)\in[r,r+K]$. Use the low $X$ type $(c^g,\rho)=(c,c-t,\nu)$ and the high module
$$
          W_\beta(X,Y)=
                 \prod_{i>C}h_{n_i(\beta)}[h_i(X)h_{i-2}(Y)]       \tag{6}
$$
with counts $n_i$. At a common high $X$ type $\xi$, the restoring multiplicity is unchanged by the translated skew diagrams in M (10). The low $Y$ degree is
$$
            U=v-|\beta|+2r'=U_0+gr-d+2(r'-r)<a/8000\quad\text{eventually}.
$$
Hence $t+3U+|\nu|\le c$. We may evaluate the low coefficient using M (5)–(6). Namely we take the type $\nu$ in $Z$ and $Y$ degree $U$ in the $\mathrm O_2$ invariants of
$$
              h_t(P)\,\mathcal S[\mathcal A_C],
$$
where $\mathcal S$ denotes the symmetric algebra. Write $V_h$ for the pair of isotropic monomials of binary weights $\pm h$ for $h>0$, and $V_0$ for the trivial line. At $p\ge4$, $p\le C$, the alphabet $\mathcal A_C$ contains separate summands
$$
     V_h\,h_u(Z)h_{p-2}(Y),\qquad 0\le u\le p,\quad
               0\le h\le p-u,\quad h\equiv p-u\bmod2.             \tag{7}
$$
At $p=3$ we may use $h=3-u$ for $0\le u\le3$. The final $Y$ label required on the product with (6) is $\delta$. All $Y$ factors remain polynomial throughout the branching calculation.

## 4. Making room for branching

Perform the construction at a fixed $\rho$, with the high counts of $(i,m)$ and low counts of $(i,u,m)$ given. If $\gamma$ has at least $K$ distinct degrees, use $\beta=\gamma$.

Otherwise choose $K$ high positions with $j>30C$. They exist because the sum of $j$ at the remaining smaller values is at most $30CD=.003a$, while $KD\le10^{-8}a$ and $N>a/21$. Make the selection deterministically and list them by weakly increasing $i_1,\ldots,i_K$, breaking ties by mark. Separate these positions by polarization, injectively by multiplication back. For each of them replace
$$
             (i_l,m_l)\quad\text{by}\quad
               (w_l,0),\ (i_l-w_l,m_l),\qquad 3C\le w_l\le10C .
$$
Choose $w_l$ strictly decreasing. The other new degrees $i_l-w_l$ are then strictly increasing and exceed $20C$. Require all new degrees to avoid every degree of $\gamma$. This gives $\beta$ with $r'=r+K$ and at least $K$ but fewer than $3K$ distinct degrees. It preserves the total high degree. Each replacement gives a joint injection since $h_{i_l}(X)$ is a summand of $h_{w_l}(X)h_{i_l-w_l}(X)$ and the second new position retains the whole mark. Both new positions have $m\le i-2$ in their new degrees by $j>30C$. None of the new groups needs any identification with other factors.

There are at least $128^K$ splittings per such input. Start with $w_0=10C+1$ and at step $l$ allow the first 128 admissible integers below $w_{l-1}$ in decreasing order. Over the whole sequence, at most $K$ integers are skipped because a proposed $w$ is occupied, since they are scanned in decreasing order. At most $K$ more are skipped because $i_l-w$ is occupied, since these are scanned in increasing order, also across steps. Thus $130K<7C$ leaves enough choices.

Conversely specifying which two sets of $K$ degrees of $\beta$ came from the split costs at most $2^{6K}=64^K$ choices. Decreasing order on the first set and increasing order on the second recover the matching. Once marks are known this recovers the whole input in the high factors and every choice of $w_l$. In particular we need not record the $K$ individual marks. The case requiring no split has one choice in each direction.

## 5. The marks that do not fit

For a low pair $(i,u)$ use the assignment of M §7 to a distinct $(p,u,h)$ in (7), with one modification. At $g=1$ use $F=C-3$ in its rule. Explicitly, use $p=i+1$ through $i<F$ and also at $(F,F-1)$, otherwise $p=i$. At $p=3$ take $h=3-u$. For $p\ge4$ take the smallest possible $h$ except for the larger $i$ at duplicated $(p,u)$, where we increase it by two. The duplicates only occur at $p=F,\ u\le F-2$ or at $p=F+1,\ u=F-1$. At $g=2$, where $u=i$, take $p=i+2$ through $i=C-2$ and $p=i$ above that, with $h=2$ at $i=1$ and $h=0$ otherwise. In both cases
$$
                    p-2\le i-d,\qquad h\le3.
$$
For high positions of $\beta$ use $p=i$.

We want the mark on each position to be at most $p-2$. If it fails, then $p=i\ge C-3$ and $m\ge i-1$. We give a single operation on **all** sufficiently large marks that attains the required inequality while preserving the symmetric groups.

There are at most $2B/C\le 2\cdot10^{-10} C$ positions with marks at least $C/2$. Thus there is an integer $z$ between $\lceil C/2\rceil$ and $\lfloor 2C/3\rfloor$ such that neither $z$ nor $z+1$ is any mark. Choose the least such $z$. Lower each mark $m>z+1$ by two, and leave all others unchanged. Write $m'$ for the result and $E$ for the total decrease. Now
$$
              0\le m'\le p-2,\qquad E\le 4 B/C\le C/100 .
$$
The change is strictly increasing as a function of the occupied marks, and invertible on them given $z$.

With a new receiver of degree zero, the whole product on the source injects into the product with corrected marks tensored with **one** factor $h_E(Y_*)$. Indeed on labelled symmetric powers use the map
$$
         \bigotimes_l h_{m_l}(Y_*)\ \longrightarrow\
          h_E(Y_*)\bigotimes_l h_{m_l'}(Y_*),\qquad
             \prod_{m_l>z+1}(u\cdot\partial_{y_l})^2 ,              \tag{8}
$$
where $u$ denotes the new position and the product acts by transfers into it. At each transfer the donor after transfer has degree at least $z$ while the receiver has degree at most $E<z$. Hence each step is injective by the two-position $\mathfrak{sl}_2$ strings. More explicitly the weights of the diagonal torus on two position variables give their bidegrees, and a power of the lowering operator is injective until the two degrees have been interchanged. The transfers commute, so the product is equivariant under permutations of equal positions. With the $X$ or $Z$ factors carried along, restrict to the symmetric groups required in each product. No distinct groups are merged since the mark change preserves strict inequalities. This proves the asserted injection with all multiplicities.

If $E>0$, take the additional low summand $(p,u,h)=(E+8,0,6)$ in (7). It is available since $E$ is even, $E+8\le C$, and all earlier assignments used $h\le3$. After branching $h_{E+6}(1+Y_*)$ contains $h_E(Y_*)$. Its cost is $E_*=E+6$. For $E=0$ use no additional summand, with $E_*=0$.

## 6. Many copies of the low character

Fix the counts $e_{i,u}$ of pairs in (5), ignoring marks, that can supply $Z$ type $\nu$. Apply the one-row Cauchy selection of M (14) to (7). The resulting nonbinary product is
$$
      A(Z,Y)=h_{E_*}(Y)\prod_{i,u}h_{e_{i,u}}[h_u(Z)h_{p-2}(Y)].   \tag{9}
$$
In each symmetric power we have kept the $Z$ and $Y$ factors together. The corresponding binary factors are $h_t(P)$, the powers $S^{e_{i,u}} V_h$ and, if $E>0$, one $V_6$.

The remaining $Y$ degree satisfies
$$
   R=U-E_*-\sum_{i,u}e_{i,u}(p-2)
             \ge gr-d+2(r'-r)-E_*\ge r'/2>200C.                   \tag{10}
$$
Here $\sum e_{i,u}(i-d)=U_0$ and we used (4). The low orthogonal invariants at the required $Z$ type supply at least $2^{\lfloor C^{1/3}\rfloor}$ copies of $A(Z,Y)h_R(Y)$ at that type.

To see this, for each $1\le j\le\lfloor C^{1/3}\rfloor$ either omit or take an opposite-weight pair in $(p,u,h)=(8+2j,0,8)$. These degrees lie below $C$, and even using every pair costs only $O(C^{2/3})=o(R)$. In the initial binary factors pick monomials as in M §8, taking weight zero for even powers of a pair and either sign for odd powers, also using weight zero or one of $\pm1$ in $h_t(P)$. The signs can make the total $w$ satisfy $|w|\le6$. It has parity $R$ since $\sum e_{i,u}u=|\nu|$ in any needed term, $h\equiv p-u\bmod2$ and $2c-t+|\nu|=2(b-r')+U$.

Use the three unused summands
$$
                      (4,0,4),\quad(5,0,3),\quad(6,0,2)
$$
as in M §8. To correct $w$, use $|w|$ pairs of opposite signs in weights three and two, at total cost $7|w|$, each pair changing the sum by one in the desired direction. The remaining cost is even and eventually greater than six, hence is a sum of fours and sixes. Supply it by equal and opposite weights in the first two unused summands.

Reflection exchanges opposite weights without signs, so averaging a weight-zero monomial gives a nonzero invariant. As in M, for the summands used to fill the cost $R$, the one-row Cauchy choice followed by ordinary multiplication of symmetric powers supplies the entire factor $h_R(Y)$. This includes the optional pairs in $V_8$. Their independent inclusion choices give the asserted number of different multidegrees, each separate from the summands used in (9). This proves the claim.

## 7. Successive branching

We give the argument with the other alphabet characters as coefficients throughout. Here is the elementary step. Let $P_0,P_1$ be nonnegative integers and $\omega_0,\omega_1$ partitions in $\dim Y-1$ letters. Suppose $P_1\ge P_0$, $P_0\ge(\omega_1)_1$ and $(P_0,\omega_0)$ is a partition. For any polynomial character $D_*(Y)$ homogeneous of degree $P_1+|\omega_1|-P_0-|\omega_0|$,
$$
 [s_{(P_1,\omega_1)}(Y)]\,s_{(P_0,\omega_0)}(Y)D_*(Y)
      =[s_{\omega_1}(Y_*)]\,s_{\omega_0}(Y_*)D_*(1+Y_*).          \tag{11}
$$
If $\omega_0$ is not contained in $\omega_1$, both sides are zero. Otherwise the first row of the skew shape shares no column with $\omega_1/\omega_0$. Thus the skew character is $h_{P_1-P_0}s_{\omega_1/\omega_0}$. The formula follows by taking its scalar product with each Schur summand of $D_*$, using the branching rule for the single additional letter. The cases of an empty first skew row or empty tails are included.

Write $W_\beta$ as the product of the factors $W_j$ belonging to its $l$ distinct degrees in some cyclic shift of increasing order. Each $W_j$ includes **all** occurrences of that degree. Let $Q_j$ be its $Y$ degree, and let $b_j$ be the total corrected mark among those positions. Then
$$
        l\ge K,\qquad Q_j\ge C-1,\qquad
       0\le b_j\le Q_j,\qquad \sum b_j\le B,\qquad B/K<C/10.
$$
Choose a shift such that
$$
           M_j=\sum_{h\le j}b_h\le jC/10\qquad(1\le j\le l).
$$
Indeed subtract the average from each $b_h$ and start just after a maximum of the cumulative sums. The centered list sums to zero, and each prefix of the shifted list has sum at most zero. Fix a choice in case of ties.

Start with $P_0=R$ and an empty tail. After using $W_1,\ldots,W_j$ put
$$
                P_j=R+\sum_{h\le j}Q_h-M_j .
$$
These numbers are nondecreasing. At each step we have $P_{j-1}\ge M_j$ by (10) and the prefix bound, using $Q_h\ge C-1$. Thus (11) applies to every output tail of size $M_j$, with $D_*=W_j$. Starting with $h_R(Y)$, it supplies all the character components of the product of $W_h(X,1+Y_*)$ with the given degrees $b_h$ in $Y_*$, including all their Schur multiplicities.

For the last step, $P_l\ge R+K(C-1)-B\ge f=\tau_1$. Also $P_l\le N$. Indeed $A(Z,1+Y_*)$ in (9) permits the remaining $B-M_l$ letters of $Y_*$, counting both the corrected low marks and the $E$ letters transferred to the new factor in (8). Its $Y$ degree before branching is $v-R-\sum Q_j$, so $v-R-\sum Q_j\ge B-M_l$ gives the assertion. Apply (11) once more from $P_l$ to $N$ with $D_*=A(Z,Y)$ and final tail $\tau$.

This comparison holds **simultaneously for all admissible lists of mark counts with the same shift**. In fact at fixed intermediate label $(P_j,\omega_j)$ the size of the tail determines $M_j$. Distinct lists of $b_j$ therefore use disjoint paths of intermediate labels in successive Schur multiplication, even if their final labels agree. Each such path contributes additively by complete reducibility. For fixed $b_j$, different choices of mark counts at the same high degree are separate summands after branching each $h_{i-2}(1+Y_*)$ and applying the direct sum rule for symmetric powers. The same holds for the low groups in (9), where we take $Y_*$ degree $E$ in the extra factor. This proves the required simultaneous statement, with $X$ and $Z$ characters still attached.

## 8. Accounting for all assignments

Fix a target high profile $\beta$, a low $X$ label $(c^g,\rho)$, and the counts $e_{i,u}$ in the distinguished summands from (7). These define a direct portion of the target coefficient. Indeed the positive splitting in §3 separates $\beta$, and different low $X$ labels separate $\rho$. For each used low label the invariant formula applies. The counts in the distinct summands assigned to $(i,u)$ are preserved by the binary invariants, and the remaining summands have nonnegative coefficients. Call the total for this portion $T_*$.

Fix the following additional data.
* Specify whether or not splitting was used. In the splitting case give the two subsets of degrees from §4.
* Give $z$, the total $E$, and the shift in §7.

Apart from the two subsets there are only polynomially many choices in $a$. For one fixed record, the counts of corrected marks after branching determine the input and its assignment. Undo the mark change using $z$, and in the splitting case match and merge the two sets by §4. Restore the ground count using $a-1$ sites. This determines all the $j$ as well. There was no choice of ordered copies in an initial symmetric group.

Consequently the simultaneous statement in §7, followed by extraction of $\nu$ and restoration of the high $X$ labels by the translated skew diagrams of §3, gives
$$
  \sum_{\text{assignments with one record}}\text{source contribution}
                 \ \le\ 2^{-\lfloor C^{1/3}\rfloor} T_* .
$$
The injections at the individual assignments are the splittings in §4 and the simultaneous transfer (8). The number of copies comes from §6. For different records we allow complete overlap in the target.

Sum over records and the direct target portions. For the unsplit inputs the result is at most $a^{O(1)} 2^{-\lfloor C^{1/3}\rfloor}T$. For the split ones there are at most $64^K$ additional records at each target, whereas each initial contribution was counted at least $128^K$ times. Their total is therefore at most
$$
                 a^{O(1)} 2^{-\lfloor C^{1/3}\rfloor}
                              (64/128)^K T .
$$
Both bounds are $o(1)T$ since $C\ge a^{1/3}$. Including §2 would give $S\le o(1)T$ on a failure. This contradiction proves (2) as a sufficient condition and hence (1). $\square$

The bound on $B_2$ relative to $C^2$ is used twice. It leaves a gap among the marks in §5 and makes their average over the distinct high degrees small enough for §7. The bound on the second row relative to $a/C$ keeps the large-profile argument available in §2.
