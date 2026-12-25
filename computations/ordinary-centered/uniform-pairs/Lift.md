# Preserving independent residual vectors with a growing core

Companion to the [ordinary comparison](Proof.md). This is a proposed argument. We combine the [two commuting families](../paired-sites/Slice.md) with [projection after restriction](../wide-sites/Lift.md#7-a-scalar-on-the-output). We give the construction because the power of a denominator and its distribution among the core letters both affect the comparison.

## 1. The assertion

Use the [source spaces](Proof.md#3-the-source-space) with $r,l$ fixed and $d=r+g$ sufficiently large. The core is $F=\mathbb C^d$, the rows are $Y=\langle y\rangle\oplus Z\oplus V$, $U=\langle y\rangle\oplus Z$, $\dim Z=l$, and the deficit letters form $W$. Our generators are linear in the notation
$$
           [f\,;\,\xi]\in
        \operatorname{Sym}^{d-1+i-j} F\otimes
        \operatorname{Sym}^j W\otimes\bigwedge^i Y .
$$
Here $f$ is the symmetric product of the core and deficit letters. A generator is one site, of parity $i\bmod 2$. The algebra is free supercommutative. Use also the auxiliary tensor $\mathbb S_\delta F$ with all site operators acting trivially on it.

Call a site pure if $j=0$. Write $p$ for the pure empty sites ($i=0$), $\theta$ for the pure linear sites on $U$ and $q_i$ for the pure pairs on $y\wedge v_i$, with $v_1,\ldots,v_l$ a basis of $Z$. Write $R=\mathbb C[p,q]$. Use these operators.

* $A$ replaces a deficit letter by a core letter.
* $B,C$ contract a core or deficit letter, respectively, against a row letter. They differentiate a symmetric product and apply interior product on a generator. They are odd derivations.

Impose their joint kernel and invariance under adding $U$ to $V$. For $l\ge2$ also impose invariance under adding $y$ to $Z$. Retain highest types $\sigma,\beta$ on $V,W$. With any number of sites, let $I$ be the image of the resulting solutions in $(\theta)^u$ on keeping just terms with exactly $u$ such factors. Put
$$
              \mathcal H=\{f\in I:Rf\subset I\}.
$$
As in [the leading space](../paired-sites/Slice.md#1-the-leading-space), this is torsion-free over $R$ by the ambient monomial basis. It is stable for the core general linear group and for $\mathrm{GL}(\langle y\rangle)\times\mathrm{GL}(Z)$ when $l\ge2$, or $\mathrm{GL}(U)$ when $l=1$. The projection on solutions admits an equivariant splitting in each fixed site and row degree by complete reducibility. This construction uses no stability of $(\theta)^u$ under contractions.

**Lifting lemma.** Let $N$ be the dimension of a free source residual space in the main proof. Its $n_0=a-n_p-n_q$ sites, total row and deficit degrees and old core degree including auxiliary are bounded in sum by $M$. Put $z=J-H-h-n_q$ if $l\ge2$, and $z=0$ if $l=1$. There are $N$ vectors in $\mathcal H$ independent over the field of $R$, with common site count
$$
                           n_0-z+L_p+lL_q .                         \tag{1}
$$
For $l\ge2$ their $y$ weight is $h-n_q-z+lL_q$ and they transform on $Z$ by $\det^{L_q}$. For $l=1$ they are highest on $U$ of type $(h-n_q+L_q,\tau_2-n_q+L_q)$. For some constants depending only on $r,l$,
$$
           0\le L_p,L_q\le C(M+d^3),\qquad
               \text{core spread}\le C(M+d^3).                     \tag{2}
$$
The last bound refers to every irreducible type in the core span.

## 2. Correcting a single row position

Keep the old core in the first $r$ basis letters $x_1,\ldots,x_r$, and embed the auxiliary tensor there. Multiply the old symmetric product **inside each site** by a common input $P\in\operatorname{Sym}^g F$. Later we use
$$
                      P_*=x_{r+1}\cdots x_d .
$$
Use distinct formal names on all row positions and all deficit positions. For ordered presentations one can split the products into tensor positions by the averaging idempotents for symmetric, alternating and supercommutative products. When $l\ge2$ group the row positions by $y$, each $v_i$ and $V$. When $l=1$ keep all $U$ positions together. Use fixed ordering within the groups of positions and then multilinear evaluation. All group sizes are fixed, including the individual $Z$ counts when $l\ge2$. The splittings respect the $V,W$ actions and also the $U$ action when $l=1$. We will verify a common scalar for every ordered summand on restriction.

For a row name $v$ take a direction $t$ and put
$$
 \begin{aligned}
     R_t&=p(t^{d-1}),\qquad P_v(t)=\frac{[t^d\,;\,v]}{dR_t},\\
     L_v(t;x)&=\partial_{t,x}P_v(t)
       =\frac{[t^{d-1}x\,;\,v]-(d-1)p(t^{d-2}x)P_v(t)}{R_t},\\
     I_v(t;w)&=\frac{[t^{d-1}w\,;\,v]-(d-1)[t^{d-2}w\,;\,1]P_v(t)}{R_t}.
 \end{aligned}                                                       \tag{3}
$$
Here $\partial_{t,x}$ differentiates in direction $x$ and $w$ is a deficit letter. Contracting $P_v$ by the row $v$ and a core covector $\phi$ gives $\phi(t)$. The two odd expressions $L_v,I_v$ therefore give $\phi(x),0$ under this contraction. Under deficit contraction by $\psi$ they give $0,\psi(w)$. For a multilinear expression $f$ apply
$$
      f\ \longmapsto\
         f-\sum_x L_v(t;x) B_{x^*,v^*}f
           -\sum_w I_v(t;w) C_{w^*,v^*}f,                           \tag{4}
$$
summing over bases. All contractions on $v$ now vanish, since two contractions on the single occurrence vanish. Contractions on other names kill the coefficients and commute through (4) by the two signs from the odd product rule and anticommutation. Thus we can do this for all row names. The operation preserves site degree and multilinearity, also in deficit names. Multiply by $R_t^2$ per position to clear denominators. Use directions $t_1,\ldots,t_d$ cyclically, so the exponent $f_j$ of $R_{t_j}$ is $O(1+M/d)$.

Every original pure linear site on $U$ still supplies at least one $\theta$ after evaluation in $U$. A correction on that position replaces it by an empty site times a pure linear coefficient. No deficit derivative on that position is possible. For a product this follows also by expanding (4) with its derivation signs, since distinct names are used once.

## 3. Deficit replacements and corrected pairs

To impose $A$ use
$$
        f_0=\lfloor d/32\rfloor,\qquad
        m_A=2d\lceil E/(2f_0)\rceil=O(E+d)
$$
additional empty sites, allowing zero. Use pairs of blocks of $d$ sites, now with **$d-1$** core positions per site. In each block make $d-1$ columns taking one position from every site. For each of $\ell=\lceil\log_2 d\rceil$ binary digits exchange the positions of the one-set of the site indices between paired blocks in a separate column. Each column receives the alternating tensor of the core basis, with positions ordered by site index. Choose a separate local column for each deficit name $w$, at most $f_0$ per block. Extend its alternating tensor to the wedge of the basis and $w$, with last position going into the slot of $w$ in the entire multilinear expression of Section 2. Give leaving $w$ in that slot relative coefficient one.

Replacing $w$ by a core vector in the wedge gives zero. The new sites have no row letters, and the old expression with some deficit letters changed to core letters is still killed by both contraction families by linear substitution. Thus all three equations hold. The inserted columns carry a total determinant character of exponent $(d-1)m_A/d$. At the evaluation $p(x_i^{d-1})=1$ with $p$ zero on mixed monomials, the unchanged blocks give $d!$ per pair. One untouched local column forces the pure powers into a permutation and the exchanged columns force the same permutation in the paired block. The signs therefore multiply to one. Divide by $d!$ per pair.

If some $w$ moves into a new site, mark every site receiving such a letter. At most $f_0$ are marked per block. At the stated evaluation the unmarked sites must have distinct pure letters by one untouched local column. In every untouched local column the marked sites must then use the complementary set of at most $f_0$ letters. Each marked site has core support at most $2f_0+\ell\le d/4$ for large $d$, allowing for the designated and exchanged columns. This is the [marked site test](../wide-sites/Lift.md#the-even-replacements) with one fewer position.

For the row operations we also need harmonic pair entries. For $f\in\operatorname{Sym}^{d+1}F$ apply (4) on both positions of $[f\,;\,v\wedge v']$ in the same direction $t_*=x_1$, leaving the result rational. Use alternating multilinear evaluation in $v,v'$ and denote the result by $\widehat Q(f;v,v')$. Its coefficients are killed by $A,B,C$, and it is equivariant in the row letters. The original pair is its uncorrected term. Every correction term uses two pure linear factors, one for each row, with at least one in
$$
                    [t_*^{d-1} F\,;\,\text{its row}].
$$
Indeed a single correction leaves a linear site from the contraction. Two leave an empty site and two linear coefficients. Each term has denominator dividing $p(t_*^{d-1})^4$. On pairs of $U$ letters the corrections have order two in $\theta$.

We will use corrected pairs within $U$ with arbitrary $f$, and pairs of $U$ with $V$ only at $f=t_j^{d+1}$. In the second case, if only the $V$ position was corrected, the surviving $U$ factor is in $[t_j^d\,;\,U]$. Thus each correction term in this entire list contains an odd factor from the single space
$$
             [t_*^{d-1}F\,;\,U]+\sum_j[t_j^d\,;\,U] ,
$$
of dimension at most $2d(l+1)$. This proves that
$$
                    p(t_*^{d-1})^{\,8d(l+1)}                       \tag{5}
$$
clears denominators for **every polynomial** in the listed entries. Expand the polynomial and use exterior multiplication on that space. This argument works over the rational function field of the directions, hence after clearing as a polynomial identity. The degree of a further multiplier on pairs within $U$ is unrestricted.

## 4. Using different row charts

Make $\lfloor d/l\rfloor$ disjoint lists of $l$ directions each, leaving the remainder unused for these lists. In each list write $Q_j(v,v')=\widehat Q(t_j^{d+1};v,v')$, using local indices $1\le j\le l$. Use the pivot
$$
                  D=\det\big(Q_j(y,v_i)\big)_{i,j=1}^l .
$$
We work where these determinants are invertible. The ordinary parts are simultaneously nonzero at the specialization in Section 5. Nilpotent parts cause no difficulty, and the determinant factors will be cleared before the power (5) is used.

For $l\ge2$ normalize a copy of the rows as follows.

1. Left multiply the column of $Z$ letters by the inverse pivot matrix, so the displayed matrix becomes the identity. Add multiples of $y$ to these new letters to make $Q_1(v_1,v_j)=0$ for $j>1$ and $Q_2(v_1,v_2)=0$, writing the transformed letters again as $v_i$. These translations change the entries by $-s_j$ and $s_1$, respectively, for shifts $v_i\mapsto v_i+s_i y$.
2. For each $v\in V$ add a combination of the new $Z$ letters to make $Q_j(y,v)=0$ for all $j$. Then add a multiple of $y$ to make $Q_1(v_1,v)=0$. These are unique since $Q_j(y,v_i)=\delta_{ij}$.

For $l=1$ keep the original $U$ unchanged. For each $v\in V$ add the unique element of $U$ making $Q_1(U,v)=0$, using the nondegenerate alternating form on $U$.

These are the [row equations](../paired-sites/Slice.md#3-the-row-equations) applied to harmonic coefficients. Use the resulting letters **independently in the ordered slots** of Section 2. In each group of slots cycle through the lists of directions. This is a linear combination of evaluations of the harmonic expression on constant letters, with even harmonic coefficients, so all three operator families still vanish. Contractions through a constant evaluation are linear combinations of the named contractions. The same applies to the evaluation of deficit positions.

For clarity, the following transformation rules hold in each list individually.

All required row additions disappear, since the normalized representatives are uniquely characterized and each addition preserves the class of allowable normalizations. For $l\ge2$ a prior change of basis of $Z$ disappears as well. For $l=1$ the rule is equivariant under $\mathrm{GL}(U)$. Later normalized letters depend linearly on their original $V$ argument. More explicitly, write $T$ for an allowed addition or basis change acting on the column of row symbols, and $N(Q)$ for the normalization matrix in a particular list. Then
$$
             N(TQT^{\mathsf T})T=S(T)N(Q)
$$
where $TQT^{\mathsf T}$ means this change on every pair matrix in the list. The induced change $S(T)$ is the identity for additions and for the basis changes removed by normalization. It retains the full $U$ action when $l=1$ and the $V$ action in all cases. These formulas are independent of the chosen list by the uniqueness just proved. Thus the use of different lists preserves the required equivariance, including on symmetrizing the tensor presentations.
For $l\ge2$ scaling $y$ by $b_0$ scales the normalized $Z$ by $b_0^{-1}$ and fixes the normalized $V$. Common scaling of all sites by $b_0$ also gives the factor $b_0^{-1}$ on each normalized $Z$ position and fixes the other letters. The pivot determinant has site degree $l$, $y$ weight $l$ and $Z$ character $\det$. For $l=1$ the normalized letters are unchanged by site scaling and the pivot has character $\det_U$.
Scaling just $Q_j$ by $b_0$ multiplies normalized $v_j$ by $b_0^{-1}$ when $l\ge2$, and does nothing to the other normalized letters. For $l=1$ it leaves every normalized letter unchanged. In each case the pivot determinant scales by $b_0$. These rules follow by keeping the identity pivot and all the zero entries, or the zero pairings in the two-dimensional case.

Multiply by $D^6$ for each row position using that list. This is sufficient. In the two-stage $Z$ normalization the powers of $D$ needed are one and at most two, by the inverse matrix and the pair on two such rows. The first later subtraction uses at most two and the last pairing at most four. For $l=1$ one suffices. After this clearing all coefficients are polynomial in the corrected pairs. Apply (5) once. The equations persist as polynomial identities since localization at the pure empty coordinates is injective.

Let $L_q$ be six times the number of row positions in the residual expression. Each original pure linear site on $U$ still gives a factor from $\theta$, because the changes of its letter stay in $U$. Hence we may project to order $u$. To see membership in $\mathcal H$, before (5) allow an arbitrary multiplier in the pure empty coordinates and the corrected pairs on $y\wedge Z$. These entries preserve all required equations and additions. The same clearing works by Section 3. On order $u$ this is multiplication by the original polynomial in $R$. This proves the module assertion, including for any additional empty factors. Formula (1) and the row types now follow by the first two transformation rules with $L_p$ counting all added empty factors. For $l=1$ the map before the determinant factors is $\mathrm{GL}(U)$-equivariant. In particular it preserves highest vectors there.

## 5. An identity on the restricted output

Assign each of the $d$ indices a label in $\{1,\ldots,l\}$ according to its position in a list, assigning the remaining fewer than $l$ indices arbitrarily. Split each label class into ten nearly equal blocks. Use a block diagonal matrix $B=(B_{ij})$ with
$$
                           t_j=\sum_i B_{ij}x_i .
$$
Restrict $P$ to the extra letters $x_{r+1},\ldots,x_d$ alone. The output restriction will be fixed in the standard basis, independent of the two inputs.

* Evaluate $p$ as in Section 3. Give $q_i$ value one on $x_j^{d+1}$ for $j$ of label $i$, and zero on all other monomials.
* For every residual coordinate keep only monomials whose extra-letter part is exactly $P_*$. Keep the auxiliary tensor.

This restriction kills all residual coordinates of core support at most $d/4$ for large $d$. Under it **every** corrected pair used for a row chart reduces to the original pair, since every correction contains a pure linear coordinate of support at most two from the direction $x_1$. The pivot matrices in Section 4 become diagonal. Their diagonal entries and the empty evaluations are
$$
          Q_j^0=\sum_i B_{ij}^{d+1},
          \qquad\text{and}\qquad
          R_j^0=\sum_i B_{ij}^{d-1}
$$
respectively. Here $j$ again denotes the global column. Pairs internal to $Z$ or involving $V$ at any of these columns are zero because the support lies in a single block. All row translations are consequently zero. Only the inverse pivot scaling remains when $l\ge2$.

Every moved deficit letter is excluded by Section 3. With no such move, every nonidentity correction (4) contains a linear variable on at most one block plus one letter. This remains so after further corrections on other row names, since they cannot differentiate that variable. It vanishes by the same support test. The surviving term is the original product with $P$ inserted and exactly $u$ factors from $\theta$. The fixed power (5) evaluates to one. This argument may be made on invertible pivots and then extended by polynomiality.

For a list used $n$ times put $e_j=6n$ in each column of the list, subtracting the number of times its particular $Z$ position was normalized there when $l\ge2$. Unused columns have $e_j=0$. Then $0\le e_j=O_l(1+M/d)$ by cycling separately within the fixed number of groups. By the last transformation rule of Section 4, this count gives the actual column degree from the row operations divided by $d+1$, before restriction as well. The rational operators (4) are homogeneous of degree zero in their directions. Thus the net column degrees to this point are
$$
                    a_j=(d-1)f_j+(d+1)e_j .
$$
For nonnegative integers $L_j$ multiply also by the empty sites $\prod_j p(t_j^{d-2}x_j)^{L_j}$. The fixed restriction acts on every ordered summand as the original embedding at $P_*$ times the common scalar
$$
    ([P_*]P)^{n_0}\,\Phi(B),\qquad
    \Phi(B)=\prod_{j=1}^d
        (R_j^0)^{f_j}(Q_j^0)^{e_j} B_{jj}^{(d-2)L_j}.               \tag{6}
$$
Here $[P_*]P$ denotes the monomial coefficient. In particular the signed averaging recovers the original product. The use of fixed individual counts in $Z$ ensures that this scalar is common to the entire source space. For $l=1$ there is no inverse scaling of any $U$ slot.

The fixed restriction commutes with selecting order $u$ in $\theta$. Thus already at $P=P_*$ and $B=1_d$ the leading components are independent after specialization. In a basis of residual monomials and auxiliary entries this gives a nonzero coefficient minor in $R$, proving independence over its field. It remains to retain independence after bounding core types.

## 6. Bounding the core types

Put $K=\max_j(e_j+f_j)$, $A_0=8(d+1)(K+1)$ and choose $L_j$ minimally so that
$$
             m_j=a_j+(d-2)L_j\ge A_0 .
$$
Then $A_0\le m_j<A_0+d$, each $L_j=O_l(1+M/d)$, and
$$
              L_p=m_A+\sum_j(f_j+L_j)+8d(l+1)=O_l(M+d).
$$
The column inputs now have nearly equal degrees even when the $Z$ counts are very unequal.

Use Hermitian tensor metrics. A monomial of degree $m$ and multi-index $\alpha$ regarded as a functional on symmetric tensors has squared norm $\binom m\alpha^{-1}$. On the tensor product of the column symmetric powers of the indicated blocks we claim
$$
                 \left\|\Phi-\prod_j B_{jj}^{m_j}\right\|=o(1)      \tag{7}
$$
as $d$ increases, uniformly in $M$. In a column with $N=e_j+f_j>0$ choose $k\ge1$ off-diagonal factors in the expansion of (6). Their total off-diagonal degree $b_0$ lies between $(d-1)k$ and $(d+1)k$. For each term the norm factor is at most
$$
  \binom{m_j}{b_0}^{-1/2}\le (b_0/m_j)^{b_0/2}
                  \le (k/(8N))^{(d-1)k/2}.
$$
There are at most $\binom Nk d^k$ terms counted with multiplicity. Their sum of norms is at most
$$
   \left(\mathrm e d\, (N/k)(k/(8N))^{(d-1)/2}\right)^k\le d^{-4k}
$$
eventually. The triangle inequality over all columns gives (7) with bound $(1-d^{-4})^{-d}-1$.

Here is why projecting the inputs now suffices. All formulas cleared above are polynomial in arbitrary core directions, the repeated input $P$ and the old core slots. Indeed (3) uses the canonical contraction tensor in (4), and (5) works identically for unrestricted directions. The equations hold first on an open set and then identically. Polarizing gives a core equivariant map from inputs of the following kinds, allowing direct sums for the tensor presentations.

1. The columns give $\bigotimes_j\operatorname{Sym}^{m_j}F$. The repeated insertion gives $\operatorname{Sym}^{n_0}(\operatorname{Sym}^g F)$.
2. The old slots and auxiliary tensor have degree at most $M$ after allowing the old core inputs to range over $F$. The last letters $x_j$ of the extra empty sites have degree $\sum_j L_j$. The direction $t_*$ has degree $(d-1)8d(l+1)$, since the rational corrections have degree zero in it.
3. The alternating columns of Section 3 contribute only a determinant twist.

These facts also hold after taking the leading component. To see that the coefficient vectors stay in $\mathcal H$, for any fixed multiplier use the polynomial lift furnished in Section 4. Alternatively each polarized value is a linear combination of values of the polynomial map. All restrictions of (6) are on the **output** and hold identically on the indicated block and extra-letter inputs. They therefore persist as linear-map identities on the separately polarized input spaces.

Use the traceless quadratic Casimir for the trace metric. On type $\gamma$ for a block of size $s$ its eigenvalue is
$$
           \sum_i(\gamma_i-\bar\gamma)^2+\sum_{i<j}(\gamma_i-\gamma_j)
                 \ge(\gamma_1-\gamma_s)^2/2 .
$$
On the unit vector $z_*=\bigotimes_j x_j^{m_j}$ the sum of the block Casimirs has expectation
$$
   \sum_{\text{blocks}}\left(
     \sum_{j\text{ in block}}(m_j-\bar m_{\rm block})^2
                     +(s-1)\sum_{j\text{ in block}}m_j\right)
           =O_l(d^3+d^2M).
$$
Indeed the diagonal action gives the first sum and an off-diagonal matrix unit moving one $x_j$ has squared norm $m_j$. The column degrees differ by at most $d$ and their maximum is $O_l(M+d)$. Project in each block to types of spread at most $C_1(M+d^3)$. For large fixed $C_1$ the common orthogonal projection $\Pi$ has $\|\Pi z_*\|^2\ge3/4$. The diagonal monomial functional of (7) is the dual of $z_*$. Consequently $\Phi(\Pi z_*)\ne0$. All retained block types have largest part $O_l(M+d^3)$ since the mean parts are $O_l(M+d)$.

For the repeated input take the unit vector in the direction $P_*^{\otimes n_0}$. The traceless Casimir in the extra letters has expectation $2g(g-1)n_0$. Each factor has uniform weight, and each off-diagonal matrix unit on the normalized squarefree monomial has squared norm two and sends it to an orthogonal vector. Different hit positions are orthogonal. The projection to extra-letter types of spread at most $C_1(M+d^3)$ again has nonzero value under the coefficient functional in (6), which is proportional to this vector's dual. The mean part is $n_0\le M$. Degree zero uses the identity projection.

Finally a core type restricting to block types $\mu^{(i)}$ has largest part at most $\sum_i\mu^{(i)}_1$ by Littlewood–Richardson. There are at most $10l$ blocks in the column projection, and in the repeated input the old block has degree zero. Thus the retained inputs have largest parts $O_l(M+d^3)$ in the full core group. All remaining inputs apart from determinant characters have total degree $O_l(M+d^2)$. Adding weight bounds gives the asserted spread on the image. Equation (6) still gives the same injection times a nonzero common scalar on these projected inputs. This proves the coefficient minor assertion after projection and completes the lifting lemma. $\square$
