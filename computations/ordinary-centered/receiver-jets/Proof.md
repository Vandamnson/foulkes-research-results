# A marked receiver and two first derivatives

Research draft of 29 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending.

## 1. A consequence for the adjacent transfer

Fix $r\ge2$. On symmetric polynomials of degree $b=a+1$ in each of $a$ vector arguments, use
$$
              M=\operatorname{Av}_{a+1}\prod_{j=1}^a E_{uj},
                 \qquad E_{ij}=z_i\cdot\partial_{z_j}.
$$
The new argument is $u$. Use $a$ letter coordinates. A bracket $[I]$ on an ordered $r$-set means the determinant differential in the first $a-r$ coordinates on the other slots in increasing order, with sign given by the list $I$ followed by these other slots. We take products without projection. The degree of a label in a product counts its occurrences in the omitted sets.

Call a product regular if it has degree $r$ on every label it uses. It has as many factors as labels. Call a label heavy if its degree is at least $r+1$.

**Theorem 1.** Given $r\ge2$ and $H\ge0$, there is a constant $C(r,H)$ with the following property. Suppose $a\ge C(r,H)$, $MF=0$, and some regular product of at least $C(r,H)$ brackets acts nontrivially on $F$. Then a product of at most $C(r,H)$ brackets acting nontrivially on $F$ has more than $H$ heavy labels.

In particular at an ordinary failure $[s_\lambda]h_a[h_{a+1}]>[s_\lambda]h_{a+1}[h_a]$, this applies to every nonzero highest vector of type $\lambda$ in the kernel of $M$. Existence follows by equivariance. The theorem uses no earlier asymptotic comparison of multiplicities. Its constants are nonexplicit.

Here is the point of the proof. Use many labels of old degree $r$ and require the new row to use each once. If the count of heavy labels is maximal, missing one of these prescribed choices produces an additional heavy label. But a competing receiver can remove a heavy label or land on one of the prescribed positions itself. These two possibilities require control of first derivatives in two different directions in addition to control of values.

We first give the coefficient theorem. For ordinary columns of length $r$, call the span of products of $k$ maximal minors of multidegree $d$ the space $V_r(d)$, where $\sum d_i=rk$. For $r+1$ rows write $w_i=x_i z+v_i$ with $z$ the added basis direction and $v_i$ in the old space $U$.

## 2. Simultaneous coefficient statement

Use $N$ ordinary labels of degree $r$, called the main list, and a **fixed** further list of labels $i$ of nonnegative degrees $d_i$ with $\sum_i d_i=rp$. On the further list choose $m_i\in\{0,1\}$, with
$$
        h=r+1,\qquad \sum_i m_i=p-h .
$$
Require $d_i+m_i>0$ at every position. Fix a subset $C$ of the further list with $m_i=1$ there. Include one new label $u$. In the enlarged rank use degrees
$$
        h \text{ on the main list},\qquad t_i=d_i+m_i
        \text{ on the further list},\qquad h\text{ at }u.               \tag{1}
$$
Thus $k=N+p$ is the bracket count in both ranks. A pattern is a specification of exponents of $x$ at all positions with sum $k$. In describing a pattern, a full exponent means the entire degree at a label. Unspecified exponents are arbitrary within the degrees.

**Theorem 2.** For all sufficiently large $N$ with the other data fixed, any prescribed element of $V_r((r^N),d)$ is the coefficient of the pattern
$$
                 (1^N;\ (m_i)_i;\ h)
$$
in an element of $V_{r+1}$ of degrees (1). We can simultaneously require zero coefficients as follows.

| Exponents on the main list | Exponents elsewhere requiring zero |
| --- | --- |
| All one | Full at $u$ with any other pattern on the further list |
| All one | One at $u$ |
| All one | Zero at $u$ and full at some member of $C$ |
| All one except a single zero | One at $u$ and full at some member of $C$ |
| All one except a single $h$ | One at $u$ |

The third and fourth conditions are empty for $C=\varnothing$. The single exceptional position in either of the last two lines can be **any** member of the main list. The lower bound on $N$ need not depend on the desired coefficient.

## 3. Form lists and restriction

Put $D=\mathbb Cz\oplus U$. Take the group $G=\mathrm{GL}(D)\times\{1,-1\}$ with character $\chi(A,\zeta)=\zeta$. For a fixed list length $l$ put
$$
 \begin{aligned}
 X&=(\operatorname{Sym}^{h}D\otimes\det_D^{-1}\otimes\chi)^{\oplus l},\\
 Y&=(z\operatorname{Sym}^{r}U\otimes\det_D^{-1}\otimes\chi)^{\oplus l},\\
 V&=\left(\operatorname{Sym}^{h}D\otimes
                   \bigotimes_i\operatorname{Sym}^{t_i}D\right)\otimes\det_D^{-p}.
 \end{aligned}
$$
The first factor of $V$ is at $u$. The torus scaling $z$ alone has centralizer $H_0$ and fixed space $Y$ in $X$. Subscripts on $X,V$ denote weights for this torus, including the twists. Thus $X_j$ uses exponent $1+j$, and $V_j$ uses a total of $p+j$ occurrences of $z$.

Inside $V_0$ let $A$ be the summand with exponent $h$ at $u$ and the specified exponents $m_i$. Let $B_0$ be the direct sum of summands to be killed from the first three lines of the table in Theorem 2. Define $B_{-1}\subset V_1$ by the fourth line, and $B_r\subset V_{-r}$ by the fifth. Only exponents outside the main list enter these definitions.

Use polynomial functions $f$ on $Y$ linear in $A$, transforming under $H_0$ by $\chi^\epsilon$ for $\epsilon=0$ or $1$. We claim that in sufficiently high polynomial degree on $Y$ they extend to $G$ functions $P$ on $X$ linear in $V$, with the same character and with
$$
 \begin{aligned}
       P(s,B_0)&=0,\\
       \partial_v P(s,B_j)&=0
            &&(s\in Y,\ v\in X_j,\ j=-1,r).
 \end{aligned}                                                        \tag{2}
$$
Derivatives are taken in the form list. The first equation also holds for all $s\in Y$.

We use the [closed orbit facts of the bounded-multiplicity proof](../bounded-pieri/Proof.md#3-the-common-lines-of-a-minimum) with one new row. In particular $\mathcal B=\mathbb C[Y]^{H_0}$ is finite over $\mathcal A=\mathbb C[X]^G$, and distinct closed $H_0$ orbits in $Y$ give distinct closed $G$ orbits. A minimum $s$ on a nonzero closed $H_0$ orbit is also a $G$-minimum. In an adapted orthonormal basis the common linear factors of the nonzero entries of $s$ are orthogonal lines, including $\mathbb Cz$. Every component uses each line to exponent exactly one. The compact stabilizer permutes the lines. Every permutation of them with the sign of the permutation on the extra factor of $G$ belongs to the stabilizer. Stabilizers are complexifications of their compact parts. These are the only special properties of the form representation needed here.

## 4. A polynomial on the normal space

Fix $s$ as above. Write $K=G_s$ and $N_s=(T_s Gs)^\perp$ for the normal space in $X$ with a unitary tensor metric. The torus preserves $N_s$, and $N_{s,0}=N_s\cap Y$ is normal to $H_0s$ in $Y$. This follows by taking fixed vectors in the tangent map. For each common line $L$ take $\pi_L$ on $N_s$ projecting to exponent one at that line, by averaging over a circle in $K$. Let $A_L$ and $\rho_L$ denote the corresponding exponent prescription $A$ in $V$ at that line and its projection. These prescriptions are transported by permuting the common lines, with the correcting sign. In particular $\rho_L$ requires **all** $h$ letters at $u$ to lie in $L$, as well as one letter from $L$ at each member of $C$.

On $N_{s,0}$ use $f(s+n,\cdot)$ on $A$. Transport it to each $\pi_L N_s$ and $A_L$ by a permutation as above, including the transformation by $\chi^\epsilon$, and call the result $f_L(n,\cdot)$. Transport is independent of the choice since a correcting permutation fixing the original line belongs to $H_0$. The polynomial
$$
                    q(n,v)=\sum_L f_L(\pi_L n,\rho_L v)                \tag{3}
$$
on $N_s$ and $V$ is $K$-equivariant with the prescribed character. Indeed a compact stabilizer element permutes the lines with their complements and projections. Upon correcting the image line it belongs to $H_0$. It suffices to check the compact stabilizer.

For $n\in N_{s,0}$ and $v\in A$, (3) gives $f(s+n,v)$ since only the original line contributes. It vanishes identically in $n$ for $v\in B_0$ or $v\in B_j$ for $j=-1,r$. To see this, the original line is excluded by the exponent pattern. A different line cannot supply the full power at $u$ if $u$ already has a positive exponent on the original line. When the exponent at $u$ is zero, some member of $C$ uses only the original line, so it cannot supply the required one copy of the different line.

We explain why (3) also deals with the tangent parts of the derivatives. For a large integer $m$, take a $G$ polynomial $P_m$ of the specified character, linear in $V$, whose Taylor polynomial on $s+N_s$ agrees with $q$ through order $m$ in $n$. Such a polynomial exists by successive normal lifting on a closed orbit. Explicitly, at order $j$ the remaining homogeneous error is a $K$-equivariant polynomial on $N_s$ linear in $V$. It defines a section of the $j$th symmetric power of the conormal bundle with coefficients in the twisted $V^*$ over $G/K$. The orbit is smooth, closed and affine, so the section belongs to the $j$th power of its ideal modulo the next power, with those coefficients. Exactness of reductive invariants lifts it to a polynomial without changing lower orders. This is the [normal lifting argument](../bounded-pieri/Proof.md#4-restriction-in-high-degree).

The value conditions at $s+n$, $n\in N_{s,0}$, now hold through order $m$. The derivative conditions along $N_s\cap X_j$ hold through order $m-1$, since the indicated terms in (3) are identically zero. For $j=r\ge2$ every direction in $X_j$ is normal, since the Lie algebra has weights only $-1,0,1$. For $j=-1$ take $T$ in the Lie algebra carrying $z$ to $U$ and killing $U$. For $v\in B_{-1}$ we have
$$
           \partial_{T(s+n)}P_m(s+n,v)=-P_m(s+n,Tv),\qquad
                         T B_{-1}\subset B_0 .                         \tag{4}
$$
Indeed losing one $z$ leaves the exponent at $u$ equal to one, or reduces it to zero while leaving the full exponent at a member of $C$. This proves vanishing to the needed order in these tangent directions. Together with $N_s\cap X_{-1}$ they span $X_{-1}$ at $n=0$, and the same spanning minor stays invertible in formal series in $n$. Hence the derivative requirement holds to order $m-1$ along any fixed direction in $X_{-1}$.

These approximation statements give arbitrarily high vanishing order along the entire orbit $H_0s$ in $Y$ for the differences in the value and derivative data. Indeed the data are $H_0$-equivariant, including their direction variables, and the action map $H_0\times(s+N_{s,0})\to Y$ has surjective differential at the identity and $s$. In local coordinates the action directions and the normal directions give parameters. Thus the stated order estimates on the normal space apply in the orbit ideal as well.

## 5. From Taylor coefficients to a uniform bound

For detail, take the $H_0$ modules of polynomial data on $Y$ transforming by $\chi^\epsilon$, linear in the respective argument spaces
$$
                A,\quad B_0,\quad X_{-1}\otimes B_{-1},\quad
                                   X_r\otimes B_r .
$$
Write $\mathcal P$ for their direct sum, $\mathcal Q$ for the image therein of $G$ polynomials of the indicated character by the value and derivative operations, and $\mathcal P'$ for the summand on $A$ supported with zero data elsewhere. These are finite $\mathcal A$-modules. For $\mathcal P$ use finite generation of invariants with coefficient variables, taking their degree-one parts, and module finiteness of $\mathcal B$. For $\mathcal Q$ note that multiplication by an invariant acts by its restriction on all four components, because its first derivative on $Y$ along a nonzero torus weight vanishes. Grade the two derivative components by their polynomial degree on $Y$ plus one. Then the data map is graded.

At a nonzero closed point of $\operatorname{Spec}\mathcal A$ with preimage $H_0s$, write $\mathfrak m,\mathfrak n$ for the corresponding maximal ideals downstairs in $\mathcal A,\mathcal B$ respectively. Finiteness and uniqueness give $\mathfrak n^c\subset\mathfrak m\mathcal B$ for some $c$. For every $l'$ the approximations in Section 4 give
$$
                         \mathcal P'\subset\mathcal Q+\mathfrak m^{l'}\mathcal P .
$$
Indeed the [Rees algebra argument](../bounded-pieri/Proof.md#4-restriction-in-high-degree) applies to each coefficient space. Take invariants of the Rees algebra of the orbit ideal in $\mathbb C[Y]$, with the corresponding twisted coefficient variables of order zero. Use generators homogeneous in order and coefficient degree. A term linear in those variables with sufficiently high order requires at least $cl'$ positive-order factors independent of them. Upon forgetting order each of these factors belongs to $\mathfrak n$. This proves the inclusion. Localize and use Krull intersection in $\mathcal P/\mathcal Q$. At points without preimage the whole data module vanishes locally. Hence $(\mathcal P'+\mathcal Q)/\mathcal Q$ is supported just at the origin and is finite dimensional. This gives (2) in large degree.

It suffices to use $l=\dim\operatorname{Sym}^r U$ to get a degree threshold independent of the list length. In fact on a longer list take a homogeneous desired function orthogonal to all realizable ones satisfying (2), in the factorial polynomial metric. Setting all excess entries to zero gives a function orthogonal to the short image since a short extension can ignore the additional entries. The restrictions are realizable in the given degree by the short result, so vanish. The same holds after unitary changes on list indices, which preserve (2) by linearity including in the derivative directions. Every point of $Y$ can be moved to the truncated list by such a change. This proves surjectivity on longer lists.

Use list length $N$ and total list degree $N$, taking $\epsilon\equiv N\bmod 2$. Project to degree one in each list entry. All zero conditions are preserved under separate scalings. On powers of columns this gives the bracket spaces by the invariant theorem for vectors. The twists have total exponent $-N-p=-k$. As in [coefficient extraction by polarization](../bounded-pieri/Proof.md#5-coefficients-uniformity-and-pieri), the coefficient of a pattern evaluates the multilinear map on precisely the tensors of its exponents in $z$, up to nonzero binomial factors. A single exponent zero or $h$ in the main list, all others one, is exactly the derivative operation in (2) by multilinearity. The nonzero normalization of the desired coefficient can be divided out. This proves Theorem 2. $\square$

## 6. Selecting a repeated regular product

Suppose Theorem 1 fails for fixed $r,H$. There is a sequence with $a\to\infty$ and integers $c\to\infty$ on which a regular product of order at least $c$ acts nontrivially on $F$, but no product of order at most $c$ acting nontrivially has more than $H$ heavy labels. Relabeling preserves nonvanishing by symmetry, up to signs. Polynomial identities of brackets apply to the complementary minor operators by exterior duality.

After a subsequence there is a **fixed** nonempty regular bracket monomial $Q$ such that for each fixed $l$ the product of $l$ disjoint copies of $Q$ acts nontrivially eventually. Here is the argument. Regard a regular product as an invariant multilinear function on a list of $\operatorname{Sym}^r U$ tensors. The invariant ring of $\mathrm{SL}(U)$ on lists is generated by polynomials of bounded degree independent of the length. On a list of length $\dim\operatorname{Sym}^r U$ use finite generation, with homogeneous generators. On longer lists use their transforms by linear changes on index space. In each fixed degree the same truncation and orthogonality argument as in Section 5 shows that these generate everything. Shorter lists follow by specialization. Taking the part of degree one in each entry in a product of generators splits the entries into disjoint sets for the individual factors. Expanding on column powers by the invariant theorem gives a linear combination of disjoint products of bounded regular monomials. Some term is nonzero on $F$. The number of disjoint bounded monomials in this term tends to infinity as the original order tends to infinity. A bounded nonempty type occurs with unbounded repetition along a subsequence, and we may drop all other factors by commutation. This proves the assertion about $Q$.

Say that a fixed monomial persists if for each fixed $l$ its product with $l$ disjoint copies of $Q$ on fresh positions acts nontrivially infinitely often. The empty product persists. Choose a persistent $B$ with the largest number $H_*$ of heavy labels, at most $H$. Write $k_B$ for its number of brackets, $S_B$ for its label set of size $s$, and $C$ for its heavy labels.

We specify a convention about persistence. Any fixed monomial with more than $H_*$ heavy labels vanishes eventually after adjoining a sufficiently large fixed number of disjoint fresh copies of $Q$. This holds simultaneously over a finite list of such exclusions and all their relabelings. Indeed failure of persistence supplies an order at which only finitely many nonzero results occur, and commuting additional factors preserves vanishing.

## 7. Selecting the receiver

Choose a sufficiently large multiple $p_0$ of the number of brackets in $Q$ so that
$$
                p_0\ge r+1,\qquad e=k_B+p_0-h-s\ge0 .
$$
The fixed further list for Theorem 2 is to contain $S_B$ with its old degrees and $p_0$ regular labels of old degree $r$ supplying copies of $Q$. Mark all of $S_B$ and none of the $p_0$ regular labels. Add $e$ marked labels of old degree zero outside $C$. For each such scalar position the restriction is evaluation at $z$. Thus $p=k_B+p_0$ and the mark count is $p-h$. Take $N$ sufficiently large for Theorem 2, also a multiple of the size of $Q$. Use the theorem to prescribe the product of $B$ and regular copies of $Q$ on all $N+p_0$ other positions, with the zero requirements of its table.

We will add private groups on entirely separate labels. One such group consists of $m$ labels and $m$ output brackets. Use $m$ a sufficiently large even multiple of the size of $Q$. By the [bounded-multiplicity result](../bounded-pieri/Proof.md#1-results), choose its polynomial so that the coefficient marking all $m$ labels is the product of the corresponding copies of $Q$. The degrees of its output columns are $r+1$. A receiver outside the group forces exactly this coefficient, because all $m$ brackets have to mark a distinct member.

Apply the full test to $MF=0$. We use the [coefficient rule](../bounded-pieri/Proof.md#7-three-disjoint-sets). At a receiver $w$ take its full exponent by setting its column to $z$, and keep squarefree $x$ powers at all other columns. A receiver outside a polynomial does not change its columns. Replace the coefficients by old bracket operators and transfer once from each unmarked old slot into $w$. Sum over receivers with the overall signs from the orientation of the minors. We only need to isolate one receiver with one mark set.

In testing the first polynomial, any term with more than $H_*$ heavy labels vanishes in the presence of sufficiently many private groups. In fact its fixed bracket coefficients have only finitely many expansions to consider, up to relabeling, since the first polynomial is fixed. At most one private group is hit. Take enough groups to retain the reserve of Section 6 even after this loss. Any hit group's remaining operators commute with the vanishing test, and transfers occur afterwards.

We list the possibilities in the first polynomial. Every member of $C$ other than the receiver has old degree at least $r+1$, since its output degree is at least $r+2$. Every main label other than the receiver which misses its mark becomes heavy. If $w\ne u$, then $u$ also becomes heavy unless marked.

* At $u$ no main label can miss a mark. The first line of the table leaves precisely the prescribed coefficient.
* For a receiver outside $C$, $u$ and the main list, all main labels must be marked, and $u$ must be marked. The second line gives zero. This includes a receiver in any private group or in none of the groups.
* For a receiver in the main list all the other main labels must be marked and $u$ must be marked. The last line gives zero.
* For a receiver in $C$ we lose one heavy label. With $u$ unmarked, no main label can miss a mark and the third line gives zero. With $u$ marked, at most one main label can miss a mark. The second and fourth lines give zero in the two possibilities.

Thus only the asserted contribution at $u$ remains. This uses the original transfer equation on $F$ throughout.

## 8. Strict transfers

Write $K$ for the total bracket count including the private groups and put $D_0=b-K$. Let $g$ be the old derivative for the surviving coefficient, namely $B$ times all the specified copies of $Q$ applied to $F$. There are $K-h$ marks. Every old slot other than the $p_0$ unmarked regular labels and the remaining zero-degree labels is marked. The number of donors is
$$
                         a-(K-h)=D_0+r .
$$
There are $D_0+r-p_0$ donors of slot degree $D_0$, followed by $p_0$ donors of slot degree $D_0+r$. Here degree zero in the bracket product means slot degree $D_0$ after differentiation. The transfer product kills $g$. In this order all steps are strict, since $p_0\ge r+1$ and the receiver degree before the last step is $D_0+r-1$. Each step is injective by the factorial inner product and commutator
$$
            \|E_{uj}v\|^2-\|E_{ju}v\|^2
                      =(\deg_j v-\deg_u v)\|v\|^2
$$
on a weight vector. The counts are nonnegative for sufficiently large $a$, since all test sizes are now fixed.

Consequently $g=0$ eventually. But persistence of $B$ gives nonzero $g$ infinitely often for this fixed number of copies. This proves Theorem 1. $\square$

This argument does not guarantee long regular products. It also allows arbitrarily many heavy labels. A resolution would need to address the surviving possibilities.
