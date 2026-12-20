# A transfer through permutations and its balanced projection

Research note of 20 December 2026. Internal calculations only. No assertion of priority or of a proof of ordinary Foulkes.

## 1. The whole-space question

Work over the complex numbers. Fix $2\le a\le b$, $N=ab$. Let $X$ consist of partitions of $[N]$ into $a$ blocks of size $b$, and $Y$ of partitions into $b$ blocks of size $a$. The ordinary question is whether the permutation module on $X$ embeds into that on $Y$. By polarization and Schur–Weyl duality this is equivalent to the natural functor comparison from $\operatorname{Sym}^a(\operatorname{Sym}^b V)$ to $\operatorname{Sym}^b(\operatorname{Sym}^a V)$. We seek one construction before choosing any irreducible representation.

Write $H_x$ for the subgroup preserving **each** block of $x$. Use $z^{\overline m}=z(z+1)\cdots(z+m-1)$ and $z^{\overline 0}=1$. Consider the single family
$$
   K_z(y,x)=\prod_{A\in x,\ B\in y} z^{\overline{|A\cap B|}}
           =\sum_{\pi\in H_x\cap H_y}z^{c(\pi)} .                    \tag{1}
$$
Here $c(\pi)$ counts cycles including fixed points. The second formula follows by inserting the last letter in its own cycle or after any existing letter, independently in each cell. The matrix intertwines $S_N$ for every $z$.

**Open sufficient condition.** Does $K_z$ have full column rank over $\mathbb C(z)$ for every $a\le b$? A yes would give the ordinary conjecture, since a nonzero maximal minor has only finitely many roots. We do not know that this stronger statement holds. The question concerns one matrix, even when its coefficients have different kernels. Testing whether their common kernel is zero would be insufficient.

This is related to the earlier common-refinement construction in this project. In (1) a refinement with parts $C$ has weight $z^{\#\text{parts}}\prod_C (|C|-1)!$, the number of permutations with those precise cycles apart from the factor of $z$. Both the weighting and retaining all orders in one map matter.

**Two exact specializations.** At $z=-1$ every cell of size two or more has zero weight. The only remaining matrix of intersection counts is all ones. This gives the canonical map up to the factor $(-1)^N$. At $z=1$ an entry counts permutations preserving both partitions block by block.

## 2. An injective lift and the loss on projection

For a family $\mathcal A$ of partitions put $J_{\mathcal A}(\pi,x)=\mathbf 1_{\pi\in H_x}$. For positive real $z$ let $D_z$ be diagonal on permutations with entries $z^{c(\pi)}$. Then
$$
               K_z=J_Y^*D_z J_X .                                  \tag{2}
$$
Both incidence maps are injective. For an individual partition use a permutation with a single cycle on each of its blocks. Membership in another subgroup of the same block sizes forces exactly the original partition. In particular at $a=b$, $K_z$ is positive definite for every $z>0$. This includes $(5,5)$, where the canonical specialization has a kernel.

For $a<b$ the exact question at positive $z$ is whether $D_z^{1/2}\operatorname{im}J_X$ meets the orthogonal complement of $D_z^{1/2}\operatorname{im}J_Y$ trivially. Positivity of the two diagonal Gram matrices alone does not imply this.

There is a useful second form. Put
$$
  Q_{d,z}(y_1,\ldots,y_r)=[t^d]\prod_{j=1}^r(1-t y_j)^{-z}
        \quad\text{in }\operatorname{Sym}^d V^*
$$
for covectors $y_j$. A source vector is a degree-$a$ polynomial $P$ on $\operatorname{Sym}^b V^*$. Lift it to the polynomial
$$
                     P(Q_{b,z}(y_1,\ldots,y_b)).                    \tag{3}
$$
Keeping just degree $a$ in each $y_j$ yields (1) up to a nonzero constant independent of $z$. For example, polarize on $N$ distinct input letters. A cell of size $m$ receives coefficient $z^{\overline m}/m!$ in one factor, and assigning its distinct letters cancels $m!$. Summing over all ordered assignments gives (1), with the same normalization for each contingency table.

**The lift (3) is injective at every positive $z$, uniformly for $a\le b$.** Set the last $b-a$ variables to zero and keep degree $b$ in each remaining variable. This gives the Gram matrix $J_X^*D_zJ_X$ up to the same kind of scalar. It is positive definite. In functor language the polarized assertion implies the assertion on any letter space by semisimplicity. Thus two degree extractions from one explicit polynomial give an invertible operator back on the input and the desired map to the output. The open step is the rank of the second extraction.

## 3. Translation and two forced polynomial factors

For one more covector $u$ the binomial series gives
$$
 Q_{d,z}(y_1+u,\ldots,y_r+u)=
  \sum_{j=0}^d Q_{d-j,z}(y)\,u^j
           \frac{(rz+d-j)^{\overline j}}{j!}.                       \tag{4}
$$
Indeed factor $1-tu$ out of each term and replace $t$ by $t/(1-tu)$. All nonconstant terms in $u$ contain $rz+d-1$. At $z=-(b-1)/b$, the lift (3) is translation invariant. The positive-$z$ argument does not assert injectivity at this negative value.

**Vanishing on the other side.** On type $\lambda\vdash N$, padded to $a$ rows, every entry of $K_z$ in fixed multiplicity bases is divisible by
$$
                  (az+a-1)^{\lceil\lambda_a/a\rceil}.               \tag{5}
$$
In fact apply (3) to the transposed matrix, with $r=d=a$ and outer degree $b$. Separate the mean $u$ of the $a$ slots and their centered differences. On type $\lambda$ every term has degree at least $\lambda_a$ in $u$. This follows from matrix Cauchy, since every slot weight in $\mathbb S_\lambda\mathbb C^a$ contains the determinant twist of width $\lambda_a$, in any basis. In a product of $b$ factors (4), at least $\lceil\lambda_a/a\rceil$ factors must contribute positive $u$ degree. Each pays the indicated linear factor. The projection to a fixed multidegree cannot undo polynomial divisibility.

**Upper degree.** Every entry on this type has degree at most
$$
                 N-\left\lceil(N-\lambda_1)/2\right\rceil           \tag{6}
$$
in $z$. Expand the generating series as $\exp(z\sum_{k\ge1}p_k t^k/k)$ where $p_k=\sum_i y_i^k$. A term with $N-h$ power sums has total $\sum(k-1)=h$ over them. At most $2h$ letters are in factors of size at least two. Each $p_1$ uses only the mean. But the mean degree is at most $\lambda_1$ by column strictness, proving (6) before and after extraction. These bounds concern the entries themselves, not just a determinant.

## 4. Two other lifts and their limitations

**A direct centered injection.** For $2\le a<b$, take a source polynomial $f$ symmetric in $a$ vector slots and homogeneous of degree $b$ in each. In the space of $b$ slots satisfying $\sum_i y_i=0$ set
$$
                 U(f)=\sum_{|I|=a} f((y_i)_{i\in I}).
$$
It is enough to set $y_{a+1}=-\sum_{i=1}^a y_i$ and the remaining entries to zero. Extract degree $b$ in the first $a$ variables. The unaltered summand gives $f$. For each omitted index among the first $a$, all $b$ letters at the substituted slot must go to that one index. The result is $(1+a(-1)^b)f$, which recovers the input.

On a letter space of dimension $a$ the target also embeds into these centered polynomials by restriction. A generic tuple of $b>a$ vectors admits a linear dependence with every coefficient nonzero, since removing any one leaves a spanning tuple. Rescale to make the sum zero and use separate homogeneity. Dimension $a$ sees every source type. The two subspaces need not be nested.

The most direct attempted comparison from $U$ fails widely. Extend $U$ to all slots by subtracting their mean and extract equal degrees $a$. At least $a(b-a)$ mean letters are needed, as each selected slot can supply at most $a$ of its original $b$ letters directly. These letters occur in a single symmetric power. By Pieri the result vanishes on every $\lambda$ with $\lambda_1<a(b-a)$. For example on the source rectangle $(b^a)$ with $b$ even the determinant to power $b$ is killed whenever $b<a(b-a)$. An injective centered lift therefore does not by itself explain balanced extraction.

**A forest injection.** Order the input and output blocks and fix a matrix $M=(m_{ij})$ of intersection sizes. Its bipartite support joins the nonempty cells. If the support is a forest, the transfer from the ordered input to the ordered output is injective. Root each component at a column and process rows outwards from the root. Each new row meets at most one previously used column, its parent. Send $s$ of its $b$ letters there first. If the receiver already has $t$ letters, then $s+t\le a\le b$. The raising operator $E=y\cdot\partial_x$ on the donor and receiver is injective to power $s$ at this weight. Indeed the $\mathfrak{sl}_2$ weight difference is $b-t\ge s$, so the entire prescribed string segment is injective. Split the remaining letters among the fresh children. Polarization is injective since specialization to equal children recovers the old variable. The composition gives the prescribed ordered transfer up to nonzero normalization.

Such a forest exists for every pair. Partition a line of $ab$ letters into successive intervals of length $b$ on one side and length $a$ on the other. Reading along the line, each new nonempty cell introduces a fresh vertex or starts another component. This proves injectivity before averaging the output slots. The next section shows exactly why one cannot finish just by varying forests.

## 5. A failure of all forests and its repair by cycles

At $(a,b)=(3,5)$ every support is connected. In general a connected component with $i$ rows and $j$ columns satisfies $bi=aj$. The number of components is at most $\gcd(a,b)$, so every entry of (1) vanishes at the origin to order at least $a+b-\gcd(a,b)$. At $(3,5)$ seven cells give trees, eight cells give one independent cycle, and nine give two.

Up to row and column permutations the only forest here is
$$
                    \begin{pmatrix}
                       3&2&0&0&0\\
                       0&1&3&1&0\\
                       0&0&0&2&3
                    \end{pmatrix}.
$$
Indeed every row uses at least two columns. At seven edges at least three columns have just one neighbor, and each row can have at most one such column. Deleting the three single-neighbor columns leaves two columns of sum three and three rows of sum two. Both columns must have two neighbors, determining the matrix.

On three vector slots $v_1,v_2,v_3$ take the nonzero source highest polynomial
$$
                f=\det(v_1,v_2,v_3)^4\prod_i (v_i)_1
$$
of type $(7,4,4)$. In an ordered input monomial regard its five occurrences per slot as distinguishable. For fixed $M$ sum over assignments with those cell counts, then identify the symmetric output by multiplying its five factors as elements of the symmetric algebra on cubics. This is the unnormalized fixed-table map $R_M$. It differs from normalized polarization by a positive scalar depending on $M$. For this convention multiply each term of (1) on slot polynomials by the same overall factor to use the sum over all ordered tables of $\prod z^{\overline{m_{ij}}} R_M$. Equivalently, in (3) multiply the balanced extraction by $(5!)^3$ and identify symmetric outputs as above.

The following are all tables through nine edges up to permutations. The displayed value is the coefficient of $[x^3][xyz]^4$ in $R_M f$, where $x,y,z$ inside the brackets are the three letter names. The parameter in (1) is independent of these names. Rows are written consecutively with slashes between them.

* Seven edges give $32000/01310/00023$, with value zero.
* Eight edges give $32000/01220/00113$, with value zero.
* Nine edges give $31100/02120/00113$ and $31100/01130/01103$, with values $3456$ and $-6912$. The other two tables $32000/01211/00122$ and $31100/02021/00212$ give zero.

The integer expansion in obstruction.py checks the entire output is zero through eight edges, beyond the displayed coefficient. It enumerates column multisets from the ten weak compositions of three, filters for row sums five and keeps one row permutation representative. In splitting a row with letter counts $r_c$ and cell letter counts $n_{jc}$ use the integer factor $\prod_c r_c!/\prod_{j,c}n_{jc}!$.

**A symbolic check.** The two nonzero tables have orbit sizes $360,60$ and leading factors $\prod_{m_{ij}>0}(m_{ij}-1)!$ equal to $4,8$. Thus the order-nine coefficient is
$$
                 360\cdot4\cdot3456-60\cdot8\cdot6912=1658880 .
$$
The coefficient polynomial has degree at most eleven by (6) and is divisible by $(3z+2)^2$ by (5). Therefore it equals
$$
                           414720 z^9(3z+2)^2 .                      \tag{7}
$$
The independent assignment calculation in kernel.py recovers exactly these coefficients without the table classification. This example explains the use of all cycles in (1). All forests and even all tables with one additional edge miss a shared nonzero vector. Neither the forest obstruction nor (7) alone gives the full rank of a map.

## 6. A single weight criterion and the remaining question

There is a test for (1) using no enumeration of irreducibles. Work with $a$ letters, and fix total content $(b^a)$. Index input columns by $a$ by $a$ nonnegative integer tables $R$ with all margins $b$, modulo row permutations. Index output rows by $b$ by $a$ tables $S$ with row sums $a$ and column sums $b$, modulo row permutations. For each pair take
$$
 B_z(S,R)=\sum_{\substack{\sum_j n_{ijc}=R_{ic}\\
                            \sum_i n_{ijc}=S_{jc}}}
            \frac{\prod_{i,j}z^{\overline{\sum_c n_{ijc}}}}
                 {\prod_{i,j,c} n_{ijc}!} .                         \tag{8}
$$
Here the arrays are nonnegative integral. This is the coefficient matrix of the kernel $\prod_{ij}(1-\sum_c X_{ic}Y_{jc})^{-z}$ at row exponents $R,S$. It represents (1) on the indicated weight up to invertible diagonal scalings. Indeed assignment of distinguishable letters gives the missing numerator $\prod R_{ic}!$ in each column and choosing orders of the rows gives orbit-size factors.

**Criterion.** $K_z$ is injective if and only if $B_z$ has full column rank. All source shapes have length at most $a$. For each such shape of size $ab$, the weight $(b^a)$ occurs. One can start at the highest weight and transfer from a part greater than $b$ to one below $b$, using the two-letter $\mathfrak{sl}_2$ strings until balanced. A nonzero kernel would therefore be visible on this weight by semisimplicity. This argument works also over the rational function field.

As a test of the repair, at $(3,5)$ the matrix (8) has 40 columns and 49 rows. At $z=1$ its rank modulo $1000003$ is 40 by kernel.py. The calculation uses the word counts $(\sum_c n_{ijc})!/\prod_c n_{ijc}!$ at each cell and accumulates one output row at a time. The integer matrix therefore has full column rank over the rationals. The forest alone has rank 39 on the same weight, with the lower bound by modular elimination and the upper bound from the nonzero kernel above. Each of the two nonzero nine-edge tables has rank 40 on its own. The sum of the forest map and the orbit-weighted leading nine-edge maps has rank 40 as well.

**Open problem.** Prove or disprove full column rank of (8) over $\mathbb C(z)$ for all $a<b$. A stronger sufficient statement would be full rank at $z=1$ alone. The same-shape positivity in Section 2 works before changing the degree pattern. It gives no lower bound on the angle between the two unequal incidence spaces. A proof that uses only injectivity before averaging, or only a common-kernel test, would leave this step open.
