# One four followed by threes and twos

Research draft, 28 December 2026. Work over $\mathbb C$ in characteristic zero. Independent review is pending.

## 1. Result

**Theorem 1.** Let $1\le a\le b$. For every partition $\lambda=(A,B,4,3^v,2^w)$ of $ab$ with $v,w\ge1$,
$$
                   [s_\lambda]h_b[h_a]\ \ge\ [s_\lambda]h_a[h_b].
$$
There is no further restriction on the first two parts, the height or the gap. The unrestricted conjecture remains open in this work.

Use the notation
$$
 \nu=(4,3^{r-1},2^w),\quad r=v+1,\quad
 m=r+w,\quad L=m+2,\quad M=m+3,\quad p=|\nu|=3r+2w+1 .
$$
Write $U_j=\operatorname{Sym}^j\mathbb C^2$, $[j+1]=U_j$, $[0]=0$, $[-j]=-[j]$, $G(n,t)=\operatorname{Sym}^t U_n$, and $E_i^n=G(i,n-i)=\bigwedge^i U_{n-1}$. Negative powers are zero. Write $\succeq$ for comparison of all binary irreducible multiplicities, and call a character genuine if it is nonnegative in this order.

Let $K_{n,c}$ collect the ordinary multiplicities in $h_n[h_c]$ on $U_{A-B}$ at shapes $(A,B,\nu)$ with $A\ge B\ge4$. It is the kernel of the shears adding binary letters to transverse ones, in transverse type $\nu$. On $s$ sites let $P_{s,c}$ be the image of this kernel on setting the pure binary generators to zero. This retains monomials with positive transverse degree on every site. See the [single-four setup](../single-four/Proof.md#1-setup).

We reduce the proof to the comparison of these images. Two consecutive site counts have relations extending beyond the middle degree. The useful identity expresses their alternating sums in terms of two previously studied comparisons at each count. At the second count this costs a specified character of generators. Section 4 proves that the necessary generators exist by an expansion using three full determinant columns.

## 2. The row and its occupied image

Assume $b>a\ge L$ by equality on the diagonal and Pieri below the length. By [Lemmas 2 and 3 of the single-four calculation](../single-four/Proof.md#3-the-positive-shear-terms), in the full shear complex for $c\ge2$ there is a single positive cohomology row of height $r$. Its character is $U_{nc+\beta}$ starting at $n=M$, where
$$
                     \beta=r+1-2M .
$$
This includes the low-degree transition and the binary multiplication actions. The [one-row correction criterion](../hook-classification/Proof.md#2-the-criterion-at-every-gap) gives
$$
 K_{b,a}-K_{a,b}\succeq\sum_{s=L}^p
          \big(G(a,b-s)P_{s,a}-G(b,a-s)P_{s,b}\big).                         \tag{1}
$$
Indeed $4\le L-1$, and the bracket lengths in the hook comparison there are at least $(M-1)a+\beta+1\ge4$. No two rows need separating. We may omit terms $s>a$, since they contribute only on the target.

For fixed $s$ use the basis $G(s,c-g)$ in the binary degree $c$. A numerator $\sum_g V_g T^g$ stands for $\sum_g V_g G(s,c-g)$, or equivalently the Hilbert series multiplied by $\sum_j(-1)^j E_j^{s+1}T^j$. The twist of a coefficient at $g$ is $h=s-g$.

### First site and later rows

At $s=L$ we have $P_{s,c}=K_{s,c}$ for $c\ge3$. In fact the positive row starts later and deletion of a site leaves no kernel. By [the first-site identity (2)](../single-four/Proof.md#5-two-first-site-identities) this gives
$$
                  P_{L,c}=[r] E_w^{L-1} G(L,c-L+w-1).                        \tag{2}
$$

At $s=M+J$ with $J\ge0$ the occupied hypercohomology for $c\ge2$ has the image $P_{s,c}$ in degree zero and, only if $J\le r$, a term
$$
       B_c=G(J,c-J)\,U_{M(c-2)+r+1-J}                                       \tag{3}
$$
in degree $r-J$. Take zero if $c<J$. When $J=r$ the assertion is a degree-zero extension with submodule $P$ and quotient $B$. Here $P_{s,2}=0$ since the full kernel at two vanishes for $r\ge2$.

To verify this apply the [outer Koszul calculation](../single-four/Proof.md#6-a-single-positive-row). The pure-site exterior differential computes the line evaluation on the positive row. The initial line twist is $M(c-2)+r+1$ and the surviving twist is this minus $J$ when $J\le c$. Both are nonnegative. Thus the quotient by the row of shear kernels has only (3), at exterior index $J$. The kernel row is in nonpositive degrees and has occupied image in degree zero, giving the asserted description by the exact sequence. In particular at $J\le r$ the quotient has no negative cohomology and the Euler characteristic of the kernel row gives
$$
               P_{s,c}=\sum_{i=0}^{s-L}(-1)^i E_i^{c+1}K_{s-i,c}.            \tag{4}
$$
The action of $R_s=\operatorname{Sym} U_s$ on (3) is by restriction to forms $x^M W$ with $x$ linear and $W$ of degree $J$, by the same evaluation calculation.

### Relations and the Euler numerator

At twist $c=1$ the occupied hypercohomology vanishes since $s\ge M\ge v+5$, by [the argument at the low twists](../single-four/Proof.md#low-twists-and-the-inner-koszul-complex). At $c\le0$ it vanishes below degree $s$. Thus the inner Koszul calculation there gives the numerator of $P$ as
$$
        \sum_{g=3}^{s+1}F_g T^g+
             \sum_{i\ge k}(-1)^{i-k}\sum_g
                 (\operatorname{Tor}^{R_s}_i(B,\mathbb C))_g T^g,
             \qquad k=r-J+1,                                                 \tag{5}
$$
with genuine $F_g$. Omit the Tor sum if $J>r$, and use (3) starting at $c=\max(2,J)$. Indeed below height $s$ the differential from height $k-1$ at $k\ge2$ identifies $\operatorname{Tor}_{k+j}B$ with $\operatorname{Tor}_j P$ for $j>0$ and injects at $j=0$. Higher rows can reach only the column of generators, at internal degrees at most $s+1$. At $k=1$ one uses the exact sequence of the extension, whose middle module is free. When $J>r$ only the free part remains.

Write $\mathcal E$ for the occupied shear Euler character at large $c$. Its numerator is the first sum of (5) plus
$$
          \sum_{i<k}(-1)^{k-1+i}\sum_g(\operatorname{Tor}_i B)_g T^g           \tag{6}
$$
when $J\le r$. Indeed its series at $c\ge2$ is $P+(-1)^{k-1}B$ in that case. We show next that (6) only uses $g\le s-2$. Section 5 then identifies the coefficients of the free part at shifts $s+1$ and $s-1$.

## 3. The three ranges of the relations

Use $s=M+J$, and let $N_g$ be the whole numerator coefficient at $T^g$ in (5).

### The row at J equal to zero

Use the [line resolution](../two-sites/Proof.md#the-modules-for-both-expressions) with starting twist $r+1$ and degree two. At exterior index $i$ the line term has signed length $r+2-i$, exterior character $E_i^M$ and shift $2+i$. A positive length gives Tor in index $i$, a negative one in index $i-1$ with absolute length. This follows by twisting the $i$th exterior power of the evaluation kernel $U_{M-1}\mathcal O(-1)$ and using the two cohomology groups of the line.

Here $k=r+1$. Thus (6) stops at $r+2\le s-2$. With $j=M-i$ the second sum in (5) is
$$
           \sum_{j=0}^{w+2}(-1)^{w+2-j}
                    [j-w-1] E_j^M T^{s-j+2}.                               \tag{7}
$$
In particular the last two shifts can be $s+1,s+2$ before taking the Euler characteristic.

### The row at J equal to one

Now $s=M+1$, $k=r$. The module (3) begins in degree two. Use [the truncated line computation](../end-twos/Proof.md#4-the-term-at-m1) with its number of threes equal to $r+1$ and number of twos equal to $w$. These parameters give exactly $M$, and its line twist at degree one is $-w-3$. At internal degree $g$ and $l=g-1\ge0$ the result is
$$
 0\longrightarrow(\operatorname{Tor}_{g-2}B)_g
  \longrightarrow [w+2+2l]E_l^M
  \longrightarrow [w+2]E_l^{M+2}
  \longrightarrow(\operatorname{Tor}_{g-3}B)_g\longrightarrow0 ,
$$
with no other indices. This uses the first cohomology at module degree one. By Lemma 3 of that calculation the first term vanishes for $g-2\ge r+1$. In particular (6) stops at $r+2\le s-2$. For all $g\ge r+3$ write $h=s-g$ and
$$
            K_h(q)=[q+2]E_{h+2}^{M+2}-[2M+q+2-2h]E_h^M .
$$
These $K_h(q)$ denote coefficients in this section, distinct from the ordinary modules $K_{n,c}$. At such $g$ equation (5) reads
$$
                     N_g=F_g+(-1)^{w+1-h} K_h(w).                            \tag{8}
$$
For $g<r+2$ it gives $N_g=F_g$. At the remaining degree $r+2$, Section 4 proves
$$
                           N_{r+2}\succeq[r+2]E_r^M .                       \tag{9}
$$

### Recombination

Define the polynomials at the two site counts by
$$
 \begin{aligned}
 R_0(q)&=\sum_{j=0}^q(-1)^{q-j}[q+1-j] E_j^M T^{M-j+2},\\
 R_1(q)&=\sum_{h=-2}^q(-1)^{q-h}K_h(q)T^{M+1-h}.
 \end{aligned}
$$
At $J=0$ the expression (7) is exactly
$$
                           R_0(w+2)+[2]R_0(w+1).
$$
At $J=1$ the nonfree terms of (8) together with the right side of (9) at its specified degree are exactly
$$
                           R_1(w+2)+[2]R_1(w+1).
$$
Both assertions follow from $[d+2]-[2][d+1]=-[d]$ and the alternating signs. The coefficient at the first shift of $R_1(w+2)$ is
$$
          K_{w+2}(w+2)=[M-w-1]E_{w+3}^M=[r+2]E_r^M
$$
by [the Gaussian recurrence for these coefficients](../two-sites/Proof.md#2-shifting-the-second-site). This is why the cost in (9) suffices.

We will use the positivity of the comparisons for $R_0(q),R_1(q)$ separately at $q=w+1,w+2$. The number $M-q-2$ playing the role of the earlier number of threes is respectively $r,r-1$, both positive.

### Remaining rows

If $2\le J\le r$, put
$$
               \rho=M-k=w+2+J,\qquad K=\rho J-2M+1.
$$
The second sum in (5) is
$$
 [\max(0,K)] E_\rho^M T^{s-\rho}
 +\sum_{h=0}^{\rho-1}(-1)^{\rho-h}[K-(\rho-h)(J+1)] E_h^M T^{s-h}.          \tag{10}
$$
Indeed the initial line twist is $D_0=M(J-2)+r+1-J\ge0$. The [Koszul calculation of the repeated-root module](../shared-row/Proof.md#22-koszul-homology-of-the-repeated-root-module) gives at exterior index $i$ the factor $E_i^M$, shift $J+i$ and signed length
$$
                 D_0+1-i(J+1)=K-(i-k)(J+1).
$$
The positive and negative cases give Tor in indices $i,i-1$ as before, so just the positive part enters at $i=k$. Formula (10) follows on setting $h=M-i$. In (6) the shifts are at most $J+k=r+1\le s-2$, as required.

## 4. The generator at the cutoff

Let $s=M+1=r+w+4$. We prove (9). Since $1\le r$ we can use (4) throughout. The first site $L$ starts at degree $r+3$ by (2). Therefore
$$
 N_{r+2}=\sum_{e=1}^2\sum_{l=0}^{r-1}(-1)^{l+2-e}
             E_l^{s+1}E_{2-e}^{r+3-l}K_{L+e,r+2-l}.                         \tag{11}
$$
The omission of degree two is valid since $r\ge2$. We calculate (11) at all $r,w$ in the theorem.

### Three columns and a marked slot

At $n=L+e$, $c=r+2-l\ge3$, put $d=c-3$ and $\delta=(3^e,1^w)$. On the Grassmannian with $n$-dimensional site space $W$ use the tautological sequence
$$
                       0\to A\to W\mathcal O\to B\to0,\qquad\dim B=2 .
$$
As in [the calculation with three full columns](../single-four/Proof.md#5-two-first-site-identities), use the Euler character of $\operatorname{Sym}(U\otimes B)\otimes\mathbf S_{\nu-3}A$ with the standard two-dimensional binary space $U$. Take weight $(d^n)$ and alternating site action. In fact the last part of the binary partition on $B$ must be at least one for induction with $\nu-3$, with equality to zero giving a repeated shifted entry. Restoring the three determinant columns gives exactly $K_{n,c}$.

By Pieri the rational character is
$$
              \mathbf S_{\nu-3} A=A\otimes\mathbf S_\delta(A^*)
                      -\sum_{\delta^-}\mathbf S_{\delta^-}(A^*) ,
$$
where the sum removes a corner. Expand $A=W-B$, $A^*=W^*-B^*$ in characters. After induction and weight and sign extraction we can replace $\operatorname{Sym}(U\otimes B)$ by $\operatorname{Sym}(U\otimes W)$ and the remaining binary bundles $B,B^*$ by $U$.

Here are details of this last step. Each term has a separate site factor and a factor $T(B)$ next to the Cauchy series. The smallest possible second part on $B$ after multiplication is $-3$, since the first part of $\delta$ is three. Negative parts induce to zero by repetition since $n-2\ge3$. For a polynomial type $\gamma$ on $B$, tensor adjunction gives $\mathbf S_\gamma U\otimes T(U)^*$ with negative last parts discarded. To obtain any discarded summand we must use the positive $B$ from $W-B$ and $\gamma_2=0$. The separate site type then has shape contained in $\delta$ on $W^*$ and degree at most $w+3e\le n$.

In the weight and sign extraction with the one-row $\operatorname{Sym}^{\gamma_1} W$, a dual weight with two unused slots gives zero by their transposition. Otherwise at least $n-2$ slots have dual weight one in absolute value. Their permutations must act by sign, since the one-row component has equal weight on them. This requires at least $n-2$ rows in the dual site shape. Indeed restrict to that coordinate subspace, where taking sign on weight $(1,\ldots,1)$ selects the column by Schur–Weyl duality. Yet $\ell(\delta)=w+e<n-2$. This rules out every discarded summand and proves the replacement.

Use three variables $X=(x_1,x_2,x_3)$ and write $x_I=\prod_{i\in I}x_i$. Let $S_t(V),\Lambda_t(V)$ be the symmetric and exterior series with power variable $t$. The resulting formula is
$$
\begin{aligned}
 K_{n,c}
 ={}&[u^n s_{(w+e,e,e)}(X)]
    \frac{\prod_{I\subseteq\{1,2,3\}} \Psi_I(u x_I)}
         {\prod_{i=1}^3(1+z x_i)(1+z^{-1}x_i)}
    \left(\sum_I u x_I[d+|I|]-[2]-\sum_i x_i\right),\\
 \Psi_I(t)={}&
 \begin{cases}
   S_t(U_{d+|I|})& |I|\ {\rm odd},\\
   \Lambda_t(U_{d+|I|})& |I|\ {\rm even}.
 \end{cases}                                                                \tag{12}
\end{aligned}
$$
Here $z$ is the binary torus variable. To see the formula, transpose the dual alphabet in the Cauchy series for $\mathbf S_\delta(W^*-U)$, giving $\delta'=(w+e,e,e)$ and the displayed denominator. Each slot can bear a subset of the three variables. Its exterior sign under permutation of slots is $(-1)^{|I|}$, giving the specified series after taking alternating sites. The positive $W$ marks one slot and reduces its binary degree by one. The other two terms in parentheses are the negative $B$ and the corner removals. Binary determinants are suppressed throughout.

### Reduction to two Gaussian characters

The [calculation](cutoff.py) first expands (12) by the Weyl alternating sum. For a permutation $\pi$ of $0,1,2$ the exponents are
$$
            w+e+\pi(0),\qquad e-1+\pi(1),\qquad e-2+\pi(2).
$$
Only the unmarked singleton $I=\{1\}$ can have unbounded multiplicity besides the empty slots. At most $d+1$ unmarked slots can be empty. Thus we need at least $n-d-2$ transverse letters, allowing a marked empty slot. The surplus over this lower bound is $2e-1-l$, so $l\le2e-1$.

For clarity, after choosing the term in parentheses, let its exponents be $i,j,k$, let $\epsilon$ record a marked slot, and use $t$ triples, $a_{12},a_{13},a_{23}$ pairs, $p_2,p_3$ singletons in the last two variables and $d_1,d_2,d_3$ letters in the denominator expansion. Put
$$
 \begin{aligned}
    j_0 &=e+\pi(0)-i-t-a_{12}-a_{13}-d_1,\\
    d_* &=\pi(0)-i+a_{23}+p_2+p_3+\epsilon-2-l-d_1 .
 \end{aligned}
$$
The first singleton gives $G(r-l,w+j_0)$, and exterior duality gives $E_{d_*}^{r-l}$ from the empty slots. The program uses $d_*\ge0$ to bound $d_1$ and accounts for both remaining exponents by enumeration. In every term $j_0-l\ge-1$, so $w+j_0\ge0$ even at $w=1$.

Only one other factor depends on $w$, namely $E_l^{s+1}$ in (11). For $b=w+j_0$ we use
$$
\begin{aligned}
 G(r-l,b)E_l^{r+b+5-j_0}
    &=\sum_{h=0}^l C_h G(r,b-h),\\
 C_h&=\sum_{i=0}^h(-1)^i E_i^{r+1}G(r-l,h-i)E_l^{r+h-i+5-j_0}.                \tag{13}
\end{aligned}
$$
Indeed both sides of the first identity continue as Laurent polynomials of degree at most $r$ in $z^b$, with exponents of parity $r$, using the Gaussian factorial formula. Both vanish at $b=-1,\ldots,-(r-l)$ since the shifted indices $b-h$ then range between $-r$ and $-1$. At $b=0,\ldots,l$ the second formula gives equality by inversion of the symmetric series. These $r+1$ values suffice.

For $r\ge3$ we obtain
$$
   N_{r+2}= A_r G(r,w-1)+B_r G(r,w),\qquad
              A_r\succeq0,\quad B_r\succeq[r+2]G(r,3).                      \tag{14}
$$
The finite certificate follows below. This proves (9) since multiplication of symmetric powers surjects onto $G(r,w+3)=E_r^M$.

At $r=2$, (13) gives the same two-term expression after using the recurrence
$$
           G(2,w+3)-[3]G(2,w+2)+[3]G(2,w+1)=G(2,w).
$$
Here $B_2=[4]G(2,3)-U_7$ and $A_2\succeq U_7 U_2$, as checked by direct substitution. Use $U_2 G(2,w-1)\succeq G(2,w)$ to reach (9).

### A certificate for all row counts in (14)

Here is how the [integer calculation](cutoff.py) proves (14). After using (13), every coefficient of $G(r,w+j)$ is a Laurent polynomial in $Z=z^r$ over $\mathbb Q(z)$ when $r\ge4$. For a single term, its degree in either direction is bounded by
$$
         d_*+\epsilon+p_2+p_3+a_{12}+a_{13}+a_{23}+t+2-e+2l .
$$
Indeed each small Gaussian contributes at most its bounded index by the factorial formula. The marked bracket contributes at most one, the exterior factor of the outer inversion contributes $2-e$, and (13) contributes at most $h+l$. The program checks the bound is at most eleven in the six lists. This also holds after subtracting $[r+2]G(r,3)$ from the coefficient at zero.

Put $Y_5=A_r$, $Y_4=B_r-[r+2]G(r,3)$, using the coefficients at $-1,0$ respectively, and put $q=z^{-2}$. We form the finite sums
$$
           (1-q)^{d-2}(1-q^2)(1-q^3)Y_d
                   =\sum_{i,j} b^{(d)}_{ij} Z^i z^j,\qquad d=4,5 .           \tag{15}
$$
The candidate on the right is read from the specialization $r=80$ by writing each exponent as $80i+j$ with $-40\le j<40$. The program checks $|i|\le d$ in the candidate and verifies exact Laurent equality in $z$ at every $r=3,\ldots,30$, also checking that all other offsets have zero coefficient. The 27 specializations from four onward exceed twice the degree bound, proving the identities by polynomial interpolation over $\mathbb Q(z)$. Three is tested separately. This reasoning does not assume that separation of exponents at 80 is exact.

An order $e'\ge0$ receives the coefficient at $z^{e'}$ after multiplication by $1-q$. Therefore each monomial in (15) contributes its coefficient times the number of partitions of $(ir+j-e')/2$ into parts $2,3$ and $d-3$ distinguished kinds of ones, with zero for nonintegral or negative indices. This number is polynomial of degree at most $d-2$ on each residue class modulo six in its nonnegative range. This follows from partial fractions. The program checks $ir+j<dr$ at $r=3$ and $i\le d$, so use only
$$
           e'=kr+a,\qquad 0\le k<d,\qquad r=a+b+1,\qquad a,b\ge0.
$$
Here $a,b$ are local integer parameters.

Take $H=6+\max |j|$ from (15). In each coordinate use singletons below $H$, then progressions starting at $H,\ldots,H+11$ with step twelve. On every resulting cell the parity and the sign test for each partition argument are constant. In fact the numerator is
$$
                 (i-k-1)a+(i-k)b+i-k+j .
$$
The two variable coefficients have the same weak sign, so a free variable with nonzero coefficient already dominates the constant of opposite sign. If both free coefficients vanish, only the fixed data matter. Thus the multiplicity is polynomial of degree at most $d-2$ separately in the two progression indices. The test evaluates its initial grid through this degree and verifies nonnegative mixed forward differences at the origin. The binomial expansion proves nonnegativity on the entire cell. The [output](cutoff.txt) records 9,230 and 6,712 cells respectively. This completes (14) and proves (9).

## 5. The coefficients at the last shifts

For $s\ge M$ we show
$$
                          F_{s+1}=0,\qquad
                         c_2(F_{s-1})\ge c_0(F_{s-1}) ,                      \tag{16}
$$
where $c_j$ denotes multiplicity at $U_j$. These coefficients agree with those in the Euler numerator by the shift bounds for (6).

Write $Y_t$ for the site coefficient at $u^s$ of the [negative-twist calculation](../neighboring-tails/Proof.md#4-three-twists-and-the-shift-identity) on the transpose $\mu=(m,m,r,1)$, for $t=-1,0,1$. It computes the continuation of the large-$c$ Euler series, regardless of cohomology at the continued twists. Here $N=r+1$, the total degree in the last two variables after removing their own Vandermonde. We have $m\ge N$. As in [the first-variable calculation](../single-four/Proof.md#7-a-shift-and-the-first-three-site-counts), $Y_{-1}=0$ since the remaining site degree at the fixed poles is at most $N+1<s$ and there is no polynomial contribution. This proves the first equality of (16) by Gaussian continuation. The coefficient of interest is now
$$
                            F_{s-1}=Y_1-U_s Y_0 .                            \tag{17}
$$

### The two moving poles

Use the following polynomials, with $H_i=0$ for $i\le0$,
$$
 H_i(z_0)=\sum_{j=0}^{i-1}
          \mathbf S_{(j+1,1^{i-j-1})}U_3\, z_0^j,\qquad i>0.
$$
Only legs $i-j-1$ from zero through three occur. Put
$$
 V_r(z_0)=(1+z_0)U_3H_r(z_0)-H_{r+1}(z_0)
              +(1+z_0)(U_4+z_0^{-1}U_2)H_{r-1}(z_0).
$$
Except for the correction given below at $w=1,s=M$, the answer in (17) is
$$
                    [z_0^{2m-s}]V_r(z_0).                                  \tag{18}
$$

Indeed the [two-variable elimination](../hook-generators/Proof.md#3-eliminating-the-first-two-transverse-variables) gives no moving pair for $Y_0$. For $Y_1$ use its formula (7) at $\theta=(r,1)$ with $z_0=u^{-1}$. For the pure singleton product on the last two letters, the coefficient of bidegree $(r,1)$ after division by $1+z_0$ is $(1+z_0)U_3H_r$, by [the hook identity (11)](../hook-generators/Proof.md#4-positivity-after-division). Subtract $H_{r+1}$ for the Weyl term of bidegree $(r+1,0)$. A single pair instead contributes $(1+z_0)(U_4+z_0^{-1}U_2)H_{r-1}$. The prerequisite $r-1>0$ holds. The two first exponents agree, so their factor is $u^{2m}$.

### The boundary with one two

At $w\ge2$ we have $m>N$ and (18) is exact. At $w=1$ the second requested exponent is $m+2=N+2$. This equals the largest degree possible in the polynomial part at infinity after eliminating the first variable. The fixed first poles cannot enter, by $s\ge m+3$ and the [fixed-pole bound](../neighboring-tails/Proof.md#42-the-moving-poles). At the moving first pole, all $N$ letters in variables $x_3,x_4$ must each accompany $x_2$ and the Vandermonde involving $x_2$ uses its leading term.

For $Y_t$, $t=0,1$, write $\alpha=u$ or $uz^a$ with $a=\pm1$, respectively. The factors involving $x_2$ alone after the first evaluation are $1$ and $(1+z^{-3a}x_2)/(1-uz^{-a}x_2)$, respectively, by the table in the elimination calculation. At infinity these give $1$ and $-z^{-2a}/u$. The first pole prefactor has highest site degree $m$, with coefficient $1$ or $z^{am}/(1-z^{-2a})$. Interactions containing $x_1$ have site degree zero after substitution. The pair $x_2x_3$ alone contributes at most $t+2$ site powers by exteriority, and $x_2x_4$ at most one. Hence the maximum is $m+3$. For equality we must use exactly these pairs to their limits and take $x_3$ in the last Vandermonde. All remaining letters come from the triple $x_1x_2x_3$. The full exterior power on $x_2x_3$ is trivial.

Thus at $s=M$ the additional term in $Y_0$ is $U_1G(2,r-2)$. In $Y_1$ the extra term is
$$
           -U_2 G(3,r-3)\sum_{a=\pm1}
                  \frac{z^{a(m-2-(r-3))}}{1-z^{-2a}}
               =-U_2^2 G(3,r-3).
$$
Here each of the $r-3$ triples contributes a factor $z^{-a}$. Consequently at this boundary use
$$
          [z_0^{r-2}]V_r(z_0)-U_{r+4} U_1 G(2,r-2)-U_2^2 G(3,r-3).           \tag{19}
$$

### The sign

At even $r$ the weights are odd, so both multiplicities in (16) vanish. At odd $r\ge3$ write $2m-s=r-l$. The possible offsets in (18) are $0\le l\le6$. At $l=6$ only the factor $z_0^{-1}U_2$ multiplying the hook of leg three in $H_{r-1}$ can contribute. Removing the full column gives $U_2G(3,r-5)$, zero for $r<5$. Its product with $U_2-1$ is genuine since $(U_2-1)U_2=U_4+1$. This proves (16) at that offset. For $0\le l\le5$ proceed as follows. The [hook test](hooks.py) uses
$$
         \mathbf S_{(i-j,1^j)}U_3
                =\sum_{h=0}^j(-1)^{j-h}E_h^4 G(3,i-h)
$$
by Pieri. It checks the difference of multiplicities at two and zero in (18) and (19).

For $r<40$ the test is direct. Thereafter every difference is a quasipolynomial of degree at most two and period dividing twelve. Indeed a summand $G(3,r+c)$ has denominator $(1-q)(1-q^2)(1-q^3)$ and numerator, after the highest monomial, $\prod_{i=1}^3(1-q^{r+c+i})$, $q=z^{-2}$. Its other factors are fixed characters. In (19) the term $U_{r+4}G(2,r-2)$ has denominator $(1-q)^2(1-q^2)$ and the same degree and period bound. In either expression the exponents requested in the reciprocal denominator are affine in $r$ with nonzero half-integral slopes and constant terms of absolute value less than 20. Indeed $|c|\le4$, the fixed character multiplying a cubic has order at most eight, and the selected exponents are zero, two or four. Thus the signs of the arguments have stabilized. Initial differences through order two are nonnegative in each progression and the third differences vanish. See [the calculation](hooks.txt). This proves (16).

## 6. Comparison

At $s\le a$ put $x=a-s$, $y=b-s$, $D=x+y$. The coefficient at twist $h$ multiplies
$$
                 D_h(s)=G(a,y)G(s,x+h)-G(b,x)G(s,y+h).
$$
This vanishes at $h=0$. At $s\ge5$ and $2\le h\le s-2$ it is genuine by the [positive twists](../odd-exterior/Proof.md#1-the-comparison) and [adjacent comparison](../adjacent-twists/Proof.md#1-the-result). At $h=1$, $s\ge6$ use the [first twist at larger gaps](../occupied-splitting/Proof.md#5-the-first-positive-twist) and the adjacent comparison. A genuine multiplier $H$ with $c_2 H\ge c_0 H$ suffices since then $(U_2-U_0)H$ is genuine.

In (2) we have $L\ge5$, and for $w=2$ also $L\ge6$. In that case $[r]$ is a positive-order string, so the twist-one condition follows by Clebsch–Gordan. Thus (2) contributes a genuine term. For $s\ge M\ge6$ the free terms of (5) are handled by (16), and the extra genuine remainder in (9) has twist $w+2\ge3$.

### The two earlier comparisons

For $J=0,1$ the recombination in Section 3 reduces the remaining comparisons to $R_J(q)$ at $q=w+1,w+2$. Here $2\le q\le M-3$.

We specify why the earlier proofs give each required sign separately. At odd gaps with $a\ge M+1$ the sign for $R_1(q)$ is the [second-site comparison (3)](../two-sites/Proof.md#1-the-ordinary-comparison) with $q$ in place of its $w$. For $R_0(q)$ use the [first-site expansion (3)](../first-site/Proof.md#1-the-ordinary-comparison). The hook theorem there proves the entire part above index $q-2$, which suffices when $q=2$. For $q\ge3$ the [last-layer calculation](../last-layer/Proof.md#1-ordinary-comparison) treats index $q-2$ and reduces the earlier indices to scalar tests. The [transvectant comparison](../transvectants/Proof.md#2-application-to-threes-and-twos) and its [line argument](../transvectants/Proof.md#4-the-first-exterior-multiplier) finish those tests. These are signs for the indicated terms of $R_0(q)$ itself.

For even gaps the [linear resolutions](../two-sites/Proof.md#the-modules-for-both-expressions) give modules generated at degree $M-q+2$ for $R_0(q)$ and $M-q$ for the [shifted formula (5)](../two-sites/Proof.md#2-shifting-the-second-site) of $R_1(q)$. Both degrees are at most $M$. The [even-gap transfer (5)](../even-gap-transfer/Proof.md#3-one-map-at-all-twists) therefore applies, at orders $a,b$ for the first and $a-1,b-1$ for the shifted second, whose additional multiplier is a genuine string. At $a=M$ only the first term is needed and generation gives the comparison directly at any gap. This handles (7)–(9).

### The remaining relations

For (10) use [the signed comparison identity (12)](../end-twos/Syzygies.md#4-the-signed-relation-sum). Its derivation works with any signed $K$, since it applies the common-root identity at each twist. It gives a sum of terms
$$
                 E_i^M T_i R_i(K),\qquad
       T_i=G(x+i,y-i)-G(y+i,x-i),\qquad 1\le i\le\min(\rho,y).
$$
Here $R_i$ denotes the [Koszul sum (1)](../end-twos/Syzygies.md#1-a-koszul-sum) of that proof, with parameters
$$
             B=J+1,\quad n=M-i,\quad S=s-i,\quad k=M-\rho,\quad p'=D+\rho
$$
where $p'$ is its parameter $p$. Since $1\le k\le n$, every $R_i(K)$ is genuine. At even gaps $T_i$ is genuine by exterior Lefschetz.

At odd gaps $M\ge6$, so [the exterior estimate (9)](../end-twos/Syzygies.md#3-a-layer-comparison) gives positivity of $E_i^M T_i$ except for a possible scalar deficit when $M$ is odd. The deficit is covered both at two and at four. Thus a loss after genuine multiplication can only occur at zero. The parity of each term is $v$ since the parity of an expanded summand at twist $h$ is
$$
            K-(\rho-h)(J+1)-1+h(M-h)+s+sh\equiv r-1\pmod 2.
$$
Consequently assume $M$ odd and $r$ odd, so $w$ is odd. Then $\rho=w+2+J$ and $J$ have opposite parity. It follows that $K=\rho J-2M+1$ is odd. At $|K|\ge2$ the Koszul sum satisfies $c_2 R_i\ge c_0 R_i$ and at $|K|=1$ it satisfies $c_2 R_i+c_4 R_i\ge c_0 R_i$, by Lemma 1 there. These cover the deficit in both cases.

This proves the comparisons in (1) and finishes Theorem 1. $\square$

The [direct calculation](ordinary.py) starts with ordinary plethysm coefficients. It tests (2), (11)–(12), the sign of the free remainder after removal of the relations, (9), (17)–(19) and adjacent comparisons at two offsets. See [the output](ordinary.txt).
