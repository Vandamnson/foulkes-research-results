# A filtration for averaged Foulkes transfers

Research draft of 20 December 2026. The results await independent review. The unrestricted ordinary conjecture remains open.

## 1. The rank problem

Fix $2\le a<b$ and a complex vector space $V$ with an ordered basis starting with $x,y$. Write $S^d=\operatorname{Sym}^d$ and
$$
      W=S^aV,\qquad X_n=S^a(S^nV),\qquad Y_n=S^nW .
$$
Ordinary Foulkes asks for a $\mathrm{GL}(V)$-equivariant injection $X_b\to Y_b$. We study one family of maps at every degree and every height. The idea is to keep the contributions from different intermediate partitions separate until we can prove that their ranks add.

Regard $X$ as the ring of symmetric polynomials in $a$ vector slots, graded by the common degree in each slot. Its degree one is $W$. The polynomial ring $Y$ maps to $X$ by the algebra homomorphism $\phi$ extending this identification. For $A=X,Y$ let $m_A:W\otimes A_{b-1}\to A_b$ denote multiplication. Use the unitary tensor inner products. For an equivariant $B:X_{b-1}\to Y_{b-1}$ set
$$
           L_B=m_Y(1\otimes B)m_X^* .                              \tag{1}
$$
The adjoint $m_X^*$ takes one letter from each slot and symmetrizes the extracted letters. Thus $L_B$ ends with full averaging. The earlier [Pieri rank test](../pieri-cuts/Pieri.md) gives the exact optimal rank by minimizing over subsets of intermediate partitions. Here we construct a lower bound with one ordered list and study its successive differences by multiplication in the two rings.

**Summary of the results.** Section 2 constructs a simultaneous rank bound. Section 3 computes its first two terms exactly. Section 4 bounds every later term using relations at lower degrees. A nonzero correction in that statement is necessary already on two letters. Section 5 applies the construction to the canonical kernel and gives the exact cost of one possible failure of divisibility. Section 6 gives a specialization compatible with the canonical map for gaps of any size.

For a polynomial representation $M$, write $M[\lambda]$ for its highest vectors of weight $\lambda$, killed by all $E_{i,i+1}$ in the letter action. Write $r_A(n,\lambda)=\dim A_n[\lambda]$. Partitions are padded with zeros to $h=\dim V$. Use zero for nonexistent representations, negative grades and illegal partitions. All ranks below are on highest vector spaces.

## 2. One order on the multipliers

List the degree-$a$ monomials $e_i$ of $W$ in decreasing lexicographic order of their exponent vectors $\gamma_i$, starting at $i=1$. Any order putting every raised monomial earlier works. Write $F_i$ for the span of the first $i$, with $F_0=0$. It is preserved by the upper triangular group. In any graded equivariant $Y$-module $A$ define
$$
\begin{aligned}
 T_i^A(n,\lambda)&=m_A\big((F_i\otimes A_{n-1})[\lambda]\big),\\
 t_i^A(n,\lambda)&=\dim T_i^A(n,\lambda)-\dim T_{i-1}^A(n,\lambda).
\end{aligned}                                                        \tag{2}
$$
Here highest vectors are taken **before** multiplication. We do not assume that every highest vector in the product ideal has a highest preimage in this smaller tensor space.

**Theorem 1.** A single choice of $B$ in (1) gives, simultaneously for all $\lambda\vdash ab$,
$$
        \operatorname{rank} L_B[\lambda]\ \ge\
               \sum_i\min\{t_i^X(b,\lambda),t_i^Y(b,\lambda)\}.       \tag{3}
$$
In particular it suffices that $t_i^X\le t_i^Y$ for all $i,\lambda$. One can use different orders at different $\lambda$.

**Proof.** Set $\mu=\lambda-\gamma_i$. Call $i$ legal when $\mu$ is a partition and $\lambda_j\ge\mu_j\ge\lambda_{j+1}$ for each $j$, with $\lambda_{h+1}=0$. Then $\lambda/\mu$ is a horizontal strip of size $a$.

In a highest tensor with last nonzero monomial $e_i$, the coefficient of $e_i$ is highest of weight $\mu$. In a single irreducible summand of the second factor this forces its highest weight to be $\mu$. Conversely, by Pieri, every such summand has a unique highest line of weight $\lambda$ in its tensor product with $W$ if $i$ is legal. The preceding argument forces that line to end at $e_i$. Thus the coefficient map onto $A_{n-1}[\mu]$ is surjective for a legal step, and an illegal step adds nothing. Equivalently the filtered tensor space is the direct sum of the Pieri contributions encountered so far.

Choose a common isometric Pieri identification on each side. Write $Z_i^A$ for multiplication on this summand. Equation (1) becomes
$$
                  \sum_{i\ \mathrm{legal}} Z_i^Y B_\mu (Z_i^X)^* .    \tag{4}
$$
At each step choose $\min(t_i^X,t_i^Y)$ columns on each side independent modulo all earlier images. The chosen columns on each side are independent together. Pair their preimages by a sum of rank-one matrices $B_\mu$ so that (4) is the output column matrix times the adjoint of the input column matrix. This has the claimed rank. The different legal steps at fixed $\lambda$ have different $\mu$. Across different $\lambda$ the parameters can be shared because a finite product of nonzero minor polynomials is nonzero.

Finally $m_X^*$ is injective. Up to a nonzero factor it is the product of the transfers $u\cdot\partial_{v_j}$ from the $a$ slots $v_j$ to an empty receiver $u$. With factorial monomial norms, the squared norm after a transfer minus that after its adjoint is $(\deg_{v_j}-\deg_u)$ times the original squared norm, by the commutator. Each fresh donor has degree $b$ and the receiver has degree at most $a-1$. The result is symmetric in the residual donors. Thus $\sum_i t_i^X(b,\lambda)=r_X(b,\lambda)$, proving the sufficient condition. The same surjectivity of $m_X$ holds for $b=a$.

## 3. Two exact contributions

Set $\alpha=(a,0,\ldots)$ and $\beta=(a-1,1,0,\ldots)$. For $A=X,Y$ put
$$
        d_A(n,\xi)=r_A(n,\xi)-r_A(n-1,\xi-\alpha).
$$
We always evaluate $d_A$ at a partition. Both algebras are domains, so $d_A$ is nonnegative.

**Theorem 2.** For $A=X,Y$ and $n\ge2$ the first two terms in (2) are
$$
\begin{aligned}
       t_1^A(n,\lambda)&=r_A(n-1,\lambda-\alpha),\\
       t_2^A(n,\lambda)&=d_A(n-1,\lambda-\beta)
                      \quad\text{if step 2 is legal}.
\end{aligned}\tag{5}
$$
Step 2 is legal exactly when $\lambda_1-\lambda_2\ge a-1$ and $\lambda_2>\lambda_3$, using zero for an absent third row. Otherwise the second term is zero.

**Proof.** Write $u=x^a$ and $v=x^{a-1}y$ in $W$. The first step multiplies by $u$. At the second let $p$ be highest of weight $\mu=\lambda-\beta$, and put $s=\mu_1-\mu_2\ge1$. A highest lift is
$$
                v\otimes p-s^{-1}u\otimes E_{21}p .                 \tag{6}
$$
Indeed $E_{12}v=u$, $E_{12}E_{21}p=sp$, and the other simple raises commute with $E_{21}$ and kill $u,v,p$. Its product modulo $uA$ is $vp$.

In $Y$, $u,v$ are distinct polynomial generators. In $X$ they are
$$
        \prod_{j=1}^a x_j,\qquad
                  \frac1a\sum_{j=1}^a y_j\prod_{\ell\ne j}x_\ell .
$$
They are relatively prime in the full polynomial ring of the slots. Division by the first product, whenever possible, leaves a symmetric polynomial of the required common degree. Thus $u$ divides $vp$ exactly when it divides $p$ in either algebra. Moreover, dividing a highest multiple of $u$ by $u$ leaves a highest vector, since $u$ is highest and is a nonzero divisor. This applies to the product of (6) as well as to $p$. The kernel modulo the first image is exactly $u A_{n-2}[\mu-\alpha]$. This proves (5), including the boundary where the first image is zero.

For example take $a=4$, $b=5$ and $\lambda=(12,6,2)$. The first step contributes two independent columns on each side and the second contributes one on each. They already account for all three input copies. At $(11,6,3)$ the first two contributions are one and zero on each side. The third monomial $x^3z$ contributes one input and two output columns. We give the full computations in the accompanying checks.

## 4. A bound at every step

Fix a legal step $i$ and abbreviate $F=F_{i-1}$, $g=\gamma_i$, $\mu=\lambda-g$. The following preceding-degree number is central to the calculation.
$$
      q_i^A=r_A(b-1,\mu)-\dim T_{i-1}^A(b-1,\mu).                     \tag{7}
$$
The first two steps have $t_i^A(b,\lambda)=q_i^A$ by (5). We give one-sided estimates for all the others.

Write $\mathfrak n$ for the strictly upper triangular Lie algebra, and $h^j_\xi(M)$ for the dimension of the weight-$\xi$ part of its cohomology $H^j(\mathfrak n,M)$. In particular $h^0_\xi$ counts highest vectors. Define
$$
\begin{aligned}
   E_i^X &= h^1_\lambda\big(\bigwedge^2 F\otimes X_{b-2}\big),\\
   E_i^Y &= \sum_{r\ge2}h^{r-1}_\mu
                      \big(\bigwedge^r F\otimes Y_{b-1-r}\big).
\end{aligned}                                                        \tag{8}
$$
Negative grades are zero. These numbers admit upper bounds using only multiplicities at smaller degrees.

**Theorem 3.** At every legal step,
$$
      t_i^X(b,\lambda)\le q_i^X+E_i^X,\qquad
      t_i^Y(b,\lambda)\ge q_i^Y-E_i^Y .                              \tag{9}
$$
Consequently a single map (1) has nullity on each $\lambda$ at most
$$
       \sum_{i\ \mathrm{legal}}
                  \max\{0,q_i^X-q_i^Y+E_i^X+E_i^Y\}.                 \tag{10}
$$
In (9) either bound may also be combined with $0\le t_i^A\le r_A(b-1,\mu)$. A positive bound in (10) does not establish a rank loss.

**Proof.** For either algebra put $P=A_{b-1}[\mu]$, $D=T_{i-1}^A(b-1,\mu)\subset P$. Let $R\subset P$ consist of the coefficients of $e_i$ in highest tensors of weight $\lambda$ in $F_i\otimes A_{b-1}$ whose product is zero. By Section 2,
$$
 t_i^A=\dim P-\dim R,\qquad
 t_i^A-q_i^A=\dim D/(D\cap R)-\dim R/(D\cap R).                       \tag{11}
$$
For the first equality, a product in the earlier image can be brought to zero by subtracting an earlier highest tensor.

To bound the first quotient use the exact sequence of upper triangular modules
$$
 0\longrightarrow\bigwedge^2 F
 \longrightarrow\bigwedge^2 F_i
 \longrightarrow\mathbb C_g\otimes F\longrightarrow0 ,              \tag{12}
$$
where $e_i\wedge f$ maps to $\bar e_i\otimes f$ and $\mathbb C_g$ is the weight line. Tensor with $A_{b-2}$. A highest tensor in $F\otimes A_{b-2}$ of weight $\mu$ gives an element of the last term of weight $\lambda$. The codimension of those that lift as highest tensors is at most $h^1_\lambda(\bigwedge^2F\otimes A_{b-2})$ by the cohomology sequence. Apply the Koszul differential
$$
            (v_1\wedge v_2)\otimes f
               \longmapsto v_1\otimes v_2f-v_2\otimes v_1f .
$$
Its product vanishes by commutativity. The coefficient of $e_i$ is the product of the tensor we lifted. Such products lie in $D\cap R$. This proves the upper bound for $X$ and works for any graded $Y$-module.

For the second quotient take $A=Y$. If $p\in R$, then $e_i p$ belongs to the ideal generated by $F$. As $Y$ is a polynomial ring, $e_i$ is a nonzero divisor modulo this ideal. Thus $p$ lies in the ideal itself. It need not yet have a highest preimage. Put
$$
      J=\ker\big(F\otimes Y_{b-2}\longrightarrow Y_{b-1}\big).
$$
The codimension of $D$ in the highest vectors of weight $\mu$ in the image is at most $h^1_\mu(J)$. Resolve $J$ by the Koszul complex on the independent variables of $F$, starting with $\bigwedge^2 F\otimes Y_{b-3}\to J$. Successive cohomology sequences give $h^1_\mu(J)\le E_i^Y$. This bounds the second quotient in (11) and proves (9). Subtract (3) from the dimension of the input to get (10).

**Computing upper bounds.** Filter $\bigwedge^r F$ by weight lines, using the order on wedge monomials induced by the upper triangular flag. For every set $J$ of $r$ preceding indices, put $\eta=\xi-\sum_{j\in J}\gamma_j$ and $\rho=(h-1,\ldots,0)$. Discard the term if $\eta+\rho$ has a repeated entry. Otherwise sort it in decreasing order, obtaining $\sigma+\rho$. If the sorting permutation has length $k$, add $r_A(n,\sigma)$ to the bound for
$$
                  h^k_\xi\big(\bigwedge^r F\otimes A_n\big).
$$
This is the full flag case of [Kostant's theorem in Kapranov and Pimenov, Theorem 1.3.6](https://arxiv.org/pdf/1504.00339#page=13), applied to each line tensored with $A_n$. The cohomology sequences give an upper bound after summation. One must allow cancellation along the filtration.

**A direct way to remove one relation.** Suppose $i>1$ and $\lambda-\alpha$ is a partition with $(\lambda-\alpha)/(\mu-\alpha)$ a legal horizontal strip. Then
$$
                     t_i^A(b,\lambda)\le d_A(b-1,\mu)               \tag{13}
$$
for $A=X,Y$. Indeed lift a highest vector of weight $\mu-\alpha$ at grade $b-2$ by the same Pieri step with final weight $\lambda-\alpha$. Wedge its $W$ factor with $u$ and apply the differential in (12). Up to sign the last coefficient is the original vector multiplied by $u$. This puts a space of dimension $r_A(b-2,\mu-\alpha)$ in $R$.

**Why the condition matters.** Take two letters, $a=4,b=6,\lambda=(12,12)$. The only legal step is $g=(0,4)$, with $\mu=(12,8)$. On either side $r_A(6,\lambda)=r_A(5,\mu)=2$ and $r_A(4,(8,8))=1$. The sole step therefore contributes two, exceeding the proposed right side of (13) by one if its hypothesis is dropped. Here $\lambda-\alpha=(8,12)$ is illegal. In fact $q_i^X=0$ because the earlier steps already span the predecessor space. Thus even $t_i^X\le q_i^X$ would be false. The ordinary dimensions coincide in this example.

### 4.1. Why the two rings enter differently

Already with three letters $x,y,z$, take the first three multipliers in the order $x^a,x^{a-1}y,x^{a-2}y^2$, placing binary monomials first. In $X$ ignore nonzero scalar factors and write
$$
\begin{aligned}
       u&=\prod_j x_j,\qquad
       v=\sum_i y_i\prod_{j\ne i}x_j,\qquad
       f=\sum_i z_i\prod_{j\ne i}x_j,\\
       w&=\sum_{i<j} y_i y_j\prod_{\ell\ne i,j}x_\ell .
\end{aligned}
$$
Then $f^2\notin (u,v)$ but $w f^2\in (u,v)$. For the first assertion set $x_1=y_1=0$ and take $z_1$ and the other $x_j$ nonzero. For the second set
$$
       G=\sum_i z_i^2 \Big(\prod_{j\ne i} x_j\Big)
                 \sum_{k\ne i} y_k\prod_{\ell\ne i,k}x_\ell .
$$
On each hyperplane $x_i=0$ one has $w f^2=vG$, so the difference is divisible by $u$ and the quotient lies in $X$. This proves the failure of regularity in the algebra. The example alone gives no comparison of highest vector multiplicities.

## 5. Compatibility with the canonical map

Use tensor averages and put $C_n=\phi_n^*:X_n\to Y_n$, the canonical Foulkes–Howe map. Set $p=b-1$. The equation
$$
                   \phi_p B=(\phi_p B)^*                             \tag{14}
$$
implies $C_b^*L_B=L_B^*C_b$ since $\phi_b m_Y=m_X(1\otimes\phi_p)$. In particular $\ker(C_b+\mathrm i L_B)=\ker C_b\cap\ker L_B$ by expanding the squared norm. Theorem 1 allows arbitrary $B$.

At a legal step take the preceding-degree spaces $P_X=X_p[\mu]$, $P_Y=Y_p[\mu]$. Let $N_A\subset P_A$ consist of those vectors whose step-$i$ product lies in the earlier image. These are the spaces $R$ of (11). Write $\Phi=\phi_p[\mu]$. Naturality gives $\Phi N_Y\subset N_X$ by applying $\phi$ to the product relation. Define
$$
           \epsilon_i=\dim (N_X\cap\operatorname{im}\Phi)/\Phi N_Y . \tag{15}
$$

**Theorem 4.** One choice of $B$ satisfying (14) gives, simultaneously on all types,
$$
        \operatorname{rank} L_B[\lambda]\ \ge\
                \sum_{i\ \mathrm{legal}}\min(t_i^X,t_i^Y-\epsilon_i).
                                                                        \tag{16}
$$
Here $\epsilon_1=0$. When the second step is legal, put $\nu=\lambda-\beta-\alpha$ and $\mathcal D_n=X_n/\phi_n(Y_n)$. Then
$$
   \epsilon_2=\dim\ker\big(u:\mathcal D_{p-1}[\nu]
                                  \longrightarrow\mathcal D_p[\nu+\alpha]\big).
                                                                        \tag{17}
$$
The correction describes the cost in the ordered construction. It need not be the loss in the optimal total rank.

**Proof.** At one predecessor put $K=\ker\Phi^*\subset P_X$, $I=\ker\Phi\subset P_Y$. The complex linear space of matrices $B_\mu$ with $B_\mu K\subset I$ contains the solutions of (14) as a Zariski dense subset. Indeed in the decompositions $K^\perp\oplus K$ and $I^\perp\oplus I$, the upper right block vanishes. The lower blocks are arbitrary. After left multiplication of the upper left block by the isomorphism $\Phi:I^\perp\to K^\perp$, that block must be Hermitian. Hermitian matrices are Zariski dense in all complex matrices because a real basis of them is a complex basis of the full space. Apply this observation simultaneously at all predecessors.

Project the two column maps $Z_i^A$ to the orthogonal complements of their earlier images, obtaining $Q_A$ with kernel $N_A$. Write $U=N_X^\perp$ and $r=\dim U=t_i^X$. The maximal rank of $Q_Y B_\mu Q_X^*$ with $B_\mu K\subset I$ is
$$
    \min\big\{r,\ t_i^Y,\ \dim Q_Y I+\dim\operatorname{pr}_{K^\perp} U\big\}.
                                                                        \tag{18}
$$
Indeed vectors in $U\cap K$ must land in $Q_Y I$. A complement in $U$ projects injectively to $K^\perp$, so its images can be chosen arbitrarily in $\operatorname{im}Q_Y$. Match independent vectors in $U\cap K$ first, then fill the remaining available dimensions using the complement. Extend the choices to the whole domain. The last entry in (18) is
$$
\begin{aligned}
   &\dim I-\dim(I\cap N_Y)+\dim\operatorname{im}\Phi
                               -\dim(N_X\cap\operatorname{im}\Phi)\\
   &\qquad=t_i^Y-\epsilon_i .
\end{aligned}
$$

To pass from the projected ranks to the entire matrix, expand in allowed matrix units in the two adapted bases. Each unit gives a rank-one term or zero. A nonzero minor of order (18) implies by the determinant expansion that some set of that many terms has independent projected columns on each side. Select those units. As in Theorem 1 the selected columns over all steps are independent on each side, so the sum of the selected terms gives the bound. The nonzero minor argument and the density just proved give (16) with (14). This argument uses complex parameters. It does not require Hermitian matrices themselves to have independently specifiable entries.

Finally $N_X=N_Y=0$ at step 1. At step 2, Section 3 gives $N_A=u A_{p-1}[\nu]$. Equation (15) thus counts exactly the classes modulo $\phi_{p-1}(Y_{p-1})$ that enter $\phi_p(Y_p)$ after multiplication by $u$. This proves (17), using exactness of Schur multiplicity spaces for the equivariant quotient. Multiplication by $u$ sends highest vectors to highest vectors.

### 5.1. Separating the remaining kernel

For clarity let $K_n=\ker C_n$ and $I_n=\ker\phi_n$. On the full spaces,
$$
           m_Y^* C_b=(1\otimes C_p)m_X^* .
$$
Consequently $m_X^*K_b\subset W\otimes K_p$ and $m_Y(W\otimes I_p)\subset I_b$. Among maps satisfying (14), the optimal rank at $\lambda$ is exactly
$$
       \operatorname{rank} C_b[\lambda]
            +\max_{D:K_p\to I_p}
               \operatorname{rank}\big(L_D|_{K_b}\big)[\lambda],    \tag{19}
$$
using equivariant $D$ extended by zero on $K_p^\perp$. For the upper bound restrict $L_B$ to $K_b$ and use $B K_p\subset I_p$. For equality choose $B=C_p+D$. Then $L_{C_p}=C_b$ by the displayed identity and $m_Ym_Y^*=1$. The extra term takes values in $I_b$ on the entire space. Projecting onto $I_b^\perp$ first gives exactly (19). The earlier [kernel rank criterion](../pieri-cuts/Pieri.md#3-restriction-to-the-canonical-defects) optimizes the last term over subsets.

This explains one limitation of compatibility. A new equation in $I_b$ outside $W I_p$ cannot be used on $K_b$ by (19). The ordinary problem allows those equations as well.

## 6. A single parameter across an arbitrary gap

Take $a\le p<b$, $k=b-p$. Use $m:Y_p\otimes Y_k\to Y_b$ and $d:X_p\otimes Y_k\to X_b$, $d(f\otimes g)=f\phi_k(g)$. Set
$$
        L(t)=m\big(B(t)\otimes 1\big)d^*,\qquad
                    B(t)[\mu]=t^{c(\mu)}B[\mu] ,                     \tag{20}
$$
where $c$ takes distinct nonnegative integer values increasing in lexicographic order on partitions of $ap$. One may take the position in that order. If $\phi_p B$ is self-adjoint then $C_b^*L(t)$ is self-adjoint for real $t$ because $\phi_bm=d(\phi_p\otimes 1)$.

**Lemma 5.** On a fixed $\lambda$ write the contribution of each $\mu$ in increasing order as $t^{c_i}Z_i^Y B_i (Z_i^X)^*$, with $Z_i^X,Z_i^Y$ the two products on this intermediate type. Here $B_i$ includes the identity on any further multiplicity factors from tensoring with $Y_k$. Let $Q_i^A$ be $Z_i^A$ projected perpendicular to all preceding product images on its side. For every fixed $B$ and all sufficiently small positive $t$,
$$
       \operatorname{rank} L(t)[\lambda]\ \ge\
                  \sum_i\operatorname{rank}\big(Q_i^Y B_i(Q_i^X)^*\big). \tag{21}
$$

**Proof.** In the successive orthogonal differences on the two sides, choose rows and columns giving a nonsingular minor of each projected block of the indicated rank. For row group $i$ and column group $j$, only terms of index at least $\max(i,j)$ survive. Divide row group $i$ by $t^{c_i}$. At zero the resulting square submatrix is lower block triangular with the chosen minors on the diagonal. Its determinant is nonzero. This works simultaneously at the finitely many $\lambda$. In particular scalar weights alone give (21) for fixed $B$, whereas (3) and (16) exploit the ability to choose matrices.

**Theorem 6.** Put $\mu_0=\lambda-k\alpha$, $\mu_1=\lambda-(k-1)\alpha-\beta$. For every $B$ the rank in (21) is at least $\operatorname{rank} B[\mu_0]$, interpreted as zero when $\mu_0$ is illegal. With one freely chosen $B$, the following lower bound holds simultaneously for all $\lambda$.
$$
  \min\{r_X(p,\mu_0),r_Y(p,\mu_0)\}
              +\min\{d_X(p,\mu_1),d_Y(p,\mu_1)\}.                    \tag{22}
$$
Include the second term only when $\lambda_2>\lambda_3$ and $\lambda_1-\lambda_2\ge ak-1$. With the constraint $\phi_p B=(\phi_p B)^*$, replace $d_Y(p,\mu_1)$ in (22) by
$$
      d_Y(p,\mu_1)-\dim\ker\big(u:\mathcal D_{p-1}[\mu_1-\alpha]
                                        \to\mathcal D_p[\mu_1]\big). \tag{23}
$$

**Proof.** A contributing $\mu$ is contained in $\lambda$ by the Littlewood–Richardson rule. Removing all $ak$ boxes from the first row gives the unique lexicographic minimum if legal. Its skew diagram is a single row. Only $S^{ak}V$ in $Y_k$ contributes and it does so once, by the single highest monomial $u^k$. The two multiplication columns are, up to nonzero scalars, multiplication by $u^k$ in the two domains. Both are injective. This proves the first assertion.

With the indicated conditions on $\lambda$, the next possible type is $\mu_1$, or it comes first if $\mu_0$ is illegal. Its skew shape has $ak-1$ boxes in row one and one in row two. In a Littlewood–Richardson filling the first row has only ones, so the content is $(ak)$ or $(ak-1,1)$. The latter type is absent from $Y_k$ because the full weight space at $(ak-1,1)$ is the single line $u^{k-1}v$, already in the top summand. The skew shape is horizontal. Thus the only contribution is again from $S^{ak}V$, once.

Replace $u,v$ in (6) by $u^k,u^{k-1}v$ respectively, with $s=(\mu_1)_1-(\mu_1)_2$. The raising equation is unchanged. The product is divisible by $u^k$ precisely when the preceding highest vector is divisible by $u$. Section 3 now gives the two ranks $d_A(p,\mu_1)$ modulo the first images. Apply (18) in the constrained case or freely pair the two projected spaces otherwise. As before, the individual maximum ranks are simultaneous by nonvanishing of a finite product of minors. Lemma 5 adds the contributions.

**An explicit specialization.** Take $p=a$ and $B=1$ on the square. The square canonical operator is self-adjoint since transposition of the two equal sets of tensor positions is an involution compressed to the same symmetric subspace. Thus (20) is compatible with $C_b$. It is injective on every input type with $\lambda_2\le a$.

Indeed dehomogenize an input highest polynomial by setting the first letter $x_j$ in each slot equal to one. The remaining letters have highest type $(\lambda_2,\lambda_3,\ldots)$ under their own general linear group. Splitting by their degrees in each slot preserves that highest condition. In a nonzero component every slot degree is at most $\lambda_2$, since the tensor product of the corresponding one-row representations must contain that type, by Pieri. Hence the original polynomial is divisible by $\prod_j x_j^{b-a}$ when $\lambda_2\le a$. Its quotient is highest at grade $a$. This proves equality of the input dimension with the inherited dimension. The width comparison itself also follows directly by multiplying on the output side. The extra assertion here is its realization by (20).

### 6.1. Recovering a lost column with scalar weights

One can test the requirement that the projected blocks pair nontrivially on a known loss under full averaging. Keep $p=a$, $B=1$ and let $a\ge3$. At $b=a+1$, the map $L(1)$ loses a copy of $(ab-b,b)$ by the [earlier averaging obstruction](../common-refinements/Refinements.md#4-a-vector-lost-and-recovered). We show that $L(t)$ for sufficiently small positive $t$ is injective on the whole multiplicity space there. In fact the same statement holds for
$$
                      \lambda=(ab-a-1,a+1),\qquad b>a .
$$

Use two letters, which computes the multiplicity of this two-row shape in every dimension at least two. The old input image, obtained by multiplying by $u^k$, has codimension at most one. A binary symmetric monomial of total second exponent $a+1$ outside this image must have all $a+1$ second letters in a single slot. Dividing a highest multiple by $u^k$ again leaves a highest vector.

For the next contribution $\mu_1=(a^2-a,a)$, the two spaces $N_X,N_Y$ in the square described by the divisibility argument for (22) each have codimension at most one. A monomial outside $u X_{a-1}$ needs a slot entirely filled with $y$. A monomial outside $uY_{a-1}$ needs a $y$ in every slot. Thus their orthogonal complements in the highest space are spanned respectively by the highest projections of the profiles $(a,0,\ldots,0)$ and $(1,\ldots,1)$, with the possibility of zero projections.

These two projections have nonzero pairing. Set $s_i=y_i/x_i$ after removing the common $x$ powers. Put $H=a^2-2a$, $E=\sum_i\partial_{s_i}$ and $F=\sum_i(a s_i-s_i^2\partial_{s_i})$. As in the earlier obstruction, the orthogonal projection is
$$
             \Pi=\sum_{j=0}^a\frac{(-1)^j F^j E^j}
                              {j!(H+2)(H+3)\cdots(H+j+1)} .
$$
The empty product is one. Commuting $E$ past the powers of $F$ gives $E\Pi=0$ and the difference from the identity has image in $\operatorname{im}F=(\ker E)^\perp$ on this weight. In the coefficient of $s_1\cdots s_a$ in $\Pi s_1^a$ only $j=a-1,a$ occur. The first contribution is nonzero and the ratio of the second to the first is $-a/(a^2-a+1)$. Indeed the two derivatives each have scalar coefficient $a!$, while the powers of $F$ contribute $(a-1)!a^{a-1}$ and $a!a^a$. Symmetrizing the initial monomial leaves that coefficient unchanged.

The projected block in (21) therefore has rank one for $B=1$. This fills the possible deficit. This calculation concerns the weighted map itself, since the ordinary comparison on two letters is already equality by conjugating partitions in a rectangle.

**What remains.** An unrestricted proof by (3) would follow from a choice of order for each $\lambda$ with $t_i^X\le t_i^Y$ at every step. This is a sufficient condition. Even if it fails, the subset test can still succeed. The two corrections in (9) measure different obstructions to a recursion on the earlier degree. We have no general inequality controlling their net effect. In particular the construction does not prove ordinary Foulkes.
