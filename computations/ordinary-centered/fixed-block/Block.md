# Ordinary Foulkes multiplicities with a growing block of wide rows

Research draft, 16 December 2026. Independent mathematical review and formal verification are pending. The unrestricted problem remains open in this work.

## 1. A block of rows across the cap

Work over the complex numbers, extending scalars from characteristic zero if necessary. For a partition $\lambda$ of $ab$ write
\[
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
\]
Set missing parts equal to zero. Fix an integer $k\ge3$. Put
\[
 \lambda=(ab-|\mu|,\mu),\qquad
 \mu=(m_1,\ldots,m_k,\eta),\qquad u=\eta_1,\qquad p=|\eta|.
\]
Thus the block starts at the second row of the full diagram.

**Proposed theorem.** There exist $\epsilon_k>0$ and $a_0(k)$ such that for all $b\ge a\ge a_0(k)$ one has
\[
 \boxed{\quad m_1\le(1+\epsilon_k)a,\quad
 m_k-u\ge\left(1-\frac{9}{1000k}\right)a
                 \quad\Longrightarrow\quad S\le T .\quad}       \tag{1}
\]
There is no additional height bound. In particular, any fixed number $k\ge3$ of rows immediately below the first can have lengths $a+o(a)$, with a remaining diagram of width $o(a)$ and up to $a-k-1$ rows. Section 8 gives explicit, conservative choices allowing $k$ to grow. Already for $k=3$ the sufficient starting value has $8{,}108$ digits.

For $k=2$ the companion [three-site argument](../three-sites/Boundary.md) gives a wider explicit interval. Here $k=3$ permits the fourth row itself to exceed $a$. Section 9 gives strict examples with nonzero source at every height from $k+2$ to $a$.

We work with symmetric polynomials on vector arguments called sites. Use a space $B$ of $k$ scalar letters $x_1,\ldots,x_k$ and further letters $Y$ of dimension at least $\ell(\eta)$. The letters transform as the defining representation. A raising operator replaces a later letter by an earlier one as a derivation. The scalar degree means the total in $B$.

We remove $k$ sites when bounding the cost of the cap. We add $k+1$ sites to construct copies in a restriction kernel. The hard part is fitting the first part of the intervening scalar highest weight inside $m_k$. For this we balance exterior powers of spaces of monomials, including incomplete homogeneous pieces.

## 2. The two dimensions

The diagonal is equality. Length above $a$ gives zero source by Pieri. If $m_1\le a$ the centered argument below gives the result immediately. Assume henceforth that $b>a$, $\ell(\lambda)\le a$, $a<m_1\le(1+\epsilon_k)a$ and the other conditions of (1) hold. We take $\epsilon_k\le1/(4\cdot10^4 k^2)$. Thus $u\le a/(100k)$ and $|\mu|+m_1\le2(k+1)a+a^2/(100k)<a^2$ eventually. Put
\[
  N=a-k,\qquad J=m_1-a-1,\qquad \nu=(m_2,\ldots,m_k,\eta).
\]
Let $I_j(\xi)$ count highest vectors of weight $\xi$ in polynomials symmetric on $j$ sites centered by setting the sum of the site vectors to zero. Let $Z_a^\nu(t)$ count such symmetric polynomials on $a$ centered sites of degree $t$ in $x_1$ and highest of shape $\nu$ in all remaining letters. Set
\[
 D=I_{a+1}(\mu)-I_a(\mu),\qquad Z=\sum_{t=0}^J Z_a^\nu(t).
\]
We need the elementary comparison
\[
                             T-S\ge D-Z .                           \tag{2}
\]
Here is a proof. Restricting by a zero site is onto on centered invariants. Extend by subtracting means and use the generators given by sums of single-site monomials of positive degree. They generate by expanding products and inducting on the number of distinct sites, and each extends to a larger set of sites. Semisimplicity passes surjectivity to highest vectors. Thus $D$ counts a kernel.

The multiplicity of $(jf-|\mu|,\mu)$ in $h_j[h_f]$ is the subspace counted by $I_j(\mu)$ with degree at most $f$ at every site in the translation-invariant extension. Indeed homogenize at each site using a new first letter. Raising into that letter becomes simultaneous translation after dehomogenization. In the sum-zero permutation representation isolate the direction of the last site, with the other $j-1$ coordinates equal. Its complement consists of sum-zero vectors on those first $j-1$ sites. The degree in this direction controls the degree at the last independent site. Matrix Cauchy and branching show it is $|\mu|-|\xi|\le m_1$, where $\xi$ interlaces $\mu$. This gives $S=I_a(\mu)\le I_b(\mu)=T$ if $m_1\le a$.

At $j=a+1$ the last-site cap $a$ suffices by symmetry. For each degree above it, the projection has dimension at most the sum of $I_a(\xi)$ for the corresponding $\xi$. Each such $\xi$ interlaces $\nu$ and $0\le|\xi|-|\nu|\le J$. Branching in $x_1$ bounds their full sum by $Z$. Multiplying by a pure power of the new letter in the symmetric algebra on degree-$a$ forms increases the outer degree to $b$ injectively. Thus $T\ge I_{a+1}(\mu)-Z$ and $S\le I_a(\mu)$, proving (2).

### 2.1. An upper bound on independent sites

Let $\mathcal U$ be the symmetric space on $N$ independent sites, highest of shape $\eta$ in $Y$, with scalar multidegrees bounded by $(J,m_2,\ldots,m_k)$ coordinatewise. Empty sites are allowed. Then
\[
                          Z\le a^{O_k(1)}\dim\mathcal U .              \tag{3}
\]
In $Z_a^\nu(t)$ eliminate one site by centering. On $k-1$ more sites set $Y$ equal to zero. This is injective because the highest equations imply invariance under adding linear combinations of $x_2,\ldots,x_k$ to each further letter, simultaneously at all sites. Where the corresponding square matrix on the $k-1$ chosen sites is invertible, those combinations can prescribe zero there. Polynomiality extends the conclusion. Take coefficients of the $k(k-1)$ retained scalar entries. Each degree is at most $2a$, and the coefficients belong to $\mathcal U$. This proves (3), including the sum over $t$.

## 3. Adding one more site than we removed

Let $H$ be a nonnegative integer, and let $E>0$ and $F\ge0$ be even integers satisfying
\[
                 E+F\ge u,\qquad kE+\min(0,F-u)\ge H+1,\qquad \Lambda=(k+1)E+F.
\]
On the $N$ independent sites take polynomials symmetric in the sites, highest of shape $\eta$ in $Y$, with positive total degree and scalar degree at most $H$ at each site in every monomial. The result is a representation of $\mathrm{GL}(B)$. Write $f_\rho$ for its multiplicity at $\rho$.

**Finite lower bound.** For $k\ge2$ and a fixed $\rho$ with at most $k$ parts one has
\[
 D\ge f_\rho\quad\text{if}\quad
 \rho_1\le m_k-\Lambda,\qquad
 \rho_1-\rho_k\ge(k-1)((k+1)!-1).                                 \tag{4}
\]

### 3.1. A symmetric highest vector on the distinguished sites

Put $\beta_i=m_i-\Lambda$ and $\tau_i=\beta_i-\rho_{k+1-i}$ for $1\le i\le k$. This is a nonnegative dominant weight with an adjacent difference of at least $(k+1)!-1$. On $k+1$ sites we need a symmetric scalar highest polynomial of weight $\tau$ whose restriction to the centered locus is nonzero.

View the centered scalar matrix as $k$ columns in the sum-zero space $V$ on $k+1$ entries. Take an index $i$ of the large difference. There is an $i$-plane in $V$ with trivial stabilizer in the permutation group. Indeed no nonidentity permutation acts as a scalar on $V$, by considering all the differences of coordinate vectors. An operator preserving every $i$-plane would preserve all lines by intersection, hence be scalar. Each fixed-plane locus is therefore proper and closed. Their finite union misses a plane since the Grassmannian is irreducible.

Choose a basis of $V$ beginning with that plane. For each nonidentity permutation take a linear functional on $\bigwedge^i V$ vanishing on the permuted first $i$ columns wedged together and nonzero on the original wedge. This is possible since the two exterior lines are distinct. Use these factors among the $\tau_i-\tau_{i+1}$ initial minors of order $i$, allowing linear combinations. Fill all other factors at each order $j$ with linear forms nonzero on the corresponding initial wedge, with $\tau_{k+1}=0$. The product is highest of weight $\tau$ and its permutation sum is nonzero at the chosen basis. This gives the required polynomial. On arbitrary distinguished sites extend it by centering those sites alone.

**A smaller gap at one end.** In place of the spread in (4) one can require $\rho_1-\rho_2\ge k(k+3)/2$. This forces $\tau_{k-1}-\tau_k$ at least that large. Projectively $\bigwedge^{k-1}V$ is the standard space $V$, by the invariant dot product and a determinant twist. Every nonzero exterior vector here is decomposable.

Choose its representative $v$ in $V$ with nonzero coordinates of distinct absolute values over the reals. With $Q(z)=\sum_i z_i^2$, take the homogeneous polynomial
\[
     \prod_{j=2}^{k+1}\left(Q(v)z_1^2-v_j^2 Q(z)\right)
     \ \prod_{i=2}^{k}\prod_{j=i+1}^{k+1}(v_1 z_i-v_j z_1) .
\]
The first product forces the first coordinate to stay fixed for a surviving permutation. The second kills the first subsequent displacement. The value at $v$ is nonzero, and the determinant twist does not change vanishing. This supplies the separating factor of degree $2k+k(k-1)/2$ required above.

### 3.2. Coupling and recovery

Write $V_\sigma$ for the irreducible scalar representation of highest weight $\sigma$. The tensor product $V_\rho\otimes V_\tau$ contains $V_\beta$. Indeed $V_\tau$ is the Cartan component of $V_\rho^*\otimes V_\beta$, so tensor adjunction gives the assertion. Fix a highest vector realizing this coupling, using the copy from Section 3.1 on the distinguished sites. For $f_\rho$ independent copies on the free sites the coupled vectors remain independent on restriction to a centered distinguished block. This follows by direct sum on the free factor and injectivity on the distinguished irreducible factor.

For each ordered block of $k+1$ distinguished sites let $P$ have as rows the scalar coordinates $b_i$ of its first $k$ sites. Let $Q$ have the corresponding rows $Y_i$. At each free site $l$ substitute
\[
                  Y_l\longmapsto Y_l-b_l P^{-1}Q .
\]
Multiply by the product of all $k+1$ maximal minors of the distinguished scalar matrix, each to power $E$. Multiply also by $(\det P)^F$ and sum over ordered blocks. This is equivariant in the scalar letters and in the further letters separately, and invariant under $Y_i\mapsto Y_i+b_i A$ simultaneously for any matrix $A$. Each minor contributes weight $(1,\ldots,1)$. The output is thus highest of shape $\mu$.

The coefficients in the further letters are sums of products of $u$ initial minors. This follows by matrix Cauchy, translating a joint highest product on the site indices and expanding by multilinearity. For a row list $L$ and initial columns $C$ the corrected minor is
\[
      \det(Y_L-b_LP^{-1}Q)_C
        =(\det P)^{-1}\det\begin{pmatrix}P&Q_C\\ b_L&(Y_L)_C\end{pmatrix}.
\]
Thus a power $u$ of $\det P$ clears denominators. This is why the extra power $F$ is attached just to the pivot minor. In every monomial each of the first $k$ distinguished sites has scalar degree at least $kE+F-u$ and the remaining one has at least $kE$. Indeed every site occurs in exactly $k$ of the maximal minors. Both lower bounds exceed $H$. Free sites retain positive total degree. The centered sum therefore lies in the kernel counted by $D$.

On the full centered locus set the first $k$ scalar rows equal to $t$ times an indeterminate basis, set the corresponding $Y$ rows to zero and determine site $k+1$ by centering. The remaining $N$ sites are free. Reduce modulo the sum over free sites of the ideals of scalar degree at least $H+1$ at that site. Every incorrect distinguished set vanishes. In each surviving order $P^{-1}=O(t^{-1})$ at infinity, since any $k$ of the basis vectors and the negative of their sum are independent. The correction contributes no leading term.

At power $k\Lambda+|\tau|$ of $t$, the remaining coefficient is the original coupled vector with distinguished rows the basis and the negative of its sum, multiplied by $(k+1)!$ times the basis determinant to power $\Lambda$. All signs agree by evenness. The free scalar degree cap means that nothing here is lost in the quotient. This proves (4).

**Additive version.** It suffices that $\rho_1\le m_k-\Lambda$ and $I_{k+1}(\tau)>0$. The spread in (4) only furnished the latter. For fixed $H,E,F$ we may add $f_\rho$ over all such $\rho$. At the highest power of $t$ in any relation the free variables distinguish different scalar isotypic components. Within each component we just proved independence. Descend in the power of $t$ to finish.

## 4. Counting monomials in one extra variable

For $r\ge1$ let $B_r(n)$ be the sum of the degrees of the $n$ cheapest distinct monomials in $r$ letters, including the constant. For $k\ge3$ we claim that
\[
 B_k(n)\le 2n+c B_{k-1}(n),\qquad
                  c=\frac{100k-201}{100(k-1)} .                    \tag{5}
\]
The point is the strict inequality $2+c(k-1)=k-0.01<k$.

Indeed, by summing the deficits below a trial degree $t$,
\[
                B_r(n)=\max_{t\ge0}\left(nt-\binom{t+r}{r+1}\right)
\]
with integer $t$. Equality is attained at the degree of the last chosen monomial. For $t\le2$ there is nothing to prove. For $t\ge3$ take $s=\lceil(t-2)/c\rceil$. It is enough to show
\[
                     R=c\binom{s+k-1}{k}\bigg/\binom{t+k}{k+1}
                       \le1 .                                      \tag{6}
\]
If $s\le t$ this follows from $c(k+1)/(t+k)<1$. Otherwise
\[
 R\le\frac{c(k+1)}{t+k}(1+k/t)^{s-t}.
\]
Put $x=t/k$. Using $c(k+1)<k$ and $s-t\le(1/c-1)t+1-2/c$ gives
\[
           \log R<-\log(1+x)+\frac{101k}{100k-201}-\frac1x .
\]
For $k\ge7$ the middle term is at most $3/2$, while
\[
              \log(1+x)+1/x\ge 2x/(2+x)+1/x\ge3/2 .
\]
The first inequality follows by differentiation and the second by $(x-2)^2\ge0$. For $3\le k\le6$, $x\ge27$ suffices since $\log28>3.1$. For the remaining integers the maxima of $R$ over $3\le t<27k$ are as follows, rounded up to three decimals.
\[
\begin{array}{c|rrrr}
  k&3&4&5&6\\ \hline
  t\text{ attaining the maximum}&8&10&11&14\\
  R\text{ at most}&0.683&0.604&0.578&0.559
\end{array}
\]
This finite check can be performed using just integers. For each indicated $t$, divide $100(k-1)(t-2)$ by $100k-201$, rounding up to obtain $s$. Compare the numerator and denominator of (6) by cross multiplication. This proves (5).

### 4.1. A finite check of the additive bound

For $a=21$, $b=22$, $\mu=(22,22,22)$, take $k=3$, $H=5$, $E=2$ and $F=0$. The tail is empty. For each $\rho_1\le14$ test $I_4((14-\rho_3,14-\rho_2,14-\rho_1))>0$ by the character average on the sum-zero representation. Extract $f_\rho$ by Weyl alternation in three variables from
\[
       [z^{18}]\prod_{1\le |v|\le5}(1-zX^v)^{-1},
                    \qquad v\in\mathbb Z_{\ge0}^3 .
\]
There are $207$ nonzero contributions. The largest is $589{,}730$. Their sum is $4{,}530{,}850$ and $Z=1{,}753{,}676$, proving $T-S\ge2{,}777{,}174$ by (2). Full four-letter multiset counts with the Weyl denominator give
\[
             S=257{,}328{,}774{,}833,\qquad T=276{,}933{,}012{,}746 .
\]
The finite check uses Sections 2 and 3 alone. At $a=19$, $b=20$, the analogous choice gives $338{,}552$ against $Z=440{,}272$ and is inconclusive.

## 5. Balancing the scalar representation

Fix a positive integer $L$. Take $M=\binom{L+k-1}{k-1}$, the dimension of the space of monomials of degree at most $L$ in $k-1$ letters. Put
\[
    K=\bigoplus_{t=0}^R\operatorname{Sym}^t B,\qquad
    R=\min\left\{r\ge2:\binom{r+k}{k}\ge M\right\}.
\]
We use $R$ hereafter for this cutoff. For a partition $\alpha$ of $d$ with at most $M$ parts, put $d_j=\alpha_j-\alpha_{j+1}$, padding by zero. The Schur module $\mathbf S_\alpha K$ contains a scalar constituent of highest weight $\sigma$ satisfying
\[
         \sigma_1\le
          \frac{2d+c\sum_{j=1}^M d_j B_{k-1}(j)}{k}
                               +O_{k,L}(\sqrt d).                  \tag{7}
\]
The claim includes $d=0$. All constants in this step may depend on $k,L$.

### 5.1. Balanced decomposable exterior vectors

Give each symmetric power its unitary inner product with normalized monomials orthonormal. For every $j\le M$ we construct an orthonormal $j$-frame in $K$. Its unit exterior product $v_j$ has scalar degree $C_j\le 2j+cB_{k-1}(j)$ and satisfies
\[
                \langle v_j,\mathrm d\pi(A)v_j\rangle=0            \tag{8}
\]
for every traceless Hermitian matrix $A$ acting by the derived representation. The expectation on a wedge is the trace of the action on the frame, obtained by differentiating a determinant.

If $j\le k+1$, take the constant and $j-1$ orthonormal Fourier combinations of the $k$ pure squares. By this we mean rows of the unitary discrete Fourier matrix in the basis of normalized pure powers. The degree is $2(j-1)$. Each combination has equal expected exponents, and a letter replacement never connects two different pure powers of the same degree at least two. This proves (8).

For $j>k+1$ fill all degrees up to but excluding the last degree $t\ge2$ of the $j$ cheapest monomials. The lower degrees have scalar expected exponent sums equal in every coordinate. In degree $t$, reserve the $k$ pure powers and group all other monomials into orbits under cyclic rotation of the letters. Take entire orbits until the remaining number needed is at most $k$. This is possible since each orbit has size at most $k$. Complete with that many orthonormal Fourier combinations of the pure powers. Every orbit has equal total exponent in each coordinate, and any off-diagonal replacement has zero diagonal expectation on a monomial. This proves (8) with $C_j=B_k(j)$, allowed by (5).

**Example in three letters.** For $j=9$ the constant and three linear monomials leave five places in degree two. Use the three mixed monomials $x_1x_2,x_2x_3,x_3x_1$ and two Fourier rows on the pure squares. The mixed monomials contribute two units to each coordinate. The two rows contribute $4/3$ more per coordinate. Including the linear monomials the three expected exponents are all $13/3$, with total $B_3(9)=13$. In contrast, choosing just two of the pure squares as monomials would give unequal expected exponents.

### 5.2. Passing to highest weights

For each $j$ set $n=d_j$. The tensor $v_j^{\otimes n}$ lies in the rectangular Schur component $\mathbf S_{(n^j)}K$ because $v_j$ is decomposable and thus a translate of a highest wedge for $\mathrm{GL}(K)$. For $n=0$ use the trivial representation.

Choose a trace-orthonormal real basis $A_i$ of traceless Hermitian $k$ by $k$ matrices, including a basis of the diagonal subspace. The positive operator
\[
                         \mathcal C=\sum_i \mathrm d\pi(A_i)^2
\]
commutes with the unitary action by invariance of the trace pairing. The derived operators here are Hermitian, as is seen by multiplying a skew-Hermitian generator by the imaginary unit. Each irreducible submodule is preserved by the derived operators and $\mathcal C$ is scalar on it. The expectation on $v_j^{\otimes n}$ is $n$ times that on $v_j$, since every term acting on different factors has expectation zero by (8).

Consequently some constituent of scalar degree $nC_j$ has eigenvalue at most $O_{k,L}(n)$. On a highest unit vector of weight $\sigma^{(j)}$ the diagonal terms alone contribute
\[
                    \sum_{i=1}^k(\sigma^{(j)}_i-nC_j/k)^2 .
\]
Thus $\sigma^{(j)}_1\le nC_j/k+O_{k,L}(\sqrt n)$.

These highest weights add inside $\mathbf S_\alpha K$. To see this, realize each rectangular module as the auxiliary highest subspace of shape $(n^j)$ in $\operatorname{Sym}(K\otimes\mathbb C^M)$ by matrix Cauchy. Multiply the chosen vectors, which are highest both for the auxiliary group and for $\mathrm{GL}(B)$. Their product is nonzero since this is a polynomial ring. Its auxiliary shape is $\alpha$. Summing the bounds using $\sum j d_j=d$ proves (7).

### 5.3. The cost that appears in (7)

Let $W$ be any finite dimensional space. Assign counts $c_z$ to monomials $z$ of degree $|z|\le L$ in $k-1$ letters. Write $d=\sum c_z$. An irreducible $\mathbf S_\alpha W$ occurring in $\bigotimes_z\operatorname{Sym}^{c_z} W$ satisfies
\[
                 \sum_j d_j B_{k-1}(j)\le \sum_z c_z |z| .         \tag{9}
\]
Indeed, realize the tensor product as the specified weight in $\operatorname{Sym}(W\otimes\mathbb C^M)$. Then $\mathbf S_\alpha\mathbb C^M$ has weight $(c_z)$. In any corresponding semistandard tableau every column of height $j$ needs $j$ distinct monomials. Moreover the multiplicity of $\mathbf S_\alpha W$ in this tensor product is polynomially bounded in $d+1$ for fixed $M$, by the dimension formula for $\mathbf S_\alpha\mathbb C^M$. The number of possible $\alpha$ is likewise polynomial.

## 6. Relabeling the sites

Set
\[
 g=\frac1{10^4 k^2},\qquad H=\lfloor ga\rfloor,\qquad
 E=2\left\lceil\frac{H+1}{2}\right\rceil,\qquad
 F=2\left\lceil\frac{u}{2}\right\rceil,\qquad
 \delta=\frac{g}{8k}.
\]
Then $E\le ga+2$, $u\le F\le u+1$ and the inequalities of Section 3 hold. We choose $L$ once, sufficiently large in terms of $k$, before letting $a$ grow.

A site in $\mathcal U$ has a scalar label $(i,z)$ indicating its monomial in $x_1$ and the remaining $k-1$ scalar letters. Distinguish sites of positive $Y$ degree from pure sites of $Y$ degree zero. The low labels have $i=0$ and $|z|\le L$. All others are high. The available sums satisfy
\[
 \sum i\le J\le\epsilon_k a,\qquad
 \sum |z|\le(k-1)(1+\epsilon_k)a .
\]

### 6.1. High labels

There is an injective assignment of high labels to monomials in $B$ of even degree strictly greater than $R$, of degree at most
\[
                        A i+\delta |z|,\qquad A=\delta(L+1).       \tag{10}
\]
Indeed each right side is at least $A$. For $t\ge A$ the number of high labels of cost at most $t$ is at most
\[
             (1+t/A)(1+t/\delta)^{k-1}
                         \le \frac{2^k t^k}{A\delta^{k-1}}.
\]
Here we bounded each coordinate separately. The available even degrees in $[t/2,t]$ contain at least $c_k t^k$ monomials for some $c_k>0$ when $t$ is large and $t>2R$. This follows by counting at least $t/8$ even degrees with at least $(t/2)^{k-1}/(k-1)!$ monomials each. Since $R=O_k(L^{(k-1)/k})$, choose $L$ large enough that $A>2R$, $A\ge16$, and $2^k/(A\delta^{k-1})\le c_k$. Ordering inputs by cost and outputs by degree now gives (10).

Take $\epsilon_k=g/(4A)$. The total scalar degree assigned to high sites is at most
\[
               A\epsilon_k a+\delta(k-1)(1+\epsilon_k)a
                                  \le ga/2 .                       \tag{11}
\]
This is below the site cap $H$ eventually. In particular there are at most $ga/2$ high sites.

For clarity, choose $L$ by doubling positive integers until we have
\[
    A\ge16,\qquad
    \binom{\lceil A/2\rceil-1+k}{k}\ge\binom{L+k-1}{k-1},
       \qquad
    A\delta^{k-1}\ge 2^k\cdot8\cdot2^{k-1}(k-1)! .
\]
These conditions implement the counting bound above, including strict separation from $R$. The first two ensure $R<A/2$. For fixed $k$ the left binomial has degree of growth $k$ in $L$, so the tests terminate. The very large size of the resulting alphabet matters only through the fixed exponents of polynomial losses below.

### 6.2. Which information must be retained

At a fixed list of counts for each label and each of the two classes, the site-symmetric space, before passing to the $Y$ highest vectors, has $Y$ representation
\[
                \bigotimes_{i,z}\operatorname{Sym}^{c_{i,z}}W,
      \qquad W=\bigoplus_{r=1}^{p}\operatorname{Sym}^r Y .           \tag{12}
\]
Here $c_{i,z}$ are counts in the positive class only. We need just total $Y$ degree $p$. Identical labels in that class force the displayed symmetries by their stabilizers. Pure sites supply one dimension per fixed list. Different count lists give a direct sum. We use this description also when $p=0$, with the zeroth symmetric power of the zero space equal to the ground field.

Put $q=\lfloor a^{1/3}\rfloor$. Record all $2M$ low counts. There are at most $(a+1)^{2M}$ records. If $\mathcal U$ is nonzero choose one record retaining at least $\dim\mathcal U/(a+1)^{2M}$ dimensions. Since $N=a-k$ and (11) holds, some low group has at least $q$ sites for all large $a$. Choose a largest group, breaking ties in a fixed order. Detach $q$ sites. If it is positive, polarize its symmetric power into the power on the remainder and $q$ separate copies of $W$. This is injective by multiplication back, up to a nonzero scalar. If pure, the detached factors are trivial.

Let $d$ and $e$ count the remaining low sites in the positive and pure classes respectively. They are fixed by the record. Apply Section 5.3 to the remaining low positive tensor factors of (12). Keep one shape $\alpha$ and one copy of $\mathbf S_\alpha W$. The loss in $Y$ highest multiplicity is at most polynomial in $a$ since the number of shapes and the outer multiplicities are so bounded. More explicitly, after tensoring with all other factors and summing over the high lists, one chooses a summand of greatest multiplicity at $\eta$ among polynomially many summands. The weight in (9) still obeys $\sum_z c_z |z|\le(k-1)(1+\epsilon_k)a$.

High lists remain distinct under (10), within each class. Take the full space on the fixed number of high sites, with the fixed class sizes, even scalar degrees greater than $R$ and total scalar degree at most $ga/2$. This space is stable under scalar basis changes. It includes the relabeled direct sum of high factors without a dimension loss. The relabeled subspace itself need not be stable.

## 7. Assembling the copies

The low positive sites with scalar labels in $K$ give $\operatorname{Sym}^d(K\otimes W)$, which contains $\mathbf S_\alpha K\otimes\mathbf S_\alpha W$. On the $e$ low pure sites use scalar degree two. The factor $\operatorname{Sym}^e(\operatorname{Sym}^2 B)$ contains a highest weight of first part at most $2e/k+2$. In the symmetric algebra on the quadratic forms the determinant of the symmetric matrix of pairwise products of the basis letters has weight $(2,\ldots,2)$ and degree $k$ in the generators. Take its $\lfloor e/k\rfloor$-th power and the remaining first-letter squares. Here the pairwise products are independent generators of the symmetric algebra.

Assign the $q$ detached sites distinct degrees, choosing any $q$ of the first $2q$ odd integers above $R$. At degree $r$ use $\operatorname{Sym}^r B$ and, if positive, the corresponding copy of $W$. Their scalar factors together contain the one-row weight $(P)$, where $P$ is the sum of the chosen degrees. Uniformly,
\[
                         q\le P\le q(R+4q+1)=o_k(a) .
\]
The high sites, the low sites and the detached sites use disjoint degree sets within each class. The decomposition of a symmetric power of a direct sum therefore realizes the full tensor product of these choices on the $N$ sites. Different choices of detached degrees lie in a direct sum of scalar-stable spaces. Every site has positive total degree and scalar degree at most $H$ for large $a$.

### 7.1. Multiplicity bookkeeping

To be precise, form the $Y$ highest space of shape $\eta$ in the tensor product of the selected $\mathbf S_\alpha W$, the detached $W$ factors if present, and the full high space. By Section 6 it has dimension at least $a^{-O_k(1)}\dim\mathcal U$. It still carries the scalar action on the high sites. By (11) its scalar constituents have size at most $ga/2$. There are polynomially many weights and each irreducible dimension is polynomial in $a$ since $k$ is fixed. Thus some one scalar highest weight occurs at least $a^{-O_k(1)}\dim\mathcal U$ times, with a possibly larger constant in the exponent.

For each detached choice take the Cartan component with the scalar highest weights from (7), the pure sites and $(P)$. This keeps every selected copy. The resulting $\rho$ satisfies
\[
 \begin{aligned}
 \rho_1-\rho_k&\ge P,\\
 \rho_1&\le
 \frac{2d+c(k-1)(1+\epsilon_k)a+2e}{k}
               +\frac{ga}{2}+o_k(a)\\
 &\le \left(1-\frac{0.01}{k}\right)a
                         +(\epsilon_k+g/2)a+o_k(a).
 \end{aligned}                                                     \tag{13}
\]
Here $d+e\le a$ and $c(k-1)=k-2.01$. The error includes the square root in (7) and the degrees of the detached sites. In fact $\rho_1-\rho_2\ge P$, so both spread tests of Section 3 hold eventually. For the other bound use $\epsilon_k\le g/4$ and
\[
           \epsilon_k+g/2+(k+1)g < 0.001/k .
\]
Thus $\rho_1+\Lambda\le (1-9/(1000k))a+u\le m_k$ for all large $a$.

### 7.2. The comparison

There are at least $\binom{2q}{q}\ge 2^q$ detached choices and only polynomially many resulting $\rho$. Their multiplicities add for a fixed $\rho$, by the disjoint degrees retained throughout the scalar action. Hence (4) and (3) give
\[
                  D\ge 2^q a^{-O_k(1)}\dim\mathcal U
                           \ge 2^q a^{-O_k(1)} Z .                 \tag{14}
\]
If $\mathcal U=0$, then $Z=0$ and $D\ge0$ directly. The ratio in (14) exceeds any prescribed fixed power of $a$ eventually. Equation (2) proves (1) and gives strictness when $Z>0$ under the assumptions of Section 2.

## 8. A uniform estimate with a growing block

The following choices make (1) effective. For every $k\ge3$ take
\[
     L=(10^7 k^4)^k,\qquad \epsilon_k=\frac{2k}{L+1},
                          \qquad a_0(k)=(2L)^{100k}.               \tag{15}
\]
For $a\ge a_0(k)$ in the nontrivial range of Section 2 we have
\[
                                  D\ge 2^{q/2} Z .                 \tag{16}
\]
We check all losses, allowing $k$ to vary.

**Cutoffs.** Here $\delta^{-1}=80000k^3$. We have $L\delta^k=(125k)^k\ge4^{k+1}(k-1)!$, which gives the third test of Section 6.1 and $A\ge16$. The binomial test follows from
\[
    \frac{(\delta L/2)^k}{k!}\ge
                       \frac{(2L)^{k-1}}{(k-1)!}.
\]
Indeed it only requires $L\delta^k\ge2^{2k-1}k$. Also $g/(4A)=2k/(L+1)$. By (15), $a\ge10^{300}$ and
\[
        \max\{k,(k+1)!,g^{-1},R,L,M\}\le(2L)^k\le a^{0.01}.
\]
Thus the first rows are legal by Section 2, and $N-ga/2\ge a/2$. Some low group has at least $a/(4M)>q$ sites. The degrees $R+4q+1$ and $ga/2$ are below $H$. The spread $q$ exceeds the requirement in (4).

**Error in (13).** On scalar degree $r$, each trace-normalized Hermitian generator acts with operator norm at most $r$, by embedding in tensor powers. Thus the expectation of $\mathcal C$ on $v_j$ is at most $k^2(jR)^2$. The error in (7) is at most
\[
           kR\sum_j j\sqrt{d_j}\le kRM\sqrt d\le a^{0.53},
\]
by Cauchy–Schwarz and $\sum_{j\le M}j\le M^2$. The remaining additive errors in $\rho_1+\Lambda-u$ are at most $3+q(R+4q+1)+2(k+1)$. Together these errors are below $a^{0.70}$. Since $\epsilon_k+g/2+(k+1)g\le0.0003/k$ and $a^{0.70}<0.0006a/k$, the upper condition in (4) holds.

**Dimension losses.** In (3) the loss is at most $(4a)^{k^2}$, including the choice of $t$. The low record costs $(a+1)^{2M}$. At rank $r$, highest weights of first part at most $a$ have at most $(a+1)^r$ choices, each of dimension at most $(a+1)^{r(r-1)/2}$ by the Weyl formula. Use this with $r=M$ for $\alpha$ and its outer multiplicity, with $r=k$ for the high representation and once more for the choice of $\rho$. There is no factor for the dimension of a $Y$ representation. The total loss is at most
\[
                   (4a)^{20(M+k+1)^2}\le 2^{a^{0.1}}\le2^{q/2}.
\]
For the middle inequality use $180\log_2(4a)\le a^{0.08}$, true at $10^{300}$ and thereafter by monotonicity. This proves (16).

## 9. Simultaneous crossing at full height

For odd $a$ let $b=a+1$ and choose $1\le s\le a-k-1$ and any even integer $2\le u\le 9a/(1000k)$. Take
\[
                   \lambda=(ab-kb-us,\ b^k,\ u^s).
\]
For $k\ge3$ and $a\ge a_0(k)$ in (15), all $k$ rows below the first in the displayed block exceed $a$ and (1) holds. This includes diagrams with $a$ rows.

To obtain $S>0$, on $a$ sites take an initial determinant of order $k+1+s$ to power $u$ and one of order $k+1$ on a subset of those sites to power $b-u$. Complete the degree at each site to $b$ with the very first letter. Each factor is highest. Average over sites. All determinant powers are even, so this average is nonzero by testing real inputs with positive first coordinates and nonvanishing chosen determinants.

Now $J=0$ and $Z=I_a((b^{k-1},u^s))$. On centered sites take initial determinants of orders $k-1+s$ and $k-1$ to powers $u$ and $b-u$. Their product also has nonzero average by evenness. The larger size is at most $a-2$, leaving a spare site for centering. Thus $Z\ge1$. Equations (2) and (16) give
\[
                           S\ge1,\qquad T-S\ge 2^{q/2}-1
\]
uniformly over $s,u$ in the stated ranges.

### 9.1. Scope of the growing case

For example, take any integer sequence $k\ge3$ with
\[
                  k^2\log(k+1)=o(\log a).
\]
Then $\log a_0(k)=O(k^2\log(k+1))=o(\log a)$, so (15) applies eventually. For any fixed $\theta>0$ we have $a^{-\theta}\le\epsilon_k$ eventually as well. Thus in (1) we may allow
\[
        m_1\le a+a^{1-\theta},\qquad m_k\ge a-\frac{a}{200k},
                     \qquad u\le\frac{a}{250k}.
\]
The count $k$ of wide rows and the number of remaining rows can both diverge. In the strict family we may take $s=a-k-1$, and hence height exactly $a$, throughout such a sequence.

The current limitation is the separation between the last wide row and the next one. In (4) the denominator correction costs roughly $u$ from the smallest part of the block, in addition to the scalar degree needed for recovery. In (13) the scalar construction saves a quantity of order $a/k$ from its first part before paying this cost. A fourth or later row of intermediate width can therefore fall outside both choices of block length. The proof gives no general comparison in that situation and makes no assertion about injectivity of the canonical map.
