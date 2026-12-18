# Ordinary Foulkes multiplicities with several intermediate rows

Research draft, revised 17 December 2026. Independent mathematical review and formal verification are pending. The unrestricted problem remains open in this work.

## 1. A comparison without individual intermediate row bounds

For $b\ge a\ge2$ and $\lambda\vdash ab$ write
\[
                      S=[s_\lambda]h_a[h_b],\qquad
                      T=[s_\lambda]h_b[h_a].
\]
Use zero for missing parts. We work over the complex numbers, extending scalars from characteristic zero if necessary.

**Proposed theorem.** Let $K\ge2$ be an integer, set $G=2^{20}K^2$ and suppose $a\ge(2G)^{100K}$. Then
\[
  \boxed{\quad \lambda_2\le(1+1/G)a,\qquad
             \lambda_{K+2}\le\frac{a}{2G^{K-1}}
             \quad\Longrightarrow\quad S\le T .\quad}             \tag{1}
\]
There are no further conditions on $\lambda_3,\ldots,\lambda_{K+1}$, on the height, or on the area of the remaining diagram. The numerical bounds have been chosen to simplify the estimates. For each fixed $K$ this includes all sequences with $\lambda_2=a+o(a)$ and $\lambda_{K+2}=o(a)$ eventually. The parameter $K$ can grow too.

**A second sufficient condition.** Suppose $a\ge2^{4600}$ and $2\le k\le a^{0.001}$. With $G=2^{20}k^2$, it suffices that
\[
   \lambda_2\le(1+1/G)a,\qquad \lambda_3\ge a/8,\qquad
   \lambda_{k+1}\ge a^{0.99},\qquad
   \lambda_{k+2}\le4\lambda_{k+1}/G.
\]
Here the number of intermediate rows can grow as a power of $a$.

The proof retains a highest weight in a block of variables when estimating how much the degree cap can cost. An isometry on monomials then adds one letter. It reduces each old expected exponent by the same small proportion. A bound on the sum of squared infinitesimal actions ensures that projecting near these expectations is injective on the whole input space. The new coordinate may fall anywhere among the old ones when the weights are sorted. One interlacing calculation controls that insertion and also fills the empty sites.

This is an ordinary multiplicity comparison. For background on fixed dimension and the increment method, see [Xuyang Peng, Asymptotic Foulkes’ conjecture in every fixed dimension, Section 2](https://hexagonmath.org/pdf/2612.01518v1). We give the needed increment and lifting arguments in the appendix. The argument does not require any canonical map to have full rank. Section 10 gives examples of strict comparison with nonzero source at full height.

## 2. Finding the last row to keep

Let $m_i=\lambda_{i+1}$. The diagonal is equality. If $\ell(\lambda)>a$ the source is zero by Pieri. For $m_1\le a$ use the general argument in Section 3 with $\mu=(m_1,m_2,\ldots)$. When $m_2<a/8$ and $m_1>a$, Appendix A gives a separate proof valid under the size hypotheses in Section 1. This case can involve many rows as well.

Suppose $b>a$, $\ell(\lambda)\le a$, $a<m_1\le(1+1/G)a$ and $m_2\ge a/8$. Under (1) choose the first $2\le k\le K$ such that
\[
                          u=m_{k+1}\le 4m_k/G.
\]
Such a $k$ exists, since otherwise $m_{K+1}>(a/8)(4/G)^{K-1}\ge a/(2G^{K-1})$. By the minimal choice,
\[
                m_k\ge (a/8)(4/G)^{k-2}\ge a^{0.99},\qquad
                           m_k/G\ge a^{0.983}.                    \tag{2}
\]
In the second sufficient condition take the specified $k$ and $G$ directly. In both settings we only need $m_k\ge a^{0.99}$ and one such drop. Write
\[
 \begin{aligned}
   \lambda&=(ab-|\mu|,\mu),\qquad \mu=(m_1,\ldots,m_k,\eta),\\
   \nu&=(m_2,\ldots,m_k,\eta),\quad u=\eta_1,\quad
   J=m_1-a-1,\quad N=a-k .
 \end{aligned}
\]
Thus $J\le a/G$, and $|\mu|+m_1\le2(k+1)a+8a^2/G<a^2$. All first rows needed in the argument are legal.

**Size conventions.** With $L_a=\log_2 a$ we use throughout
\[
 \begin{gathered}
 L_a\ge4600,\qquad 2^{20}k^2\le G\le a^{0.007},
 \qquad k\le a^{0.001},\qquad \log_2(4a)\le a^{0.005}.
 \end{gathered}                                                     \tag{3}
\]
For (1) use $L_a\ge100K(21+2\log_2 K)$, which gives $G\le a^{0.005}$ and $a^{0.01}\ge(2G)^K$. For the second condition use $2^{20}\le a^{0.005}$. The logarithm bound follows by monotonicity starting at $4600$. In particular $m_k/G\ge a^{0.983}$ in either case.

### 2.1. How the estimates fit together

Deleting one site gives a kernel of dimension $D$. The cap on the degree of a single site can cost up to a second dimension $Z$. Section 3 proves that $D\ge Z$ suffices. The rest of the proof uses two descriptions of symmetric polynomials in $N=a-k$ independent vector arguments.

* Section 4 constructs independent elements in the kernel from one suitable highest weight $\gamma$ on those arguments. The room needed for the construction is the same in every scalar coordinate.
* Sections 5 to 7 start with the space counted by $Z$. They find many copies of a highest weight $\rho$ while spending a controlled number of the arguments and extracting their scalar coefficients.
* Sections 8 and 9 restore those arguments, increase the number of copies and pass from $\rho$ to a suitable $\gamma$. The new multiplicity more than compensates for all the earlier losses.

The key constraint is that a typical scalar coordinate must leave room for the determinant powers in Section 4. Keeping the individual parts of a highest weight in Section 5, then decreasing their expectations in Section 6, provides this room even when the last retained part is much smaller than the first.

## 3. A sufficient gain on centered sites

A site is a vector argument of a polynomial. Use a block of $k$ scalar letters and further letters $Y$ of dimension at least $\ell(\eta)$. Letters transform as the defining representation. Raising replaces a later letter by an earlier one as a derivation. Let $I_j(\xi)$ denote the multiplicity of highest weight $\xi$ in polynomials symmetric on $j$ sites with vector sum zero. These polynomials have unique simultaneous translation-invariant extensions, obtained by subtracting the means.

Write $Z_a^\nu(t)$ for the dimension on $a$ centered sites at degree $t$ in the first scalar letter, highest of shape $\nu$ in all remaining letters. Set
\[
       D=I_{a+1}(\mu)-I_a(\mu),\qquad Z=\sum_{t=0}^J Z_a^\nu(t).
\]
We use
\[
                                T-S\ge D-Z .                       \tag{4}
\]

Indeed restriction by a zero site on centered symmetric polynomials is onto. Extend by subtracting means, then express the result using sums of positive-degree single-site monomials. They generate by expanding products and inducting on the number of distinct sites. Extend each sum to the larger configuration and restrict to its centered locus. Semisimplicity gives surjectivity on highest vectors, so $D$ counts a kernel.

The multiplicity of $(jf-|\mu|,\mu)$ in $h_j[h_f]$ is the dimension counted by $I_j(\mu)$ with the additional requirement of degree at most $f$ at each site in the translation-invariant extension. Homogenize each site with a new first letter to see this. Raising into that letter becomes simultaneous differentiation after dehomogenization.

In the sum-zero permutation representation separate the line of the last coordinate balanced equally by the others. Its complement consists of the sum-zero vectors on the first $j-1$ sites and misses the last independent site. Thus degree on the line controls last-site degree. By matrix Cauchy and branching this degree is $|\mu|-|\xi|\le m_1$ for $\xi$ interlacing $\mu$. In particular for $m_1\le a$ one has $S=I_a(\mu)\le I_b(\mu)=T$.

At $j=a+1$ the last-site cap $a$ suffices by symmetry. Project to the line degrees above $a$. The image remains invariant under permutations of the other $a$ sites. The dimension lost is therefore at most the sum of $I_a(\xi)$ over $\mu_i\ge\xi_i\ge\mu_{i+1}$ with $|\mu|-|\xi|>a$. Each such $\xi$ has $\xi_i\ge\nu_i\ge\xi_{i+1}$ and $0\le|\xi|-|\nu|\le J$. Branching in the first scalar letter bounds this sum by $Z$. Multiplying by the initial pure degree-$a$ form in the symmetric algebra raises the outer degree injectively to $b$. Hence $T\ge I_{a+1}(\mu)-Z$, and $S\le I_a(\mu)$ gives (4).

One way to see the cap estimate explicitly is to choose the last direction to be $v_j-\frac{1}{j-1}\sum_{h<j}v_h$ in independent vector variables $v_h$. The other directions use only differences among the first $j-1$ variables. The largest nonzero degree in the last direction is then exactly the degree in $v_j$, since its highest term survives substitution.

For the comparison with $Z$ it is important that the branching sum can overcount the loss. At $(a,b)=(5,6)$ and $\lambda=(14,8,6,2)$ the recorded exact calculations give
\[
              S=16,\qquad T=32,\qquad D=60,\qquad Z=62.
\]
In this example the estimate (4) alone does not decide the sign. The large-parameter proof below constructs enough elements of the kernel to make (4) effective.

## 4. A lower bound by skew columns

We state the recovery argument in the required rank. Use the new scalar order of $k$ letters throughout this section. Put
\[
 H=\lfloor a^{3/4}\rfloor,\quad E=2\lceil(H+1)/2\rceil,\quad F=2\lceil u/2\rceil,
 \quad \Lambda=(k+1)E+F,\quad \beta_i=m_i-\Lambda .
\]
Then $E>H$, $F\ge u$ and by (2) and (3)
\[
                         \Lambda\le 5\min(m_k,a)/G .                       \tag{5}
\]

Indeed $u\le4m_k/G$, $m_k\le (1+1/G)a$ and $(k+1)(H+2)+1\le\min(m_k,a)/(2G)$.

On $N$ independent sites take symmetric polynomials highest of shape $\eta$ in $Y$, of positive total degree and scalar degree at most $H$ at each site in every monomial. Write $f_\rho$ for the multiplicity of a scalar shape $\rho$ in this representation of $\mathrm{GL}_k$. If
\[
     \rho\subseteq\beta,\qquad
       \min(\rho_1,\beta_2)-\rho_2\ge(k-1)k(k+1),
\]
then
\[
                                D\ge f_\rho .                       \tag{6}
\]

### 4.1. A nonzero factor on the distinguished sites

Write $\tau_i$ for the number of columns of $\beta/\rho$ with at least $i$ boxes. Fill each nonempty column by $1,2,\ldots$ from the top. Row entries increase weakly since the entry in row $i$ and column $j$ is $i-\rho'_j$. Each entry above one has its predecessor above it in the column, giving the lattice reading word. Thus $V_\beta$ occurs in $V_\rho\otimes V_\tau$ by the Littlewood–Richardson rule, where $V_\xi$ denotes the scalar irreducible. The columns indexed by $\rho_2<j\le\min(\rho_1,\beta_2)$ contain row two and miss row one. Therefore $\tau_1-\tau_k$ is at least the stated lower bound, so some adjacent difference of $\tau$ is at least $k(k+1)$.

On $k+1$ centered distinguished sites the scalar columns lie in the $k$-dimensional sum-zero space. Choose a real basis whose first $i$ vectors span a plane with distinct diagonal entries $d_j$ of its orthogonal projector, in the original $k+1$ coordinates. For each pair $j,l$ equality is a proper condition. A plane of dimension $i\le k-1$ can be taken inside the sum-zero subspace with coordinate $l$ zero while containing a vector with coordinate $j$ nonzero. Here $k+1\ge3$. The conditions are polynomial after clearing the Gram determinant. Their finite union misses a basis since a product of nonzero real polynomials is nonzero.

For the wedge $w$ of the first $i$ columns, put $R=\|w\|^2$ and $R_j=\|\iota_{e_j^*}w\|^2$. Use sums of squares of real exterior coordinates, then extend these polynomials to the complex numbers. On independent real columns, $R_j/R$ is the projector diagonal at $j$, as one sees in an orthonormal basis of the plane. Thus
\[
                        \prod_{j<l}(R_j-d_lR)
\]
is nonzero on the chosen basis and zero on every nonidentity permutation of its rows. At the first changed position $j$ the new diagonal is $d_l$ for some $l>j$. This is a polynomial of degree $k(k+1)$ in initial minors of order $i$. Complete the product for $\tau$ using initial minors nonzero at the basis. The permutation sum is nonzero there since only the identity survives. This gives the required symmetric highest vector.

### 4.2. Recovering the free factor

Extend the distinguished vector to arbitrary sites by centering those $k+1$ alone. Couple its scalar representation to the $f_\rho$ copies on the free sites. The $f_\rho$ highest vectors obtained at shape $\beta$ are independent on restriction to the centered distinguished block, by the direct sum on the free factor and injectivity on the distinguished irreducible.

For each ordered distinguished block let $P$ have as rows the scalar coordinates $b_i$ of its first $k$ sites and let $Q$ contain the corresponding $Y$ rows. In each free row substitute
\[
                            Y_l\longmapsto Y_l-b_lP^{-1}Q.
\]
Multiply by all $k+1$ maximal minors of the distinguished scalar matrix, each to power $E$, and also by $(\det P)^F$. Sum over ordered blocks. The substitution commutes with both letter groups. The multiplier transforms by the scalar determinant character of exponent $\Lambda$. The result is invariant under $Y_i\mapsto Y_i+b_iA$ simultaneously for any matrix $A$, since $Q$ changes by $PA$. The determinant weights bring the scalar shape up to $(m_1,\ldots,m_k)$. Hence the result is highest of shape $\mu$.

Each scalar coefficient before the substitution is spanned by products of $u$ initial minors in $Y$. This follows from matrix Cauchy by acting on the site indices of the joint highest product and expanding by multilinearity. Each corrected minor on rows $L$ and initial columns $C$ is
\[
      \det(Y_L-b_LP^{-1}Q)_C
         =(\det P)^{-1}\det\begin{pmatrix}P&Q_C\\ b_L&(Y_L)_C\end{pmatrix}.
\]
Thus $(\det P)^F$ clears all denominators. Every distinguished site retains scalar degree at least $kE$ in every monomial. Each free site retains positive total degree. The centered sum therefore belongs to the kernel counted by $D$.

On the full centered locus set the first $k$ scalar rows to $t$ times a variable basis, set the corresponding $Y$ rows to zero and determine site $k+1$ by centering. The remaining $N$ sites are free. Reduce modulo the sum of the ideals of scalar degree at least $H+1$ at each free site. Every incorrect distinguished set disappears. In any order of the surviving set, $P^{-1}=O(t^{-1})$ at infinity since every $k$ of the basis and the negative of its sum are independent.

The coefficient of $t^{k\Lambda+|\tau|}$ is the original coupled vector evaluated on the distinguished basis and the negative of its sum, times $(k+1)!$ and the basis determinant to power $\Lambda$. All signs agree by evenness. No free monomial of this coefficient is lost by the scalar degree bound. This proves (6).

The use of even powers matters at this last step. Whichever distinguished row is omitted, the leading determinant is the same up to sign. The centered distinguished polynomial is symmetric in those rows, so the sum over the omitted row does not introduce any new cancellation. The input can be recovered from the top coefficient over the open set of bases, which suffices for a polynomial identity.

## 5. What the upper space retains

Return to the letters in $Z$. Write $x$ for the first scalar letter and $B_0$ for the other $k-1$. Put
\[
   C=128k,\qquad A=\lfloor H/(2C)\rfloor,\qquad q=\lfloor a^{3/10}\rfloor .
\]
Assume $Z>0$. We claim that there are integers $e,d,I$, a partition $\xi$ and a space $\mathcal L$ of dimension at least $2^{-10kq} Z$ with these properties.
* There are $d=N-q-e$ active sites, symmetric under their permutations, together with $q$ separate ordered sites retaining only their $Y$ letters. The $e$ sites set aside carry no variables in $\mathcal L$.
* On the active sites the scalar degree at each site is at most $A$. A site in a monomial with $Y$ degree zero has either positive $x$ degree or $B_0$ degree at least three.
* The vectors are highest of shape $\eta$ in the combined $Y$ letters. On the active sites they have $x$ degree $I\le J$ and are highest in $B_0$ of shape
\[
                              \xi\subseteq(m_2,\ldots,m_k).        \tag{7}
\]
In particular they have a common scalar weight. The scalar powers at the ordered sites will be chosen afresh in Section 8.

### 5.1. Separating sites

Choose one summand of $Z$ of largest dimension. Eliminate one site by centering. On $k-1$ more sites set $Y=0$. This is injective. The highest equations in the letters other than $x$ give invariance under adding combinations of $B_0$ to $Y$ at every site. Where the square matrix on the chosen sites is invertible these shifts give the required restriction. Polynomiality extends the conclusion.

We retain all scalar entries at these $k-1$ sites for the moment. On the $N$ other sites the total scalar degree is at most $J+\sum_{i=2}^k m_i\le 2ka$. Thus at most
\[
                 h_{\max}=8kC a^{1/4}\le a^{0.255}
\]
sites have scalar degree above $A$. At most $a/4$ sites have scalar degree above $8k$. Project to a fixed count $h$ of sites above $A$, then take the first $h$ of the $N$ sites to be these and the next $q-h$ to be of degree at most $8k$. For fixed $h$ this last projection is injective by site symmetry. Every orbit of monomials has an ordering meeting the conditions.

On the remaining $N-q$ sites separate off $e$ sites with $Y$ degree zero, $x$ degree zero and $B_0$ degree at most two. Use one value of $e$ and a fixed subset, again by symmetry. Precise dimension losses for these choices are given below.

### 5.2. Retaining highest vectors

All projections so far commute with $\mathrm{GL}(B_0)$ and the group on $Y$. Before taking scalar coefficients, the vectors are still highest of weight $(m_2,\ldots,m_k)$ in $B_0$. Extract scalar coefficients at the $k-1$ chosen sites, the $q$ ordered sites and the $e$ sites, retaining symmetry in the latter set when taking coefficients. On the $d$ active sites select a fixed $x$ grade $I$.

For clarity, decompose the active representation into scalar irreducibles for $\mathrm{GL}(B_0)$. A summand of shape $\xi$ could have contributed only if its tensor product with the scalar representation on the extracted sites contained shape $(m_2,\ldots,m_k)$. The latter representation on the sites is polynomial. The Littlewood–Richardson rule implies (7). This remains a support condition on the extracted coefficients even though they need not be highest vectors in the active variables. The coefficients are still $Y$-highest. The active conditions above are stable under $\mathrm{GL}(B_0)$, so we can select one shape and pass to its full highest space in those conditions, dividing by at most the number of shapes and the dimension of one irreducible.

### 5.3. Counting coefficients

To see why the extracted coefficients can be counted before taking a highest space, let $A_\xi$ denote the full multiplicity space of an eligible active shape at the fixed grades, including the $Y$ condition on all remaining letters. If $B$ is the number of possible scalar coefficients for the separated sites, the joint coefficient map bounds the input dimension at this step by
\[
                      B\sum_\xi \dim V_\xi\,\dim A_\xi .
\]
The bound uses the entire target of the coefficient map. Passing to the largest $\dim A_\xi$ therefore gives a space of actual highest vectors regardless of whether any one extracted coefficient is itself highest.

Here are bounds on all losses. The choices of the grades, $h,e$ cost at most $(4a)^4$. At the $k-1$ sites the scalar coefficient count is at most $(4a)^{k(k-1)}$. On the $e$ sites symmetric powers of the alphabet of degree at most two in $k-1$ letters cost at most $(4a)^{(k+1)^2}$. The $h$ large sites cost at most $(4a)^{kh}$ since each individual coordinate has total degree at most $2a$. At each of the other $q-h$ ordered sites the scalar coefficient count is at most $\binom{9k}{k}\le2^{9k}$. Finally the shape choices and dimensions in (7) cost at most $(4a)^{k+k^2}$ by the Weyl formula. Altogether the loss is at most
\[
           2^{9kq}(4a)^{k h_{\max}+20k^2}\le 2^{10kq}.
\]
For the last step use (3) and $q\ge a^{0.30}/2$. One can use a largest summand whenever a direct sum was taken. If an extraction has several outputs only their combined map needs to be injective. This proves the claim.

## 6. An isometry using one extra letter

We now use the $k$ scalar letters with $B_0$ first and a new letter last. The old $x$ degree is encoded in the new letter. We are constructing a fresh scalar representation, so this order is independent of the order used to bound $Z$.

Use normalized monomials, with distinct degrees orthogonal and the standard invariant inner product on each symmetric power. The derived matrix unit $E_{rs}$ for $r\ne s$ replaces one $s$ by an $r$ with coefficient $\sqrt{(\alpha_r+1)\alpha_s}$. The diagonal operator $E_{rr}$ counts the exponent.

Write $n=k-1$, $p_0=1/(1024k^2)$ and $\delta=p_0/2$. For an input label $(\alpha,i)$ with exponents $\alpha$ in $B_0$ and $i$ in $x$, define a unit vector $U|\alpha,i\rangle$ as follows. The stated probabilities are squared coefficients. Take their positive square roots as coefficients.

* With probability $1-np_0$ use the unmarked output $(\alpha,4i)$.
* For each $1\le j\le n$ allocate probability $p_0$ to marking $j$. Write $\alpha_j=4l+r$, $0\le r<4$. Choose $b=1$ with probability $r/4$, and $b=0$ otherwise. Replace just $\alpha_j$ by $2(l+b)$. For the last exponent use $Ci+s$ or $Ci+C-s$ with equal probabilities, where
\[
                          s=6+4\big(8(j-1)+2r+b\big).
\]

All marked residues satisfy $6\le s<C/2$ and $s\equiv2\bmod4$. The last exponent distinguishes the two kinds of output. In the marked case its quotient and remainder by $C$ determine $i,j,r,b$ and the choice of sign. The modified exponent then recovers $l$. Thus all supports for different input labels are disjoint, proving isometry. Zero-probability terms are omitted.

The map is the identity on the $Y$ part. On inputs of scalar degree at most $A$, output degrees are at most $CA+C+2<H$. Every active pure site has scalar degree at least three after the map. Positive $Y$ degrees remain positive. The conditions on the total scalar degree and on zero $Y$ degree are invariant under all scalar basis changes. We only need stability of this ambient space.

### 6.1. Exact infinitesimal identities

Write $N_x$ for the old $x$-degree operator. On the one-site input space one has
\[
 \begin{aligned}
 U^* E_{jj}U &=(1-\delta)E_{jj} &&(j\le n),\\
 U^* E_{jl}U &=(1-2p_0)E_{jl} &&(1\le j,l\le n,\ j\ne l),\\
 U^* E_{kk}U &=c_0N_x+c_1\,\mathrm{Id},\\
 U^* E_{jk}U &= U^* E_{kj}U=0 &&(j\le n),
 \end{aligned}                                                     \tag{8}
\]
where
\[
              c_0=4(1-np_0)+np_0 C\le5,\qquad
              c_1=np_0 C/2\le1/16 .
\]

Conditional on marking $j$, its exponent has mean $2(l+r/4)=\alpha_j/2$. The mean of the two complementary residues is $C/2$. This proves the diagonal identities by disjointness. A transfer involving the last letter leaves the output support since its exponents are even. For a transfer between old letters the last exponent stays fixed. On a marked component touching either transferred letter the marked exponent would become odd. On every other component the transfer has its original coefficient and the two input labels have matching marking probabilities. Their total mass is $1-2p_0$. These arguments also apply with $n=1$, where there is no transfer between old letters.

## 7. A projection preserving a whole multiplicity space

Apply $U$ at every active site and use the identity on all other letters. Call the tensor isometry $\Phi$. It preserves site symmetry. Define
\[
       w_i=(1-\delta)\xi_i\ (i<k),\qquad
       z=c_0 I+c_1d,\qquad \omega=(w_1,\ldots,w_{k-1},z).
\]
In particular $z\le5a/G+d/16$. Let $\omega^\downarrow$ denote these entries sorted in decreasing order. Put
\[
                        \Delta=3k^2 a^{7/8}.
\]
We claim that orthogonal projection onto the sum of the scalar isotypic components with
\[
                         \|\rho-\omega^\downarrow\|\le\Delta        \tag{9}
\]
is injective on $\Phi\mathcal L$. The norm is Euclidean. We work in the scalar-stable ambient space satisfying the output conditions of Section 6 and the fixed $Y$ highest condition.

### 7.1. A bound for every unit input

Use the trace-orthonormal basis of Hermitian matrices formed by the diagonal units and the real and imaginary Hermitian combinations of opposite matrix units, each normalized by $\sqrt2$. Denote its elements by $X$. Write $T_X$ for the derived action summed over all active sites and $m_X=\operatorname{tr}(X\operatorname{diag}\omega)$. We will prove for every unit $f\in\mathcal L$ that
\[
      \sum_X\|(T_X-m_X)\Phi f\|^2\le 2k^2a+2k^3Ha<\Delta^2.          \tag{10}
\]
First take the part in the tensor product of the one-site images, before imposing any symmetry. Pulling back by $\Phi$ gives the sum of the compressed actions (8). The diagonal terms are exactly $m_X$ on the input. For each old pair $i<j$, the upper matrix unit kills $f$. The squared norm of the lower one on $f$ is $\xi_i-\xi_j$ by adjunction and the commutator. Summing the two Hermitian terms for that pair introduces the factor $(1-2p_0)^2\le1$. This gives the first bound $2k^2a$, including the case of zero active sites.

For a fixed $X$ the parts leaving the one-site image at different sites are pairwise orthogonal. Indeed each is outside that image at exactly its own site and inside it at all others. This holds in the labeled tensor space even when $f$ links different sites. At scalar degree $r$ the one-site action has operator norm at most $r$, by the tensor power realization and $\|X\|_{\rm op}\le1$. Its squared norm is bounded by $Hr$ on this output. Summing over sites uses the expected total scalar degree
\[
                 \sum_{i<k} w_i+z\le 2ka
\]
by (8). Summing over the $k^2$ generators proves (10).

### 7.2. Sorting the expectations

The positive operator $\mathcal C=\sum_X T_X^2$ commutes with the unitary group by invariance of the trace pairing. It is scalar on each irreducible, since each derived action preserves that submodule. Its eigenvalue on shape $\rho$ is at least $\|\rho\|^2$, by evaluating just the diagonal terms at a highest vector. For every weight $\zeta$ of this irreducible we have
\[
              \omega\cdot\zeta\le\omega^\downarrow\cdot\rho
\]
by rearrangement and dominance. Indeed the sum of any $l$ coordinates of the content of a semistandard tableau is at most the number of boxes in its first $l$ rows, by column strictness. Thus on the entire component,
\[
 \sum_X(T_X-m_X)^2=\mathcal C-2\sum_i\omega_i T_{E_{ii}}+
                   \|\omega\|^2\,\mathrm{Id}
                   \ \ge\ \|\rho-\omega^\downarrow\|^2\,\mathrm{Id}.
\]
A nonzero input in the kernel of the proposed projection would contradict (10) after normalization. This proves injectivity. It uses the same threshold for every linear combination in $\mathcal L$.

By (9) the first part is at most $3a$, and (3) implies $3k\Delta\le a^{0.90}\le m_k/G$. Take the entire sum of copies in the ambient space for each eligible $\rho$. Its dimension summed over $\rho$ is at least $\dim\mathcal L$, even though the projected image need not be a submodule. There are at most $(4a)^k$ shapes, each of dimension at most $(4a)^{k(k-1)/2}$ by the Weyl formula. The combined loss is at most $(4a)^{2k^2}\le 2^{kq}$. Hence there are at least
\[
                           2^{-11kq}Z                              \tag{11}
\]
copies of one such shape on the active sites together with the ordered $Y$ factors. In obtaining (11) the only polynomial dimensions divided out are in the scalar letters. The $Y$ highest space retains its full contribution.

### 7.3. Why projection gives a dimension bound

Let $\Pi$ denote the projection in (9). The estimate in fact gives a uniform lower bound
\[
  \|\Pi\Phi f\|^2\ge
     \left(1-\frac{2k^2a+2k^3Ha}{\Delta^2}\right)\|f\|^2 .
\]
Indeed the positive operator just considered preserves all the isotypic components and is at least $\Delta^2$ on the orthogonal complement of the selected ones. The compressed actions on the whole space $\mathcal L$ made the numerator uniform. Estimates on individual input monomials would not alone show this for arbitrary linear combinations.

We will use only the multiplicity in the full isotypic component selected for (11). This permits a further decomposition by the degrees at individual sites, even if that decomposition would split the image of $\mathcal L$.

## 8. Giving the ordered sites distinct degrees

The ordered $Y$ sites must become symmetric with the other sites. We give each a scalar degree that will identify its place, then use the scalar tensor product on these sites to obtain additional copies.

In the space in (11) each irreducible has total scalar degree $|\rho|\le 3ka$. Each active site has a well-defined homogeneous scalar degree on each monomial. Decomposing by the unordered list of these degrees gives a direct sum of scalar-stable spaces, also preserving the highest condition in $Y$.

Use the integers in $[a^{2/3},2a^{2/3}]$, all below $H$. Split them into disjoint sets of $q$ distinct degrees, discarding a final remainder. There are more than $3k a^{1/3}$ sets. Indeed the interval has at least $a^{2/3}/2$ integers and $q\le a^{3/10}$. Each active list uses at most $3ka^{1/3}$ entries from the interval, counted with repetitions. Thus it avoids at least one entire set.

There are at most $a$ sets. Summing multiplicities of the lists that avoid each set and taking a largest sum gives one set for which we retain at least the number in (11) divided by $a$. This choice is made on whole scalar submodules.

Assign the $q$ distinct degrees $p_j$ of that set to the ordered sites. Tensor the $j$th $Y$ factor with the symmetric power of the scalar letters of degree $p_j$. The degrees distinguish these sites from each other and from all active sites. When all site variables are symmetrized the full tensor product therefore embeds. Formally this is the decomposition of a symmetric power of a direct sum according to the counts in the summands. One can equally recover the ordered factors by extracting the prescribed degrees. The total added scalar degree satisfies
\[
              P=\sum_j p_j\le2a^{29/30}< \min(m_k,a)/G.              \tag{12}
\]

### 8.1. Multiplicities from the separate sites

For the first $q-1$ scalar factors the dimension satisfies
\[
 \prod_{j<q}\binom{p_j+k-1}{k-1}
      \ \ge\ a^{0.65(k-1)(q-1)}
      \ \ge\ 2^{16kq}(4a)^{2k^2}.
\]
For the first inequality use $p_j/(k-1)\ge a^{2/3-0.001}$. For the second, $(k-1)(q-1)\ge kq/4$, $L_a\ge4600$ and $q\ge100k$ suffice. The number of shapes times the largest dimension is at most $(4a)^{2k^2}$ by (12) and the Weyl formula. Thus one shape occurs at least $2^{16kq}$ times. Take its Cartan component with the last one-row factor. This gives at least as many copies of a common shape $\theta$ of size $P$ with $\theta_1-\theta_2\ge p_q\ge q$. Here the Cartan component of two irreducibles is the constituent of highest weight equal to the sum, obtained by tensoring highest vectors.

## 9. Filling the remaining sites

The $e$ sites set aside in Section 5 now receive scalar degrees one and two and no $Y$ letters. No active site of $Y$ degree zero has either degree, so symmetrizing preserves these tensor factors. To see independence even with positive sites of the same scalar degrees, also distinguish $Y$ degree zero from positive $Y$ degree in the symmetric-power decomposition.

Put
\[
 r=\min(e,\lceil16a/G\rceil),\qquad
 \sigma=\rho+\theta+(2r,0,\ldots,0).
\]
Use degree two on $r$ sites. The factor $\operatorname{Sym}^r(\operatorname{Sym}^2\mathbb C^k)$ contains the one-row representation of degree $2r$ by polarization. Taking the Cartan component with the new factors of Section 8 yields $\sigma$ in as many copies as retained. It remains to add a horizontal strip of size $e-r$ using the degree-one sites.

### 9.1. The effect of the inserted coordinate

Inserting $z$ into the decreasing list $(w_1,\ldots,w_{k-1})$ makes its $i$th sorted entry at least $w_i$ for $i<k$ and at most $w_{i-1}$ for $i>1$. Also $w_i\le (1-\delta)m_{i+1}$ by (7), and $\delta\ge512/G$. In particular $\sigma_i\le w_{i-1}+\Delta+P\le\beta_i$ for $i>1$, using $\delta m_i\ge512m_k/G$ together with (5), (9) and (12). Since $z\le5a/G+a/16<(1-\delta)m_2$, we have
\[
         \rho_1\le(1-\delta)m_2+\Delta,\qquad
         \sigma_1\le\beta_2-20a/G .                              \tag{13}
\]
For the latter use $\delta m_2\ge64a/G$, $P+2r\le35a/G$, $\Delta\le a/G$ and $\Lambda\le5a/G$.

For a horizontal strip inside $\beta$ the maximum number of boxes one can add to $\sigma$ is
\[
                   L=\beta_1+\sum_{i<k}\min(\beta_{i+1},\sigma_i)
                                      -|\sigma|.
\]
Indeed the final first part can range from $\sigma_1$ to $\beta_1$ and part $i+1$ from $\sigma_{i+1}$ to $\min(\beta_{i+1},\sigma_i)$, independently. By (13) the increase $2r$ in the first row cancels in this formula. For the increases from $\theta$ bound the cost simply by $P$. Since $w_i\le\beta_{i+1}$ and $\rho_i\ge w_i-\Delta$ for $i<k$, while $|\rho|\le\sum_i w_i+z+k\Delta$ with the sum over $i<k$, we obtain
\[
 \begin{aligned}
       L&\ge\beta_1-z-2k\Delta-P\\
        &\ge a-12a/G-d/16 \ \ge\ e-r .
 \end{aligned}                                                     \tag{14}
\]
In the last inequality use $e=a-k-q-d$ if $e>r$. Otherwise no strip is required. The estimate allows the inserted value to be larger than several of the original parts.

### 9.2. The gap and the multiplicity

Add the strip to the first row as far as possible, then distribute any remainder within the intervals above. Write $\gamma$ for the resulting shape. Pieri gives the corresponding constituent. If the whole strip fits in the first row, then $\min(\gamma_1,\beta_2)-\gamma_2\ge\sigma_1-\sigma_2\ge q$. Otherwise $\gamma_1=\beta_1$ and $\gamma_2\le\sigma_1$, so this gap is at least $20a/G$. Both bounds exceed $(k-1)k(k+1)$ by (3).

All sites now have positive total degree and scalar degree at most $H$. We used a common $\theta$ and a common strip for all the copies. Combining (6), (11) and the loss of at most $a$ for the avoided set gives
\[
                  D\ge\frac{2^{16kq}}{a}2^{-11kq}Z
                              \ge 2^{kq}Z .                       \tag{15}
\]
If $Z=0$ then the last bound holds directly by surjectivity. Equation (4) proves both comparisons. In the range of Section 2 using the drop and with $Z>0$, the comparison is strict.

## 10. Width, height and examples

For example let $K=K(a)\ge2$ with $K\log(K+1)=o(\log a)$. Then $\log((2G)^{100K})=o(\log a)$, and $2G^{K-1}=a^{o(1)}$. For any fixed $\theta>0$ the conditions
\[
                 \lambda_2\le a+a^{1-\theta},\qquad
                 \lambda_{K+2}\le a^{1-\theta}
\]
therefore suffice eventually. For fixed $K$ the stronger limits in Section 1 also follow directly from (1).

For a strict family take odd $a$ in (1), $b=a+1$, and even integers
\[
       b=m_1=m_2\ge m_3\ge\cdots\ge m_K\ge a/2,\qquad
                          2\le u\le a/(2G^{K-1}).
\]
For any $1\le s\le a-K-1$ take
\[
            \lambda=(ab-\textstyle\sum_{i=1}^K m_i-us,\
                              m_1,\ldots,m_K,u^s).
\]
The first admissible drop is at $k=K$. The intermediate rows can differ from one another and the diagram can have height $a$.

For a positive source use on $a$ sites the product of initial determinants of each column order at least two of $\lambda$, on nested sets of sites. Complete each site to degree $b$ using the initial letter. The determinant exponents are the row differences starting with $\lambda_2-\lambda_3$, all even. The site average is nonzero by evaluating on real inputs with positive initial coordinates and nonvanishing chosen minors.

Here $J=0$ and $Z=I_a((m_2,\ldots,m_K,u^s))>0$. Take the analogous product over all the columns of this smaller diagram on centered sites. All exponents are even, and the largest determinant uses at most $a-2$ sites, leaving a spare site for centering. Thus the average is nonzero. By (4) and (15),
\[
                         S\ge1,\qquad T-S\ge 2^{Kq}-1 .
\]

### 10.1. Small examples

The accompanying direct calculation uses a multiset recurrence and Weyl alternation for both ordinary coefficients. A separate character average on the sum-zero permutation space gives $D$ and $Z$. For $(a,b)=(7,8)$ it gives
\[
 \begin{array}{c|r r|r r|r}
   \lambda&S&T&D&Z&T-S\\ \hline
   (28,8,8,6,4,2)&438&3137&3137&438&2699\\
   (30,8,8,4,2,2,2)&32&345&356&43&313\\
   (26,8,8,6,4,2,2)&66&1211&1363&218&1145
 \end{array}
\]
These illustrate (4) and the positive-source construction at much smaller parameters. They are outside the large-parameter hypotheses of (1) and (15).

The proof uses a drop to pay for clearing the shear denominators and a small excess of the second row to keep the inserted coordinate affordable in (14). Diagrams with no usable drop, and second rows well above the smaller degree, can still fall outside the argument. The general ordinary conjecture remains unresolved here.

## Appendix A. A small third row

We give a separate argument using only the constants needed here. Assume
\[
 b>a\ge2^{4600},\quad \ell(\lambda)\le a,\quad
 a<m=\lambda_2\le (1+2^{-22})a,\quad w=\lambda_3<a/8 .
\]
Write $\mu=(m,\nu)$, $p=|\nu|$, $J=m-a-1$. In this appendix $x$ is a single scalar letter, and $Y$ consists of all letters after it. Use the definitions of $D,Z$ in Section 3. We have $2m+p<a^2$ since $p\le aw$. This ensures every preceding first row used below is legal.

### A.1. Paying for many occupied sites

Put $N=a-1$. Let $W_d(v)$ count the $Y$-highest vectors of shape $\nu$ in symmetric polynomials on $N$ independent sites of scalar degree $v$, with exactly $d$ sites of positive $Y$ degree in every monomial. The other sites may be empty. We claim
\[
               W_d(v)\le a^{-30}D
       \qquad(d\ge a/3,\quad 0\le v\le3J+8).                     \tag{A1}
\]
Select the $d$ sites first and impose symmetry within them and within the $e=N-d$ others. This identifies the original space with the selected one by restriction to a support profile and symmetrization back. Multiply each of the $e$ pure sites by its own scalar. This step is reversible and makes every site nonempty.

Set $H=\lfloor a/100\rfloor$, let $E$ be the least even integer above $H$ and $F$ the least even integer at least $w$. We still want to add scalar degree
\[
             L=m-2E-F-e-v,\qquad a/7\le L\le d .
\]
Indeed $L=d+J+2-2E-F-v$, $F\le a/8+1$, and $v\le 3a/2^{22}+8$. On the $d$ sites multiply by a monomial symmetric polynomial of shape $\pi\vdash L$. Give $\pi$ a prefix of $v$ parts equal to 64. For each size from 2 to 32 choose a multiplicity independently from 0 to $\lfloor a/2^{16}\rfloor$. Complete with ones. This fits since $64v+527a/2^{16}<a/7$ and $L\le d$. There are at least $a^{30}$ choices since $(a/2^{16})^{31}\ge a^{30}$.

These products give a direct sum. Order monomials lexicographically, first by the $d$ scalar exponents on the selected sites. The leading vector of those exponents in any nonzero input is decreasing weakly by symmetry, so all entries after $v$ are zero. Multiplication adds the padded vector $\pi$ to this leading vector. Its entries after $v$ identify the choice of $\pi$ even in a linear combination of inputs for that choice. Every multiplier is injective and the distinct leading terms cannot cancel. Symmetrize over all $N$ sites. The two groups are recoverable by positive and zero $Y$ degree, and every scalar exponent is at most $v+64\le H$.

For completeness, the one-letter recovery now uses two distinguished sites $i,j$ on $a+1$ sites. For the resulting free polynomial $f$, sum over ordered pairs the expression
\[
           x_i^{E+F} x_j^E\, f\big((x_l,Y_l-x_lY_i/x_i)_{l\ne i,j}\big).
\]
There are at most $w$ denominator factors since each of the $w$ initial minors in $Y$ changes by a rank-one substitution. This is polynomial, is invariant under $Y_l\mapsto Y_l+x_l A$ simultaneously, and is highest of shape $\mu$. It vanishes on a zero site. On centered sites take $x_1=t,Y_1=0$, eliminate site 2 and reduce modulo $x_l^{H+1}$ for $l\ge3$. Only the first pair in either order survives, and the coefficient of $t^{2E+F}$ is $2f$ by evenness. This proves (A1).

### A.2. Increments and the initial pure power

Write $M_{j,c}=[s_{(jc-|\mu|,\mu)}]h_j[h_c]$. For $a<n\le b$ let $K_n=M_{n,a}-M_{n-1,a}$ and $C_n=M_{a,n}-M_{a,n-1}$. We have
\[
       T-S=\sum_{a<n\le b}(K_n-C_n),\qquad
       K_n\ge0,\qquad C_n\le Z_{a-1}^\nu(m-n).                   \tag{A2}
\]
A negative grade gives zero. The first identity telescopes. Multiplication by the first pure power is injective. For $C_n$ take the term of degree $n$ at the last site in Section 3. Its kernel is the preceding cap space. Simultaneous translation invariance gives translation invariance of this term in the other sites by comparing top degrees. Horizontal Pieri bounds the image by the sum of $I_{a-1}(\zeta)$ with $\mu/\zeta$ a horizontal strip of size $n$. Branching in $x$ gives the last bound as in Section 3.

Here is the lifting argument for $K_n$, following the degree-one cohomology calculation in [Peng, Lemma 2.2](https://hexagonmath.org/pdf/2612.01518v1#page=5). Write $U=\langle x,Y\rangle$. With initial letter $x_0$, put
\[
 \mathcal P=\operatorname{Sym}(\operatorname{Sym}^a(\mathbb C x_0\oplus U)),
 \qquad z_0=[x_0^a],\qquad \mathcal F=\mathcal P/(z_0).
\]
A bracket denotes one generator, of site degree one. In $\mathcal F$ suppress the powers of $x_0$ and use generators $[x^iY^\alpha]$ of ordinary degrees 1 through $a$. Raising into $x_0$ differentiates within a bracket and drops constants. Then $K_n$ counts the $U$-highest vectors of shape $\mu$ in site degree $n$ of $\mathcal F$ killed by these derivatives.

Indeed use the complex on $\mathcal P_j\otimes\bigwedge^\bullet U$ with differential $\partial=\sum_i E_{0i}\epsilon_i$ where $\epsilon_i$ wedges the corresponding basis letter. The differential commutes with $\mathrm{GL}(U)$ and squares to zero. With the unitary metrics $E_{0i}^*=E_{i0}$ and $\epsilon_i^*=\iota_i$. In exterior degree one the commutators give
\[
 \partial\partial^*+\partial^*\partial
   =\sum_i E_{i0}E_{0i}+E_{00}
       -\sum_{i,j}E_{ji}\otimes\epsilon_i\iota_j .
\]
On the component of type $\mu$ at site degree $n-1$ the middle term is $(n-1)a-|\mu|+1$. If the polynomial type is $\zeta$, Pieri gives $\mu=\zeta+\square_h$. The last sum without its minus sign acts by $\mu_h-h$. In fact it is half the difference between the tensor product Casimir and the two separate Casimirs for $U$, since $\epsilon_i\iota_j$ acts as a matrix unit on $U$. On type $\zeta$ the eigenvalue of $\sum E_{ij}E_{ji}$ is $\sum_i\zeta_i(\zeta_i+\dim U+1-2i)$ by applying it to a highest vector. Subtraction gives the claimed scalar. The Laplacian is therefore at least $(n-1)a-|\mu|-m+2>0$. Closed one-cochains in this component are boundaries.

Lift a degree-zero cocycle of type $\mu$ in $\mathcal F_n$ to the same type in $\mathcal P_n$. Its differential is $z_0$ times a closed one-cochain in the preceding site degree. Subtract $z_0$ times a primitive to get a cocycle lift. The kernel on cocycles is $z_0$ times the preceding cocycles, since $z_0$ is invariant under the raising operators and is a nonzero divisor. Taking $U$-highest vectors is exact by semisimplicity. This proves the description of $K_n$.

### A.3. Three contributions

For $r=0,1,2$ define
\[
 G_r=\operatorname{Sym}^r\left(\bigoplus_{j\ge2}\operatorname{Sym}^j Y\right),
 \qquad Z_j^{[r]}(u)=[s_\nu]G_r Z_j(u).
\]
Here $Z_j(u)$ is the $Y$ character on $j$ centered sites at scalar degree $u$. We use $Y$ also for the span of its letters, take products of characters and restrict all series to the required total degree. In particular $Z_j^{[0]}=Z_j^\nu$. Put $s=a+1-w-4$. For $a<n\le\min(m,b)$ and $t=m-n$ we claim
\[
                    K_n\ge\sum_{r=0}^2 Z_{s-r}^{[r]}(t+r).        \tag{A3}
\]

Let $X,U_i,V_i$ act in brackets by $\partial_x,\partial_{Y_i},x\partial_{Y_i}$ respectively, dropping constants. They extend by the product rule. In addition to the $Y$-highest condition we need the joint kernel of these operators. Put $P=[x]$ and set the linear brackets $[Y_i]$ to zero to obtain the quotient $\mathcal R$. The derivatives $X,U_i$ descend. We first construct solutions for these derivatives in $\mathcal R$ with $n-w$ sites and scalar degree $m-w$.

To restore $V_i$ invariance multiply by $P^w$ and in each bracket substitute $Y\mapsto Y-x[Y]/P$. This is well defined after inverting $P$ since the discarded linear brackets go to zero. The shift is taken with independent parameters before inserting the bracket ratios. The denominators divide $P^w$ on shape $\nu$ by the rank-one minor argument of A.1, applied to polarized sites before passing back to brackets. The lift has the desired two degrees and is invariant under $Y\mapsto Y+xA$. On this invariant space restriction to $[Y]=0$ is injective because each configuration with $P\ne0$ can be moved to the slice. The $U_i$ commute with the $V_i$, and $[X,V_i]=U_i$. Consequently $U_i$ kills the lift by restriction, then so does $X$. Restriction recovers the input times $P^w$, proving independence.

To construct the solutions put $L_0=a-w-1$ and bound each scalar exponent by $L_0+1$. One may work first with unrestricted $Y$ degrees since the degree at each site on shape $\nu$ is at most $w$ by Pieri. The total cap $a$ therefore holds. Separate $s$ sites by the count $r$ of zero scalar exponents. Such sites have $Y$ degree at least two in $\mathcal R$. A positive site has scalar exponent $1+h$, $0\le h\le L_0$. Subtract one per site in recording the scalar grade, so that at shifted grade $t$ the sum of the indices $h$ is $t+r$.

The $U_i$ preserve $r$. On the $j=s-r>0$ positive sites use ordinary translation in $Y$. On the other sites use translation modulo the constant and linear terms, which form a translation submodule. The joint $U_i$ kernel identifies with the $G_r$ factor times functions on the positive sites with $Y$ centered and the scalar indices unrestricted within their bounds. Restrict to zero mean on the positive sites. To invert, translate all sites by minus this mean and project away the low terms on the zero-exponent sites. The mean depends only on the positive sites, so this is well defined on the quotient. For $j=0$ just keep the translation invariants in the zero-exponent factor.

Write $X=X_0+X_1$ where $X_0$ preserves $r$ and $X_1$ increases it by one. Both preserve the $U_i$ kernel. On the positive sites $X_0$ lowers $h$ with factor $h+1$ when $h>0$, and kills index zero. For $r=0,1,2$ the bound on $h$ is inactive at indices summing to $t+r\le J+2<L_0$. The kernel of $X_0$ in this grade has dimension at least $Z_{s-r}^{[r]}(t+r)$ by rank and nullity. Indeed the difference of the current and preceding dimensions removes the independent scalar mean on the $j$ positive sites.

Append four pure scalar sites with the same chains, initially as a separate symmetric tensor factor. At each fixed $r$ the part of the total derivative preserving $r$ surjects from shifted grade $t$ to $t-1$. Each chain is the lowering chain of a binary form of degree $L_0$ after rescaling. The symmetric subspaces and $Y$ multiplicities commute with this action. The ordinary index $t+r$ is at most $J+s\le2L_0\le(4+j)L_0/2$. Each irreducible $\mathfrak{sl}_2$ string thus covers the previous weight, also for $j=0$.

Tensor an initial kernel vector at $r=0,1,2$ with $P^4$. Its derivative has only the term at the next $r$. Subtract a preimage there under the surjection just proved and repeat up to $r=s$. Multiply the factors in $\mathcal R$. This commutes with the derivatives and preserves $r$ since the pure factors have positive scalar exponent. Multiply further by $P^{n-a-1}$, which the derivatives kill. The site count is now $n-w$ and the shifted grade is $t$. In a relation, the smallest initial $r$ present still has leading component given by multiplication by a power of $P$ in a polynomial ring. This is injective. Restoring $V_i$ invariance proves (A3).

### A.4. Restriction and conclusion

For $0\le r\le2$ and $0\le u\le J+r$ we have
\[
 0\le Z_{a-r}^{[r]}(u)-Z_{s-r}^{[r]}(u)\le a^{-28}D .             \tag{A4}
\]
To see this, telescope restriction by a zero site. At $\ell$ sites its centered kernel is spanned by images of orbit sums occupying all sites. On independent sites this follows from the orbit basis. For the centered quotient, lift a kernel element to a symmetric polynomial. Its restriction belongs to the ideal of the sums of letters. Express it with those generators and average the coefficients over the $\ell-1$ sites. Lift these coefficients symmetrically and subtract the corresponding element of the ideal upstairs. This leaves an independent lift with zero restriction. The argument preserves grades and passes to products with $G_r$ and to the highest spaces by semisimplicity.

For $s-r<\ell\le a-r$ use the occupied sums on $\ell$ independent sites, except that at $\ell=a-r$ eliminate the last site by centering. Every unchanged site is still occupied. This leaves between $s-r$ and $N-r$ occupied sites. At least $s-r-u\ge a/3$ have positive $Y$ degree. Insert the $r$ additional $G_r$ sites at scalar exponent $u+1$, which was absent, and pad to $N$ sites with empty ones. The newly inserted sites and the empty ones are identifiable, so this is injective on the indicated independent support spaces. The new grade is $u+r(u+1)\le3J+8$. Apply (A1) for each count $d$ of positive $Y$ degrees after insertion. There are at most $a^2$ choices of $\ell,d$, proving (A4).

If $p\le a/2$ the $r=0$ loss is zero, since $p+J<s$ and so no occupied sum in this range exists. Then (A2) and (A3) suffice for $T\ge S$. Suppose now $p>a/2$. Put
\[
              R=Z_{a-1}^{[1]}(J+1)+Z_{a-2}^{[2]}(J+2).
\]
Using $r=0$ for all $n\le m$ in (A2), and $r=1,2$ also at $n=a+1$, (A3) and (A4) give
\[
                  T-S\ge R-a^{-26}D .                             \tag{A5}
\]
Here $Z_{a-1}^\nu(t)\le Z_a^\nu(t)$, at most $J+3$ errors occur, and $C_n=0$ for $n>m$.

We finish by bounding $Z$ in (4). Work in the translation-invariant extensions on $a$ independent sites. Call a site nonlinear in a monomial if its $Y$ degree is at least two. At grade $t<J$ extract the nonlinear terms at the last site, separating its scalar degree $i$. At $t=J$ do the same only for $i>0$. Put the other sites on their centered locus. For each $t,i$ the image has dimension at most $Z_{a-1}^{[1]}(J+1)$. Keep all nonlinear degrees in $G_1$ and multiply the remaining function by an invariant scalar polynomial of degree $J+1-t+i\ge2$. Products of power sums of degrees two and three work on at least three centered sites, and multiplication is injective there.

On the common kernel these same terms vanish even with the other sites independent. Indeed translate all sites by minus the mean of the others. Translation can only decrease the two last-site degrees, and the tested set is closed under increasing either degree. By symmetry the conclusion holds at every site. At $t=J$ each nonlinear site on the kernel thus has scalar degree zero. Extract the terms nonlinear at both of the last two sites and center the rest. This image has dimension at most $Z_{a-2}^{[2]}(J+2)$ by symmetry in the extracted sites and multiplication by the centered power sum of degree two. The same translation argument on the two sites gives at most one nonlinear site in each remaining monomial.

Each site carries at most $w$ letters of $Y$ by Pieri. Hence at least $p-w$ sites have positive $Y$ degree in the remaining terms. Eliminate the last site by centering. The resulting independent polynomials still have at least $p-w-1\ge a/3$ such sites. Applying (A1) for each $d,t$ bounds the remaining dimension by $a^{-28}D$. There were at most $(J+1)^2$ first extractions and one second extraction, so
\[
                     Z\le a^2R+a^{-28}D .
\]
Combine (4) and (A5) with respective weights $2a^{-26}$ and $1-2a^{-26}$. The coefficients of both $D$ and $R$ in the resulting lower bound are nonnegative. This concludes the small-third-row argument and completes (1).
