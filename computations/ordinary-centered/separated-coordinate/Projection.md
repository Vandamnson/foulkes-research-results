# Ordinary Foulkes multiplicities with several rows above the degree cap

Research draft, 18 December 2026. Independent review and formal verification are pending. The unrestricted conjecture remains open in this work.

## 1. Statement and examples

For integers $b\ge a\ge2$ and a partition $\lambda\vdash ab$ write
\[
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
 m_i=\lambda_{i+1}.
\]
Missing entries are zero. We work over the complex numbers, extending scalars from characteristic zero if necessary.

**Proposed theorem.** Let $B,k$ be integers with
\[
                 2^{12}\le B\le a^{1/2000},\qquad 1\le k\le B.
\]
Then $S\le T$ under the following conditions.
\[
 \boxed{\quad
 \ell(\lambda)\ge a/B^6,\qquad m_1\le aB,\qquad
 m_k\ge a/B,\qquad m_{k+1}\le a/B^{110} .
 \quad}                                                           \tag{1}
\]
In particular rows $2$ through $k+1$ can all exceed the smaller degree $a$ substantially. The height can equal $a$. Section 8 uses the height bound to fill unused sites. There is no restriction on the gap $b-a$.

**Consequence.** For fixed $K\ge1$ and $a\to\infty$, the comparison holds eventually if $\liminf\ell(\lambda)/a>0$, $\lambda_2=O(a)$ and $\lambda_{K+2}=o(a)$. There are no further conditions on $\lambda_3,\ldots,\lambda_{K+1}$. Section 9 also gives strict examples with positive source at $b=a+1$.

### 1.1. The problem with a large scalar exponent

The earlier [scalar projection argument](../scalar-channel/Scalar.md) encoded one exponent $i$ by $4i$ on most of the image. This provided unused powers to distinguish the remaining outputs. The extra scalar degree is expensive when $m_1-a$ is large. Here we first retain the actual branching constraints on the space that can be lost to the cap. They force room in at least one row, even if all the original rows in the block are large.

On one coordinate we interpolate between two sequences of powers. This leaves gaps while keeping the raising and lowering coefficients close to the original coefficients. The error bound is larger than the savings required in the other rows. An estimate using the difference of two Casimir operators makes the cost in the tight rows quadratic in this error.

## 2. Retaining the shape of the loss

Assume $b>a$, $a<m_1$ and $\ell(\lambda)\le a$. The diagonal is equality, height greater than $a$ gives $S=0$ by Pieri, and we recall the case $m_1\le a$ below. Write
\[
  \lambda=(ab-|\mu|,\mu),\qquad
  \mu=(m_1,\ldots,m_k,\eta),\qquad \nu=(m_2,\ldots,m_k,\eta),
  \qquad u=\eta_1 .
\]
For $k=1$ the list $m_2,\ldots,m_k$ is empty, so $\nu=\eta$. In (1), $|\mu|+m_1\le (k+1)aB+a^2/B^{110}<a^2$, so the necessary first rows are legal.

A site is a vector argument of a polynomial. The letters are its scalar coordinates $x_1,\ldots,x_k$ and further coordinates $Y$ of dimension at least $\ell(\eta)$. Letters transform as the defining representation. A raising operator replaces a later letter by an earlier one as a derivation. Let $I_j(\xi)$ count highest vectors of shape $\xi$ in polynomials symmetric on $j$ sites subject to their sum being zero. Use $\mu\succ\chi$ for interlacing, meaning $\mu_i\ge\chi_i\ge\mu_{i+1}$ for every $i$. Put
\[
 D=I_{a+1}(\mu)-I_a(\mu),\qquad
 Z=\sum_{\substack{\mu\succ\chi\\|\mu|-|\chi|>a}} I_a(\chi).
\]
We will use the comparison
\[
                              T-S\ge D-Z.                           \tag{2}
\]

The restriction setting one site to zero is surjective on centered symmetric polynomials. Extend first by subtracting means, expand in sums of single-site monomials of positive degree, and extend the sums to one more site. These sums generate by multiplying and inducting on the number of distinct sites. Semisimplicity gives surjectivity on highest spaces. Thus $D$ counts the corresponding kernel.

A highest vector of shape $(jc-|\mu|,\mu)$ in $h_j[h_c]$ is a highest vector counted by $I_j(\mu)$ whose translation-invariant extension has degree at most $c$ in each site. Indeed dehomogenize in a new initial letter. Raising into that letter becomes simultaneous differentiation. By symmetry it suffices to cap the last site. In the translation-invariant extension the earlier differences and the last site minus the average of the earlier sites form independent coordinates. Only the last of these directions involves the last site. The top degree in that direction is therefore exactly the last-site degree. By matrix Cauchy the multiplicity space before taking site invariants is the Schur functor of shape $\mu$ on these $j-1$ directions. Branching off the last line gives degrees $|\mu|-|\chi|\le m_1$ with $\mu\succ\chi$. Thus $m_1\le a$ gives $S=I_a(\mu)\le I_b(\mu)=T$.

At $j=a+1$, the image in line degrees above $a$ is invariant under permutation of the first $a$ sites, so its dimension is at most $Z$. Each coefficient of shape $\chi$ in the remaining directions lies in its invariant space, of dimension $I_a(\chi)$. Multiplication by the initial pure degree-$a$ form raises the outer degree injectively from $a+1$ to $b$. This and $S\le I_a(\mu)$ give (2).

### 2.1. Scalar types before any extraction

There is a space of dimension $Z$ on the centered $a$ sites consisting of highest vectors of shape $\nu$ in the letters $x_2,\ldots,x_k,Y$. In each copy of type $\chi$ above take the corresponding highest line by branching, since $\chi_i\ge\nu_i\ge\chi_{i+1}$. The $x_1$ degree on it is $|\chi|-|\nu|$. Keep all these lines in their direct sum.

Under the group on all $k$ scalar letters the only possible isotypic components meeting this space by nonzero projection have labels $\kappa^0$ with
\[
 \boxed{\quad
 m_{i+1}\le\kappa^0_i\le m_i\ (i<k),\quad
 0\le\kappa^0_k\le m_k,\quad
             |\kappa^0|\le\sum_{i=1}^k m_i-a-1 .
 \quad}                                                           \tag{3}
\]
Indeed restriction from type $\chi$ to the scalar and $Y$ groups gives $\kappa^0\subseteq\chi$ by the Littlewood–Richardson rule. The $Y$ shape is $\eta$, which gives the size bound. Restriction of the scalar representation to $x_2,\ldots,x_k$ contains $(m_2,\ldots,m_k)$, giving the lower bounds. The projections used in this reasoning commute with the two smaller groups. In particular the $Y$ weight stays $\eta$ throughout.

It is essential to use the lines coming from these $\chi$. If we keep every vector of shape $\nu$ at the allowed $x_1$ degrees, branching still gives $\kappa_i^0\le m_i$ for $i\ge2$. But the first part could reach $m_2+m_1-a-1$ by putting all $m_1-a-1$ extra boxes in the first row. This exceeds $m_1$ when $m_2>a+1$.

### 2.2. Example of the support restriction

Take $a=7$ and $\mu=(10,10,8,2)$. We may add at most two boxes to $\nu=(10,8,2)$. The shape $(12,8,2)$ is allowed by this size constraint. It cannot occur in $Z$ because its first part exceeds $10$. The shapes $(10,10,2)$ and $(10,8,2,2)$ do interlace $\mu$ and have the same total size as the excluded shape. The example in Section 9.3 shows the effect of this distinction on (2).

For $k=2$ the first scalar part in (3) is then forced to be exactly $10$. The second scalar part is at most $2$ since $|\kappa^0|\le20-8$. Thus the available room can be entirely below the first scalar row. A construction that spends degree only in the first scalar row would have no such guarantee.

## 3. From independent sites to the restriction kernel

Put
\[
 \begin{aligned}
    H&=\lfloor a^{41/50}\rfloor,\quad N=a-k,\quad
    E=2\lceil(H+1)/2\rceil,\quad F=2\lceil u/2\rceil,\\
    \Lambda&=(k+1)E+F\le 2a/B^{110},\qquad
    \beta_i=m_i-\Lambda\quad(1\le i\le k).
 \end{aligned}
\]
The bound follows from $a\ge B^{2000}$. On $N$ independent sites let $f_\gamma$ denote the multiplicity of scalar type $\gamma$ in the symmetric polynomials highest of shape $\eta$ in $Y$, with every site of positive total degree and scalar degree at most $H$ in every monomial.

**Recovery lemma.** For $k\ge2$ the following conditions imply $D\ge f_\gamma$.
\[
         \gamma\subseteq\beta,\qquad
         \min(\gamma_1,\beta_2)-\gamma_2\ge(k-1)k(k+1).             \tag{4}
\]
For $k=1$ replace (4) by $\gamma_1\le\beta_1$ and $\tau_1=\beta_1-\gamma_1$ even, with $\tau=(\tau_1)$. On two distinguished sites the required factor is the scalar difference to this even power. The coupling in Section 3.1 is then just multiplication.

For $k\ge2$ we give the argument to specify the degree cost. Let $\tau_i$ count the columns of $\beta/\gamma$ with at least $i$ boxes. Filling the columns consecutively from 1 gives a Littlewood–Richardson tableau. Its row entries $i-\gamma'_j$ increase weakly, and every letter above 1 has its predecessor above it in the same column. Thus $V_\beta$ occurs in $V_\gamma\otimes V_\tau$. Here $V$ denotes a scalar irreducible. The indicated gap counts columns meeting row two but missing row one. Thus $\tau_1-\tau_k\ge(k-1)k(k+1)$, so $\tau_i-\tau_{i+1}\ge k(k+1)$ for some $i<k$.

On $k+1$ centered distinguished sites choose a real basis of the sum-zero space as scalar columns. Arrange for the projector onto the span of the first $i$ columns to have distinct diagonal entries $d_j$ in the $k+1$ coordinates. For each pair $j,l$ equality is a proper polynomial condition after clearing the Gram determinant. The plane could have coordinate $l$ zero without coordinate $j$ identically zero, since $i<k$. The product of the finitely many nonzero polynomials is nonzero.

For the wedge $w$ of the first $i$ columns use $R=\|w\|^2$ and $R_j=\|\iota_{e_j^*}w\|^2$, taking sums of squares and then extending polynomially over $\mathbb C$. On a real plane $R_j/R$ gives its projector diagonal by orthonormalization. The polynomial
\[
                       \prod_{j<l}(R_j-d_l R)
\]
has degree $k(k+1)$ in initial minors of order $i$. It is nonzero at the chosen basis and vanishes at every nonidentity row permutation by inspecting the first changed position. Complete the product to shape $\tau$ by initial minors nonzero there and sum over the permutations. This gives a nonzero symmetric highest vector.

### 3.1. Recovering the leading coefficient

Extend this last vector by centering the distinguished sites among themselves. Couple its scalar module to each free copy of $V_\gamma$ at weight $\beta$. These coupled vectors are independent on the centered distinguished block with arbitrary free sites by the direct sum in the free factor.

For an ordered distinguished block let $P$ be the scalar matrix and $Q$ the $Y$ matrix of its first $k$ sites. In each free site with scalar row $v_l$ replace
\[
                          Y_l\longmapsto Y_l-v_lP^{-1}Q .
\]
Multiply by all $k+1$ maximal scalar minors of the distinguished block, each to power $E$, and by $(\det P)^F$. Sum over ordered blocks in the $a+1$ sites. This is invariant under simultaneous shears $Y_l\mapsto Y_l+v_l A$. The separate group actions on the two alphabets are respected, with a scalar determinant twist of exponent $\Lambda$. The output is highest of shape $\mu$.

Before correction, each scalar coefficient of $Y$ shape $\eta$ lies in the span of products of $u$ initial $Y$ minors by matrix Cauchy and expansion under changes of site basis. A corrected minor on rows $L$ and initial columns $J$ is
\[
  \frac{1}{\det P}\det\begin{pmatrix}P&Q_J\\ v_L&(Y_L)_J\end{pmatrix}.
\]
Thus $F\ge u$ clears the denominators. Each distinguished row occurs in $k$ of the powered maximal minors. After clearing the denominators every distinguished site therefore has scalar degree at least $kE$, and the free sites retain positive total degree. Hence the sum on centered sites vanishes on a zero site.

Set the first $k$ scalar rows equal to $t$ times a variable basis with $Y$ rows zero. Eliminate site $k+1$ by centering. Truncate each remaining site's scalar degree at $H$. Every incorrect distinguished set vanishes after truncation because at least one of these remaining sites has scalar degree at least $kE>H$. Substitution for site $k+1$ cannot decrease that degree. For each surviving order $P^{-1}=O(t^{-1})$ since any $k$ of the basis and its negative sum are independent. The coefficient of $t^{k\Lambda+|\tau|}$ is the original coupled vector evaluated on the distinguished basis and its negative sum, times $(k+1)!$ and the basis determinant to power $\Lambda$. Even powers give the same sign for every order. No free term of this coefficient is truncated, proving independence and (4).

## 4. A space with room in one coordinate

Set
\[
 R=B^{90},\qquad L=B^{30},\qquad p=B^{-100},\qquad
 A=\lfloor H/(4R)\rfloor,\qquad q=\lfloor a^{6/25}\rfloor .
\]
Assume $Z>0$. We obtain a partition $\kappa^0$ as in (3), a partition $\kappa\subseteq\kappa^0$, and a space $\mathcal L$ of scalar highest vectors of shape $\kappa$ with
\[
                           \dim\mathcal L\ge a^{-kq/50}Z.           \tag{5}
\]
There are $d$ active sites symmetric under permutation, $q$ ordered sites retaining only their $Y$ variables and $e=N-d-q$ unused sites. The joint $Y$ condition is highest weight $\eta$. On each active site the scalar degree is at most $A$. When the $Y$ degree there is zero, the scalar degree is at least three. We also have
\[
                  d\ge\ell(\eta)-q\ge a/(2B^6),\qquad
                  M=|\kappa|\le aB^2 .
\]

**Construction.** Eliminate one of the $a$ sites in Section 2.1 by centering. On $k-1$ more sites set $Y=0$. This step is vacuous if $k=1$. The restriction is injective on the original space because the highest conditions in $x_2,\ldots,x_k,Y$ allow adding any combinations of $x_2,\ldots,x_k$ to $Y$. On the open set where their square matrix at the chosen sites is invertible these shears achieve the restriction. The restriction commutes with the full scalar group, so (3) is still a support bound. Only now project to one type $\kappa^0$ with largest image. The joint $Y$ highest condition is preserved. Symmetry holds in the other $N$ sites.

Separate the $h$ sites of scalar degree above $A$ within these $N$ sites. We have
\[
             h\le 8 B^2 R a^{9/50}\le a^{0.23}.
\]
At least $N-a/4$ sites have scalar degree at most $4kB$, since the total degree is at most $kaB$. Project to one count $h$, then require the first $h$ sites to be the high ones and the next $q-h$ to have scalar degree at most $4kB$. For fixed $h$ this last step is injective by symmetry. Every orbit of monomials has such an ordering.

Of the remaining $N-q$ sites put aside the $e$ sites with $Y$ degree zero and scalar degree at most two. Again use a fixed count and a fixed subset. All of these projections commute with the scalar and $Y$ groups. Take scalar coefficients on the $k-1$ chosen sites, the $q$ ordered sites and the $e$ unused sites, keeping symmetry within the last set. The $d$ active and $q$ ordered sites now support shape $\eta$, so $d+q\ge\ell(\eta)$ by matrix Cauchy. This is the use of the height hypothesis.

### 4.1. Dimension and type

The active conditions are scalar stable. An active scalar label $\kappa$ could only have contributed through a tensor product with a polynomial representation on the other sites containing $\kappa^0$. This gives $\kappa\subseteq\kappa^0$ by Littlewood–Richardson. The joint map to all extracted coefficients is injective. In its ambient space select the largest multiplicity among these eligible active types and take its full highest space. No claim is needed that the separate extracted coefficients are highest.

For the count, use $M_0=aB^2$ as an upper bound for total scalar degree. The two types and the active irreducible dimension cost at most $(2M_0)^{2k+k^2}$ by the Weyl dimension formula. The counts $h,e$ cost at most $(2M_0)^2$. The initial $k-1$ sites cost at most $(2M_0)^{k(k-1)}$ and the $h$ high sites at most $(2M_0)^{kh}$. The symmetric coefficient count for the $e$ unused sites is at most $(2M_0)^{(k+2)^2}$ by counting multiplicities of scalar monomials of degree at most two. The other ordered sites cost at most $(1+4kB)^{kq}$. Consequently the combined loss is at most
\[
             (2M_0)^{kh+20k^2}(1+4kB)^{kq}\le a^{kq/50}.
\]
Indeed $2M_0\le a^2$, $1+4kB\le a^{0.002}$ and $2h+40k\le q/100$ since $a\ge B^{2000}$ and $B\ge4096$. This proves (5).

### 4.2. Choosing the coordinate

The case $k=1$ proceeds directly from (5) to Section 8.2. For $k\ge2$, by (3) some $j$ has $m_j-\kappa_j\ge a/k$. Starting there, move to the preceding index while the difference between adjacent $\kappa$ parts is less than $a/(2k^2)$. At most $k-1$ moves are possible. The resulting index $g$ has
\[
 m_g-\kappa_g\ge a/(2k),\qquad
     g=1\quad\text{or}\quad \kappa_{g-1}-\kappa_g\ge a/(2k^2).     \tag{6}
\]
The first inequality follows because the $m$ parts increase weakly as we move left. The second will control what reaches the earlier rows.

For instance, if $m=(5a,4a,3a)$ and $\kappa^0=\kappa=(5a,3a,3a-1)$, the chosen index is $g=2$. There is a gap above this index, while the parts at indices two and three differ by only one. The proof below needs no lower bound on this latter difference. Conversely, if $\kappa^0=(5a,3a,3a)$, $\kappa=(3a,3a,3a)$ and $m=(5a,5a,3a)$, starting from index two moves the choice to the first index. Both examples satisfy (3) and $\kappa\subseteq\kappa^0$. They illustrate the numerical choices without asserting occurrence of a type in a particular representation.

## 5. An isometry with gaps between powers

Use orthonormal monomials in the scalar symmetric powers. The off-diagonal matrix unit $E_{jl}$ transfers one letter from $l$ to $j$ with coefficient $\sqrt{(\alpha_j+1)\alpha_l}$ and $E_{jj}$ counts the exponent. Use $x_g$ as a distinguished coordinate. Order the others by their original indices and number them $1,\ldots,n$ where $n=k-1$. For formulas on one site write $i$ for the exponent at $g$ and $\alpha$ for the vector of the other exponents.

### 5.1. Two sequences of powers

Put $W=32k$ and $Q=R+L+W$. For $i=tR+s$, $0\le s<R$, set
\[
 \phi_s=2\arctan\!\left(\frac{\max(0,s-R+L+1)}{L}\right),\qquad
 v_i=\cos(\phi_s)|tQ+s\rangle+\sin(\phi_s)|tQ+s+L+W\rangle .
\]
Terms of coefficient zero are always omitted. The first sequence stops before the interval of powers $[tQ+R,tQ+R+W-1]$. The second starts after this interval. At the end of the block its coefficient equals one and its last exponent is $(t+1)Q-1$. Thus all the $v_i$ have disjoint supports. If an exponent of $v_i$ can be increased by one into the support of some $v_j$, then $j=i+1$.

Let $a^\dagger|j\rangle=\sqrt{j+1}|j+1\rangle$. The transitions satisfy
\[
      \left|\frac{\langle v_{i+1},a^\dagger v_i\rangle}{\sqrt{i+1}}-1\right|
                          \le 10 B^{-60}.                           \tag{7}
\]
Indeed, inside a block this ratio is the sum of the products of the two cosines and the two sines, weighted respectively by
\[
          \sqrt{1+\frac{t(L+W)}{i+1}},\qquad
          \sqrt{1+\frac{(t+1)(L+W)}{i+1}}.
\]
For nonzero products these weights lie between 1 and $1+4L/R$, since the second product requires $s\ge R-L$. The angles change by at most $2/L$ by the derivative of arctangent. The unweighted sum is $\cos(\phi_{s+1}-\phi_s)\ge1-2/L^2$. Across a block boundary the ratio is $\sqrt{Q/R}$. These estimates give (7), using $L^2=R/L=B^{60}$. Every exponent used lies between $i$ and $i+4Li/R$.

### 5.2. Using the gaps

Define $U|\alpha,i\rangle$ by the following superposition, with positive square roots of the listed probabilities as coefficients. Use $|\alpha\rangle\otimes v_i$ with probability $1-np$. For each $1\le j\le n$ use probability $p$ to mark coordinate $j$. Write $\alpha_j=4l+r$ with $0\le r<4$. Use $b'=1$ with conditional probability $r/4$, and $b'=0$ otherwise. Replace $\alpha_j$ by $2(l+b')$ and give the letter at $g$ the exponent
\[
                    iQ+R+2+2\big(8(j-1)+2r+b'\big).
\]
All other powers are unchanged. This is in the interior of the gap in block $i$. Such exponents are separated by at least two and have distance at least two from all unmarked powers. They determine $i,j,r,b'$ and then the doubled exponent determines $l$. Thus supports are disjoint for distinct inputs and $U$ is an isometry. In particular the block number of this marked output is the input exponent $i$, even when $i$ belongs to a much earlier unmarked block.

On active sites the output scalar degree is bounded by $A+1+2R(A+1)\le H$. The scalar degree at a site with zero $Y$ degree stays at least three. Extend by the identity on $Y$. An unmarked power never decreases, and any marked output alone contributes at least $R$ at $g$. The new ambient conditions on degrees are stable under all scalar changes of basis.

On the letters other than $g$ we have
\[
 U^* E_{jj}U=(1-p/2)E_{jj},\qquad
 U^* E_{jl}U=(1-2p)E_{jl}\quad(j\ne l).                            \tag{8}
\]
In the first formula the marked exponent has conditional mean $\alpha_j/2$. For the second, a transfer touching the marked exponent makes it odd and therefore leaves the support. All other terms have the same transfer coefficient and matching probabilities on the two sides. Their total mass is $1-np+(n-2)p=1-2p$ when $n\ge2$.

For mixed units the marked outputs give no transfer back into the image. By (7) the coefficients of $U^*E_{gj}U$ differ from those of $(1-np)E_{gj}$ by at most $10 B^{-60}$ times the original coefficients entrywise. The reverse transfer is the adjoint. Finally the exponent at $g$ never decreases and its expected increase is at most
\[
                        4Li/R+2npR(i+1).                           \tag{9}
\]
Here $Q<2R$. These assertions use all scalar degrees up to the input bound, allowing changes of total degree under $U$.

## 6. A simultaneous projection

Write $\kappa^-$ for the list $\kappa$ with part $g$ removed. Apply the isometry at each of the $d$ active sites, giving $\Phi=U^{\otimes d}$ with the other variables unchanged. This preserves the active permutation symmetry. Let $T_{ij}$ denote a matrix unit summed over active sites, and set
\[
  w=(1-p/2)\kappa^-,\qquad
  \mathcal M=\sum_{j\ne g}(T_{gj}T_{jg}+T_{jg}T_{gj}).
\]
From here indices of matrix units again refer to the original letter order.

Decompose into full scalar types $\rho$, then into scalar types $\zeta$ on the letters other than $g$, with degree $h=|\rho|-|\zeta|$ at $g$. These are mutually orthogonal subspaces for the unitary metrics. The operator $\mathcal M$ is the full Casimir minus the smaller Casimir and $T_{gg}^2$. Hence it acts on each such subspace by a scalar $\mathcal M(\rho,\zeta)$. We claim that projection onto the subspaces with
\[
 \begin{split}
 \|\zeta-w\|&\le a/B^{110},\\
 \kappa_g\le h&\le\kappa_g+a/B^7,\\
 \mathcal M(\rho,\zeta)&\le a^2/B^{110}
 \end{split}                                                       \tag{10}
\]
is injective on $\Phi\mathcal L$. The norm is Euclidean.

### 6.1. Estimates uniform in the input

Take an arbitrary unit vector $f$ of $\mathcal L$. By (9) and the fixed input degree $\kappa_g$ its expected increase at $g$ satisfies
\[
       0\le\langle T_{gg}\rangle-\kappa_g
       \le 4L\kappa_g/R+2npR(\kappa_g+d)\le 6a/B^8.
\]
Here expectation is in $\Phi f$. There is no mass below $\kappa_g$, by the support of every input word and the construction of $U$. The expected total output degree is at most $2aB^2$ by (8).

For each matrix unit split its action into projection onto the tensor product of one-site images and the part orthogonal to this product. Use the full labeled tensor space before imposing site symmetry. The contributions leaving the image at different sites are orthogonal, since each is outside at precisely its own site. At degree $l$ on a site the action has norm at most $l$ by the tensor power realization. Thus the squared norm outside, summed over all $k^2$ generators, is at most
\[
                       k^2 H\cdot 2aB^2\le 2a^{1.82}B^4.           \tag{11}
\]
This uses $l^2\le Hl$ and works without any product assumption on $f$.

For the projected actions pull back by $\Phi$. Among the other letters the diagonal actions are exactly $w_i$ on $f$. For a pair of indices $i<j$, the upper operator kills the scalar highest vector and the lower one has squared norm $\kappa_i-\kappa_j$ by adjunction and the commutator. By (8) the sum of squared norms on the other letters, subtracting $w_i$ on the diagonal, is therefore at most $aB^3$ for this projected part.

### 6.2. Mixed terms

The mixed error on the full input of scalar degree $M$ has operator norm at most $10 B^{-60}M$ for each summed matrix unit. In the orthonormal monomial basis the entrywise absolute value is dominated by $10 B^{-60}$ times the unmodified transfer matrix. All entries of that matrix are nonnegative, including after summing over sites. Its norm is at most $M$. Applying it to the vector of absolute values proves the bound. Combining the error with the multiples of the original transfers and using (11) gives
\[
 \begin{aligned}
 \langle\mathcal M\rangle
     &\le 2aB^3+400kB^{-120}M^2+2a^{1.82}B^4\\
     &\le a^2/B^{112}.
 \end{aligned}                                                     \tag{12}
\]
In particular the mixed error enters squared.

For the smaller group, the sum of squared norms including diagonal centering at $w$ is the expectation of
\[
              \mathcal C_{k-1}-2\sum_i w_i T_{ii}+\|w\|^2 .
\]
The indices here omit $g$. This operator is at least $\|\zeta-w\|^2$ on type $\zeta$. Indeed the Casimir is at least $\|\zeta\|^2$ by evaluating on a highest vector. Also $w$ is decreasing and every weight of $\zeta$ is dominated by $\zeta$. Thus the squared mass outside the first bound in (10) is at most
\[
                   (aB^3+2a^{1.82}B^4) B^{220}/a^2 < B^{-2}.
\]
The mass outside the second bound is at most $6/B$ by the expected increase. Outside the third it is at most $B^{-2}$ by (12) and positivity. The sum is less than one. Since all three projections use the same decomposition, this proves the claimed injectivity on every linear combination.

The relative sizes of the errors explain the use of two groups. The one-site bound on a mixed transfer has order $B^{-60}$, much larger than $p=B^{-100}$. A single Euclidean bound from all the generators would lose too much precision in the other rows. The smaller group controls its own shape to within $a/B^{110}$. For the mixed transfers it suffices to control the sum of their squared norms, because of the gap above the chosen coordinate.

## 7. The price of increasing an earlier row

On a triple from (10) put $v=\operatorname{sort}(\zeta,h)$, in decreasing order. By branching, $\rho_i\ge\zeta_i\ge\rho_{i+1}$. Thus $\rho$ dominates $v$. Indeed a sum of the $j$ largest entries of $v$ either omits $h$, or it includes $h$ and one can compare the complementary sums using $\zeta_i\ge\rho_{i+1}$.

The Casimir on $l$ letters acts at type $\xi$ by
\[
        c_l(\xi)=\sum_i\xi_i^2+\sum_{i<j}(\xi_i-\xi_j)
\]
by commuting raising operators to the right on a highest vector. The linear part for $\rho$ is at least that for $\zeta$, since $\zeta_i-\zeta_j\le\rho_i-\rho_{j+1}$ uses distinct pairs. Consequently, putting $D_j=\sum_{i\le j}(\rho_i-v_i)\ge0$,
\[
 \begin{aligned}
 \mathcal M(\rho,\zeta)&=c_k(\rho)-c_{k-1}(\zeta)-h^2\\
  &\ge\|\rho\|^2-\|v\|^2\\
  &=\|\rho-v\|^2+2\sum_{j<k}(v_j-v_{j+1})D_j .
 \end{aligned}                                                     \tag{13}
\]
In particular $\|\rho-v\|\le a/B^{55}$. That accuracy alone would not suffice for (4).

If $g>1$, (6) and (10) imply that the first $g-1$ entries of $v$ are $\zeta_1,\ldots,\zeta_{g-1}$, and
\[
              v_{g-1}-v_g\ge a/(4B^2).
\]
Indeed $v_g$ is at most $\kappa_g+a/B^7$, whereas $\zeta_{g-1}\ge\kappa_{g-1}-paB/2-a/B^{110}$. Therefore $D_{g-1}\le 2a/B^{108}$ by (13). Each difference $\rho_i-\zeta_i$ for $i<g$ is nonnegative and bounded by this sum. This is where the separation in (6) is used.

For $i>g$ we have the direct interlacing bound $\rho_i\le\zeta_{i-1}$. At $g$ use $v_g\le\kappa_g+a/B^7$, valid also for $g=1$. The three cases give
\[
 \boxed{\quad
  \begin{aligned}
    \rho_i&\le(1-p/2)\kappa_i+3a/B^{108} &&(i\ne g),\\
    \rho_g&\le\kappa_g+2a/B^7 .
  \end{aligned}
  \quad}                                                          \tag{14}
\]
In particular $\rho_i\le m_i-a/(4B^{101})$ at every index. At ordinary indices this follows by substituting $m_i$ for $\kappa_i$ and using $m_i\ge a/B$. At the chosen index use the room in (6).

### 7.1. What survives as a representation

Keep the active symmetry, degree bounds and joint $Y$ highest condition, including the ordered sites. In this scalar module the full isotypic components satisfying (14) have combined dimension at least $\dim\mathcal L$ by (10). The projected image itself need not be a module.

There are at most $(2aB)^k$ eligible labels. Their dimensions are at most $(2aB)^{k^2}$ by Weyl's formula. The loss is at most $a^{kq/100}$ since $q\ge 1000k$. We therefore have at least
\[
                             a^{-3kq/100}Z                         \tag{15}
\]
copies of one type $\rho$ satisfying (14). We have counted $Y$ highest vectors throughout.

## 8. Restoring the sites

For $k\ge2$ we first put scalar powers on the $q$ ordered sites, each at a distinct degree. Decompose the space in (15) by the unordered list of active scalar degrees. This is a decomposition into scalar submodules. Since $|\rho|\le kaB$, a list uses at most $kaB/a^{0.64}$ entries from the interval $[a^{0.64},2a^{0.64}]$. Split the integers in this interval into disjoint sets of $q$ degrees, discarding a final remainder. There are at least $a^{0.4}/3$ sets, more than the preceding bound. Every list avoids an entire set, since $kB\le a^{0.001}$. Fix a set retaining at least $1/a$ of the multiplicity by summing over lists avoiding it.

Assign the $q$ degrees $p_j$ in this set to the ordered sites. Tensor with $\operatorname{Sym}^{p_j}\mathbb C^k$ at site $j$. Symmetrization with the active sites is injective on this tensor product since the chosen degrees identify the sites and are absent on every retained active list. Equivalently, decompose a symmetric power of a direct sum by its occupancies. The total added degree is
\[
                        P=\sum_j p_j\le 2a^{0.88}.
\]
The product of the first $q-1$ dimensions is at least
\[
 \prod_{j<q}\binom{p_j+k-1}{k-1}
       \ge a^{0.63(k-1)(q-1)}\ge a^{0.30kq}.
\]
Here $p_j/(k-1)\ge a^{0.63}$ and $q\ge1000k$. The number of labels times the largest dimension is at most $(2a)^{2k^2}\le a^{kq/100}$. Select one type and take its Cartan component with the last factor. This gives at least $a^{0.29kq}$ copies of a single type $\theta$ of size $P$ with $\theta_1-\theta_2\ge p_q\ge q$. Taking the Cartan component with $\rho$ gives
\[
             \sigma=\rho+\theta,\qquad \sigma_1-\sigma_2\ge q,
              \qquad \sigma_i\le\beta_i-q .
\]
For the last inequality use $\Lambda+P+q\le a/(4B^{101})$ and (14).

For clarity, if the chosen degrees are $p_1,\ldots,p_q$, the independent variables on one site form a direct sum of spaces
\[
    \operatorname{Sym}^{l}\mathbb C^k\otimes
    \operatorname{Sym}^{r}Y,\qquad l,r\ge0.
\]
Here $Y$ also denotes the space of the remaining letters. Grouping summands by $l$, require occupancy one for $l=p_j$. The corresponding factors carry their full $Y$ variables. Projecting to highest weight $\eta$ in all the $Y$ variables then commutes with the scalar tensor product. This explains why the count of copies uses only the scalar dimensions.

### 8.1. Horizontal strips

Use scalar degree one on the $e$ unused sites, with no $Y$ variables. This sector is absent among all the other sites by the degree conditions of Sections 4 and 5, so the symmetric factor $\operatorname{Sym}^e\mathbb C^k$ is retained. For $\sigma\subseteq\beta$, the largest horizontal strip that can be added within $\beta$ has size
\[
       C(\sigma)=\beta_1-\sigma_k-
                    \sum_{i<k}(\sigma_i-\beta_{i+1})_+ .
\]
Indeed the final first row can go up to $\beta_1$ and row $i+1$ up to $\min(\beta_{i+1},\sigma_i)$ independently.

The interlacing lower bounds in (3) give $\kappa_i^0\ge\beta_{i+1}$ for $i<k$. Evaluating the same expression at $\kappa^0$, even if it is outside $\beta$, gives $|\beta|-|\kappa^0|$. The expression is nonincreasing and decreases by at most one per box. By (14),
\[
 \begin{aligned}
 C(\sigma)&\ge a+1-k\Lambda-\sum_i(\sigma_i-\kappa_i^0)_+\\
 &\ge a+1-k\Lambda-P-2a/B^7-3ka/B^{108}\\
 &\ge a-3a/B^7\ge e+q .
 \end{aligned}                                                     \tag{16}
\]
The last step uses $e=a-k-q-d$ and $d\ge a/(2B^6)$.

Reduce the allowed final second row to at most $\beta_2-q$. This costs at most $q$ boxes of capacity. Add a strip of size $e$, using the first row as far as possible and distributing the remainder within the other independent intervals. Call the result $\gamma$. If the entire strip fits in the first row use $\sigma_1-\sigma_2\ge q$ and $\sigma_2\le\beta_2-q$. Otherwise $\gamma_1=\beta_1$ and the new second-row cap applies. Either way $\min(\gamma_1,\beta_2)-\gamma_2\ge q>(k-1)k(k+1)$.

By Pieri this shape occurs for every retained copy. All $N$ sites have positive total degree and scalar degrees at most $H$. By (4) and (15),
\[
                D\ge a^{-3kq/100-1}a^{0.29kq}Z\ge a^{kq/5} Z.      \tag{17}
\]
If $Z=0$ the final inequality follows from surjectivity alone. This proves the comparison for $k\ge2$ by (2).

### 8.2. One scalar letter

When $k=1$ the symmetric powers of the scalar space all have dimension one. We obtain the gain in (17) by varying the ordered degrees themselves. We can take $Z>0$ and use (5), identifying scalar shapes with their degrees. By (3),
\[
           \kappa\le\kappa^0\le m_1-a-1,\qquad e=a-1-q-d.
\]
Decompose the full highest space $\mathcal L$ of (5) by the unordered list of active scalar degrees. For each list assign distinct integer degrees $p_1,\ldots,p_q$ from $[a^{0.64},2a^{0.64}]$ to the ordered sites, avoiding all entries of this list. Give the $e$ unused sites pure scalar degree one. Require
\[
    \gamma=\kappa+e+\sum_{j=1}^q p_j\equiv\beta_1\pmod2 .
\]
There are at least $a^{0.63q}$ assignments for each list. At each step even if we prescribe the parity, there are at least
\[
               a^{0.64}/2-2-q-aB/a^{0.64}\ge a^{0.63}
\]
choices. Only the last parity need be prescribed. Moreover
\[
 \gamma\le m_1-2-q-d+2a^{0.88}\le m_1-\Lambda=\beta_1
\]
by $d\ge a/(2B^6)$. Every output site has positive total degree and scalar degree at most $H$.

For fixed input list and assignment, symmetrization preserves the whole dimension. The degrees $p_j$ identify the ordered sites, and pure degree one without $Y$ identifies the unused ones. When assignments vary, count their possible overlap within any one output list of scalar degrees. This list has at most $aB/a^{0.64}\le a^{0.361}$ entries in the interval, since $\gamma\le m_1$. There are therefore at most $a^{0.361q}$ ordered choices. Deleting the chosen entries and $e$ ones determines the input list. This deletion remains unambiguous at the level of lists if active sites of scalar degree one carry positive $Y$ degree.

Each output list retains at least the maximum of the dimensions contributing to it, hence at least their sum divided by $a^{0.361q}$. Distinct output lists are independent. By (5) we conclude
\[
            \sum_{\gamma} f_\gamma\ge
                   a^{(0.63-0.361-0.02)q} Z ,
\]
where the sum runs over the eligible degrees. There are at most $aB+1\le a^2$ of these. Applying the one-letter recovery lemma at the largest multiplicity gives $D\ge a^{q/5}Z$, as claimed in (17).

In all cases (2) now proves the theorem, with strict inequality when $b>a$, $m_1>a$, $\ell(\lambda)\le a$ and $Z>0$.

## 9. Consequences and limits

### 9.1. Arbitrary intermediate rows

Fix $C>0$, $c>0$ and an integer $K\ge1$. Suppose $a\to\infty$, $b\ge a$ and
\[
       \ell(\lambda)\ge ca,\qquad m_1\le Ca,\qquad m_{K+1}=o(a).
\]
Then $S\le T$ eventually. We may suppose $m_1>a$ by Section 2. Choose an integer $B_1\ge\max(4096,C,1/c,K)$ and let $B_{j+1}=B_j^{110}$. Eventually $a\ge B_K^{2000}$ and $m_{K+1}\le a/B_K^{110}$. At the first $1\le k\le K$ with $m_{k+1}\le a/B_k^{110}$ we have $m_k\ge a/B_k$. For $k=1$ this follows from $m_1>a$. For $k>1$ it follows from failure of the preceding test. Apply (1) with $B=B_k$.

More generally, for any $K\ge1$ and $B_1\ge\max(4096,K)$ the same proof gives the finite criterion
\[
   a\ge B_K^{2000},\qquad \ell(\lambda)\ge a/B_1^6,\qquad
           m_1\le a B_1,\qquad m_{K+1}\le a/B_K^{110}.
\]
The onset grows rapidly with $K$. This criterion permits all the intervening rows to vary without individual lower bounds.

### 9.2. A positive source at full height

Suppose (1) holds, $b>a$, $\ell(\lambda)\le a$, $m_1>a$, and every part from the third row onward is even. Neither $b$ nor $m_1$ has a parity restriction. Then
\[
                  S\ge1,\qquad T-S\ge a^{kq/5}-1 .                \tag{18}
\]
For the second inequality, take $\chi=\nu$ in $Z$, so $|\mu|-|\chi|=m_1>a$. Products of initial minors on nested sets of sites with even exponents yield $I_a(\nu)>0$ by averaging over permutations. The largest minor has size at most $a-2$, leaving a spare site to impose centering. On generic real inputs the summands are nonnegative and some are positive. Apply (2) and (17).

For the first inequality use the finite criterion of Appendix A. Indeed
\[
 \lambda_1-\lambda_2=ab-|\mu|-m_1\ge ab-(k+1)aB-a^2/B^{110}\ge4a .
\]
Its exceptional shape would give $m_{k+1}=m_1-1\ge a$, since $k+1\le a-1$. This contradicts (1).

For example take $b=a+1$, $B=\lfloor a^{1/2000}\rfloor$ and any $1\le k\le B$. Put $m_1=\cdots=m_k=2\lfloor (aB-1)/2\rfloor$, optionally increasing $m_1$ by one. Complete the remaining $a-k-1$ rows with a weakly decreasing list of fours and twos. The first row is determined by the area. For sufficiently large $a$ these are legal partitions of height $a$ satisfying (18). Both the block length and the ratio $m_1/a$ can tend to infinity.

### 9.3. A finite test of the loss bound

The following exact values are outside the numerical hypothesis on $a$. Here $b=a+1$ and $Z'$ is the bound obtained by allowing all horizontal additions of at most $m_1-a-1$ boxes to $\nu$, without requiring interlacing with $\mu$. These additions include the shapes in $Z$ by the branching inequalities in Section 2.1.
\[
\begin{array}{c|r r|r r r|r r}
 \lambda & S & T & D & Z & Z' & D-Z & T-S\\ \hline
 (8,8,8,4,2)&1&2&88&145&280&-57&1\\
 (21,8,8,3,2)&52&182&227&115&156&112&130\\
 (26,10,10,8,2)&1867&6938&12079&9379&17334&2700&5071\\
 (22,12,10,8,2,2)&3939&29064&119223&134617&161242&-15394&25125
\end{array}
\]
For the third example, retaining interlacing changes the sign of the lower bound. The last example shows that the refined bound can still miss a positive gap. The accompanying calculation obtains $S,T$ by counting multisets and applying Weyl alternation. It calculates $D,Z,Z'$ separately by averaging characters on the sum-zero representation.

For a one-letter example, take $(a,b)=(7,8)$ and $\lambda=(36,10,2,2,2,2,2)$. The two loss sums agree at $5$. The computed values are $D=22$, $S=5$, $T=23$. In this case (2) gives $17$ out of the actual gap of $18$.

### 9.4. What still costs degree

The estimate in (16) needs enough active sites to pay for the increased exponent in the distinguished coordinate. Section 8.2 needs them for the added degrees and the determinant factors. Their number is bounded below here by the height of $\eta$ less $q$. For shorter diagrams the same argument would need a different way to cover that cost. A separate restriction is the expense $\Lambda$ in every row in (4). The construction does not give a comparison for a general sequence of widths without the drop required by (1). No conclusion about injectivity of the canonical Foulkes–Howe map is used or asserted.

### 9.5. Related argument

The earlier draft **Ordinary Foulkes multiplicities with several intermediate rows** (17 December 2026) contains the scalar projection method discussed in Section 1.1. It treats all heights under a much tighter bound on $\lambda_2$. The present proof includes its own recovery and dimension arguments. The two ranges overlap.

## Appendix A. A criterion for a positive source

Here we only assume $a\ge3$, $b\ge2$, $\lambda\vdash ab$, $\ell(\lambda)\le a$, $m_1=\lambda_2\ge2$, and every part of $\nu=(\lambda_3,\lambda_4,\ldots)$ even. Use zeros to complete $\mu=(m_1,\nu)$ to length $a-1$. Then
\[
 \boxed{\quad
 \begin{gathered}
    m_1\le b\quad\text{or}\quad\lambda_1-m_1\ge4a\\
    \Longrightarrow\quad
 S>0\quad\Longleftrightarrow\quad
 \mu\ne (v+1,v^{a-2})\ \text{for every even }v\ge2 .
 \end{gathered}
 \quad}                                                          \tag{A1}
\]
The exceptional shape gives $S=0$ for every $b$ for which the first row is legal. Indeed its Schur functor on the sum-zero representation $V$ of the permutation group on $a$ letters is $(\det V)^v\otimes V=V$ as a permutation-group module. Thus $I_a(\mu)=0$.

### A.1. An invariant of degree three per site after homogenizing

For $1\le j\le a-1$ let $\delta(j)=(3,2^{j-1})$. We have
\[
          I_a(\delta(j))=\begin{cases}1&j\le a-2,\\0&j=a-1.\end{cases}  \tag{A2}
\]
The last case was just proved. For $j\le a-2$, take $j$ centered columns $z_1,\ldots,z_j\in V$, put $w=z_1\wedge\cdots\wedge z_j$, and form
\[
                   \sum_{i=1}^a (z_1)_i\,\|\iota_{e_i^*}w\|^2 .
\]
As in Section 3 the norm square denotes the polynomial sum of coordinate squares. The polynomial is symmetric in the sites and highest of shape $\delta(j)$. To see it is nonzero take $z_h=e_1+e_2-2e_{h+2}$ for $1\le h\le j$. Their span on the first $j+2$ positions is perpendicular to the constant vector and $e_1-e_2$. Dividing by $\|w\|^2$, the contraction squares are projector diagonals. The first two are $1-1/(j+2)-1/2$, and the third is $1-1/(j+2)$. The sum after division is $-1$.

For uniqueness, $S_{\delta(j)}V$ is a constituent of $V\otimes W\otimes W$ with $W=\bigwedge^j V$, by the Cartan component. Its invariant dimension is at most that of this tensor product, which is
\[
       \dim\operatorname{End}_{\mathfrak S_{a-1}}W-
       \dim\operatorname{End}_{\mathfrak S_a}W=2-1=1.
\]
Indeed $W$ is self-dual and $V$ is the permutation representation less the trivial one, so the difference follows by restriction to a point stabilizer. The exterior power is irreducible and restricts to two distinct irreducibles, the exterior powers of orders $j$ and $j-1$ of the smaller sum-zero representation.

For a direct verification, the endomorphism algebra of $\bigwedge^j\mathbb C^n$ under site permutations has dimension at most two for $1\le j<n$. In the basis of oriented subsets, an entry for two subsets differing in at least two elements on either side vanishes by a transposition in one difference. Each of the other two orbits supplies at most one parameter. Splitting off the constant line gives two nonzero summands, so each is irreducible and the two are inequivalent. Apply this at $n=a,a-1$.

### A.2. Paying for the degrees at the sites

For an even partition $\omega$ of length at most $a-1$, including the empty partition, set
\[
               c(\omega)=2\left\lceil\frac{|\omega|+\omega_1}{2a}
                                    \right\rceil .
\]
There is a nonzero highest vector of tail $\omega$ at every inner degree $c\ge c(\omega)$. To construct it, pair equal-height columns of height at least two in the diagram with first row $ac-|\omega|$ and tail $\omega$. The first row is legal by the definition of $c(\omega)$. Each pair of height $h$ gives a squared initial determinant on $h$ distinct sites. Assign the sites cyclically, continuing the cycle across pairs. Each pair uses at most $a$ sites. There are $(|\omega|+\omega_1)/2$ site assignments, so no site is used in more than $c(\omega)/2$ pairs.

Pad each site to degree $c$ by the initial letter. The required number of initial letters is exactly the number of columns of height one. Averaging over the sites gives a highest vector nonzero on generic real inputs with positive initial coordinates. For the empty partition use just the pure initial powers.

Suppose now that $\mu$ is outside the exception. If $m_1$ is even let $\omega=\mu$ and $r=0$. If $m_1$ is odd let $r=3$. Choose $j=1$ if $m_1-m_2\ge3$. Otherwise $m_1=m_2+1$, and we take $j$ to be the last position in the run
\[
                           m_2=\cdots=m_j.
\]
In this case $m_2$ is positive and the exclusion ensures $j\le a-2$. Put $\omega=\mu-\delta(j)$ in the odd case. This is a nonnegative even partition. At the end of the run use $m_j-m_{j+1}\ge2$.

The odd case requires one additional factor on the same $a$ sites. By (A2) and the line-degree argument of Section 2, the invariant with tail $\delta(j)$ homogenizes at inner degree three, since its first part is three. Multiply it by the even-tail vector at degree $b-3$. Multiplication here is pointwise in the polynomial ring on the sites. It preserves symmetry, adds the highest weights and has no zero divisors. Thus in both cases we have the finite implication
\[
                 b\ge r+c(\omega)\quad\Longrightarrow\quad S>0 .   \tag{A3}
\]
In particular the same construction at a sufficiently large inner degree gives $I_a(\mu)>0$ independently of $b$. For $m_1\le b$ we have $S=I_a(\mu)$. If instead $\lambda_1-m_1\ge4a$, then $|\omega|+\omega_1\le|\mu|+m_1\le a(b-4)$. Rounding up to an even degree gives $c(\omega)\le b-3$. This proves (A1).

As an example, at $(a,b)=(6,7)$ and $\lambda=(19,9,8,2,2,2)$ take $j=2$ and $\omega=(6,6,2,2,2)$. Here $c(\omega)=4$, so (A3) applies with equality. The directly computed ordinary multiplicities are $S=8$ and $T=77$.
