# A test at the square for all Foulkes degrees

Research draft of 20 December 2026. The tests below are sufficient conditions. Their uniform validity and the unrestricted ordinary conjecture remain open.

## 1. The two degrees in the test

Let $a\ge2$. Work over the complex numbers, and write $S^i=\operatorname{Sym}^i$. On a finite dimensional letter space $V$ set
$$
       W=S^a V,\qquad Y=S(W),\qquad X_n=S^a(S^n V).
$$
The product in $X$ multiplies in corresponding slots. Let $\phi:Y\to X$ be the algebra map induced by $Y_1=W=X_1$. Write $I$ for its kernel, $R$ for its image and $D=X/R$ for the cokernel as a graded $Y$-module. The map $X_n\to D_n$ is denoted by $q_n$. Ordinary Foulkes asks whether $Y_b$ contains $X_b$ as a representation of $\mathrm{GL}(V)$ for every $b\ge a$. Cancelling $R_b$ reduces this to finding a surjection $I_b\to D_b$.

At $b=a$ there is a literal identification $Y_a=X_a=G$. It need not agree with $\phi_a$. For instance, the square map has a kernel at $a=5$, as recalled in [Cheung, Ikenmeyer and Mkrtchyan, Theorem 6](https://arxiv.org/pdf/1509.03944#page=3). The purpose of the correction below is to put this kernel to use.

Write $m_A:W\otimes A_a\to A_{a+1}$ for multiplication on a module $A$, and let $L=\ker m_Y$. Use an equivariant endomorphism $B$ of $G$. The only linear condition on $B$ is
$$
           m_X(1\otimes B)L\ \subseteq\ R_{a+1}.                      \tag{1}
$$
Thus, after $B$ acts on the square, choosing a different multiplier is allowed to change the result by any value of the canonical map.

**Theorem 1.** Under (1) there is a well-defined equivariant map
$$
   A_{a+1}:Y_{a+1}\longrightarrow D_{a+1},\qquad
   A_{a+1}(wy)=q_{a+1}(w B y),\qquad w\in W,\ y\in Y_a .              \tag{2}
$$
Either of the following conditions suffices for ordinary Foulkes at every $b\ge a$ on $V$.

* The map $q_a B:I_a\to D_a$ is onto.
* The map $A_{a+1}:I_{a+1}\to D_{a+1}$ is onto.

The first implies the second. For a purely linear test in the first condition, it suffices to take $B=1+H\phi_a$ and solve (1) for $H$. Section 3 writes this last test as membership of one vector in a span of incidence vectors. The test then has no parameter for the partition, gap or letter dimension.

**What changed.** In the [earlier test on the ideal](../cartan-relations/Presentation.md#5-two-exact-forms-of-the-ordinary-question), a correction on $I_a$ must respect every relation on the ideal it generates. The new test asks for an extension to the whole polynomial space $Y_a$. This makes a single relation degree sufficient. It imposes an extra requirement, as the example in Section 7 shows.

## 2. Why one multiplication suffices

In the tensor model of $G$, the map $\phi_a$ is self-adjoint for the unitary tensor metric. Indeed both spaces consist of invariant tensors on $a$ groups of $a$ positions. Transpose the square of positions and project back to these invariants. The transpose is an involution. Evaluating on products of pure powers gives the map induced by the slot product. Thus $I_a=R_a^\perp$ and $q_a$ restricts to an isomorphism on $I_a$.

We recall the generation property needed for $D$. For $n\ge a$ the adjoint to $W\otimes X_{n-1}\to X_n$ is, up to a nonzero scalar, extraction from $a$ donor variables $v_i$ into an empty variable $u$ by
$$
                 \prod_{i=1}^a (u\cdot\partial_{v_i}).
$$
This follows by pairing against $a$th powers in the first factor. With factorial norms on monomials, $P_i=u\cdot\partial_{v_i}$ satisfies
$$
             \|P_i F\|^2-\|P_i^*F\|^2
                  =(\deg_{v_i}-\deg_u)\|F\|^2
$$
on each multidegree, by the commutator with $P_i^*=v_i\cdot\partial_u$. At step $i$ the donor degree is $n$ and the receiver degree is $i-1$. Each step is injective. The full product preserves symmetry of the remaining slots. Duality and passage to the quotient give $W D_{n-1}=D_n$.

**Proof of Theorem 1.** Put $A_a=q_a B$. Condition (1) means exactly that $m_D(1\otimes A_a)$ kills $L$. In every degree $a+d$ define
$$
              A_{a+d}(p y)=p A_a(y),\qquad p\in Y_d,\quad y\in Y_a. \tag{3}
$$
In a monomial of degree $a+d$ any two choices of the $a$ letters constituting $y$ are connected by exchanges with letters of $p$. Each exchange gives a relation in $L$ times the remaining $d-1$ letters. This proves well-definedness. It uses only the polynomial ring.

The maps form a $Y$-linear map $Y_{\ge a}\to D_{\ge a}$. If $A_n(I_n)=D_n$, then
$$
       A_{n+1}(I_{n+1})\supseteq A_{n+1}(W I_n)=W D_n=D_{n+1}.
$$
This proves both statements since $Y_a=X_a$. An explicit surjection in every degree covered by this argument is
$$
            Y_n\longrightarrow X_n,\qquad y\longmapsto
                   \phi_n(y)+s_n A_n(y),                            \tag{4}
$$
where $s_n$ is an equivariant section of $q_n$. On $I_n$ it fills $s_n D_n$. Projecting to $R_n$ along this space gives the original surjection to $R_n$. This proves the claim. For $B=1+H\phi_a$ the restriction to $I_a$ is the identity before taking the quotient.

**The singular square of order five.** By [Cheung, Ikenmeyer and Mkrtchyan, Theorem 6(a)](https://arxiv.org/pdf/1509.03944#page=3), $D_6=0$ at this order. Hence (1) allows $B=1$ even though $I_5$ is nonzero. Here the next degree already settles the comparison by generation. The open question for (1) is what can be done without assuming this vanishing.

**Why the quotient matters.** Suppose instead that $m_X(1\otimes B)L=0$ in $X_{a+1}$. Then $B$ extends to a $Y$-linear map $T:Y_{\ge a}\to X_{\ge a}$ by the same exchanges. Take independent letters $x,y$ in $V$, and write $u=x^a$, $v=y^a$ in $W$. In the polynomial ring on the labeled slots, $\phi(u)$ and $\phi(v)$ are coprime products of coordinate variables. The identity
$$
           \phi(v)^a T(u^a)=\phi(u)^a T(v^a)
$$
forces $\phi(u)^a$ to divide $T(u^a)$. They have the same slot degrees, so $T(u^a)=c\phi(u)^a$. For every $f\in Y_{\ge a}$ compare the two evaluations of $T(u^a f)$ and cancel $\phi(u)^a$ to obtain $T(f)=c\phi(f)$. The one-letter case follows directly. This rigidity holds even without equivariance. Requiring exact exchange in $X$ cannot repair a singular square.

## 3. A single span of incidence vectors

Use distinct labels. Let $P_{r,s}$ be the permutation space on partitions of $rs$ labels into $r$ unordered blocks of size $s$. Use the orthonormal basis of partitions. A pair of partitions of opposite sizes is transversal if every intersection has size one. Write
$$
 M=P_{a,a},\qquad U=P_{a,a+1},\qquad Z=P_{a+1,a}.
$$
Let $C:M\to M$ and $C_+:Z\to U$ send a partition to the sum of all its transversal partners. Thus $C=C^*$. Put $K=\ker C$, $K_+=\ker C_+^*$, and
$$
               \mathcal A=\operatorname{End}_{\mathfrak S_{a^2}} M.
$$

Fix a partition $z_0$ in $Z$ and distinguish a block $P$ in it. Denote the partition left after removal by $e$ and use the remaining labels for $M$. Let $\Gamma$ be the stabilizer of $z_0$ and $\Gamma_0$ the subgroup preserving $P$. Let $\Gamma_e$ be the stabilizer of $e$ on the remaining labels. Denote averaging over $\Gamma$ by $\Pi$.

Define $E:M\to U$ by adjoining the $a$ labels of $P$ bijectively to the $a$ blocks in all possible ways and adding the resulting vectors. For each orbit $O$ of $\Gamma_e$ on square partitions, write $H_O$ for the unique equivariant endomorphism of $M$ with $H_O e$ equal to the sum of the basis vectors of $O$. Existence and uniqueness follow by transporting this fixed vector to all translates of $e$. These operators form a basis of $\mathcal A$.

**Proposition 2.** The normalized test $B=1+H C$ is solvable on distinct labels if and only if
$$
 (1-\Pi) E e\
 \in\ \operatorname{im} C_+
       +\operatorname{span}\big\{(1-\Pi)E H_O C e: O\big\}.            \tag{5}
$$
If so, ordinary Foulkes holds at this order for every gap and every letter space.

**Proof.** Multilinearization identifies $G$ with $M$, the next slot space with $U$ and the next polynomial space with $Z$, in their respective degrees. On monomials with all labels distinct, the canonical maps are nonzero scalar multiples of $C$ and $C_+$. Indeed symmetrizing each input block distributes its labels bijectively among the slots, with the same number of choices for every transversal partner. Multiplication with the distinguished block is likewise a constant times $E$.

The multilinear part of $W\otimes Y_a$ is indexed by a partition with one distinguished block. Multiplication forgets the distinction. Its kernel is generated by the differences of the choices of block on the same partition. These are precisely the relations checked by asking that the class of $E B e$ in $U/\operatorname{im}C_+$ be fixed by $\Gamma$. All other partitions follow by relabeling. Therefore (1) becomes
$$
                    (1-\Pi)E B e\in\operatorname{im}C_+.             \tag{6}
$$
Expanding $H$ gives (5), absorbing the sign and the normalization of $C$ into its coefficients.

For clarity, the passage back to variables is exact. In degree $m$, tensor a permutation space on $m$ distinct labels with $V^{\otimes m}$ over the symmetric group, using inversion to convert a left action to a right one. A partition is evaluated by grouping tensor positions according to its blocks and symmetrizing. For a transitive set this is the space of coinvariants of the stabilizer, which yields precisely the symmetric powers used here. Group averaging gives exactness in characteristic zero. The same argument applies to a distinguished block and to all the displayed kernels and images. Thus a single solution gives (1) on all $V$, with the required restriction at the square. Apply Theorem 1.

For general $B$, the induced map on the square defect is the compression $P_K B|_K$ for the orthogonal projection $P_K$. If this compression is the identity, one can subtract $(1-P_K)(B-1)P_K$ without changing (6), since
$$
                      E(\operatorname{im}C)\subseteq\operatorname{im}C_+.
$$
In fact $E C z$ is exactly $C_+$ applied to the partition obtained by adjoining the whole block $P$ to $z$. The adjusted $B-1$ vanishes on $K$ and factors through $C$, proving that the normalization in (5) loses no solution with identity compression.

## 4. The exact obstruction at the square

The dual of (5) can be stated without specifying an unknown endomorphism. Define
$$
    \mathcal F=K_+^{\Gamma_0}\cap\ker\Pi,\qquad
    T_f\in\mathcal A,\qquad T_f e=E^* f\quad(f\in\mathcal F).
$$
The last vector is fixed by $\Gamma_e$, so this defines $T_f$ uniquely. Set
$$
               \mathcal O=\{T_f:f\in\mathcal F,\ T_f C=0\}.           \tag{7}
$$
For every $f\in\mathcal F$, $C T_f=0$. Indeed $E C$ takes values in $\operatorname{im}C_+$, so $C E^* f=0$, and equivariance gives the assertion on every translate. Thus (7) is a space of endomorphisms supported on $K$ on both sides.

**Theorem 3.** In $\operatorname{End}_{\mathfrak S_{a^2}} K$ with the Hilbert–Schmidt inner product, the compressions of all solutions of (6) form exactly $\mathcal O^\perp$. In particular (5) holds if and only if
$$
                          \operatorname{tr} T=0\qquad(T\in\mathcal O). \tag{8}
$$

**Proof.** In (6) one can test against $K_+$. Since the tested vector is fixed by $\Gamma_0$ and killed by $\Pi$, it suffices to test against $\mathcal F$. The projections onto $K_+$, the $\Gamma_0$-fixed space and the kernel of $\Pi$ commute. For $B,T_f\in\mathcal A$ the inner product is the sum over square partitions, and every summand is the same by transitivity. Hence
$$
         \langle B,T_f\rangle_{\mathrm{HS}}
             =(\dim M)\langle B e,E^* f\rangle
             =(\dim M)\langle E B e,f\rangle .
$$
Thus the solution space is perpendicular to the image of $\mathcal F$. Compression to $K$ is orthogonal projection onto the endomorphisms supported on $K$ on both sides. The annihilator of the projection of a space is the intersection of its annihilator with that smaller space. Here the intersection imposes precisely $T_f C=0$, since $C T_f=0$ already. This proves the first assertion. The identity on $K$ pairs by trace, giving (8).

**A description by tables.** A vector $f$ fixed by $\Gamma_0$ is a function of an $a$ by $a+1$ table. Its rows are the blocks of an input in $U$, its columns are the blocks of $z_0$ and its entries are intersection sizes. Row sums are $a+1$ and column sums are $a$. Permuting rows and permuting the unmarked columns do not change the value. Conversely a table determines the orbit by matching the labels in each intersection. Use $f(A,j)$ for the value with column $j$ marked. Then the conditions read as follows.

* The sum $\sum_j f(A,j)$ is zero, with repetitions counted.
* For each partition in $Z$ the sum over its transversal partners in $U$ is zero, keeping $z_0$ and $P$ fixed when computing the values.
* Restrict to a marked column of ones and erase that column. The resulting function $g$ of square tables, multiplied by $a!$, is $T_f e$. The factor counts bijections in $E$. Transporting to other column partitions gives every matrix entry. Summing over the transversal partners of the column partition must give zero, which is $T_f C=0$.

The condition (8) asks exactly for $g(a\,\mathrm{Id}_a)=0$. Indeed all diagonal entries are equal. This isolates a single value of the restricted function. The vanishing of that value for arbitrary orders is unresolved.

## 5. What an actual counterexample would force

A failure of (8) would only rule out the identity compression. We can use all solutions together. Decompose the square kernel on distinct labels as
$$
     K=\bigoplus_{\mu} [\mu]\otimes L_\mu,\qquad m_\mu=\dim L_\mu ,
$$
where $[\mu]$ denotes the irreducible symmetric group module. Use unitary decompositions. Let $\mathcal O_\mu$ consist of the matrices $T\in\operatorname{End} L_\mu$ such that the operator $1_{[\mu]}\otimes T$, extended by zero on **every other summand**, belongs to $\mathcal O$. This is an intersection condition. Merely projecting $\mathcal O$ to a block could give a larger space.

For subspaces $P,Q\subset L_\mu$ write $P Q^*$ for the span of $u v^*$ with $u\in P$, $v\in Q$. Put
$$
   c_\mu=\max_{P Q^*\subseteq\mathcal O_\mu}
                \big(\dim P+\dim Q-m_\mu\big).                      \tag{9}
$$
The maximum is nonnegative by taking $P=0$ and $Q=L_\mu$. Take $c_\mu=0$ for absent types. Let $t^\lambda_{\mu,d}$ be the multiplicity of $\mathbf S_\lambda V$ in $Y_d\otimes\mathbf S_\mu V$, computed in sufficiently many letters. Write $[A]_\lambda$ for a Schur multiplicity.

**Theorem 4.** For every $d\ge0$ and $\lambda\vdash a(a+d)$,
$$
 [D_{a+d}]_\lambda-[Y_d I_a]_\lambda
                       \ \le\ \sum_\mu t^\lambda_{\mu,d}\,c_\mu ,   \tag{10}
$$
where $Y_d I_a$ denotes the product image in $Y_{a+d}$. In particular, if ordinary Foulkes fails at any degree of this order, then for some $\mu$ with $t^\lambda_{\mu,d}>0$ an $f\in\mathcal F$ has $T_f$ equal to the orthogonal projection onto one irreducible copy in $K$.

Each of the following tests therefore suffices for the ordinary conjecture at all degrees of this order.

* No such irreducible projection occurs in $\mathcal O$.
* For every present $\mu$, $\dim\mathcal O_\mu<m_\mu$.

The proof uses the elementary dimension inequality for a space of matrices, also called the test for a [shrunk subspace](https://arxiv.org/pdf/1508.00690#page=3). We include the argument because we require a bound on the multiplicities after an arbitrary number of multiplications.

**Proof.** Let $\mathcal B$ be the solution space of (6). For $B\in\mathcal B$ write $b_\mu$ for the matrix on $L_\mu$ of its compression to $K$. By Theorem 3 the annihilator of the space of possible $b_\mu$ is exactly $\mathcal O_\mu$. The factor $\dim[\mu]$ in the trace pairing has no effect on orthogonality. For $P\subset L_\mu$ put
$$
              J(P)=\operatorname{span}_{B\in\mathcal B} b_\mu^* P .
$$
Then $P Q^*\subseteq\mathcal O_\mu$ holds exactly when $Q\subseteq J(P)^\perp$. Maximizing first over $Q$ gives
$$
              c_\mu=\max_P\big(\dim P-\dim J(P)\big).               \tag{11}
$$

Here is the needed estimate for direct sums. Suppose a family of operators $M_i(s)$ acts on finite dimensional spaces $H_i$ with
$$
       \dim\operatorname{span}_s M_i(s)P\ge\dim P-c_i
                                            \quad(P\subseteq H_i).
$$
Use the same parameter $s$ in every summand. For $L\subseteq\bigoplus_i H_i$, filter by the initial segments of the direct sum. At step $i$ project $L\cap\bigoplus_{j\le i}H_j$ onto $H_i$, with image $P_i$. The corresponding piece of the span of the images of $L$ contains $\operatorname{span}_s M_i(s)P_i$. Adding dimensions yields
$$
      \dim\operatorname{span}_s\big(\bigoplus_i M_i(s)\big)L
                       \ge\dim L-\sum_i c_i .                       \tag{12}
$$
In particular no independent choices of $B$ on different summands are required.

Return to variables in dimension at least $a(a+d+1)$. By Schur–Weyl duality the multiplicity spaces of $I_a$ and $D_a$ identify with the same $L_\mu$, with $q_a B|_{I_a}$ given by $b_\mu$. Take these identifications unitary using the quotient metric. The multiplication $Y_d\otimes D_a\to D_{a+d}$ is onto, so its adjoint embeds the $\lambda$ multiplicity space as a subspace $L$ in
$$
                  \bigoplus_\mu L_\mu^{\oplus t^\lambda_{\mu,d}} .
$$
Apply (12) to the adjoints $b_\mu^*$ with these repetitions. All these images of $L$ lie in a single space, the image of the adjoint of
$$
                     Y_d\otimes I_a\longrightarrow Y_d I_a
$$
on the same multiplicity. Indeed (3) says exactly that multiplication into $D_{a+d}$ after $1\otimes q_a B|_{I_a}$ factors through this product map. The upper bound on the span of the images is therefore $[Y_d I_a]_\lambda$. The lower bound from (12) gives (10). The conclusion holds in every letter dimension by stability for partitions that fit.

If the ordinary comparison fails, then $[D_{a+d}]_\lambda>[I_{a+d}]_\lambda\ge[Y_d I_a]_\lambda$. Consequently some contributing $c_\mu$ is positive. For a maximizing pair in (9), $\dim P+\dim Q>m_\mu$, so take a unit vector $v\in P\cap Q$. The matrix $vv^*$ belongs to $\mathcal O_\mu$, proving the projection assertion. Also $\dim P\dim Q\ge m_\mu$ since the dimensions are positive integers with sum at least $m_\mu+1$. This proves the second test.

**An intrinsic form of the projection test.** For that projection the function $g$ of Section 4 must be positive semidefinite as a kernel on square partitions, after using the row and column partitions as arguments. It has
$$
          a!\,g(a\,\mathrm{Id}_a)=\frac{\dim[\mu]}{\dim M},
       \qquad a!\sum_z |g(z,e)|^2=g(e,e).                           \tag{13}
$$
The sum runs over all square partitions $z$. These follow from the trace and idempotence of $T_f$. The necessary witness has one block and gives one copy there. An arbitrary function satisfying the three table conditions need not have these properties.

## 6. Two reasons to keep several corrections

First, even on a single multiplicity space, all matrices in a family can be singular while (11) is zero. For instance consider all skew-symmetric three by three complex matrices. Their determinants vanish. On any nonzero vector $v$ their images fill the plane defined by $v^{\mathsf T}x=0$, as seen by choosing a nonzero coordinate of $v$. Two independent vectors give distinct planes and together span the whole space. The adjoints run through the same family, so (11) is zero. This illustrates the linear algebra used in (10). We do not claim this example occurs in the actual square.

Second, a comparable bound can use just the next degree. For $B\in\mathcal B$ take the maps
$$
               A_{a+1}|_{I_{a+1}}:I_{a+1}\longrightarrow D_{a+1}.
$$
For each type $\nu$ let $c'_\nu$ be the maximum of $\dim P-\dim\operatorname{span}_{B} (A_{a+1}|_{I_{a+1}})^* P$ over subspaces of the $\nu$ multiplicity space in $D_{a+1}$. For $d\ge1$ the same proof gives
$$
 [D_{a+d}]_\lambda-[Y_{d-1} I_{a+1}]_\lambda
                     \le \sum_\nu t^\lambda_{\nu,d-1}c'_\nu .        \tag{14}
$$
Indeed (12) still holds with different domain and target spaces in each summand. Formula (3) applies with the first $a+1$ letters grouped together. All $c'_\nu=0$ would suffice even if some $c_\mu$ were positive. The additional equations in $I_{a+1}$ are now allowed to contribute.

The bounds do not require the module generated by $I_a$ to have only linear relations. They also do not claim that a violation of one of the sufficient tests yields a failure of the ordinary comparison.

## 7. The cost of extending off the ideal

An example over a polynomial ring separates (1) from respecting just the relations on the ideal. It also tests whether a large minimum rank in the dual of the first multiplication could suffice by itself. We use ordinary vector spaces with no group action.

Take $n\ge5$, $Y=\mathbb C[x_1,\ldots,x_n]$, $W=Y_1$, $s\ge2$ and $I=(x_1^s,\ldots,x_n^s)$. Use a module $D$ starting with $D_s=\mathbb C^n$. Specify its first multiplication by giving the image of the dual map in $W^\vee\otimes D_s^\vee$ as the space of matrices below.
$$
       \mathcal P=\operatorname{span}\{1,\Lambda,S\},\qquad
          \Lambda=\operatorname{diag}(1,\ldots,n),\qquad
          S e_i=e_{i+1}
$$
with indices cyclic. Thus $D_{s+1}=\mathcal P^\vee$. Impose only the linear relations $\mathcal P^\perp$ under the natural dual pairing.

Every nonzero matrix in $\mathcal P$ has rank at least $n-1$. For a diagonal combination there is at most one zero entry. With nonzero coefficient on $S$, the kernel equations determine each previous coordinate from the current one, so nullity is at most one. Furthermore $D_{s+2}=0$. In fact a vector in its dual gives a symmetric bilinear map $F:W\times W\to D_s^\vee$ such that each $F(u,-)$ belongs to $\mathcal P$, viewing matrices as linear maps with the first index for $W$. The linear map $u\mapsto F(u,-)$ has rank at most three. Its kernel is in the kernel of each $F(v,-)$ by symmetry. Thus every contraction has rank at most three and is zero. Generation gives vanishing thereafter.

The module $D$ is annihilated by $I$, so one can take $X=Y/I\oplus D$ with $D$ a square-zero ideal. The map from $Y$ has kernel $I$ and cokernel $D$. There is a surjection $I\to D$ sending $x_i^s$ to the $i$th coordinate vector. There are no relations in coefficient degree one since the monomials $x_j x_i^s$ are distinct, and in higher degrees the target vanishes. In particular $X_s$ and $Y_s$ have equal dimension and the analogue of the ordinary comparison holds in every later degree.

Yet every graded $Y$-linear map $Y_{\ge s}\to D$ is zero. Write $B:Y_s\to D_s$ for its degree $s$ part. For each $P\in\mathcal P$ the tensor
$$
                    (1\otimes B^\vee)P
                      \in W^\vee\otimes S^s W^\vee
$$
must be fully symmetric because it factors through multiplication by one letter. For $P=1$ denote that symmetric tensor by $F$. For $P=\Lambda$ it is obtained by multiplying each entry of $F$ by the index of the first letter. Symmetry now forces all nonzero entries of $F$ to have every index equal. For $P=S$ the first index moves cyclically. Moving it past one unmoved index then forces each remaining coefficient to vanish. Thus $F=0$ and $B=0$.

If the cyclic matrix is omitted, the map sending $x_i^s$ to the $i$th coordinate vector and other monomials to zero extends to $Y_{\ge s}$. Both tensors for $1$ and $\Lambda$ are symmetric, so the exchange argument applies. This shows how a single additional component of the next degree changes the extension question.

## 8. The remaining problem

One route to the conjecture is to exclude a particular kind of function in Section 4. It must have zero sum over markings, vanish after transversal summation and give exactly an irreducible orthogonal projector when restricted to the marked column of ones, with the factor $a!$ restored. A proof excluding such functions for all $a$ would settle ordinary Foulkes. Finding one would still leave the stronger dimension requirement (9) and the next-degree test (14).

The abstract examples show the limitations of a rank bound alone. They make no assertion about which obstructions occur for the actual Foulkes map.

**Checks.** The [incidence calculation](incidence.py) implements both sides of the orthogonality argument with distinct labels. The actual pointed kernels at orders two and three are zero. To test the calculation with a nonzero obstruction, replace the common square image by the constants and the next image by their products. At order three the resulting space of functions has dimension six and its restrictions have dimension three. The identity fails the modified exchange test there, while the original transversal matrix is still an invertible solution. The [extension calculation](extension.py) checks the two examples of Section 7 by exact elimination. The [direct sum calculation](blocks.py) tests the use of correlated matrices in (12). See the [review record](REVIEW.md) for scope and limitations.
