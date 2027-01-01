# Squarefree products in a simultaneous determinant lift

Work over the complex numbers. For $\lambda=(A,B,\nu)\vdash ab$ set $q=\nu_1,\ x=B-b,\ s=x+q,\ g=b-s$. Write $S_b=[s_\lambda]h_a[h_b]$, $T_b=[s_\lambda]h_b[h_a]$, and $J^S=S_b-S_{b-1},\ J^T=T_b-T_{b-1}$ keeping $(a,B,\nu)$ fixed, with illegal labels contributing zero. Use $\nu'$ for the conjugate and take absent parts to be zero.

**Theorem.** Let $b\ge a\ge4$. For an arbitrary partition of $ab$, put $B=\lambda_2$, $\nu=(\lambda_3,\lambda_4,\ldots)$, $q=\nu_1$, taking missing parts to be zero. For **any** integer $k\ge2$,
$$
  \boxed{\quad
     B+q+k\le 2a+2,\qquad \nu_{k+1}\le k
        \quad\Longrightarrow\quad S_b\le T_b .
  \quad}                                                          \tag{A}
$$
At every height there is also the numerical bound
$$
  \boxed{\quad 3B+q\le4a+3\quad\Longrightarrow\quad S_b\le T_b .\quad}  \tag{B}
$$

Equivalently, in (A) we may take $k=\max(2,\delta)$, where $\delta=\max(\{0\}\cup\{i:\nu_i\ge i\})$ is the side of the Durfee square of $\nu$. In particular if $\lambda_5\le2$, the first bound is $B+q\le 2a$. For $t\ge2$ and $a=4t,\ B=5t,\ \nu=(3t)$ it reaches $B+2q=11t$ for every $b\ge a$. The second bound applies with no restriction on the shape below the third row. These are proposed ordinary multiplicity comparisons. Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

The issue in [the differentiation argument](../site-differentiation/Proof.md) is that the last shear may cost one extra site for every column of $\nu$. In this note we place the scalar letter into several transverse determinants at once. They become invariant under the shear. Differentiating the inserted rows must then recover a spanning set. We prove this by extracting squarefree coefficients of a polynomial that descends to a quotient.

## 1. A spanning lemma

Let $h\ge1$, let $U$ be a finite dimensional complex vector space, and take independent covectors $\ell_1,\ldots,\ell_N\in U^*$ with span $P$. Let $d_1\ge\cdots\ge d_h\ge1$, and assume
$$
                         h+d_1\le N.                             \tag{1}
$$
For $I\subseteq\{1,\ldots,N\}$ of size $h$, use the map
$$
 \begin{aligned}
  \bigotimes_{j=1}^h\bigwedge^{d_j+1}U
    &\longrightarrow \bigotimes_{j=1}^h\bigwedge^{d_j}U,\\
  \xi_1\otimes\cdots\otimes\xi_h
    &\longmapsto
       \sum_{\sigma:\{1,\ldots,h\}\xrightarrow{\sim} I}
             \bigotimes_{j=1}^h\iota_{\ell_{\sigma(j)}}\xi_j ,
 \end{aligned}                                                     \tag{2}
$$
where $\iota$ contracts the first exterior slot, with the usual exterior signs. The sum over bijections has no extra signs.

**Lemma 1.** Project to the Cartan component of the output in (2), the Schur module with column heights $d_1,\ldots,d_h$. The projected images for all $I$ span this component.

**Proof.** Suppose a dual Cartan tensor $T$ in $\bigotimes_j\bigwedge^{d_j}U^*$ annihilates all the images. For covectors $v_1,\ldots,v_h\in P$ form the tensor
$$
 \Phi(v_1,\ldots,v_h)
        =\left(\bigotimes_{j=1}^h (v_h\wedge\cdots\wedge v_1\wedge\,\cdot\,)\right)T .
$$
As a polynomial of degree $h$ in $v_1=\sum_i z_i\ell_i$, all its squarefree coefficients vanish. In fact the coefficient of $\prod_{i\in I}z_i$ after wedging just $v_1$ is the transpose of (2) applied to $T$. Wedging the other $v_i$ preserves this vanishing.

Fix generic $v_2,\ldots,v_h$, with the empty list allowed. The polynomial in $v_1$ descends to
$$
                   P/\langle v_2,\ldots,v_h\rangle
$$
since adding an element of the indicated span has no effect. This quotient has dimension $N-h+1$. The images of the $\ell_i$ are in linear general position there. Their squarefree products of length $h$ form a basis of the $h$-th symmetric power of that quotient. Indeed there are $\binom Nh$ products, the dimension of the symmetric power. For each subset $I$, a linear form vanishing on the $N-h$ complementary vectors and nonzero on the vectors indexed by $I$ separates its product from all the others by evaluation. Thus the symmetric multilinear form polarizing our polynomial vanishes, since on those products its values are the squarefree coefficients divided by $h!$. This holds componentwise, so $\Phi$ vanishes identically by polynomiality.

To recover $T$, take any $u_1,\ldots,u_{d_1}\in U$. By (1) choose $h$ independent $v_i\in P$ vanishing on all these vectors. Choose $h$ further vectors in $U$ dual to the $v_i$. Evaluate every factor of $\Phi$ on these dual vectors followed by $u_1,\ldots,u_{d_j}$. Up to a fixed sign the result is
$$
                 T\left(\bigotimes_{j=1}^h
                            (u_1\wedge\cdots\wedge u_{d_j})\right)=0 .
$$
These nested tensors span the Cartan component, since the initial wedge product is its highest vector and we have all its simultaneous translates. Pairing the two Cartan components is nondegenerate by multiplicity one. Hence $T=0$. $\square$

For rectangular column heights the numerical threshold in this lemma is exact. Suppose $N\ge h$, all $d_j=N-h+1$, and take $T$ to be the tensor product of $h$ copies of $\ell_1\wedge\cdots\wedge\ell_{N-h+1}$. This is a nonzero dual Cartan tensor. Every $I$ of size $h$ meets the first $N-h+1$ indices, so each term of the transpose of (2) kills $T$. This obstruction concerns the fixed collection of covectors in Lemma 1.

## 2. The construction on centered sites

Retain the notation of [the site comparison](../site-differentiation/Proof.md). Thus $\mathcal I_{s,c}(e,\nu)$ consists of polynomials on $s$ arguments $(y_i,Z_i)$, invariant under site permutations and common translations, of scalar degree $e$ and highest transverse type $\nu$, with total degree at most $c$ at each site. Omitting the cap gives dimension $I_s(e,\nu)$. The degree of a shear means the degree in $v$ after $Z_i\mapsto Z_i+y_i v$ simultaneously.

**Lemma 2.** Suppose $x\ge2,\ q>g\ge2,\ s=x+q$, and
$$
               \nu'_{g+1}\le g,\qquad x(x+g-3)\ge x+g .          \tag{3}
$$
Then on the subspace of $\mathcal I_{s,s+1}(s+x,\nu)$ of shear degree at most $g$, the map
$$
                      R=\prod_{i=0}^{s-1}\partial_{y_i}
$$
is onto the space of dimension $I_s(x,\nu)$.

**Proof.** Start with ordered sites and choose site 0 as an origin, numbering the others from 1 to $s-1$. Let $U$ be the space of linear differences on the sites, with basis the functions $t_i-t_0$ and dual basis $\ell_i$, $1\le i\le s-1$. A vector of $U$ may be evaluated on scalar coordinates or on any transverse coordinate. By Cauchy the target on ordered sites is
$$
                 \operatorname{Sym}^x U\otimes S_\nu U.
$$
The transverse factor is generated by products of $q$ initial minors of heights $\nu'_1,\ldots,\nu'_q$, using vectors of $U$ as columns and the initial transverse letters as rows. This is the Cartan projection from the corresponding tensor product of exterior powers.

For $x\ge2$, the scalar factor is spanned by products $M$ of $x$ differences using at most $x$ sites in total. Indeed products of two differences with a common origin are linear combinations of squared differences by polarization. For each resulting squared difference choose one endpoint as the new origin and expand all remaining $x-2$ factors in differences from it. This uses at most $2+(x-2)=x$ sites. For each such $M$ number an occupied site as site 0. At least $s-x=q$ of the dual basis elements correspond to sites absent from $M$. Take any $N=q$ of them. Set
$$
        h=q-g,\qquad d_j=\nu'_{g+j}\ (1\le j\le h),\qquad r=s-h=x+g .
$$
Mark the last $h$ transverse columns. Here (1) holds by (3). Lemma 1 lets us span the transverse factor by keeping the first $g$ minors arbitrary and using (2) on the marked columns. Indeed multiplication of minors in the marked group alone factors through its Cartan projection. The products with the remaining minors span the required full Cartan component.

To realize a summand for $I$ in (2), enlarge each marked minor by a new **first** row $y$, using the exterior input $\xi_j$ of size $d_j+1$. Leave the unmarked minors unchanged. Call this product $D$, extended linearly for exterior inputs. It is centered and transverse highest of type $\nu$. It has scalar degree $h$. Each minor is of degree at most one at any particular site, by alternation, even when several difference columns involve that site. The degree of the product at each site is therefore at most $q$. Under the shear each marked minor is unchanged by a row operation, and each unmarked minor has degree at most one in $v$ by multilinearity and alternation. Thus $D$ has shear degree at most $g$.

Differentiating with respect to the $h$ scalar coordinates at $I$ produces exactly the required transverse polynomial. Every marked minor is linear in the scalar coordinates. Differentiating one in $y_i$ contracts its exterior input with $\ell_i$ by first-row expansion. The Leibniz rule over the $h$ derivatives and $h$ marked minors therefore gives (2).

It remains to absorb the other $r$ scalar derivatives. The monomial $M$ is centered in the complementary sites since site 0 is retained. It has cap $x$ there. By the ordered version of [the centered differential lemma](../site-differentiation/Proof.md#2-an-onto-differential-on-centered-spaces) with scalar variables alone, there exists a centered scalar polynomial $L$ on these $r$ sites, of scalar degree $x+r$ and cap $x+1$, with
$$
                      \left(\prod_{i\notin I}\partial_{y_i}\right)L=M.
$$
Indeed its numerical assumption $2(x+r)\le (r-1)(x+1)+1$ is exactly $x(r-3)\ge r$ in (3). This lift may depend on $I$. Now $LD$ has cap $x+1+q=s+1$, scalar degree $x+r+h=x+s$, and shear degree at most $g$. Applying first the derivatives on $I$ removes every scalar letter of $D$, leaving $L$ unchanged. The remaining derivatives recover $M$. This gives the desired spanning on ordered sites. Averaging over the sites preserves the shear bound and commutes with $R$, proving the result. $\square$

## 3. Scalar lifts with individual caps

Retain $\nu'_{g+1}\le g,\ q>g\ge2$. The scalar part of Lemma 2 can be made with individual caps. In particular its conclusion holds for
$$
                              x=2,\qquad s\ge7.                     \tag{4}
$$
To prove this, fix $I$ and expand the exterior inputs of the enlarged determinants as wedges of coordinate differences based at a common site $i_0\in I$. This is allowed because the differences based at any one site are a basis. Now each enlarged determinant uses $d_j+2$ sites including $i_0$. Discard summands with no way of assigning the $h$ distinct scalar derivatives on $I$ to distinct marked determinants involving the corresponding sites. Their contribution after (2) is zero. For a surviving summand choose one such assignment. Except for the determinant assigned $i_0$, each marked determinant involves at least two sites in $I$, and thus at most $d_j$ complementary sites. The exception involves at most $d_j+1$ complementary sites.

Expand the other determinants similarly. At each complementary site $i$ take a scalar cap $c_i=s+1-m_i$, where $m_i$ is the number of determinant factors involving it. All $c_i\ge x+1$. For any omitted complementary index $i$, among the other $r-1$ complementary sites the unused positions of the marked factors give
$$
 \sum_{u\notin I,\ u\ne i} c_u
       \ge (r-1)(x+1)+h(r-1-d_1)-1 .                            \tag{5}
$$
Here $r=g+2$ and $d_1\le g$, so $h(r-1-d_1)-1\ge h-1$. Thus the right side is at least $3(r-1)+h-1\ge 2(x+r)-1$ by $r+h=s\ge7$.

Here is the ordered scalar argument for those caps. First integrate $M$ once in each complementary variable before centering. The kernel of the product of the $r$ derivatives is the sum of the subspaces missing at least one variable $y_i$. On the subspace missing $y_i$ the simultaneous scalar derivative is onto from degree $x+r$ to degree $x+r-1$, by the binary strings of total order $\sum_{u\notin I,\ u\ne i}c_u$ and the inequality just proved. The same holds on the sum. The simultaneous derivative of the chosen integral belongs to that kernel since $M$ is centered. Subtract an element of the kernel with the same simultaneous derivative to obtain a centered integral. Its product with the chosen determinant summand satisfies the total caps by construction. Integration can depend on that summand.

## 4. Comparing first differences

Suppose $b>a\ge4,\ \ell(\nu)\le a-2,\ q\ge2,\ x=B-b\ge0,\ s=x+q\le a-1$. Put $g=b-s\ge2$. We prove
$$
  \boxed{\quad
        \nu_{g+1}\le g\quad\text{or}\quad
        \nu_{2x+2}\ge2x+2
     \quad\Longrightarrow\quad J^T\ge I_{a-1}(x,\nu)=J^S .
  \quad}                                                          \tag{6}
$$
If $q\le g$ the [site comparison](../site-differentiation/Proof.md) applies directly, with equality on the source side by [the marked restriction theorem](../marked-restriction/Proof.md#1-the-restriction-theorem). In fact throughout this section $A-B\ge a-1$ by the numerical estimate in Section 5 of the site comparison, which only uses $s\le a-1,\ \ell(\nu)\le a-2,\ b>a$ and $a\ge4$. The marked theorem applies since $s<b$.

Let $q>g$, so $s\ge3$. Let $K_{n,c}$ be the joint kernel of the simultaneous derivatives on the space of $n$ positive sites with cap $c$, with the derivatives killing linear brackets. Write brackets on a space for full highest multiplicity in the letters $(y,Z)$, and $\mu=(b+x,\nu)$. The [positive-site reduction and the single-marker estimate](../site-differentiation/Proof.md#4-a-single-top-degree-for-the-larger-site-counts) give
$$
  J^T=[K_{b,a}]_\mu,\qquad
  [K_{b,r+1}]_\mu-[K_{b,r}]_\mu\ge I_r(x,\nu)-I_{r-1}(x,\nu)
                         \quad(s\le r\le a-1).
$$
For $\ell(\nu)\ge s-1$ we have $I_{s-1}(x,\nu)=0$ by the dimension of the centered configuration, so summing suffices. Take $\ell(\nu)\le s-2$. It remains to show
$$
                   [K_{b,s+1}]_\mu\ge I_s(x,\nu)                   \tag{7}
$$
before summing from $r=s+1$.

There are two ways we obtain (7).

**An adjacent comparison on fewer sites.** Use the auxiliary parameters
$$
           a_0=s+1,\qquad b_0=s+2,\qquad B_0=b_0+x .
$$
If the ordinary comparison holds at these parameters with the same $\nu$, the two first differences satisfy the comparison there since the preceding pair is diagonal. The same first-gap and marked restriction bounds give $J^S=I_s(x,\nu)$ and $J^T=[K_{b_0,s+1}]_{(B_0,\nu)}$ there. Multiplication by the linear bracket $[y]^{b-b_0}$ is injective in the positive bracket algebra and preserves the joint kernel and highest conditions. This gives (7).

In particular, if $\nu_{2x+2}\ge2x+2$, use [Theorem 2 of the exterior-product argument for wider tails](../second-width/main.tex). Its width excess is $B_0-a_0=x+1$. Since $q\le a_0$, the $x+1$ shortest columns of $(B_0,\nu)$ have height one, so its sum of heights plus one per column is $2x+2$. The required row is $\lambda_{2x+4}=\nu_{2x+2}$, exactly as in (6). This use of the wider-tail result only needs its counting argument in Sections 2 and 3.

**A centered lift.** Otherwise assume $\nu_{g+1}\le g$, that is, $d_1=\nu'_{g+1}\le g$. For $x\ge3$ the scalar hypothesis in (3) holds since $r=x+g\ge5$. If $x\ge3$ or (4) holds, take a linear lift $H$ from Lemma 2 or Section 3 of our input of dimension $I_s(x,\nu)$. Project to positive sites, obtaining $H^+$. Put $P=[y]$, $L=[Z]$, and form
$$
      P^g H^+(y,Z-yv)\big|_{v=L/P}.                              \tag{8}
$$
The projection commutes with the shear. Exactly as in [Lemma 2 of the site comparison](../site-differentiation/Proof.md#3-padding-the-lift-and-imposing-the-last-raises), this is polynomial by the bound $g$ on shear degree. It lies in the joint kernel, is highest of type $\mu$, and preserves the site cap. Applying the product of scalar derivatives on the $b$ sites recovers the original input with $g$ constant sites adjoined, since every correction contains a pure transverse linear bracket. This proves (7) when either scalar hypothesis holds.

**Small scalar degrees.** For $x=2,\ s<7$, necessarily $q=3,4$. For $x=1$, the auxiliary adjacent comparison has $a_0=q+2$, $B_0=a_0+2$, so [Theorem 1 of the second-width argument](../second-width/main.tex) applies. In its notation there are four short columns. When $q\ge8$, $a_0\ge10$ and the nonexceptional proof there is entirely general. For $x=1,\ 3\le q\le7$, and for the two small values at $x=2$, we verify the auxiliary adjacent comparison directly in Section 5.

For $x=0$ we use the following endpoint, which will also handle a boundary in (B).

**Endpoint.** At adjacent parameters $n=m+1,\ m\ge4$, the ordinary comparison holds when $B=n$ and $q\le m$.

Indeed, $q\le3$ follows from [the bound $B+2q\le2m+3$](../missing-scalar/Proof.md). Suppose $q\ge4$, and take $\ell(\nu)\le m-2$ since otherwise the source vanishes. We detail the specialization of the [exterior-product argument](../second-width/main.tex) used here. In its Sections 2 and 3 set the smaller parameter to $m$, width excess to one, and $\rho=(n,\nu)$. Failure of the comparison gives a nonzero multilinear functional $G$ on the exterior factors of $V$, the sum-zero space on $n$ labels. There is a factor of height $c$ for each column of height $c$ in $\rho$. We recall the two tests.

* With $v_i=e_i-\mathbf1/n$, a tuple of wedges of $v_i$'s covering all $n$ labels gives zero.
* A tuple of difference wedges $\Delta_D$, formed by wedging differences from one base point in a set $D$ of $c+1$ labels, gives zero if no label occurs in every set.

Fix one of the $q$ factors of height at least two at a difference wedge. Its label set misses a label because the height is at most $m-1$. In one height-one factor use an edge from that missing label. Such a factor exists since $q<n$. These edges span $V$, and the first wedge can be any difference wedge, so some such choices retain a nonzero functional. The two sets must meet by the second test, hence meet in exactly one label $z$.

Every remaining factor of height $c$ then factors through contraction by the coordinate form $l_z$, since the difference wedges avoiding $z$ span the exterior power of its kernel. The contraction lemma of Section 3 of the cited argument, with two factors fixed and excess one, gives $c\le2$. At least $q-1\ge3$ remaining factors have height two. We recall the short contradiction at equality to make clear that the count also applies with only two initially fixed factors.

On $O=\{1,\ldots,n\}\setminus\{z\}$ the contracted functional $R_0$ has $m-1$ factors, evaluated on scalars for singletons and on differences for pairs. Write $u_j=e_j-\mathbf1_O/m$. By the first test, using $u_j$ in one pair position gives zero if that singleton $j$ and the other sets cover $O$. Indeed $u_j$ comes from contracting $v_z\wedge v_j$ up to a nonzero scalar, and the other singletons and pairs come from contracting $v_i$ and $v_i\wedge v_l$.

Choose a nonzero tuple maximizing the size of its union in $O$, then maximizing its absolute value. Each set has a label private to it. For a proper union, expand a set without a private label by using a point outside the union as new base point, increasing the union in all terms. For full union, expanding a nonprivate pair into $u_i-u_j$ gives zero by the preceding test. A nonprivate singleton in a full union also gives zero, using $v_z$ in that singleton position. There are $m-1$ sets and a pair, so the union is full. There is exactly one nonprivate label $c$, used in every pair and in no singleton.

For a pair $\{c,p\}$ define $f(t)$ by inserting $u_c-u_t$ at that position. We have $f(p)\ne0$, the insertion of $u_p$ alone is zero by the test, and $\sum_{t\in O} f(t)=m f(p)$. But for $t\ne c,p$ the difference $f(t)-f(p)$ replaces the pair by $\{p,t\}$. The set formerly private at $t$ loses privacy, while $c$ still occurs in at least two other pairs. Its value is zero by the full-union test. Thus the sum is $(m-1)f(p)$, a contradiction. This proves the endpoint. Applying it with $m=a_0$ proves the required adjacent comparison for $x=0$.

## 5. Finite verification and telescoping

For the remaining auxiliary comparisons with $x=1$ put $a_0=q+2,\ b_0=q+3,\ B_0=q+4,\ \rho=(B_0,\nu)$, $3\le q\le7$, $\ell(\nu)\le q-1$. Write $C_n(\theta)=I_n(0,\theta)$ for centered highest multiplicity. The ordinary source and target are
$$
 \begin{aligned}
   S&=C_{a_0}(\rho)-C_{a_0-1}(\nu),\\
   T&=C_{b_0}(\rho)-C_{a_0}(\nu)-I_{a_0}(1,\nu).
 \end{aligned}                                                    \tag{9}
$$
For clarity, with $H=\sum_{d\ge0}h_d$ and $E=\sum_{d\ge0}(-1)^d e_d$, the unrestricted centered character on $n$ sites is $E h_n[H]$ by separating the mean. The capped version $E h_n[\sum_{d=0}^c h_d]$ extracts the ordinary coefficient for a legal padded partition. This is the Weyl formula with the initial letter specialized to one and its denominator factors $E$ included. No two sites of degrees at least $a_0+1$ can occur in the coefficient at $\rho$, since their horizontal strips require at least $2a_0+2$ boxes in the first two rows by Pieri, and those rows total $2a_0$. A single site of degree $B_0$ leaves $\nu$. For the target only, one of degree $B_0-1$ can also be removed, leaving every one-box extension of $\nu$ once. The sum of their centered multiplicities is $I_{a_0}(1,\nu)$ by branching, proving (9).

For an explicit evaluation at cycle type $\gamma\vdash n$, let $c_j$ be the coefficient of $z^j$ in $(1-z)\prod_i(1-z^{\gamma_i})^{-1}$, with negative indices zero. Then $I_n(x,\theta)$ is the average over permutations of
$$
                       c_x\det(c_{\theta_i-i+j}).
$$
This follows from the symmetric powers of the sum-zero representation and Jacobi–Trudi. Enumerating the nonincreasing lists of at most $q-2$ positive parts at most $q$ after the initial $q$ gives the following [finite check](small.py).
$$
\begin{array}{c|r|r|r}
q&\text{labels}&\#(T\le S)&\sum (T-S)\\\hline
3&4&0&13\\
4&15&0&533\\
5&56&0&19128\\
6&210&0&1469965\\
7&792&0&179096678
\end{array}
$$
For $x=2$, put $a_0=q+3,\ b_0=q+4,\ B_0=q+6$, with $\ell(\nu)\le q$. The same script uses the [integer Schur recurrence](../linear-output/characters.py) directly in both orientations. For a label of length $r$ the recurrence is $n h_n[h_c]=\sum_{i=1}^n p_i[h_c]h_{n-i}[h_c]$, with $p_i[h_c]=\sum_{|\beta|=c} z^{i\beta}$ over weak compositions of length $r$. Multiply by the Weyl alternant and extract the coefficient at the label plus $(r-1,r-2,\ldots,0)$. The counts in the same format are
$$
\begin{array}{c|r|r|r}
q&\text{labels}&\#(T\le S)&\sum (T-S)\\\hline
3&10&0&145\\
4&35&0&7112
\end{array}
$$
This completes the proof of (6).

Finally assume $b\ge a\ge4$. The diagonal gives equality. Above height $a$ the source vanishes by Pieri, and $q\le1$ gives equality by [column specialization](../polarized-quotient/Comparison.md#5-endpoints). Otherwise increase the larger parameter from $a$ to the given $b$, with $(B,\nu)$ fixed. At steps above $B$ the source is constant by the single-site bound from Pieri and the target can only increase by adjoining the pure initial-letter generator.

At the first step $a+1\le B$, put $x=B-a-1,\ g=2a+2-B-q$. Condition (A) gives $g\ge k\ge2$, so $s=x+q\le a-1$ and $\nu_{g+1}\le g$. Condition (B) gives $g\ge 2x+1$. When $g=1$, necessarily $x=0,\ B=a+1,\ q=a$, so the adjacent endpoint applies and later steps are above $B$. Otherwise $s\le a-1$, and either $\nu_{g+1}\le g$ or $\nu_{2x+2}\ge2x+2$, since $g+1\ge2x+2$. At each subsequent step through $B$, $x$ and $s$ decrease by one while $g$ increases by two. Both alternatives of (6) persist once true. Thus the first differences compare at every required step. Telescoping proves (A) and (B). $\square$
