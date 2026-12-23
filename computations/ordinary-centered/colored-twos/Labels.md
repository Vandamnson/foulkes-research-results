# A uniform linear increment at even width in the ordinary Foulkes comparison

Research draft of 23 December 2026. The arguments here and the earlier project drafts they use await independent review. We work over the complex numbers.

## 1. A fixed fraction of a second row

For $1\le a\le b$ and $\lambda\vdash ab$, let
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Suppose $\ell(\lambda)\le a$ and pad with zeros. The remaining shapes have $S=0$ by Pieri. Write $q=b-a$ and let
$$
        M=\sum_{i=1}^a(\lambda_i-b)_+=\sum_{i=1}^a(b-\lambda_i)_+
$$
be the number of boxes moved from $(b^a)$. An empty last row uses $b$ boxes.

**Theorem 1.** Suppose $b$ is even and $M\le(1+10^{-9})b$. Then $S\le T$ if
$$
                       10^4\le q\le b^{1/100}.                       \tag{1}
$$

**Corollary 2.** For all even $b\ge\exp(30000)$, uniformly in $1\le a\le b$,
$$
                M\le(1+10^{-9})b\quad\Longrightarrow\quad S\le T.   \tag{2}
$$
The onset is included to make the quantifiers explicit. It is far beyond a practical cutoff.

The [repeated-parts comparison](../repeated-parts/Window.md#1-a-linear-increment-at-fixed-gap) already allows a positive fraction at each fixed gap. Its uniform increment is $e^{-290}b/\log b$. A loss in the even proof occurs when many large parts must split simultaneously. Their pieces become indistinguishable after symmetrization. We give the pieces labels in the $q$ additional rows of the target. The labels survive both determinant projection and the loss of the ordering of the sites. This argument treats even widths. It does not establish the unrestricted ordinary conjecture.

**Deduction of the corollary.** Equality holds if $a=b$ or $a=1$. For $0<q<10^4$ use the earlier [finite even bound](../repeated-parts/Window.md#1-a-linear-increment-at-fixed-gap) with $K=\lfloor10^{-9} b\rfloor$ and $m=2\lceil(q+1)/2\rceil$. In $13q+(21m+2)(m+6K+72q+3)$ the constant term is below $10^{12}$ and the part involving $K$ is below $b/100$. Use Theorem 1 up to $b^{1/100}$.

For larger gaps we may take $a>\sqrt b$ by [quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex). Let $y=\log b$. Here $b^{1/100}\ge2e^{280}y$ and $(\sqrt b-2)/4\ge e^{280}y^2$ for $y\ge30000$, by evaluation at the left endpoint and monotonicity of the ratios. If $q\ge b/4$, we have $q(ab-M)\ge b^2(a-2)/4$. Otherwise $a>3b/4$, so $\min(b,\lambda_{\lfloor b/2\rfloor+1})\ge b-8$ by summing the deficits of at least $b/4$ rows. These are the two tests of [Orders of minors, Theorem 1](../orbit-orders/Orders.md#1-two-bounds). $\square$

## 2. Which profiles need to split

Assume (1) for the rest of the proof. We have $b\ge q^{100}$. By [the disjoint transfer bound](../disjoint-transfer/Surplus.md) we may take $e=\lambda_a<13q$. Let $\alpha,\beta$ list the excesses and deficits respectively, as partitions of $M$. Put
$$
 \begin{aligned}
 u&=M-b+e=|\beta|-\beta_1,\qquad p=q+\ell(\beta),\\
 m&=2\lceil(q+1)/2\rceil,\qquad L=\lceil10^{-5}b\rceil .
 \end{aligned}
$$
Then
$$
   b-13q\le M\le(1+10^{-9})b,\qquad
   0\le u\le 2\cdot10^{-9}b,\qquad p\le q+1+u\le3\cdot10^{-9}b .      \tag{3}
$$

We use the following facts from the [repeated-parts model](../repeated-parts/Window.md#2-the-range-requiring-a-proof). Take matrices $Y,X$ with $\ell(\beta),\ell(\alpha)$ rows respectively. A site is a column. A profile $\rho$ is a partition of $M$ with all parts at least two. On $\ell(\rho)$ sites let $H_\rho$ be the space of joint highest polynomials of types $\beta,\alpha$ in $Y,X$, with both site degrees equal to $\rho_i$ and simultaneous symmetry among equal parts. Restriction of harmonic source polynomials at the constant mode equal to one and all degree-one modes zero gives
$$
                            S\le\sum_\rho \dim H_\rho .              \tag{4}
$$
The target has $b$ sites. Put $q$ rows $A$ before $Y$ and call the stacked matrix $C$. Then $T$ is the dimension of the simultaneous site invariants of joint highest type $((b^q,\beta),\alpha)$ in
$$
         \mathbb C[C,X]/(CX^{\mathsf T}),\qquad
                        \deg C_i-\deg X_i=q.                        \tag{5}
$$
Here degrees are per site. In particular we need a full determinant character $\det^b$ in $A$, highest vectors in $Y,X$, and invariance under $Y\mapsto Y+PA$ for all $P$.

Call a profile retained if
$$
                 \ell(\rho)\ge L\qquad\text{or}\qquad
                           \sum_{i=1}^m \rho_i\le0.99b ,             \tag{6}
$$
padding by zeros. All other profiles will be split. The restriction to the relation space in (5) is injective on the entire span of candidates with retained $X$ profiles and the prescribed row weights and site differences. Indeed, [the pivot lemma](../repeated-parts/Window.md#3-choosing-the-pivot-columns-after-restricting) with $r=q+1$ would give a monomial with
$$
 \ell(\rho)\le p+B_0,\qquad
 \sum_{i>r}\rho_i\le2B_0+u+2(p-r),\qquad B_0=M-b+2p-2.
$$
Its hypotheses $b\ge2p$, $M\le2(b-p)$ follow from (3). The first bound is less than $L$, and the second less than $10^{-6}b$, forcing the first $m$ parts to sum to more than $0.99b$. This contradicts (6).

The following sections describe how to store many distinct labels on the sites of degree two. Those sites will form a single block with some empty sites. The remaining occupied sites will be used for the shear equations.

## 3. A set of monomials for the labels

Put $H=\mathbb C^q$, and $x_*=x_1\cdots x_q$. We use a set $\mathcal A$ of normalized degree-$q$ monomials in $H$. It contains $x_*$ and $1100m$ pairs $a_i^+,a_i^-$ whose exponent vectors sum to $(2^q)$ within each pair. All exponents are at most two. For any two different monomials with exponent vectors $\alpha',\beta'$ in the set, require
$$
                  \tfrac12\|\alpha'-\beta'\|_1\ge q/10.              \tag{7}
$$
Normalization uses the inner product with squared monomial norm the product of exponent factorials.

Here is an explicit construction. Set $s=\lfloor q/2\rfloor$. A sign word of length $s$ assigns exponents $(2,0)$ or $(0,2)$ to each successive pair of coordinates, with a final exponent one if $q$ is odd. Its negative gives the complementary assignment. Take $h$ the largest power of two at most $s/4$. Use Walsh words $w_i(v)=(-1)^{i\cdot v}$ for binary vectors of length $\log_2 h$, indexed by the same space. Concatenate
$$
                        w_i,\ w_j,\ w_k,\ w_{i+j+k}
$$
and fill the remaining $s-4h$ positions with positive signs. Distinct triples differ in at least two of the four indices, and distinct Walsh words differ in half their positions. Distances between concatenations are between $h$ and $2h$, with $h>s/8$ and $2h\le s/2$. Taking negatives keeps the minimum distance at least $h$. The distance in (7) between two sign words is twice their Hamming distance, and the distance to $x_*$ is $s$. We have $h^3>1100m$ for $q\ge10^4$, so use the first $1100m$ triples in lexicographic order and their negatives.

Let $N$ be a number of sites with $1\le N\le0.002 b$. Consider words of length $N$ in $\mathcal A$ and their simultaneous images under permutations of the $q$ letters. Their span $U$ is a subspace of $(S^q H)^{\otimes N}$. The word positions are ordered. Write
$$
                          B=2\lfloor b/8\rfloor .
$$
Let $\Pi$ be orthogonal projection onto the sum of core $GL(H)$ types of first row at most $B$.

**Lemma 3.** The restriction of $\Pi$ to $U$ is injective.


**Proof.** Let $J$ count occurrences of $x_1$ and $g$ be unitary. For a normalized monomial $f$ with exponents at most two, the derivative calculation in [the exterior-power estimate, equation (15)](../repeated-parts/Window.md#8-a-first-row-estimate-in-exterior-powers) gives
$$
                  \langle gf,\binom Jj gf\rangle\le2^j .
$$
Indeed this is the squared norm of the $j$th derivative in a unit direction divided by $j!$. If $f,f'$ are distinct elements of $\mathcal A$, their corresponding derivatives in the original coordinates have disjoint monomial supports for $j<q/10$, by (7). The mixed entry of the rotated binomial operator therefore vanishes for these $j$, and has absolute value at most $2^j$ for other $j$ by Cauchy–Schwarz.

For $t=6/5$ expand $t^J$ at one. The diagonal entries after rotation are at most $5/3$, and the off-diagonal entries are at most $(5/3)(2/5)^{q/10}$. As $|\mathcal A|=2200m+1$, the absolute row sums are less than three for $q\ge10^4$. This bounds the norm of the compression of $g^{-1}t^Jg$ to the label span by three. The same holds for every fixed permutation of the letters.

On words use the total $J$. For a single permuted alphabet the norm bound becomes $3^N$ by tensor product. Decompose $v\in U$ into at most $q!$ orthogonal pieces by assigning each distinct basis word to one alphabet containing it. Apply Cauchy–Schwarz to the sum of the images under $t^{J/2}g$. This gives
$$
                       \langle gv,t^J gv\rangle\le q!\,3^N\|v\|^2 . \tag{8}
$$
On averaging over $U(q)$ the scalar on a type of first row $D$ is at least $t^D/\binom{D+q-1}{q-1}$. Indeed this is the lower bound from the dimension of the subspace of maximal first-letter degree, by branching and Weyl dimension as in the cited estimate. For $D>B$ we have $D\le qN$ and
$$
 \log\frac{t^D}{\binom{D+q-1}{q-1}}
       \ge B\log(6/5)-q\log(qb+q)>0.04b,
 \qquad
                  \log(q!\,3^N)<0.003 b .
$$
For example $q\log(qb+q)\le3 b^{1/100}\log b<10^{-4}b$ in (1). A nonzero $v$ supported exclusively on these types would contradict (8). $\square$

## 4. Putting the labels into determinant polynomials

Let $U_0\subset U$ be the subspace of weight $(N^q)$ invariant under letter permutations. The following map respects permutations of all $N$ word positions.

**Lemma 4.** There is a linear injection of $U_0$ into the space of polynomials of row character $\det^B$ on $B$ sites of $A$, of degree $q$ at every site and symmetric on the last $n=B-N$ sites.

**Proof.** Let $F$ extract the coefficient of $x_*$. By the [exact averaging construction, equation (21)](../repeated-parts/Window.md#9-applying-the-width-estimate-for-odd-b), there is one $Q\in S^n(S^qH)$ for which
$$
        \int_{SU(q)}Q(F\cdot g) f(g)\,dg
           =\int_{\mathcal L}\chi(l)^n f(l)\,dl                     \tag{9}
$$
for matrix coefficients of the types of size $qN$ and first row at most $B$. Here $(F\cdot g)(p)=F(gp)$, and $\mathcal L$ is the subgroup of monomial matrices in $SU(q)$ with underlying permutation sign $\chi$. The two integrals use Haar probability measure. The identity only requires $n\ge q(q-1)$, which follows from (1) and the bound on $N$. In the cited proof the parity of the original rectangle enters in the last evaluation. We use $B$ even here.

For clarity, averaging $f(lg)$ with weight $\chi(l)^n$ gives $f_{\mathcal L}(g)$. Its conjugate on $SU(q)$ is polynomial of degree $qn$ because each dual type twisted by $\det^B$ is polynomial of that degree. Diagonal averaging gives degree $n$ in each row and the sign gives row symmetry after correcting permutation matrices to determinant one. By quadratic stabilization this is an allowed multiplier $Q(F\cdot g)$. If every multiplier pairs to zero with $f$, pairing with this conjugate gives $\|f_{\mathcal L}\|^2=0$. The functional $f_{\mathcal L}(1)$ thus vanishes on the common kernel, yielding (9) by linear algebra.

For $v\in U_0$ take the $SU(q)$ average of $(\Pi v)\otimes Q$. It has the indicated row and site types. Evaluate its last $n$ sites at $F$ in the symmetric algebra. Each $l\in\mathcal L$ acts on $\Pi v$ by $\chi(l)^N$ because $\Pi$ preserves the balanced weight and permutation invariance. By (9) the result is $\Pi v$ since $n+N=B$ is even. Apply Lemma 3. Every operation commutes with permutations of the first $N$ sites. $\square$

## 5. Splitting a concentrated profile

Take a profile failing (6). Set $R=b/(40m)$. Call every part $k_i\ge R$ a donor and number them in decreasing order, resolving ties in any fixed order. By (3) there are at most $41m$ donors and their total mass exceeds
$$
                          0.99b-mR=0.965b.
$$
We choose a new profile $\sigma$ by the following rules.

**Recording the original profile.** There are at most $161m$ parts of size at least $R/4$ in the original profile. All original parts below $R/4$ other than twos will remain unchanged, and no new such parts will occur except twos. Record the list of original parts at least $R/4$, padded with zeros to $161m$, by a set of $1000m$ distinct positive integers at most $\lfloor\sqrt b\rfloor$. Use any fixed injection. There are enough sets since
$$
 \binom{\lfloor\sqrt b\rfloor}{1000m}
    \ge\left(\frac{\lfloor\sqrt b\rfloor}{1000m}\right)^{1000m}
    >(2b)^{161m}.
$$
For example the base in parentheses exceeds $b^{0.4}$ in (1). These integers will be frequencies of label pairs. The original count of twos will be visible separately.

**The new twos.** For donor $i$ put
$$
                      n_i=\lfloor k_i/2000\rfloor+41m-i .
$$
These are strictly decreasing and larger than $\sqrt b$. Split off $2n_i$ parts equal to two from donor $i$. In addition, for every integer $j$ in the recorded set split off $2j$ further twos from the first donor. The old twos stay in their own group. Let $N$ be the total number of twos after this operation. We have
$$
                 0.0009 b\le N\le 0.002 b.                           \tag{10}
$$
Indeed the donor count gives at least $0.965b/1000-82m$ twos before recording the set. For the upper bound use $M/1000+2(41m)^2+2000m\sqrt b+L$. Even in the first donor the mass removed is at most $k_i/500+164m+4000m\sqrt b<0.01 k_i$ since $k_i\ge R$. The remaining mass $s_i$ of every donor is at least $0.99 R$.

**The larger pieces.** Split $s_i$ into $j_i=\lceil2s_i/R\rceil$ distinct integers in $[R/4,R]$. Require every new piece to be different from the original nondonor parts and from all earlier pieces. Here is a direct construction. The average $s_i/j_i$ is between $0.33R$ and $R/2$, and $2\le j_i\le 82m$. Choose the first $j_i-2$ integers within $1000m$ of the average, avoiding the forbidden values. At any point there are at most $161m$ forbidden values in the interval since they account for disjoint mass at most $M$. For the final two there is a prescribed sum with half within $41000m^2$ of the average. Take one integer within $1000m$ of this half and the other its complement, avoiding at most $322m+1$ exclusions. These intervals stay inside $[R/4,R]$ by (1).

Consequently $\sigma$ is retained by (10). Each part other than two is at most $R$. There are at most $L+4M/R$ such parts, since every new larger piece is at least $R/4$. All choices above can be made once for each input profile.

**Polarization and the labels.** A part $k$ carries $S^kY\otimes S^kX$, using the row-letter spaces. Splitting it into pieces by tensor polarization in the two alphabets is injective, since multiplying the pieces recovers the input. The polarizations are equivariant and symmetric among pieces of equal degree of the same donor. Label the $N$ twos as follows.

* Give the old twos $x_*$.
* Use a different complementary pair from $\mathcal A$ for each donor $i$, assigning $n_i$ occurrences to each sign.
* Use distinct further pairs for the recorded integers $j$, with $j$ occurrences of each sign, all in the part split from the first donor.

At most $1041m$ pairs are needed. The word of labels is balanced of weight $(N^q)$. Tensor the polarized inputs with the word. Average over simultaneous permutations of the $N$ twos, acting on their $Y,X$ factors and label positions, and average over permutations of the $q$ core letters on the labels. The result has coefficients in $U_0$. For each profile $\sigma$ receiving such inputs, also include the original retained space $H_\sigma$, using $x_*$ on every two.

**Lemma 5.** For each such $\sigma$, these maps are jointly injective into the labelled space, with simultaneous symmetry on every group of equal parts.

**Proof.** The only new repetitions occur among the twos. Read a coefficient at the original word of one of the averaged inputs. A permutation of the core letters is a bijection of monomials that fixes $x_*$. Thus the frequency of $x_*$ and the multiset of all other positive frequencies are preserved. Each frequency besides that of $x_*$ occurs twice. Those at most $\sqrt b$ recover the recorded set. Together with the old count of twos and the unchanged parts below $R/4$ in $\sigma$, this determines the entire original profile. The retained copy has only $x_*$ and is separate.

For the same input, any permutation returning the word, possibly after a core permutation, must preserve the old twos and each group of common frequency. Each of the other groups lies within a single donor, even if the two signs exchange. Hence the polarized tensor is unchanged by the corresponding site permutation. The coefficient is a positive scalar times that tensor. The unlabelled pieces at degrees above two are symmetric when required, since all new larger pieces are distinct and avoid the old degrees. This proves the claim. $\square$

Apply Lemma 4 to these coefficients. It gives a polynomial on the $N$ two-sites and $B-N$ empty sites, with $A$ degree $q$ at each site and character $\det^B$. The $Y,X$ factors are unchanged. We call these $B$ sites the distinguished block.

## 6. Placing the distinguished block

It remains to impose all site symmetries, the shear equations and the relations in (5). The proof is a modification of [the determinant test](../repeated-parts/Window.md#5-testing-all-the-summands-after-projection). The positioning of the ordinary blocks relative to the distinguished one is important.

For a retained profile that receives no split input use the construction there with just its ordinary unmarked copy. To check the ordering condition, expand a coefficient in $Y$ into products of $\beta_1$ initial-row minors with the prescribed degrees. These products span by matrix Cauchy. In such a product $G$, at most $2u$ occurrences are in minors taller than one. Call a site rich if at least two of its occurrences are singleton minors. The total degree of occupied sites that are not rich is at most $4u$. There are at least $m$ rich sites. If the length is at least $L$, at most $2u$ occupied sites are not rich. Otherwise fewer than $m$ rich sites would put mass at least $M-4u>0.99 b$ in the first $m$ parts, contrary to (6). The ordinary test now works by ordering the rich sites first. The other needed inequality $b-\ell(\rho)-m\ge4u$ follows from $\ell(\rho)\le M/2$.

Now fix a profile $\sigma$ receiving split inputs, and use Lemmas 4 and 5 for the entire sum assigned to it. Write $t_0$ for the number of occupied sites other than twos. We have
$$
        t_0\le L+4M/R<0.001 b,\qquad M-2N-4u>0.99 b .               \tag{11}
$$
All these $t_0$ sites have degree at most $R$. In every product $G$ of the indicated $Y$ minors of degrees $\sigma$, at least $m$ of these $t_0$ sites are rich. Otherwise they account for at most $(m-1)R+4u$ occurrences, contradicting (11).

**The ordinary blocks.** Put $z=m\lceil t_0/m\rceil$. Use $z/m$ ordinary blocks of size $m$ before the distinguished block. These contain the $t_0$ occupied sites in question and $z-t_0$ empty sites. After the distinguished block place all remaining empty sites in ordinary blocks of size $m$, adding the even remainder to the final block. The first ordinary block uses $D_0$, the others use $D_j$ from [the earlier block construction](../repeated-parts/Window.md#4-several-copies-of-the-same-profile). In particular all ordinary block factors are nonzero, have $A$ degree $q$ at each site and determinant exponent equal to block size. On the initial block
$$
             D_0(A)=\left[\prod_i Y_{1i}\right]D^+(A,Y_1),
$$
where $D^+$ has character $\det^m$ on the first $q+1$ rows.

Take their product $D_*$ and average it **separately** on the $t_0$ occupied ordinary sites and on the ordinary empty sites. Denote this average by $D$. It is nonzero since further averaging on all ordinary sites is nonzero by multiplication in the symmetric algebra on $S^qH$. The placement of the two sets within the blocks is fixed by the counts just specified.

Multiply each labelled polynomial $J$ from Lemma 4, including its $Y,X$ coefficients, by $D$ and average over all empty sites, including the $B-N$ previously distinguished empties. This operation is injective. With the occupied letters as coefficients, it is multiplication by a nonzero element in the polynomial algebra on the empty-site modes of degree $q$ in $A$. Here we use that $D,J$ are each already symmetric on their own empty sites. The resulting $A$ dependence is invariant under permutations of the $t_0$ occupied ordinary $A$ columns alone as well as under all empty permutations.

Average over all simultaneous site permutations and project orthogonally to invariance under $Y\mapsto Y+PA$. At a prescribed ordering of the $X$ degrees, only the stabilizer of this ordering contributes to the average, and it fixes the summands. The ordered component thus changes by a nonzero scalar before shear projection. Different sorted profiles are separated by $X$ degrees, which the projection preserves.


## 7. The shear pairing with many labels

Fix a nonzero $X$ monomial coefficient before shear projection and suppress the common scalar. Write it as
$$
                         F(A,Y)=\operatorname{Av}_{\rm empty}(D J(A,Y)).
$$
Choose a product $G$ of initial-row minors of $Y$ of the required site degrees with partial pairing
$$
              F_G=\langle F,G\rangle_Y
                  =\operatorname{Av}_{\rm empty}(D J_G)\ne0,
        \qquad J_G=\langle J,G\rangle_Y .
$$
We use the inner product linear in the first argument with orthogonal monomials of squared norms the products of their exponent factorials. Such a $G$ exists by the spanning assertion of Section 6. The partial pairing $J_G$ has row character $\det^B$ in $A$ on the distinguished block. Expand it into products of $B$ maximal minors in that block, retaining individual site degrees. This follows by matrix Cauchy and expansion under column substitutions. Use the analogous expansion of the ordinary factors after the initial block.

Order the ordinary occupied sites with rich ones first, followed by the $z-t_0$ initial empty fillers, then the distinguished block and the final empty blocks. Remove one singleton at each initial site of $G$. Assign every remaining $Y$ minor to a different $A$ determinant in a strictly later block than any of its sites.

Here are the nested capacity inequalities giving the assignment.

* After the initial block the total demand is $\beta_1-m\le b-m$.
* At any later ordinary block before the distinguished one let $x$ count the earlier sites. When all earlier sites are rich, at least $2x$ original singletons precede this block. Demand is at most $\beta_1-2x\le b-x-m$, since $x\ge m$. Otherwise the remaining ordinary sites contribute at most $4u$ occurrences and the distinguished block contributes at most $2N$. This is less than $b-z$ by (3), (10) and (11).
* At the distinguished block, all requests reaching it use its two-sites, so demand is at most $2N\le b-z-B$. No later block contains a $Y$ site.

Assign by descending latest block of a request. As in the earlier determinant test, insert $D^+$ for $D_0$ and the removed singletons. Replace each paired product by
$$
 \det(A_I)\det(Y_{[v],K})
       \quad\longmapsto\quad
 \det\begin{pmatrix}A_I&A_K\\Y_{[v],I}&Y_{[v],K}\end{pmatrix}.
$$
The test is shear invariant. Every nonleading term in a stacked determinant moves positive $Y$ degree to a strictly later block. This increases the sum of the $Y$ degrees weighted by block number, and hence is orthogonal to $F$. Among the remaining terms, the prescribed site degrees select exactly the stated coefficient $D_0$ of $D^+$. Thus the pairing with the test equals
$$
             \langle F_G,D_* J_G\rangle_A
                  = \langle F_G,F_G\rangle_A>0 .                    \tag{12}
$$
For the equality, first average the second argument over permutations of the occupied ordinary $A$ sites and of the ordinary empty sites. This replaces $D_*$ by $D$ without touching $J_G$. Then average over all empties. Each average fixes the first argument. This is why the first average in Section 6 used two separate sets. A permutation moving an occupied site into the distinguished empty set need not fix $F_G$.

We have proved injectivity on the full labelled sum after shear projection. The positive row type is $(b^q,\beta)$, and the $X$ type is $\alpha$. All site differences remain $q$, and all $X$ profiles are retained. The restriction argument in Section 2 therefore preserves the sum in the quotient (5). Every summand of (4) has been included once, which proves Theorem 1. $\square$

## 8. Equal donors with positive source

Let $q$ tend to infinity through even integers. Put
$$
 b=2q\,2^q,\quad a=b-q,\quad K=2q\lfloor 10^{-9}2^q\rfloor,\qquad
 k=(b+K)/q,\quad
 \lambda=((b+k)^q,b^{a-q-2},b-K,0).
$$
Here $M=b+K$ and (1) holds eventually. The sufficient bound for even widths in [the previous Theorem 1](../repeated-parts/Window.md#1-a-linear-increment-at-fixed-gap) fails eventually because $qK/b$ tends to infinity. Neither of the two order tests used in Corollary 2 applies, since $q/\log b\to1/\log 2$. This comparison is only with those tests.

The profile $(k^q)$ fails (6). It is genuinely present in the source restriction of (4) in the following sense. On the first $q$ sites take the $k$th power of an $X$ determinant. Put $j=2K/q$. Multiply by the $j$th power of the two-row $Y$ determinant on each successive disjoint pair of sites there, and by $Y_{1i}^{k-j}$ on each of the $q$ sites. This has types $(b,K),(k^q)$ in $Y,X$. All the powers are even. Average over $a$ sites. The polynomial survives on $YX^{\mathsf T}=0$. Choose real $Y$ with first row nowhere zero and all pairs of columns independent, then take identity $X$ on the first $q$ sites and solve on the others. The indicated term is positive and all other terms are nonnegative.

In particular $S>0$. The nonzero coefficient of the profile in the restriction can also be seen by pairing this polynomial with its harmonic projection. That pairing is the positive squared norm of the projection. All monomials of the test have exactly this profile, with no singleton sites, so the projected polynomial retains a nonzero component of this profile upon the source restriction.

## 9. Scope

The proof uses the symmetry of sites at even reference width $b$. At odd width, the [change of reference](../repeated-parts/Window.md#9-applying-the-width-estimate-for-odd-b) makes the sites symmetric, but a site can then have $X$ degree one. In particular the restriction argument of Section 2 does not apply unchanged. The uniform conclusion for both parities from that earlier draft remains available. Neither comparison here treats two empty rows.
