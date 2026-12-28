# Pairing early and late generators for tails of threes

Research draft, 28 December 2026. We work over $\mathbb C$ in the ordinary characteristic-zero Foulkes problem. This proof includes a small finite rank calculation. Independent review and formal verification are pending.

## 1. Ordinary results

Let $1\le a<b$, $\lambda=(A,B,\nu)\vdash ab$, $A\ge B\ge3$, and write $s=\ell(\lambda)$.

**Theorem 1.** Suppose $4\le s\le a$ and
$$
                          \nu=(3^{s-3},3-e),\qquad e=0,1,2.
$$
The ordinary comparison
$$
       [s_\lambda]h_b[h_a]\ \ge\ [s_\lambda]h_a[h_b]                          \tag{1}
$$
holds for every gap if $s\ge a-1$. For even $b-a$ it also holds under the following conditions.

| Last part | Sufficient condition |
|---|---|
| $3$ | $a<2s-2$ |
| $2$ | $a<2s-2$ or $s$ odd |
| $1$ | $a<2s-3$ or $s$ odd |

**Corollary 2.** Suppose $b-a$ is even, $4\le s\le a$, $\lambda_3=3$ and there are $v$ threes below the first two rows. Then (1) holds whenever
$$
                              a-s<v.                                         \tag{2}
$$
No lower bound on either of the first two parts is needed beyond the partition conditions.

The full-length case was considered in [the earlier width-three argument](../root-contraction/Width-three.md). We give an argument using the same identities for length $a-1$ and for unbounded $a-s$ at even gaps. The method is to match generators between different numbers of sites. The important requirement is **freeness under multiplication** in the space after projecting to occupied sites. An inclusion at the first degree alone would give insufficient information for this argument.

The rectangular tail already has a generator two degrees late. At the next site count its character has a negative term and a positive term at successive late degrees. A single scalar two site counts farther along cancels both the initial loss and the remaining loss from that next count. The resulting comparison of occupied contributions holds independently of the restrictions on $a$ in the table. Those restrictions enter when returning from occupied sites to ordinary multiplicities.

## 2. A free character identity

Use binary special linear characters $U_i=\operatorname{Sym}^i\mathbb C^2$, $[j]=U_{j-1}$ for $j>0$, $[0]=0$, and $G(i,j)=\operatorname{Sym}^j U_i$ with negative indices giving zero. In identities of Laurent polynomials write $[k]=(z^k-z^{-k})/(z-z^{-1})$ for all integers. Products denote tensor products, and $\succeq$ denotes comparison of irreducible multiplicities.

For fixed $a,b$ as above let
$$
 \begin{aligned}
   D(n,h)&=G(a,b-n)G(n,a-h)-G(b,a-n)G(n,b-h),\\
   C_u(n)&=-D(n,n+u),\qquad u\ge1 .
 \end{aligned}                                                               \tag{3}
$$
Thus $D(n,h)$ is the target minus source contribution of a free module over $R_n=\operatorname{Sym}(U_n^*)$ generated at degree $h$. In particular $D(n,n)=0$ by the Gaussian factorial formula. Also $C_u(n)=0$ for $n>a$.

**Lemma 3.** For all $n,u\ge1$ one has
$$
                  D(n+u,n)=\sum_{i=0}^u G(i,u-i)\, C_u(n+i).                 \tag{4}
$$
This identity includes $n+u>a$.

**Proof.** For $n\le a$ set $x=a-n$, $y=b-n$. In [the common-root formula (3)](../common-roots/Binary.md#1-the-calculation-with-free-coefficients) take the parameters $(x,n+u,n,y-u)$. It gives
$$
       G(n+u,x)G(a,y-u)
           =\sum_{i=0}^u G(b,x-i)\,G(i,u-i)\,G(n+i,y-u-i).
$$
Here we use binary reciprocity $G(j,k)=G(k,j)$. If $y<u$ both sides vanish. Subtract the formula with $a,b$ exchanged, including when $x<u$. This gives (4). For $n>a$ the identity is zero on both sides. $\square$

In particular a generator at $(n+u,n)$ contributes the full opposite of a generator at $(n,n+u)$, together with further costs $C_u$ having positive coefficients in (4).

We use [the exterior transfer](../even-gap-transfer/Proof.md#3-one-map-at-all-twists) in two forms. At even gap $C_u(n)\succeq0$ for every $u$. Also if $N_c$ is a graded equivariant $R_n$-module such that $N_{n+j}=(R_n)_j N_n$ for $j\ge0$, then
$$
                 G(a,b-n)N_a-G(b,a-n)N_b\succeq0.                             \tag{5}
$$
For $n>a$ this last assertion needs no generation, since only a target term can occur. Both assertions hold at every gap for $n=a$ by inspection of (3) and by generation respectively. We will also use $C_u(a-1)\succeq0$ when $u\ge2$, since $G(a-1,1-u)=0$.

## 3. Occupied sites

Fix a tail $\nu$ from Theorem 1. Write $p=|\nu|$ and
$$
   K_{n,c}=\sum_{\substack{A'+B'=nc-p\\A'\ge B'\ge3}}
                 [s_{(A',B',\nu)}]h_n[h_c]\ U_{A'-B'} .
$$
This is the space of polynomials on $n$ symmetric sites of degree $c$ at each, transverse highest of type $\nu$ and invariant under shears adding the two binary rows to the transverse rows. This identification follows by taking binary highest vectors, which are then full highest vectors. Let $P_{n,c}$ be its image on retaining monomials having positive transverse degree on every site. Set
$$
                   Y_{n,c}=\sum_{j=s}^{\min(n,p)}G(c,n-j)P_{j,c}.
$$
We recall the ingredients from [the exact correction, Sections 3–5](../third-width-transfer/Proof.md#3-the-part-generated-by-occupied-sites).

* $K_{n,c}\succeq Y_{n,c}$ by choosing equivariant lifts and multiplying by pure binary generators. In a relation use the lowest total degree in those generators and reduce the lifts modulo them. The projected vectors and the monomials in the generators are independent.
* The spaces $P_{n,c}$ form a module over $R_n$, since symmetric multilinear binary forms preserve the occupied sites. Their coefficients form a polynomial ring by binary factorization. The action commutes with projection. The module is torsion free as a subspace of polynomials on labeled sites.
* For $e=1,2$ the module is generated from degree $n$ onwards as in (5) for every $n\ge s+1$. For $e=0$ this holds at $n\ge s+2$. Indeed [the incidence proof](../root-contraction/Incidences.md#1-generation) at $n$ sites uses $3+\sum_i(\nu_i-2)_+\le n-1$. The left hand side is $s$ for $e=1,2$ and $s+1$ for $e=0$. To spell out this use when the inequality fails at the initial site count, each product has three minors, with the third of height $s-1$ or $s$ respectively. Move one fixed site into every minor by the duplicate-row expansion. At degree $c\ge n+1$ the obstruction with cohomological degree $n-1$ would need at least $n-1$ sites in all three minors, impossible since the third height is at most $n-2$. At degree $n$ of cohomology, all sites must lie in at least two minors, so at least two lie in just the first two. Interchanging those sites fixes the minors' product and negates their top cohomology. All lower positive cohomological degrees would require a site in at least four minors. This proves the claim by the same basepoint-free Koszul argument, followed by projection.

### When the source has no correction

The possible positive shear cohomology terms, in the notation of [the shuffle list and its width-three evaluation](../third-width-transfer/Proof.md#6-positivity-and-the-families-in-section-1), have the following data.

| $e$ | $t$ | $h$ | $\rho$ | $M$ | $r=t+1$ | $\beta$ |
|---|---|---|---|---|---|---|
| 0 | $s-2$ | 0 | $(2^{s-2})$ | $s-1$ | $s-1$ | $2-s$ |
| 0 | $s-2$ | 2 | $(2^{s-1})$ | $s$ | $s-1$ | $-s-2$ |
| 1 | $s-3$ | 2 | $(2^{s-1})$ | $s$ | $s-2$ | $-s-3$ |
| 2 | $s-2$ | 0 | $(2^{s-3})$ | $s-2$ | $s-1$ | $4-s$ |

Indeed all parts of $\rho$ have size at most two, so the size test forces them all to be two. Such a shape with $l$ twos has a single increment at $M=l+1$, by the determinant square on the sum-zero representation and the upper bound from quadratic site sums. These cohomology calculations require $c\ge s$ and do not use the incidence assumption for generation.

In outer degree $n$ the projection is exact in the needed range if $n<M+r$ for every row. More explicitly,
$$
       P_{n,c}=\sum_{j\ge0}(-1)^j \bigwedge^j U_c\,K_{n-j,c}
                      \qquad(n<\min(M+r),\ c\ge s).                          \tag{6}
$$
Indeed a positive row can enter strictly negative total degree in the quotient complex only at exterior index $j\ge t+1$ and $n-j\ge M$. This is [the argument for (14)](../third-width-transfer/Proof.md#51-which-part-of-the-koszul-resolution-contributes). Thus $K_{a,b}=Y_{a,b}$ if $a<\min(M+r)$. In particular $P_{s,c}=K_{s,c}$, and for $e=0,1$ also
$$
                  P_{s+1,c}=K_{s+1,c}-[c+1]K_{s,c}\qquad(c\ge s).             \tag{7}
$$
The kernel in (7) is exactly the span of pure binary products with $K_{s,c}$ by independence of the lifts and equality of dimensions.

## 4. The first two site counts

For $c\ge s$ we claim
$$
    P_{s,c}=
    \begin{cases}
       G(s,c-s-2),&e=0,\\
       [s]G(s,c-s-1)-[2]G(s,c-s-2),&e=1,\\
       G(2,s-3)G(s,c-s),&e=2.
    \end{cases}                                                              \tag{8}
$$
For $e=0$ also put $n=s+1$. Then
$$
 \begin{aligned}
        P_{n,c}={}&G(3,s-4)G(n,c-s)
           +\big([2s]+[s-1][s-2]\big)G(n,c-s-1)\\
             &-[2][s+2]G(n,c-s-2)+[2]G(n,c-s-3).                              \tag{9}
 \end{aligned}
$$

We use [the complementary-minor model](../root-contraction/Width-three.md#2-the-dual-model). At $n$ sites form a two-row binary matrix $X$ and dual rows $Z$ satisfying $XZ^{\mathsf t}=0$. Use the alternating character of the sites and impose binary degree minus dual degree $c-3$ at every site. The dual highest type is the reversed complement of $\nu$, padded to length $n-2$, in width three. For $n=s$ it is $(e)$, and for $n=s+1$ it is $(3,e)$ with zeros omitted. More explicitly, complete the original matrix to an invertible square matrix. Use the last rows of its inverse transpose in reverse order for $Z$, and multiply by the cube of the determinant. Complementation of minors then gives the required primal polynomials. The determinant cube accounts for the site sign and the shift by three. Reversing the procedure on products of initial minors and taking binary translates gives all of $K_{n,c}$. The incidence equations give the full relations since the rank-two locus of $X$ is dense in their variety, and they form a complete intersection smooth on that locus. Indeed the annihilator of the dual rows has dimension at least two, so $X$ can be made full rank there. The expected codimension follows on that open set.

For a single dual row $z$ write $F_i=\bigwedge^{n-i}U_{c-3}=G(n-i,c-2-n+i)$ for the contribution of the unmarked sites when $i$ sites have positive dual degree. Here a site with dual degree $j$ uses binary forms of degree $c-3+j$. The two equations form a regular sequence of binary type $[2]$, of dual degree one and site degree difference zero. Removing them by the Koszul complex gives the following formulas for the types of sizes zero through three.
$$
\begin{array}{c|l}
 0 & F_0\\
 1 & F_1[c-1]-[2]F_0\\
 2 & F_2\bigwedge^2 U_{c-2}+F_1[c]-[2]F_1[c-1]+F_0\\
 3 & F_3\bigwedge^3 U_{c-2}+F_2[c][c-1]+F_1[c+1]\\
   &\quad -[2]\big(F_2\bigwedge^2 U_{c-2}+F_1[c]\big)+F_1[c-1].
\end{array}
$$
For instance at size three the markings are three singletons, a double and a singleton, or a triple. Equal positive degrees use the alternating power. This gives the table before and after subtracting the equation terms.

At $n=s$ the rows of sizes zero and one give (8) immediately. At size two, divide the asserted equality by $G(s-2,c-s)$ and use $[c]-[2][c-1]=-[c-2]$. The identity becomes
$$
   \frac{[c-1][c-2]}{[2]}-\frac{[c-s][c-2]}{[s-1]}
      +\frac{[c-s][c-s-1]}{[s-1][s]}
    =\frac{[s-2][c][c-1]}{[2][s]} .
$$
As a Laurent identity in $z^c$ only powers $-2,0,2$ occur. It suffices to check $c=0,1,s$, which follow from $[2][s]=[s-1]+[s+1]$ and substitution.

At $n=s+1$ the size-three formula reduces to
$$
      K_{s+1,c}=G(s-2,c-s)G(3,c-4)+G(s-1,c-s-1)[2c-2].
$$
Here we used $[c-1]\,([c]-[c-2])=[2c-2]$. Apply (7) and divide by $G(s-2,c-s)$. With $u=c-s$, $B_s=[2s]+[s-1][s-2]$, the equality (9) becomes
$$
 \begin{aligned}
  &\frac{[c-1][c-2][c-3]}{[2][3]}+
        \frac{[u][2c-2]}{[s-1]}-\frac{[c+1][u][u-1]}{[s-1][s]}\\
   &\quad=\frac{1}{[s-1][s][s+1]}\big(
       G(3,s-4)[c+1][c][c-1]+B_s[u][c][c-1]\\
   &\hspace{42mm} -[2][s+2][u][u-1][c-1]+[2][u][u-1][u-2]\big).
 \end{aligned}
$$
Only powers $-3,-1,1,3$ of $z^c$ occur. At $c=0,1,s$ both sides reduce respectively to $0,-[2],G(3,s-4)$. At $c=s+1$ use
$[s-1][s]-[s+2][s-3]=[2][3]$. This proves (9). The small evaluation points here test Laurent identities after division. They impose no assumption on representations of negative degree.

## 5. A free copy when the last part is two

**Lemma 4.** For $e=1$ the spaces $P_{s+1,c}$ contain a graded free copy of $U_{s-1}\otimes R_{s+1}(-s)$. In particular its character at $c\ge s$ is $[s]G(s+1,c-s)$ and the quotient still satisfies generation as in (5).

### Construction

Take $n=s+1$ sites with binary vectors $v_i$. Use dual rows $z,u$ for the type $(3,1)$. Write $(j,k)=\det(v_j,v_k)$ and $\Delta(T)$ for the product of the binary brackets of the ordered pairs of positions in a list $T$, taking each earlier position against each later one. For $g$ a binary form of degree $s-1$ alternate over the sites $i,j,k,T$ the expression
$$
      g(v_i)\,(j,k)^{s-2}\Delta(T)
      \begin{cases}
       z_i^2(z_j u_k-z_k u_j),&s\text{ even},\\
       z_i\big(z_j(z_i u_k-z_k u_i)+z_k(z_i u_j-z_j u_i)\big),&s\text{ odd}.
      \end{cases}                                                           \tag{10}
$$
In both cases the expression changes sign on interchanging $j,k$. The unmarked group $T$ has size $s-2$. The site degree differences are all $s-3$ and adding $z$ to $u$ fixes the dual polynomial. This gives an equivariant map $U_{s-1}\to K_{s+1,s}$. Compose with projection.

We prove the freeness by testing linear independence over the field of binary coordinates. A homogeneous relation with coefficients from $R_{s+1}$ would give (10) with a form $g$ whose coefficients depend on the binary points. At the resulting degree $c$ the primal polynomial belongs to the kernel in (7). In the dual model, at fixed generic binary points, this kernel is contained in the span of
$$
                         z_i^2(z_i u_j-z_j u_i).                              \tag{11}
$$
Indeed each pure product omits one site $i$ from all three minors on the other $s$ sites. Two minors have height $s$ and one height $s-1$. Their complements are two singletons at $i$ and a pair containing $i$. The assertion is only a containment, which suffices. We use it for the global relation at its actual degree, before passing to rational coefficients.

### Testing on disjoint supports

Work first with $s\ge9$ and $v_i=(1,t_i)$ for distinct generic $t_i$. Arbitrary independent scalings can be restored by inverse scalings of the dual coordinates, because the site degree differences are fixed. Put
$$
                          w_i=\prod_{j\ne i}(t_i-t_j)^{-1}.
$$
Divide the alternation by the full Vandermonde. Apart from a common nonzero constant, the coefficient of the displayed dual factor in the sum over ordered distinct $i,j,k$ is
$$
              g(v_i) w_i w_j w_k
                  (t_j-t_i)(t_k-t_i)(t_k-t_j)^{s-1}.                          \tag{12}
$$
Indeed the removed brackets are precisely those with at least one end among $i,j,k$.

Choose three vectors $A,B,C$ in $\ker X$ supported on disjoint triples, each nonzero on its three sites. For a triple $(i,j,k)$ take values $(t_j-t_k,t_k-t_i,t_i-t_j)$. Substitute $z=A+\epsilon B$, $u=C$ and take the coefficient of $\epsilon$. This kills (11). For either parity, half the coefficient from (12), with the same constant suppressed, is
$$
 \sum_{i\in\operatorname{supp} A} g(v_i)w_i A_i^2\!
 \sum_{j\in\operatorname{supp} B,\ k\in\operatorname{supp} C}
    w_j w_k (t_j-t_i)(t_k-t_i)(t_k-t_j)^{s-1} B_j C_k.                       \tag{13}
$$
In the odd case the term containing $z_i u_i$ vanishes by disjointness.

Fix the triple $I$ of $A$. There are at least seven remaining sites. Choose three of them with distinct coordinates $l_1,l_2,l_3$ and four more as two pairs of auxiliary sites. For each $1\le p<q\le3$ use $B$ on the site of $l_p$ and the first auxiliary pair, $C$ on the site of $l_q$ and the second pair. We claim that the three inner sums in (13), as functions of $t_i$, span the polynomials of degree at most two over the fraction field.

Indeed, move the three coordinates in $I$ respectively towards $l_1,l_2,l_3$ with the other coordinates fixed. In each row divide the inner sum by the product of the two singular weights $w_j w_k$ at $l_p,l_q$. The only surviving term in the limit is a nonzero scalar times $(l_p-T')(l_q-T')$ as a polynomial in a formal argument $T'$. These three polynomials are independent by evaluating at $l_1,l_2,l_3$. Thus the generic coefficient matrix is invertible. Evaluation at the three distinct $t_i$ for $i\in I$ is also invertible. Since $w_i A_i^2$ is nonzero, (13) forces $g(v_i)=0$ on $I$. Varying $I$ forces $g=0$. This reasoning allows $g$ itself to depend rationally on all the $t_i$.

### Finite certificate for four through eight rows

For these sizes we give a direct full-rank test after projection in the primal variables. Label sites $0,\ldots,s$ and set $t_i=1+i(i+1)$. Use the binary rows $1,t$ and append $s-2$ transverse rows. Fill the transverse entries in row order in each of $s$ successive evaluations with the stream $v\leftarrow v^2+17$ starting at $1345+s$ and using the updated value each time, modulo $1000003$. Do not restart the stream between evaluations.

For each evaluation use inclusion-exclusion over the sets of sites whose transverse coordinates are set to zero. Four or more such sites already kill the height-$s$ minors. Write $Z_i=(-1)^i$ times the determinant on all but site $i$, and $Z_{jk}=(-1)^{j+k}$ times the determinant on all but $j,k$ in the first $s-1$ rows when $j<k$, extended by antisymmetry. Use $Z_i$ and $Z_{jk}$ for the dual singleton and bracket in (10) by complementary minors, suppressing an overall sign. Take $j<k$ and the remaining sites in increasing order in the alternation, dropping the common nonzero repetition factor. The columns use $g(v_i)=t_i^l$ for $0\le l<s$. The determinants of the resulting $s$ by $s$ matrices are

| $s$ | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|
| residue | 241553 | 629557 | 865206 | 959171 | 444374 |

The calculation is in [base.py](base.py). A nonzero residue gives a nonzero integer determinant and therefore full rank for generic binary vectors. This proves the independence for the remaining sizes. The polynomial ring of binary coefficients embeds by binary factorization, so the absence of a relation proves freeness. The generation statement follows from Section 3 by passing to a quotient. $\square$

## 6. A free scalar when the last part is three

**Lemma 5.** For $e=0$, the spaces $P_{s+2,c}$ contain a free copy of $R_{s+2}(-s)$ with scalar generator.

**Proof.** Set $k=s-2$. On $s+2$ sites use the [constant-tail invariant, Section 3](../marked-line/Constant-tail.md) with groups $C,P,R$ of sizes $k,2,2$. Let $D(C,P)$ denote the determinant on all $s$ rows using the concatenated columns. Average
$$
               D(C,P)^2 D(C,R)\,\Delta(C)\Delta(R)
                       (P_1,R_1)^k (P_2,R_2)^k                              \tag{14}
$$
over site permutations, using binary brackets as in Section 5. Each site has degree $s$. The three determinants give the tail $(3^{s-2})$, with the shear invariance, and the whole expression is binary invariant.

We must show survival **after projection**. At $s-4$ distinguished sites prescribe the cube of a different transverse coordinate at each, using the first $s-4$ transverse rows. These sites must lie in all three determinants, hence in $C$. Remove the assigned rows and columns in all determinants. We can keep the distinguished sites in a fixed order at the beginning of $C$, since reordering $C$ changes the two alternating factors by the same sign. There remain two sites $J$ of $C$ and the four sites of $P,R$.

At these six sites use three binary vectors $X=(1,0)$ and three $Y=(0,1)$. At a site of binary direction $V$ take the two remaining transverse coordinates to be $t_i V$, with separate scalar variables. Extract the product of all six $t_i$. This enforces occupancy everywhere. Use generic distinct binary directions at the distinguished sites, away from $X,Y$.

The Vandermondes require one $X$ and one $Y$ in $J$ and in $R$, hence also in $P$. Order $J$ and $R$ as $X,Y$ without affecting signs, reordering $P$ simultaneously with $R$ where necessary. The last two brackets require the cross pairing between $P$ and $R$, giving $(-1)^k$. Up to the fixed removal sign, the squared determinant now gives
$$
                (t_{J_X}-t_{P_X})^2(t_{J_Y}-t_{P_Y})^2 .
$$
The last determinant must supply $t_{R_X}t_{R_Y}$, with coefficient one in its four remaining rows. The two squared differences then supply the other four variables with coefficient four. Every surviving assignment therefore gives the same nonzero value, including the fixed Vandermonde on the distinguished sites followed by $X,Y$. This proves the required nonvanishing. Torsion freeness gives the free scalar copy, and the quotient inherits generation at $s+2$. $\square$

## 7. Cancellation and return to ordinary multiplicities

**Proposition 6.** For all three tails, $Y_{b,a}\succeq Y_{a,b}$ if either $b-a$ is even or $s\ge a-1$. Here $a\ge s$. There is no other size restriction.

**Proof.** The contribution of a factor $T G(n,c-h)$ in a site character is $T D(n,h)$ by (3).

For $e=2$ the initial term of (8) gives zero difference, and all later terms satisfy (5). For $e=1$ set aside the free copy from Lemma 4 at $s+1$. Its contribution together with (8) is
$$
   -[s] C_1(s)+[2] C_2(s)+[s]D(s+1,s)
                  =[s] C_1(s+1)+[2] C_2(s).                                 \tag{15}
$$
The identity is (4) with $u=1$. The quotient and all subsequent terms satisfy (5).

For $e=0$ set aside the scalar from Lemma 5 at $s+2$. Combine its contribution with (8) and (9). The term with $B_s$ has zero difference. The result is
$$
 \begin{aligned}
    &-C_2(s)+G(3,s-4)D(s+1,s)+[2][s+2]C_1(s+1)
                          -[2]C_2(s+1)+D(s+2,s)\\
    &\hspace{5mm}=G(3,s-4)D(s+1,s)+[2][s+2]C_1(s+1)+C_2(s+2).                 \tag{16}
 \end{aligned}
$$
Here (4) with $u=2$ cancels two separate negative terms. The quotient at $s+2$ and the remaining terms satisfy (5).

At even gap apply (4) and the signs in Section 2. For $a\le s+1$ and arbitrary gap, all the modules using (5) have site count at least $a$. The $C_u$ terms in (15) and (16) have the direct signs from Section 2. In (16), $D(s+1,s)$ for $a=s$ has only a target term, and for $a=s+1$ satisfies (5) because a free module generated one degree early is generated from degree $a$ onward. This proves the proposition. $\square$

**Proof of Theorem 1.** When $a<\min(M+r)$, the proposition and Section 3 give
$$
                   K_{b,a}\succeq Y_{b,a}\succeq Y_{a,b}=K_{a,b}.
$$
The three thresholds are $2s-2,2s-2,2s-3$, respectively. They include $a\le s+1$ except for $s=4,e=2,a=5$, covered by [a three with ones](../three-with-ones/Proof.md).

For $e=1,2$ there is a single row. In that case [the exact correction (13)](../third-width-transfer/Proof.md#5-the-exact-formula) applies irrespective of generation. It gives
$$
 \begin{aligned}
   K_{b,a}-K_{a,b}-(Y_{b,a}-Y_{a,b})
      &=\sum_{H=\max(a-M+1,r)}^{\min(a,b-M)}
           [ab+\beta+1-HW]\,C(H,W,r),\\
     W&=a+b-M+1-H,\\
     C(H,W,r)&=G(W,H-r)G(r,W-r-1)-G(H,W-r)G(r,H-r-1).
 \end{aligned}
$$
The string lengths are positive and $W>H\ge r$. If $s$ is odd then $M$ is odd in both cases. Thus even $b-a$ gives even $W-H$, and $C(H,W,r)$ is the nonnegative $C_1(r)$ of Section 2 with orders $H,W$. This proves the additional cases and hence (1). $\square$

**Proof of Corollary 2.** Theorem 1 covers fewer than two tail entries below three. For the remaining cases write $\nu=(3^v,2^w,1^f)$ with $w+f\ge2$. The incidence criterion holds already at $s$ since $3+v\le s-1$. The shuffle list is empty if both $w,f$ are positive. If $f=0$ its single threshold is $M+r=s+v+1$, and if $w=0$ it is $s+v$. Under (2) each exceeds $a$. Apply (5) to all occupied terms and use source exactness, as in [the width-three criterion](../third-width-transfer/Proof.md#2-the-criterion). $\square$

### What survives outside the range

At odd gaps use the common multiplier from [the spinor transfer, (8)](../spinor-transfer/Proof.md#5-ordinary-multiplicities), with dimensions $a+b-2n$ for $s\le n\le a$. This proves the multiplied form of Proposition 6 at every gap. Indeed every $C_u$ in (15) and (16), the expansion of $D(s+1,s)$, and the module quotients admit that same multiple. For $e=1,2$ include also the dimensions $H+W-2r$ appearing in the single correction to obtain the corresponding ordinary weighted sums. For $e=0$ the source threshold remains necessary for this deduction with the present proof. We have made no assertion that the two cohomology contributions in the rectangular case can be added as independent rows.

The unrestricted conjecture remains open here.
