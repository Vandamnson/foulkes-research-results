# Successive corrections at the Foulkes square

Research draft of 20 December 2026. The argument gives sufficient tests at two degrees for the ordinary conjecture at every gap. Whether the Foulkes spaces pass the tests remains open.

## 1. What a partial correction buys

Fix $a\ge 2$ and a complex letter space $V$. Write
$$
        W=S^a V,\qquad Y=S(W),\qquad X_n=S^a(S^n V)
$$
with $S$ denoting symmetric powers or the symmetric algebra. Multiply in corresponding slots of $X$. The map $\phi:Y\to X$ induced by $Y_1=W=X_1$ has kernel $I$, image $R$ and cokernel $D$ as a graded $Y$-module. Ordinary Foulkes asks whether $Y_b$ contains $X_b$ for every $b\ge a$. By semisimplicity this is equivalent to
$$
                   I_b\succeq D_b,                                  \tag{1}
$$
where the order compares every irreducible multiplicity for $\mathrm{GL}(V)$.

At the square the spaces $Y_a$ and $X_a$ coincide. Denote this space by $G$. With unitary tensor metrics one has
$$
        I_a=R_a^\perp=K,\qquad D_a\simeq K,\qquad W D_n=D_{n+1}
                                    \quad(n\ge a).                    \tag{2}
$$
We use the quotient metric and the displayed identification. The square map is the compression of transposition of the $a$ by $a$ array of tensor positions, hence self-adjoint. For generation, the dual of multiplication on $X$ transfers one letter from each of $a$ slots of degree $n+1$ to an empty slot. At each transfer the donor degree exceeds the receiving degree, so the raising operator is injective by the commutator identity. The product lands in the symmetric slots. Dualizing and taking the quotient gives (2). See the [transfer proof](../square-correction/Correction.md#2-why-one-multiplication-suffices) for details.

The [previous test](../square-correction/Correction.md#5-what-an-actual-counterexample-would-force) sought a family of maps from $G$ to $K$ respecting multiplication and giving enough independent images on $I_a$. Here we retain the products of even one successfully matched summand, then solve the equations again in a smaller quotient. A correction in this quotient may have no lift to the original target.

We prove two necessary conditions for a failure and give a model for the method.

* On some nonzero part $U$ of the square kernel, all allowed corrections must be strictly upper triangular in a common basis on each multiplicity space. At gap one they must vanish there. The dual equations must produce an idempotent with image exactly $U$.
* Allowing different copies on the two sides gives a second test. On some pair of isomorphic remainders the dual equations must produce every equivariant map between them. The same failing partition must supply all the target directions.
* In a separate model there can be arbitrarily many successive corrections. All equivariant module maps into the original target together miss all but the first group of generators.

## 2. Comparing one summand at a time

All maps and subspaces below are equivariant unless otherwise stated. Write $Y_d A$ for the image of multiplication on $Y_d\otimes A$ in the indicated module. Choose $L,H\subseteq K$ of the same representation type, viewed in $I_a,D_a$ respectively. Put
$$
         Q=K\ominus L,\qquad U=K\ominus H,\qquad
         D^U_{a+d}=D_{a+d}/Y_d H \quad(d\ge0).
$$
Here $\ominus$ means orthogonal complement inside the first space. We will sometimes identify a quotient with its orthogonal representatives. Let $J$ be the kernel of $W\otimes G\to Y_{a+1}$. For this pair solve for $B:G\to U$ subject to
$$
             B L=0,\qquad m_D(1\otimes B)J\subseteq W H.              \tag{3}
$$
The map $m_D$ multiplies $W\otimes D_a$ in $D$. Let $\mathcal B(Q,U)$ be the space of restrictions $B|_Q$ of these solutions. It is essential to allow $B$ to have arbitrary values on $R_a$ when solving (3).

**Theorem 1.** Start with $L=H=0$. If some solution of (3) is nonzero on $Q$, take any irreducible $q\subseteq Q$ on which it is nonzero. Adjoin $q$ to $L$ and $u=Bq$ to $H$. At every step, simultaneously for every $d\ge0$,
$$
                    Y_d L\succeq Y_d H .                             \tag{4}
$$
If $D^U_{a+1}=0$ at any step, (1) holds in every degree $b\ge a$. This includes the case $U=0$. Otherwise one can continue until $\mathcal B(Q,U)=0$. The number of additions is bounded by the sum of the irreducible multiplicities of $K$.

**Proof.** For any solution of (3) the prescription
$$
       p y \longmapsto p B(y)+Y_d H,
                 \qquad (p\in Y_d,\ y\in G)                            \tag{5}
$$
gives a map $Y_{a+d}/Y_d L\to D^U_{a+d}$. Indeed, in a product of basis letters of $W$ one can move between any two choices of the $a$ letters in $y$ by exchanging one letter at a time. Each change has value in $Y_{d-1} W H$ by (3). Thus the rule is well defined, and $B L=0$ gives descent. No generation assertion for relations on the ideal $Y L$ is needed.

The image of the increment $(Y_d L+Y_d q)/Y_d L$ in (5) is exactly $(Y_d H+Y_d u)/Y_d H$. Adding the corresponding multiplicity inequalities proves (4) by induction. If $D^U_{a+1}=0$, generation in (2) gives $D_{a+d}=Y_d H$ for $d\ge1$. Use $Y_d L\subseteq I_{a+d}$ and the equality at the square. Each addition removes one irreducible copy from the remainders, proving termination.

For tests independent of letter dimension one may work with the multilinear spaces on distinct labels in degrees $a$ and $a+1$. Evaluation by tensoring over the symmetric group is exact in characteristic zero, as in the [partition description](../square-correction/Correction.md#3-a-single-span-of-incidence-vectors). Equivalently use stable Schur multiplicity spaces. For a fixed failing degree one may take as many letters as there are boxes and keep the same two initial spaces of multiplicities.

## 3. A common flag for every correction

On one particular comparison, the same argument can be run in reverse. Suppose that (1) fails for $b=a+d$, $d\ge1$, and a partition $\lambda$ of $ab$. Denote the $\lambda$ multiplicity in $A$ by $[A]_\lambda$. For submodules $U,Q\subseteq K$ set
$$
 \begin{aligned}
   r(U)&=[D_{a+d}/Y_d(K\ominus U)]_\lambda,\\
   s(Q)&=[I_{a+d}/Y_d(K\ominus Q)]_\lambda .
 \end{aligned}                                                       \tag{6}
$$
We have $r(K)>s(K)$, and $r(0)=0$ by (2). The function $s$ counts even the ideal equations outside $Y_d K$.

**Theorem 2.** There is a nonzero $U\subseteq K$ with $r(U)>s(U)$ such that the matrices of $\mathcal B(U,U)$ on each multiplicity space are strictly upper triangular in a common orthonormal basis. More precisely let $t_\mu$ be the multiplicity of $\mathbf S_\lambda V$ in $Y_d\otimes\mathbf S_\mu V$, and $\delta=r(U)-s(U)$. On each present type $\mu$ every product of $\lfloor t_\mu/\delta\rfloor$ corrections vanishes. At gap one $\mathcal B(U,U)=0$.

There is also a pair, possibly different, $Q\simeq U\ne0$ with $r(U)>s(Q)$ and $\mathcal B(Q,U)=0$. Both assertions concern the same failing degree and partition.

**Proof.** First minimize the number of irreducible copies in $U$ subject to $r(U)>s(U)$. For a copy $q\subseteq U$ of type $\mu$ measure how much the two quotients lose when we remove it. Put
$$
       \rho(q)=r(U)-r(U\ominus q),\qquad
       \sigma(q)=s(U)-s(U\ominus q).
$$
Each loss is the multiplicity of an image of $Y_d\otimes q$ in its respective quotient. By minimality,
$$
          t_\mu\ge\rho(q)\ge\sigma(q)+\delta\ge\delta .
$$
If $B$ solves (3) for the equal pair and $u=Bq$ is nonzero, the surjection of increments in (5) gives the crucial decrease
$$
               \rho(u)\le\sigma(q)\le\rho(q)-\delta .
$$
This holds even when a different correction acts at each step.

On the $\mu$ multiplicity space, let $V_i$ be the span of the lines for which $\rho(q)\le i$. The span is important since those lines need not form a subspace. Set $V_i=0$ for $i<0$. Then $V_{\delta-1}=0$, $V_{t_\mu}$ is the full space and every allowed matrix sends $V_i$ into $V_{i-\delta}$. An orthonormal basis adapted to this filtration proves the assertion, including the product bound. At $d=1$ the Pieri rule gives $t_\mu\le1$.

Now minimize the common number of copies over all pairs $Q\simeq U$ satisfying $r(U)>s(Q)$. If $B$ were nonzero on an irreducible $q\subseteq Q$, the increment surjection with $u=Bq$ gives $r(U\ominus u)>s(Q\ominus q)$. The smaller pair is still isomorphic, a contradiction.

**A finite recursion with equal remainders.** The flag condition can be used without first selecting a failing partition. On each type start from its entire multiplicity space and replace the current space by the span of its images under all the matrices. These spaces decrease. If any stabilizes at a nonzero space, the common strict triangular form is impossible. If they all reach zero, bases adapted to the chains give such a form.

When strict triangular form is impossible, there is a word $B_k\cdots B_1$ on some type with a nonzero eigenvalue. Here is a short proof. Otherwise every nonempty word has trace zero. Their linear span is an algebra in which all powers of each element have trace zero, so every element is nilpotent by the power sum identities. Such an algebra has a nonzero vector killed by every element on the space in question. Indeed take a smallest nonzero invariant subspace $A$. For $v\ne0$ in $A$ the images of $v$ under the algebra form an invariant subspace excluding $v$, hence zero. Induction on the quotient gives a common strict triangular form, a contradiction. On a space of dimension $m$ it suffices to search the spans of words through length $m^2$ for nonzero trace, since stabilization under multiplication by generators gives the whole span.

Start with an eigenline $q_1$ for a nonzero eigenvalue of such a word. Its successive images give a cycle $B_i q_i=q_{i+1}$ with $q_{k+1}=q_1$. The increment inequalities $\rho(q_{i+1})\le\sigma(q_i)$ require no minimality. Summing gives, simultaneously for every $d,\lambda$,
$$
  r(U)-s(U)\ \le\ \frac1k\sum_{i=1}^k
            \big(r(U\ominus q_i)-s(U\ominus q_i)\big).
$$
Start at $K$ and continue on each of these smaller equal remainders. A node with $D^U_{a+1}=0$ has nonpositive difference for every $d\ge1$. If all branches end this way, (1) holds in every degree. A nonzero eigenvalue of one solution gives just one child. Finding a common strict triangular form leaves this recursion inconclusive at that node. Theorem 1 may still give progress with unequal remainders.

**Why products matter.** For the matrix units on three coordinates take $A=E_{12}+E_{23}$ and $B=E_{21}-E_{32}$. Direct multiplication gives $(xA+yB)^3=0$ for all scalars. But $AB$ has diagonal $(1,-1,0)$ and no off-diagonal entries. The first coordinate line goes by $B$ to the second and returns by $A$. Thus testing individual eigenvalues could miss a cycle even in three dimensions. This is a matrix example.

## 4. What must occur on distinct labels

We give an exact way to check the residual equations. Use the permutation space $P_{r,s}$ on partitions of $rs$ labels into $r$ blocks of size $s$, with orthonormal basis. Let
$$
       M=P_{a,a},\qquad Z=P_{a+1,a},\qquad N=P_{a,a+1}.
$$
Let $C:M\to M$ and $C_+:Z\to N$ sum over partitions meeting each input block in one label per output block. On distinct labels $K=\ker C$ and $D_{a+1}$ identifies with $\ker C_+^*$.

Take a partition $z_0$ in $Z$ with a marked block $P$ and write $e$ for the remaining square partition. Let $\Gamma$ stabilize $z_0$, $\Gamma_0$ stabilize the marked pair and $\Pi$ average over $\Gamma$. For every $a$-subset $A$ let $E_A$ adjoin its labels bijectively to the blocks of a square partition on the complement, summing over all bijections. Denote by $U_A$ the transport of $U$ to the complement. Define
$$
 \begin{aligned}
    N(U)&=\{f\in\ker C_+^*: E_A^* f\in U_A\ \text{for all } A\},\\
    \mathcal F(U)&=N(U)^{\Gamma_0}\cap\ker\Pi,\qquad
                   T_f e=E_P^* f\quad(f\in\mathcal F(U)),\\
    \mathcal O(U)&=\{T_f:f\in\mathcal F(U),\ T_f C=0\}.
 \end{aligned}                                                       \tag{7}
$$
Equivariance uniquely extends $T_f$ to $M$ since $E_P^* f$ is fixed by the stabilizer of $e$. Its range is in $U$. Each member of $\mathcal O(U)$ kills $R_a=\operatorname{im}C$, so we may view it as a map $K\to U$.

**Theorem 3.** With Hilbert–Schmidt pairing on equivariant maps,
$$
     \mathcal B(Q,U)^\perp
                  =\{T|_Q:T\in\mathcal O(U)\}
                       \quad\text{in }\operatorname{Hom}(Q,U).       \tag{8}
$$
Consequently an ordinary failure forces both of the following conditions, possibly with different $U$.

* For some $U\ne0$ the space $\mathcal O(U)$ contains an idempotent with image $U$. In fact, for every type of multiplicity $m>0$ in $U$, the restrictions to $U$ include all lower triangular matrices in a suitable orthonormal basis, supported on that type alone. This gives at least $m(m+1)/2$ independent matrices. At gap one all matrices occur.
* For some $Q\simeq U\ne0$, the restrictions to $Q$ give every equivariant map $Q\to U$. Thus $\dim\mathcal O(U)\ge\sum_\mu m_\mu^2$ for the multiplicities of this $U$.

**Proof.** In distinct labels, multiplication by a marked block is a fixed nonzero scalar times $E_A$ before quotienting. The identity $E_A C=C_+\,\iota_A$ follows by adjoining $A$ as a whole block via $\iota_A$ and enumerating transversal partners. Hence $E_A^* f\in K_A$ for $f\in\ker C_+^*$. Orthogonality to every product with $H$ is precisely $E_A^* f\in U_A$ for all $A$. So $N(U)$ represents the quotient $D^U_{a+1}$. Testing only the one distinguished subset in its definition could retain extra vectors.

Before restriction to $Q$, work on maps $B:M\to U$ vanishing on $L$. Equation (3) says that the projection of $E_P B e$ to $N(U)$ is fixed by $\Gamma$. Indeed polynomial multiplication forgets the mark, and differences of markings generate its kernel. Since $N(U)$ is invariant under all permutations, we may test against $\mathcal F(U)$. For such $f$,
$$
       \langle B,T_f\rangle_{\mathrm{HS}}
              =(\dim M)\langle E_P B e,f\rangle .
$$
Each summand in the trace is identical by transitivity. Thus on the columns $R_a\oplus Q$ the annihilator consists of the restrictions of the $T_f$. The annihilator after keeping only columns $Q$ is found by extending a candidate by zero on $R_a$. This requires $T_f C=0$, proving (8). No condition on the discarded columns $L$ is imposed on $T_f$.

On the equal pair in Theorem 2 the strictly upper triangular matrices are orthogonal to all lower triangular matrices. One can extend the latter by zero on any other types. In particular the identity of $U$ belongs to the annihilator. Any lift of that identity supplied by (8) has range in $U$ and is the identity there, giving the idempotent. It can be oblique on $K$. The second conclusion follows directly from (8) and Theorem 2.

The new condition concerns the support of **all** the extractions of the function. The earlier orthogonal projection condition still holds by Proposition 5 below. Its projector need not equal the idempotent obtained here.

## 5. The same later partition must supply the obstruction

The criteria above use only two degrees. We record additional constraints on how they could arise from a particular failure. Use a pair realizing the second minimum of Theorem 2. At gap one we can also use the minimal equal pair, as shown below. Put $\delta=r(U)-s(Q)>0$ and fix $L=K\ominus Q$, $H=K\ominus U$. Use unitary decompositions and denote a multiplicity space by $A[\lambda]$. Write
$$
   T_\mu=(Y_d\otimes\mathbf S_\mu V)[\lambda],\qquad
   (Y_d\otimes K)[\lambda]=\bigoplus_\mu T_\mu\otimes K[\mu].
$$
The adjoint of multiplication into $D_{a+d}$ embeds $D^U_{a+d}[\lambda]$ as a subspace $F$ of $(Y_d\otimes U)[\lambda]$. Indeed the quotient representatives kill $Y_d H$. Denote the kernel of multiplication on $(Y_d\otimes K)[\lambda]$ into $I_{a+d}[\lambda]$ by $Z_d$.

Choose a common type $\mu$ in the remainders and unit vectors $u\in U[\mu]$, $q\in Q[\mu]$. Also use $u,q$ for the copies they select. Define two subspaces of $T_\mu$.
$$
 \begin{aligned}
       A_u&=(1\otimes u^*)F,\\
       N_q&=\{t\in T_\mu:t\otimes q+z_L\in Z_d
                                 \text{ for some } z_L\in(Y_d\otimes L)[\lambda]\}.
 \end{aligned}                                                       \tag{9}
$$
In the first line project to type $\mu$ before contracting. The second line permits relations with arbitrary discarded columns.

**Theorem 4.** For every such $\mu,u,q$,
$$
             \dim(A_u\cap N_q)\ \ge\ \delta .                        \tag{10}
$$
In particular the coefficient vectors of $F$ span the entire remaining multiplicity space $U[\mu]$ on each type. At $d=1$ one has $\delta=1$, every remaining type reaches $\lambda$ by a horizontal strip of $a$ boxes, and
$$
        [(W U+W H)/W H]_\lambda=r(U),\qquad
               (W K)[\lambda]=(W L)[\lambda]\ \text{in } I_{a+1}.    \tag{11}
$$
On this adjacent multiplicity the projection of $F$ to each remaining $U[\mu]$ is onto, after identifying $T_\mu$ with a line.

**Proof.** The kernel of projection along $u$ in $F$ represents the quotient after adding $u$ to $H$. Thus $\dim A_u=r(U)-r(U\ominus u)$. Multiplying $t\otimes q$ modulo $Y_d L$ has kernel $N_q$ and rank $s(Q)-s(Q\ominus q)$. Minimality of the pair gives
$$
     \dim A_u-\operatorname{codim}N_q
       =\delta-r(U\ominus u)+s(Q\ominus q)\ \ge\ \delta ,
$$
which proves (10). A vector orthogonal to the entire coefficient span would give $A_u=0$. At $d=1$ the Pieri rule gives $\dim T_\mu\le1$ with equality precisely for a horizontal strip. Therefore $A_u=N_q=T_\mu$ and $\delta=1$. Varying $q$ gives the equality of product images. Generation gives the assertion on the target. For the minimal equal pair at gap one the proof of Theorem 2 already gives $\rho(u)=1$ and $\sigma(q)=0$ for all $u,q$ of a common type, proving the same statements.

**Realizing the maps in (8).** The surjectivity in the second part of Theorem 3 has a direct explanation at the failing partition. For $x\in F$ and $z\in Z_d$ use the functional
$$
              B\mapsto \langle x,(1\otimes B)z\rangle            \tag{12}
$$
on equivariant maps $G\to U$, taking inner products linear in the second argument. This vanishes on every solution of the exchange equation modulo $W H$, even without requiring $B L=0$. Indeed (5) before descent factors through multiplication on $Y_d\otimes G$. Its representing operator lies in $\mathcal O(U)$ by the argument for (8) before dropping any columns, since (12) only uses columns of $K$. Here and below, multiplicity pairing is converted to the trace on the labeled square by dividing each representing block by the dimension of the corresponding symmetric group irreducible.

Fix $q$ and vary $u$. Pick a unit $t\in A_u\cap N_q$ and choose $x,z$ realizing $t$ in (9). On columns $Q$ the representing operator of (12) has only one column $v q^*$ on type $\mu$, up to the positive trace factor. Indeed the $Q$ part of $z$ is $t\otimes q$, and $v=(t^*\otimes1)x_\mu$ satisfies $u^*v=1$. As $u$ varies these $v$ span $U[\mu]$, since no nonzero vector can be orthogonal to all of them. Letting $q$ run through a basis gives every map. At $d=1$ the function in (7) may be taken in the single next-degree isotypic component $\lambda$. To see this, test the exchange equation only after projecting the target to that component. The same trace proof applies with $N(U)$ replaced by its $\lambda$ component. Formula (12) still vanishes on that solution space since $z$ lies in the $\lambda$ component of the exchange kernel.

## 6. A projection from two vectors

There is a second way to retain the failing partition. Use $Q=U=K$ here, with no minimization. Let $F$ again denote the full adjoint image for $\lambda$. Choose any orthonormal basis of each $T_\mu$ and order all the resulting copies $H_i=K[\mu_i]$ in the direct sum $(Y_d\otimes K)[\lambda]$. Put
$$
     F_i=\operatorname{pr}_i\left(F\cap\bigoplus_{j\le i}H_j\right),
     \qquad
     Z_i=\operatorname{pr}_i\left(Z_d\cap\bigoplus_{j\ge i}H_j\right).
$$

**Proposition 5.** For every such order and choice of bases,
$$
          \sum_i\dim(F_i\cap Z_i)\ \ge\
             [D_{a+d}]_\lambda-[Y_d K]_\lambda .                     \tag{13}
$$
For each $i$ all matrices $v w^*$ with $v\in F_i$, $w\in Z_i$, extended by zero on the other types, occur in $\mathcal O(K)$ on the $\mu_i$ multiplicity space. Under failure of (1) there is a unit vector $v=w$ at some $i$. Its orthogonal projection is obtained from just one pair $x,z$ in (12).

**Proof.** Summing the projected dimensions gives $\dim F$ and $\dim Z_d$ by the successive kernels of the projections. Subtract the ambient dimension and use rank-nullity for the product on $Y_d\otimes K$. This proves (13). Lift $v$ and $w$ to $x$ and $z$ with the prescribed supports. In (12) the operator $1\otimes B|_K$ acts separately in every coordinate $H_j$. Only coordinate $i$ can contribute. The representing matrix there is $v w^*$ up to the trace factor, which can be removed by rescaling. Under failure the right hand side of (13) is positive.

In particular at gap one the two vectors can have a common nonzero projection on exactly one intermediate partition and agree there. All their other intermediate supports are disjoint. For larger gaps this conclusion is on individual coordinates of the $T_\mu$, which may repeat the same intermediate partition.

**Sharpness of the common flag bound in linear algebra.** Take one multiplicity space $\mathbb C^m$ and a coefficient space with rows $1,\ldots,m$, each repeated $c\ge1$ times. Let $F$ consist of entries in row $j$ and column $i$ with $j\le i$. Let the product on the other side retain exactly the entries $j<i$. Add $(m-1)c$ independent equations outside its image to the space counted by $s$. These data model (6) at a single multiplicity.

At the full space the excess is $c$. Removing a subspace $H$ on both sides decreases the difference by $c\dim H$. Indeed for each row $j$ the two losses per repetition are the dimensions of the projections of $H$ to columns $i\ge j$ and $i>j$, respectively. Their differences telescope. Thus the full space is minimal among equal pairs with positive excess.

The condition that $1\otimes B$ send the kernel of this product into $F^\perp$ gives exactly the strictly upper triangular matrices. An entry from column $i$ to column $k$ is forbidden precisely when some row satisfies $i\le j\le k$. A product of $m-1$ such matrices can be nonzero for $m\ge2$, and all products of length $m$ vanish. Here $t_\mu/\delta=mc/c=m$. This sharpness assertion concerns the linear algebra of the bound.

## 7. A model requiring many successive corrections

Here is a test of the difference between solving repeatedly and taking every map into the initial target. It uses a finite sign group and a polynomial ring. It makes no claim about which behavior occurs in the actual Foulkes modules.

Fix $s\ge4$, $r\ge2$, $n=2s-1$. Use $r$ groups of $n$ variables $x_{ji}$ and set $Y=S(W)$ on these variables. For $S\subseteq\{1,\ldots,n\}$ write $x_{j,S}=\prod_{i\in S} x_{ji}$. Take $I$ generated by all $x_{j,S}$ with $|S|=s$. Let $D$ begin in degree $s$ on corresponding generators $e_{j,S}$. Write $T_0=\{1,\ldots,s+1\}$. In $W^\vee\otimes D_s^\vee$ put
$$
   P_{j,T}=\sum_{i\in T}x_{ji}^\vee\otimes e_{j,T\setminus\{i\}}^\vee
         \quad (|T|=s+1),\qquad
   A_j=x_{j1}^\vee\otimes e_{j,T_0\setminus\{1\}}^\vee .
$$
Let $\mathcal P$ be spanned by the $P_{j,T}$ with the following replacements, one in each group except the last.
$$
                   P_{j,T_0}\mapsto P_{j,T_0}+A_{j+1}
                                \qquad(1\le j<r).                    \tag{14}
$$
Impose just the linear relations annihilated by $\mathcal P$ on the free module generated by $D_s$. Thus $D_{s+1}^\vee=\mathcal P$.

Use the subgroup of independent sign changes for which the products of signs on $T_0$ in all groups agree. Give $e_{j,S}$ the character of $x_{j,S}$. This preserves (14). Two monomial characters are equal exactly when their parity sets differ by a sum modulo two of pairs of entire $T_0$ sets from different groups. Indeed the annihilator of the sign subgroup over the field of two elements is the span of its defining equations. A nonempty such sum has size at least $2s+2$. Therefore the generators have distinct characters, and no other monomial of degree $s$ has one of these characters.

**Proposition 6.** In this model $I D=0$, so $X=Y/I\oplus D$ with square-zero ideal $D$ has the indicated kernel and cokernel for the map from $Y$. The initial pieces $Y_s$ and $X_s$ are isomorphic. Every nonzero matrix in $\mathcal P$ has rank at least $s+1$, and $D_{2s-1}\ne0$. Nevertheless all equivariant graded module maps $I\to D$ together reach only the generators of group one in degree $s$. Solving (3) again after each group succeeds in every degree. Taking all available images together at each round requires exactly $r$ rounds.

**Proof of the multiplication assertions.** For a nonzero combination of the displayed generators of $\mathcal P$, use the first group $j$ with a nonzero coefficient. In its diagonal block there is no contribution from a preceding group. Choose a set $T$ with nonzero coefficient and restrict rows to $i\in T$ and columns to $T\setminus\{i\}$ in that block. The resulting matrix is diagonal with that coefficient, proving the rank bound.

For $d\ge2$ the dual of $D_{s+d}$ consists of tensors in $S^d W^\vee\otimes D_s^\vee$ whose every contraction by $d-1$ letters lies in $\mathcal P$. This is the dual statement of imposing only the given linear relations. Each free index of a nonzero entry must belong to the group of its generator, by symmetry and the support of $\mathcal P$. Contract by a nonempty list of basis letters. A nonzero contraction down to one free letter therefore lies in a single group.

The part of $\mathcal P$ supported in just group $j$ is the span of the original $P_{j,T}$, omitting $T_0$ if $j<r$. Indeed $A_k$ is independent of the span of the full sums in its group, since it is a single term of a sum on disjoint coordinates. No term from a different group can cancel the extra term in (14) while removing that different group.

Thus, in a single group, one may interchange any free index with any of the $s$ indices of the generator while preserving the entry. A repeated index forces zero, since a repetition can be moved into a free index and the generator. The surviving entries are constant on each set of $s+d$ distinct indices. In a group $j<r$ they vanish if that set contains $T_0$, by choosing the $s+1$ remaining indices after contraction to be $T_0$. Conversely the sum of all entries for each allowed set satisfies all contractions. Hence
$$
    \dim D_{s+d}=r\binom{n}{s+d}-(r-1)\binom{n-s-1}{d-1}
                       \qquad(d\ge2),                               \tag{15}
$$
with impossible binomial coefficients zero. The last group survives through degree $2s-1$, and $D_{2s}=0$. Since both $I$ and $D$ start in degree $s$, generation gives $I D=0$. The assertion at the square follows by matching the generators.

**Proof of the assertion about maps.** An equivariant map on $I_s$ is diagonal, say $x_{j,S}\mapsto c_{j,S}e_{j,S}$. The same holds for maps from $Y_s$ with all other monomials sent to zero. In the ideal the products
$$
                       x_{ji} x_{j,T\setminus\{i\}}\quad(i\in T)
$$
are equal. Pairing their images with the generator indexed by $(j,T)$ in (14) or the unchanged list forces all corresponding $c_{j,T\setminus\{i\}}$ to agree. Replacing one element at a time connects all $s$-subsets, so there is one constant $c_j$ per group. Pairing the same equality for $(j+1,T_0)$ with (14) compares $c_{j+1}$ to zero. This kills every constant except $c_1$.

Conversely the projection onto the generators of group one extends from $Y_s$ by (5). On a degree $s+1$ monomial the only nonzero products in that projection are supported on squarefree sets in group one. On those sets every choice of distinguished letter gives the same value. This proves exchange. Quotient by the products of the first group. On the dual side one keeps precisely the vectors with zero columns in that group. Independence of the original sums there removes its entire list including its term in (14). The remaining list is exactly the construction on groups two through $r$.

Iterating, each next projection kills the earlier polynomial generators and satisfies (3) in the current quotient. All available images together give exactly that next group. This proves the assertion by the increment argument of Theorem 1, which also applies to an entire group mapped isomorphically. The example separates successive corrections even from the family of all equivariant maps defined just on the ideal.

## 8. What remains

For the actual Foulkes modules one possible target is now to find, for each nonzero $U$, a product of exchange solutions modulo $W(K\ominus U)$ with a nonzero eigenvalue on $U$. Another is to exclude the full space of restrictions in Theorem 3 using the common support in (7). The model explains why a failure to find a single correction at the initial square would leave room for both approaches. The unrestricted ordinary comparison is unresolved.

The [quotient calculation](quotients.py), [opposite filtrations](flags.py) and [module calculation](chain.py) check the linear algebra and the separating example. The [review record](REVIEW.md) gives their scope.
