# Common refinements and an obstruction to averaging in Foulkes transfers

Research draft of 20 December 2026. The arguments are internal to this investigation. Independent review is pending. The unrestricted ordinary Foulkes conjecture remains open.

## 1. Two injections and a singular product

Let $2\le a\le b$, $N=ab$. Partition $[N]$ into $a$ blocks of size $b$ on the input side $X$ and $b$ blocks of size $a$ on the output side $Y$. Work over $\mathbb C$ with orthonormal partition bases. Ordinary Foulkes asks for an $S_N$-equivariant injection $\mathbb C[X]\to\mathbb C[Y]$. By polarization this is the comparison from $S^a(S^b V)$ to $S^b(S^a V)$, with $S^d=\operatorname{Sym}^d$.

Write $\rho\le x$ if every part of $\rho$ lies inside a block of $x$. Use only refinements $\rho$ that refine some input and some output. Let $\mathcal R_j$ denote these refinements with exactly $j$ parts of size $a$. On any collection of such rows form the two incidence matrices
$$
   J_X(\rho,x)=\mathbf{1}_{\rho\le x},\qquad J_Y(\rho,y)=\mathbf{1}_{\rho\le y}.
$$
Put $b=ha+r$ with $0\le r<a$. Every input block accommodates at most $h$ parts of size $a$, so $j\le ah$.

**Theorem 1.** On the union of the rows with $j\ge a$, both matrices have full column rank. For $J_Y$ even $\mathcal R_{ah}$ alone suffices. Thus for $a\le b<2a$ the two statements hold on exactly the same extreme set of rows $\mathcal R_a$.

**Theorem 2.** Suppose $a\ge3$ and $b=ha+1$ with $h\ge1$. The matrix $J_Y^*J_X$ on $\mathcal R_{ah}$ kills a nonzero copy of type $(N-b,b)$. The same holds with any equivariant diagonal weight on these rows. On $\mathcal R_{ah-1}$ every strictly positive equivariant diagonal weight detects that very copy **modulo the entire old image**. Consequently the generic rank increases by at least $\binom N b-\binom N{b-1}$ on labeled partitions.

In particular the product fails for every adjacent pair starting at $(3,4)$ even though its two incidence matrices are injective. The proof exhibits a vector and tracks it across all degrees in the family. Section 5 gives a second repair by exchanging two letters. It has a useful compatibility with the canonical map on the entire representation.

## 2. Reconstruction from common refinements

A transversal to an input $x$ is a set meeting each of its blocks once. First distinguish $a$ output blocks as a group $P$, leaving $b-a$ blocks $Q$. Define a marked matrix $D$ on these pairs by requiring each block of $P$ to lie inside a block of $x$ and each block of $Q$ to be transversal to $x$. The latter condition leaves exactly $a$ letters in each input block. Thus each receives exactly one whole block from $P$.

For each $B\in Q$ expand the indicator of distinct input blocks by inclusion-exclusion over set partitions $\sigma$ of $B$. The term imposing equality within every part of $\sigma$ has coefficient
$$
             \mu(\sigma)=\prod_{F\in\sigma}(-1)^{|F|-1}(|F|-1)! .
$$
Indeed the sum of these coefficients over partitions refining a fixed equality pattern is the product, over the equality classes, of the signed sums of permutations in each class. This is one on distinct letters and zero otherwise. Consequently
$$
    D(P,Q\,\vert\,x)=\sum_{(\sigma_B)_{B\in Q}}
      \left(\prod_{B\in Q}\mu(\sigma_B)\right)
      J_X\left(P\cup\bigcup_{B\in Q}\sigma_B,x\right).                \tag{1}
$$
Every row here refines the output $P\cup Q$ and has at least $a$ whole parts. A row refining no input vanishes identically in (1).

**Why the marked matrix is injective.** In the tensor model extract one transversal at a time. For each new receiving variable $u$ apply $E_i=u\cdot\partial_{x_i}$ once for each of the $a$ input variables. At each step the current donor degree is at least $a+1$ and the receiver degree at most $a-1$. In the Fischer product with factorial monomial norms squared,
$$
  \|E_i f\|^2-\|E_i^* f\|^2=(\deg_{x_i}-\deg_u)\|f\|^2 .
$$
This follows by commuting $E_i^*=x_i\cdot\partial_u$ past $E_i$. Every step is injective. The resulting polynomial is symmetric among the donors and separately among the receivers, since the extractions commute. On distinct letters this is $D$ up to fixed nonzero normalization. With no extractions it is the identity. This is the marked transfer used in the project's earlier two-map argument. Equation (1) realizes it entirely in the stated common rows and proves the first assertion for $J_X$.

**Recovery of the other side.** Fix $ah$ disjoint blocks of size $a$ and require them as whole parts of $\rho$. In $Y$ they must be actual blocks. If $r=0$ they already specify the output. Otherwise the residual output has $r$ blocks of size $a$. Apply the input assertion just proved to the smaller pair $(r,a)$ on these $ar$ letters. When $r=1$ there is only one residual output, detected by splitting it into singletons.

Each residual refinement used this way also refines a partition into $a$ blocks of size $r$. Attach $h$ of the fixed whole blocks to each to get an input. Every residual part has size at most $r<a$, so the extended row belongs to $\mathcal R_{ah}$. The values on these rows recover all coefficients of outputs containing the fixed blocks. Vary the fixed blocks to finish Theorem 1. No rank assumption on a smaller Foulkes map enters this argument.

## 3. The top two coefficients

A variable $t$ for the whole parts gives a refinement of the [permutation transfer](../forest-transfer/Transfer.md). Give a permutation cycle of size $j<a$ weight $c_j$, and one of size $a$ weight $t/(a-1)!$. Write
$$
    L(t)(y,x)=\sum_{\rho\le x,\ \rho\le y}
       t^{m_a(\rho)}\prod_{\substack{F\in\rho\\|F|<a}} (|F|-1)!\,c_{|F|},       \tag{2}
$$
where $m_a$ counts the parts of size $a$. The factorial counts cyclic orders. Taking $c_j=z$ and $t=(a-1)!z$ gives the previous $K_z$. Varying $t$ independently separates the coefficients under discussion.

**The leading coefficient for any remainder.** For each set $P$ of $ah$ disjoint whole blocks, use partitions of the remaining $ar$ letters. Let $D_P$ send an input to zero unless every block in $P$ lies in an input block. Otherwise each input block contains exactly $h$ of them. Remove them to obtain a partition into $a$ blocks of size $r$. Let $I_P$ append the blocks of $P$ to a partition into $r$ blocks of size $a$.

Write $K_{r,a}(c)$ for the weighted permutation sum on the pair $(r,a)$ with cycle weights $c_j$, mapping from $r$ blocks to $a$ blocks. For $r>0$,
$$
                   [t^{ah}]L(t)=\sum_P I_P\,K_{r,a}(c)^{\mathsf T}D_P .
$$
Indeed fixing the whole parts leaves exactly the common residual refinements for that smaller pair, in reverse order. For $r=0$ the residual space is one-dimensional on the empty partition, and the middle operator is one. The smaller transfer acts by its transpose, and the resulting terms with different $P$ are added in a single target. Even a proof of injectivity for the smaller forward map would leave this sum to analyze.

Now put $b=ha+1$ and $a\ge3$. Let $T_h$ be the zero-one matrix requiring $h$ whole output blocks inside each input block, with the remaining output block transversal. At the top, the residual one letter per input block forces all remaining parts of $\rho$ to be singletons. Conversely each incident pair for $T_h$ has just one such refinement. Thus
$$
                      [t^{ah}]L(t)=c_1^a T_h .                        \tag{3}
$$
There is one orbit of rows at this level, so every equivariant diagonal gives a scalar multiple of $T_h$.

One level down, there are $ah-1$ whole parts. On the input side one block has $a+1$ letters left and all others have one. On the output side two blocks of size $a$ remain. All nonsingleton residual parts must come from the exceptional input block. The numbers it sends to the two output blocks are $j$ and $a+1-j$. Interchanging those blocks if necessary we have $1\le j\le\lfloor(a+1)/2\rfloor$. The choice $j=1$ gives $T_h$ again, as one output block has stayed intact even though the refinement split it.

For $j\ge2$ write $U_j$ for the zero-one matrix of this table up to row and column permutations. Every other input block supplies its one remaining letter to one of the two blocks, and their column sums fix how many go to each. Any equivariant nonnegative diagonal on $\mathcal R_{ah-1}$ therefore gives
$$
                         \alpha T_h+\sum_{j=2}^{\lfloor(a+1)/2\rfloor}
                                   \beta_j U_j \,                        \tag{4}
$$
with nonnegative coefficients. For strictly positive weights every $\beta_j>0$. Indeed the refinement taking the two exceptional pieces whole and leaving the $a-1$ other residual letters separate realizes $U_j$. In particular the single profile
$$
                     (a^{ah-1},\,a-1,\,2,\,1^{a-1})                    \tag{5}
$$
gives exactly $U_2$ with unit row weights. Both pieces have size at least two, must be in the same input block and cannot be in the same output block. The intersections specify the refinement uniquely, also when $a-1=2$.

## 4. A vector lost and recovered

In binary letters $x,y$, consider the source vector
$$
                 w=[y^b][x^b]^{a-1}
$$
where brackets denote inner factors. Take $v$ to be its orthogonal projection to the highest vectors of weight $(N-b,b)$ in the unitary tensor product convention. Every equivariant map carries this projection to the corresponding projection of the image. Indeed on this weight it is the isotypic projection for $(N-b,b)$.

Here is an elementary way to test such a projection in $n$ slots of degree $m$. Dehomogenize by writing $x_i=1$, $y_i=s_i$. Highest vectors at second weight $b$ are symmetric polynomials $f$ of total degree $b$ and individual degrees at most $m$ with
$$
                         \sum_{i=1}^n\partial_{s_i}f=0.               \tag{6}
$$
This is the raising operator before dehomogenization. A symmetric monomial of profile $\gamma$ pairs with such a vector by a nonzero multiple of its coefficient at $\gamma$, since distinct monomials are orthogonal and orbit norms are positive.

The source has $n=a,m=b$. The polynomial $\sum_i(s_i-\bar s)^b$ with $\bar s=\sum s_i/a$ satisfies (6). Its coefficient at $s_1^b$ is
$$
                \frac{(a-1)^b+(a-1)(-1)^b}{a^b}\ne0
$$
for $a\ge3$. Thus $v\ne0$.

In the target $n=b,m=a$. The image $T_hw$ is a nonzero multiple of the monomial with profile $(a^h,1)$, suppressing zeros. All highest vectors in this weight have zero coefficient there. Take the coefficient of $s_1^a\cdots s_h^a$ in (6). No derivative in the first $h$ positions contributes because of the degree cap. Each of the other $b-h$ terms is the same coefficient at $(a^h,1)$. This proves $T_h v=0$.

In the new table $U_j$, putting all the $y$ letters in the exceptional input block gives the profile
$$
                         (a^{h-1},\,a+1-j,\,j).                       \tag{7}
$$
We will show that its highest projection is detected even after quotienting by the entire old image.

**A functional on the entire old image.** Let $C$ be the canonical matrix, requiring every output block to be transversal. We claim that $Cv$ is orthogonal to the image of $T_h$. Indeed $C^*T_h$ is symmetric. For two input partitions with intersection counts $A_{ij}$, a common output must use $h$ letters in each cell for the whole blocks, leaving a permutation matrix. When this is possible the count is constant, since all these tables agree up to permutations. The condition is invariant under transposition. Thus $T_h^* C v=C^*T_h v=0$. These identities on labeled letters pass to the symmetric tensor model by taking the tensor product over the group algebra with invariant inner products.

The image $Cw$ is a positive multiple of the profile $(1^b)$. We need the projection of $e_b=s_1\cdots s_b$ in the target. Write $H=N-2b$, $E=\sum_i\partial_{s_i}$ and $F=\sum_i(a s_i-s_i^2\partial_{s_i})$. The operators come from the two adjoint letter transfers on homogeneous tensors. The highest projection on this weight is
$$
                    \Pi=\sum_{j=0}^b
             \frac{(-1)^j F^j E^j}{j!(H+2)^{\overline j}},           \tag{8}
$$
where the bar denotes a rising factorial. Indeed commuting $E$ past $F^j$ on $E^j f$ gives the extra term $j(H+j+1)F^{j-1}E^j f$. The terms cancel, so $E\Pi=0$, and $\Pi f-f$ belongs to the orthogonal complement of $\ker E$.

For a profile $\gamma$ padded to $b$ positions write $s^\gamma=\prod_i s_i^{\gamma_i}$. We obtain
$$
 [s^\gamma]\Pi e_b =
  (H+1)\prod_i\binom{a}{\gamma_i}
            \int_0^1 (1-t)^H\prod_i(\gamma_i/a-t)\,dt.               \tag{9}
$$
In fact $E^j e_b$ is $j!$ times the elementary symmetric polynomial of degree $b-j$. For a term supported on $S$ of size $b-j$, applying $F^j$ gives coefficient $j!\prod_i\binom a{\gamma_i}\prod_{i\in S}(\gamma_i/a)$. Insert this into (8) and use
$$
    (H+1)\int_0^1(1-t)^H t^j\,dt=j!/(H+2)^{\overline j}.
$$
Summing over $S$ gives (9).

**Why every split has the same sign.** For $(a^h,1)$ the integral is zero by (6). For (7), only two factors of the product in (9) change. Their difference is constant,
$$
 \left(\frac{a+1-j}a-t\right)\left(\frac ja-t\right)
       -(1-t)\left(\frac1a-t\right)=\frac{(j-1)(a-j)}{a^2}>0 .
$$
The other factors are $(1-t)^{h-1}(-t)^{b-h-1}$. Thus all coefficients at (7) are nonzero with sign $(-1)^{b-h-1}$. In $U_jw$ the input block carrying the $y$ letters can be ordinary, giving $(a^h,1)$, or exceptional, giving (7) with positive coefficient. Since $Cv$ is a positive multiple of $\Pi e_b$, we have proved
$$
           \langle Cv,U_jv\rangle=\langle Cv,U_jw\rangle\ne0          \tag{10}
$$
with the same sign for all $j\ge2$ in (4).

**Rank gain.** Let $L_0$ be a nonzero multiple of $T_h$ and $L_1$ any matrix in (4) with at least one $\beta_j>0$. Suppose
$$
                    A(\epsilon)=L_0+\epsilon L_1+O(\epsilon^2)
$$
is an equivariant polynomial matrix. In the partition modules,
$$
 \operatorname{rank}_{\mathbb C(\epsilon)} A(\epsilon)
       \ \ge\ \operatorname{rank}T_h+\binom N b-\binom N{b-1}.        \tag{11}
$$
Indeed (10) shows that $L_1$ from $\ker L_0$ to the quotient by $\operatorname{im} L_0$ is nonzero on the highest vector $v$. By Schur–Weyl duality it therefore carries at least one copy of the Specht module $(N-b,b)$, of the dimension displayed in (11) by the two-row hook formula. In bases reducing $L_0$ to an identity block and zeros, adjoin to that block rows and columns of a nonsingular minor of this quotient map. The lowest coefficient of the enlarged determinant is that minor times the corresponding power of $\epsilon$. This proves (11), and also Theorem 2 by taking $A(\epsilon)=\epsilon^{ah}L(1/\epsilon)$ for positive $c_j$. The same proof works with arbitrary strictly positive invariant row weights at these two levels.

The extra rank in (11) is measured on labeled partitions. On binary multiplicity spaces the conclusion is at least one extra dimension in the indicated type. Nothing here rules out other null vectors of that type or of other types.

## 5. A correction compatible with the canonical map

Return to arbitrary $b\ge a\ge3$. Choose $1\le l\le\lfloor b/a\rfloor$, put $p=la$ and $q=b-p$. In this section $T_l$ keeps $l$ whole blocks per donor and makes the other $q$ blocks transversal. As before $C$ is the all-transversal map. Define $E_l$ by first making the output of $T_l$, then exchanging a single letter between two of the retained whole blocks coming from **different** donors. Count each choice of an unordered pair of letters once.

**Theorem 3.** For arbitrary real coefficients $d_l,e_l$ set $R=\sum_l(d_l T_l+e_l E_l)$. Then
$$
             C^*R=R^*C,\qquad \ker(C+iR)=\ker C\cap\ker R.             \tag{12}
$$
For every $a\ge3$, take $v$ as in Section 4, now with arbitrary $b\ge a$. Then $T_l v=0$ exactly when $q=1$. In that case $E_l v\ne0$.

**Proof.** Split off the $q$ transversals without averaging them together with the other $p$ blocks. Call this extraction $\delta$. The retained input, on the remaining $ap$ letters, consists of $a$ blocks of size $p$. Let $C_p$ be the all-transversal map on these letters and $P_l$ the map that splits every block into $l$ blocks of size $a$. Let $Z$ on the retained input sum the transpositions exchanging letters between different blocks. It is the central sum of all transpositions minus $a\binom p2$ times the identity.

For clarity use unnormalized incidence on labeled sets. The marked space is a direct sum over the choice of the retained letters and the partition of the others into $q$ blocks. Let $m$ forget which blocks were retained, so $m^*$ sums over all markings. Applying retained operators in each summand gives
$$
 \begin{aligned}
      m^* C&=C_p\delta,\\
      T_l&=mP_l\delta,\qquad E_l=mP_l Z\delta .
 \end{aligned}                                                        \tag{13}
$$
The first identity checks all transversals on both sides of a fixed marking. In the second the whole blocks distinguish the marking uniquely. For the exchange, swapping the two letters before splitting matches swapping them in the resulting two blocks. The exchanged blocks have sizes $a-1$ and one across their two donors. They can be distinguished from transversals since $a\ge3$.

The operator $C_p^*P_l$ is real symmetric. For inputs $x,x'$ a common retained output must split every block of $x'$ into $l$ transversals to $x$. This requires every intersection size to be $l$. In that event the count depends only on $a,l$, and the condition is symmetric. The operator also commutes with $Z$ by equivariance. Hence $\delta^* C_p^*P_l\delta$ and $\delta^* C_p^*P_lZ\delta$ are self-adjoint. This gives the first identity of (12), and expanding the squared norm gives the second.

**Why precisely one transversal is exceptional.** The construction of $v$, projection (8) and integral (9) work for every $b\ge a$. The vector $T_lw$ has profile $(a^l,1^q)$. Put $c=1/a$, $\alpha=(a-1)l+1$, $\beta=(a-2)b+l+1$ and
$$
           m_j=\int_0^1 t^{\alpha-1}(1-t)^{\beta-1}(c-t)^j\,dt .
$$
By (9) the pairing $\langle Cv,T_lv\rangle$ is a positive multiple of $(-1)^{(a-1)l}m_q$. The exponent of $t$ counts the zero positions. Integrate the derivative of $t^\alpha(1-t)^\beta(c-t)^j$ and use $c(\alpha+\beta)-\alpha=(q-1)(1-2c)$. The result is
$$
   (\alpha+\beta+j)m_{j+1}
   =(q-1-j)(1-2c)m_j+jc(1-c)m_{j-1},                                 \tag{14}
$$
omitting the last term at $j=0$. We have $m_0>0$. If $q\ge2$, induction through $0\le j<q$ gives $m_q>0$, since $c<1/2$. If $q=1$ the first step gives zero and Section 4 proves the stronger statement $T_lv=0$.

For $b=ha+1$, the image $E_hw$ has only the old profile $(a^h,1)$ and the new one $(a^{h-1},a-1,1,1)$, the latter with positive coefficient. Take the coefficient at $(a^{h-1},a-1,1)$ in (6) for $\Pi e_b$. Writing $f_\gamma$ for its coefficients gives
$$
   a f_{(a^h,1)}+2 f_{(a^{h-1},a-1,2)}
           +(b-h-1) f_{(a^{h-1},a-1,1,1)}=0 .
$$
The first term vanishes, the second is nonzero by (9), and $b-h-1>0$. Thus $\langle Cv,E_hv\rangle\ne0$. In particular (11) also holds for $L_0=T_h$ and $L_1=E_h$.

**A coefficient with a positive operator before averaging.** In the permutation sum use cycle weights $(-1)^{j-1}$, adding $u/(a-1)!$ at $j=a$ and $s/(a-2)!$ at $j=a-1$. Denote the resulting transfer by $B(u,s)$. Directly,
$$
          [u^p]B(u,0)=T_l,\qquad
          [u^{p-2}s^2] B(u,s)=\binom p2 a^2 T_l+E_l=:R_l .           \tag{15}
$$
Indeed an intersection cell of size $0,1$ has weight one, a cell with size from $2$ through $a-2$ has weight zero, and cells of sizes $a-1,a$ have weights $s,u+as$. The signed sum on two or more unmarked letters vanishes. A term of degree $p$ uses exactly $p$ marked columns, since no column holds two large cycles. The remaining columns are transversal.

With two marks of size $a-1$, no donor can supply $l+1$ marks, since even the two savings of one letter leave a demand of at least $(l+1)a-2>p$. Hence each donor supplies $l$ marks. The two remaining letters either restore the whole blocks or exchange donors. For whole blocks one chooses two of $p$ and has $a$ choices of the omitted letter in each. For exchanged blocks the majority donor in each identifies the swap uniquely. This proves (15).

The retained operator $\binom p2 a^2 I+Z$ obtained from (13) and (15) is positive definite. The norm of $Z$ is bounded by its constant row sum $\binom a2 p^2$, strictly smaller than $\binom p2 a^2$ if $l>1$. For $l=1$ the two bounds agree, but the exchange graph contains a triangle through each input. Pick two blocks, fix a letter of the first and swap it with either of two letters in the second. The two new partitions differ by exchanging those latter letters. The quadratic form of the row sum times the identity plus $Z$ is a sum of squared absolute values of sums at the two ends of edges. Vanishing would force opposite values on each edge, impossible on a triangle except at zero.

In particular $R_1$ has an injective marked lift for every $b\ge a$, by Section 2 and $P_1=I$. For $l>1$ positivity here gives no injectivity assertion about $P_l$. For every $l$, (12) applies to $R_l$. At $b=ha+1$, $R_h v=E_hv\ne0$.

## 6. Consequences and limits

For an arbitrary pair, (12) gives a test on just the kernel of $C$. It is enough that one real linear combination of the listed operators be injective on that kernel. Indeed every such combination sends $\ker C$ into $(\operatorname{im} C)^\perp$. A common-kernel test for the full list would not suffice to choose a single combination.

There is a further freedom in (13). For each $l$ replace $Z$ by any self-adjoint element of the real center of the group algebra on the $ap$ retained letters, transported identically to each summand. It commutes with $C_p^*P_l$ and gives (12) by the same proof. For example, at $l=1$ one can choose a different real scalar on each irreducible type of the square. This changes the contributions before their final sum. The rank after summation remains the outstanding question.

**A concrete remaining test.** At $b=ha+1$, let $D=\ker T_h$ and $Q=\mathbb C[Y]/\operatorname{im} T_h$. On these two spaces the next coefficient in (2) induces
$$
          D\longrightarrow Q,\qquad
          f\longmapsto c_1^{a-1}\sum_{j=2}^{\lfloor(a+1)/2\rfloor}
                       w_j w_{a+1-j}\,[U_j f] ,
$$
where $w_k$ is the weighted sum of permutations of $k$ letters with cycle weights $c_i$. Indeed the $a-1$ ordinary leftover letters are singletons and the two pieces of the exceptional block may be permuted internally. Contributions from $T_h$ disappear. With $c_1=1$ every $w_k$ for $2\le k<a$ may be specified independently over $\mathbb C$, since its new variable $c_k$ has coefficient $(k-1)!$. The pairs of indices in the sum are disjoint, so all scalar combinations are available, taking a square root for a repeated index.

If one such map $D\to Q$ is injective, the minor argument in Section 4 gives full column rank. The sign calculation proves this on one specified copy. The full test remains open. Failure of the test would leave higher coefficients available.

For $b=a+1$ and $3\le a\le15$, binary.py checks the second weight $b$. Conjugating partitions in a rectangle gives equal dimensions. A modular minor and Section 4 give nullity one for $T_1$. Both $E_1$ and $R_1$ have full rank there.

The obstruction concerns a particular map. The rank gain uses an independent variable for whole parts. Full rank for $K_z$ and the unrestricted ordinary comparison remain open.
