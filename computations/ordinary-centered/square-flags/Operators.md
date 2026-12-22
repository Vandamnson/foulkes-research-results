# Detecting equations of split forms by one operator

Research note of 22 December 2026, in characteristic zero. The ordinary Foulkes comparison is open in this investigation. The new steps are the fixed operators in Section 2, the comparison on successive quotients and the checks on the kernel at order five. No independent review or formal verification is claimed.

## 1. The spaces

Let $V$ have dimension $h$ with basis $e_0,\ldots,e_{h-1}$ and write $W_f=S^f V$. Use the polynomial algebra on the generators of $W_f$, so $P_{n,f}=S^n W_f$ consists of degree-$n$ polynomial functions on $W_f^*$. Write $K_{n,f}^r$ for the space of those functions whose derivatives of orders strictly below $r$ vanish at every product of $f$ linear forms. Directions for differentiation are arbitrary in $W_f^*$. Define

$$
 K^0_{n,f}=P_{n,f},\qquad J^r_{n,f}=K^r_{n,f}/K^{r+1}_{n,f}.
$$

We take $n,f\ge1$. The filtration ends in $K^{n+1}=0$. It is stable under $\mathrm{GL}(V)$. These are the [successive orders used in the two-receiver argument](../marked-transfer/Binary.md#1-what-the-extracted-factor-remembers).

Let $C_{n,f}:P_{n,f}\to P_{f,n}$ be evaluation on a product of $f$ linear forms, with the tensor averaging convention. Its kernel is $K^1_{n,f}$. With unitary tensor metrics, its adjoint is $C_{f,n}$, since transposing the rectangular array of tensor positions interchanges the two groupings. In particular $J^0_{a,b}$ and $J^0_{b,a}$ have the same character. Write $U[\lambda]$ for highest vectors of weight $\lambda$ and $U_\eta$ for the entire weight space of weight $\eta$. For $b\ge a$ the ordinary target multiplicity minus the source multiplicity is

$$
 \sum_{r\ge1}\left(\dim J^r_{b,a}[\lambda]-\dim J^r_{a,b}[\lambda]\right). \tag{1}
$$

Comparison at each order would suffice. The operators below apply in either orientation.

## 2. Two fixed operators

Index the generators of the polynomial ring by transverse exponent vectors $\beta=(\beta_1,\ldots,\beta_{h-1})$ of size at most $f$. Put

$$
 q_\beta=\frac{e_0^{f-|\beta|}e_1^{\beta_1}\cdots e_{h-1}^{\beta_{h-1}}}
 {(f-|\beta|)!\prod_i\beta_i!}.
$$

For nonzero $\alpha$ define a derivation $L_\alpha$ by $L_\alpha q_\beta=q_{\beta-\alpha}$, with zero for an invalid index. Denote the transverse unit vectors by $u_i$ and the full weight unit vectors by $\epsilon_i$. The operators are fixed once the first three letters are chosen. For instance, in ordinary monomials $L_{u_1}$ replaces one $e_1$ by $e_0$ with coefficient $\beta_1/(f-|\beta|+1)$ and sums over the $n$ factors.

**Theorem 1.** For $r\ge1$ the following maps are injective.

$$
\begin{aligned}
 L_{u_1}:J^r_{n,f}[\lambda]&\longrightarrow
            (J^{r-1}_{n,f})_{\lambda+\epsilon_0-\epsilon_1}
            &&(h\ge2),\\
 L_{2u_2}:J^r_{n,f}[\lambda]&\longrightarrow
            (J^{r-1}_{n,f})_{\lambda+2\epsilon_0-2\epsilon_2}
            &&(h\ge3).
\end{aligned} \tag{2}
$$

Here $\lambda$ is indexed from zero in vectors of weights. In the usual partition notation the second line moves two boxes from the third row into the first. The output in (2) need not be highest. A weight with a negative entry has zero space.

**Proof.** A first-order derivation with linear coefficients takes $K^r$ into $K^{r-1}$ by the product rule, so both maps descend. Choose a highest representative $F$ of a class using complete reducibility. Write $E_{ij}=e_i\partial_{e_j}$ for letter operators acting by derivations. On the divided generators one obtains

$$
 [E_{0j},L_\alpha]=|\alpha|L_{\alpha+u_j},\qquad
 [E_{ij},L_\alpha]=-\alpha_i L_{\alpha-u_i+u_j}
                       \quad(1\le i<j).                             \tag{3}
$$

In the first formula $E_{0j}q_\beta=(f-|\beta|+1)q_{\beta-u_j}$ when $\beta_j>0$. The coefficient after the shift is larger by $|\alpha|$. In the second formula one uses $E_{ij}q_\beta=(\beta_i+1)q_{\beta+u_i-u_j}$ when $\beta_j>0$. These calculations include the endpoint where $\beta_i=\alpha_i-1$. A term with zero prefactor is omitted.

If $L_{u_1}F\in K^r$, the second commutator gives $L_{u_j}F\in K^r$ for every $j$, and the first gives $L_\alpha F\in K^r$ for every $\alpha\ne0$. If $L_{2u_2}F\in K^r$, the second commutator gives all the quadratic shifts on indices $2,\ldots,h-1$. The first then gives all $L_\alpha F\in K^r$ with $\sum_{j\ge2}\alpha_j\ge2$. In both cases we used $E_{ij}F=0$ for $i<j$.

Write $\mathcal U$ for the resulting set of indices. It is closed upward within the allowed exponents. For $\alpha\in\mathcal U$,

$$
 L_\alpha F=q_0\,\partial_{q_\alpha}F+
                  \sum_{\beta>\alpha}q_{\beta-\alpha}\,\partial_{q_\beta}F, \tag{4}
$$

where $>$ means componentwise domination and inequality. Multiplication by $q_0$ is cancellable modulo $K^r$. On the dense set of products where $q_0\ne0$ the factor is a local unit, and the finitely many polynomial conditions on derivatives extend to every product. Descending in $|\alpha|$ in (4) gives $\partial_{q_\alpha}F\in K^r$ for every $\alpha\in\mathcal U$.

For the first map the only remaining derivative is $\partial_{q_0}F$. Euler's identity gives $q_0\partial_{q_0}F\in K^r$, so this derivative also lies in $K^r$. Thus $F\in K^{r+1}$.

For the quadratic map take a generic split form $Q=\prod_i\ell_i$. In the coordinate space $W_f^*$ project onto the coordinates complementary to $\mathcal U$, namely the binary coefficients on the first two letters and those linear in the remaining letters. The differential of the product parametrization is onto these coordinates. Indeed the binary parts $l_i$ of the factors have distinct projective roots. The $f$ binary cofactors $\prod_{j\ne i} l_j$ are a basis in degree $f-1$, by evaluation at the roots. Varying binary parts spans all binary degree-$f$ forms. After these variations, varying each extra letter in the factors independently gives the entire corresponding copy in degree $f-1$. This also works at $f=1$. The factorials in the $q_\beta$ only rescale coordinates.

Since the derivatives of order $r-1$ of $F$ vanish on the product parametrization, the $r$th differential at $Q$ kills a tangent direction in its first entry, with all other entries arbitrary. The partial derivative conclusion from (4) says it also kills every coordinate direction indexed by $\mathcal U$. These two sets span $W_f^*$. The $r$th differential thus vanishes at generic products and hence everywhere on the split locus. This proves the second assertion. $\square$

**Consequence.** A nonzero class at order $r$ gives a nonzero class at order $r-1$ after one of the shifts and some ordinary raises. More precisely, take all vectors $L_\alpha F$ for the relevant $\mathcal U$ in $J^{r-1}$. Their span is stable under the raises by (3). Choose a nonzero term of lexicographically largest weight. It is highest. This gives a highest weight of the form

$$
        \mu=\lambda+|\alpha|\epsilon_0-\sum_i\alpha_i\epsilon_i .
$$

For the quadratic test the total below the first two rows goes down by at least two. One can iterate on highest vectors. This is a statement about detection. It does not match the two sides of (1).


## 3. Pairing the two detected spaces

Use real coefficients followed by complexification. Write $\mathcal C(F,G)=\langle C_{a,b}F,G\rangle$ for the tensor bilinear form between the two orientations. It descends to a perfect pairing between $J^0_{a,b}$ and $J^0_{b,a}$, including each pair of corresponding weight spaces. On the first nontrivial quotients consider

$$
             \mathcal C(L_\alpha F,L_\alpha G).                     \tag{5}
$$

For either test in (2), this pairs two injective images in the same shifted weight on opposite sides of a perfect pairing. For a fixed $\lambda$ and order one, full rank on the source would follow if the left image did not intersect the annihilator of the right image. Injectivity in (2) by itself does not give that assertion.

Here is a sufficient condition at every order. For a nonzero $F$ in $J^r[\lambda]$, apply $L_{u_1}$ and then an arbitrary word of raises, including the empty word. Repeat $r$ times and reduce modulo $K^1$. Use all such words. Each output is well defined on the quotient, and one output is nonzero. Indeed, at each stage (2) gives a nonzero element, and a maximal nonzero sequence of raises in the next quotient gives a highest element for the next application. Only finitely many words matter because every operator strictly increases the weight in a finite weight set.

Pair the outputs by $\mathcal C$, allowing independent choices of words on the left and right. Take arbitrary linear combinations of the resulting matrices on the two spaces of highest vectors of weight $\lambda$. Full row rank for some such combination at each $r$ suffices for ordinary Foulkes by (1). This is an open sufficient condition. In particular, two nonzero outputs at different weights cannot be paired directly. If a bound for a particular $r$ fails, the sum in (1) could still be nonnegative.

## 4. A deformation and its leading terms

Set the first letter in each site equal to one. Write $X=(x_1,\ldots,x_a),Y=(y_1,\ldots,y_b)$ for the remaining variables and $z_{ij}=x_i\cdot y_j$. Use the full homogeneous Fischer pairing in both arguments. On a site of original degree $f$, a dehomogenized monomial of exponent $\beta$ has squared norm $(f-|\beta|)!\prod_i\beta_i!$. For a kernel, contract each of its monomials with the input on its own side and drop monomials over either site cap. Work at a fixed weight $\lambda$, with $d=ab-\lambda_1$ in ordinary partition notation. Define a polynomial family of pairings by the kernel

$$
             \mathcal P_s(X,Y)=\prod_{i,j}(1-z_{ij})^{-s}.          \tag{6}
$$

Only degrees through $d$ in each alphabet are used. At $s=-1$ this gives $(-1)^d$ times the canonical pairing up to a positive normalization. Indeed homogenizing $\prod(1+z_{ij})$ gives the tensor of all cross contractions, and each homogeneous input has exactly $d$ transverse letters. These pairings are defined on multiplicity spaces by restriction to highest vectors. There is no equivariance assertion for the entire dehomogenized polynomial operator at a general parameter.

**Proposition 2.** For $s>0$, before imposing the target cap or the target highest conditions the kernel (6) detects every symmetric input on $a\le b$ sites. For $a=b$ the pairing on each highest space is positive definite.

To see this write $p_\alpha(X)=\sum_i x_i^\alpha$ and $c_\alpha=(|\alpha|-1)!/\prod_j\alpha_j!$ for nonzero $\alpha$. Then

$$
 \mathcal P_s=\exp\left(s\sum_{\alpha\ne0}c_\alpha
                                      p_\alpha(X)p_\alpha(Y)\right). \tag{7}
$$

Set the last $b-a$ sites of $Y$ equal to zero, leaving the ordinary square kernel with $a$ sites on each side. The coefficients of all products of matching power sums are positive. These products span the symmetric polynomials on $a$ sites, since one obtains the distinct-site sums by expanding products and subtracting collisions inductively. Thus the sum of weighted squares of the pairings with them detects every input. This works with the specified cap on the input, as one may just project the spanning family to that cap. At the square both restrictions coincide. For $a<b$ the square test would allow degree $b$ in the first $a$ output sites, whereas the actual output cap is $a$.

**Proposition 3.** For $F\in K^r_{a,b}$ and $G\in K^q_{b,a}$ of weight $\lambda$, the pairing (6) is divisible by $(s+1)^{\max(r,q)}$. When $q=r$ the coefficient of $(s+1)^r$ comes from $r$ distinct rows paired with $r$ distinct columns. It descends to $J^r_{a,b}\times J^r_{b,a}$.

Expand around $s=-1$ as $\prod_{i,j}(1-z_{ij})$ times the exponential of $(s+1)\sum_{ij}(-\log(1-z_{ij}))$. In a term of order $k$ at most $k$ rows are marked. Every unmarked row contracts against the same split degree-$b$ form. Polarization of $F$ at that split form with fewer than $r$ exceptional inputs vanishes. This can be checked with $Y$ indeterminate, projecting the individual row caps first and the $Y$ caps afterwards. The column version gives the other bound. At equality $k=r=q$ each of the $r$ marked cells must occupy a different row and a different column. The exponential factorial cancels their orderings. The divisibility with one order increased gives descent.

In particular the derivative on the first quotients is the sum of the pairings (5), each with weight $c_\alpha(-1)^{d-|\alpha|}$ and the same positive normalization. To verify this, differentiate (7). The adjoint of multiplication by $p_\alpha$ under the capped Fischer pairing is precisely the derivation $L_\alpha$. The ratio of factorials in that adjoint becomes coefficient one on the divided basis in Section 2. For one specified shift we can just use the kernel $\mathcal P_{-1}p_\alpha(X)p_\alpha(Y)$.

If the coefficient of order $r$ in Proposition 3 has full row rank on every pair of $r$th quotients of weight $\lambda$, the deformed pairing has full row rank generically on that weight. Choose bases adapted to the two filtrations. Divide a row of order $r$ by $(s+1)^r$. At $s=-1$ the resulting matrix is block lower triangular in order of vanishing, with the indicated diagonal blocks. The block at order zero is already perfect. This supplies a second sufficient condition for (1).


## 5. The eight missing copies at order five

**Proposition 4 (with exact computation).** For $a=b=5$ the parameter derivative of (6) at $s=-1$ gives a nonsingular pairing on the two canonical kernels in each highest weight. The same conclusion holds on replacing the derivative by just (5) with $\alpha=u_1$, or just (5) with $\alpha=2u_2$. In particular $K^2_{5,5}=0$.

Use the decomposition of the kernel in [Cheung, Ikenmeyer and Mkrtchyan, Theorem 6(b)](https://arxiv.org/pdf/1509.03944#page=3). Each of the following partitions loses exactly one copy. The multiplicity column is the dimension of the entire highest space. The last column counts nonzero power-sum evaluation vectors in the certificate.

| Partition | Multiplicity | Vectors |
| --- | ---: | ---: |
| $(14,7,2,2)$ | 4 | 797 |
| $(13,7,2,2,1)$ | 1 | 1,760 |
| $(12,7,3,2,1)$ | 2 | 8,354 |
| $(12,6,3,2,2)$ | 1 | 15,346 |
| $(12,5,4,3,1)$ | 1 | 12,861 |
| $(11,5,4,4,1)$ | 1 | 43,242 |
| $(10,8,4,2,1)$ | 3 | 38,526 |
| $(9,7,6,3)$ | 2 | 47,885 |

Here are details for verifying the [integer and rational certificate](detectors.txt) with [the calculation](jets.py). For a column of height $j\ge2$ in $\lambda$, use the determinant of the first $j$ letters on a listed set of $j$ sites. Complete the degree at each site to five with the first letter and average over site permutations. Every result is highest. The lists use sites numbered from zero. They are selected by trial, but the certificate is exact. The number of vectors is the multiplicity from the Weyl alternant, and a nonzero determinant coefficient below also certifies independence.

For a multiset $m$ of nonzero transverse vectors $\alpha$ let $v_m$ be the column of Fischer pairings of the chosen vectors with $\prod_{\alpha\in m}p_\alpha$. Use only $|\alpha|\le5$ and total content equal to the tail. Write $n_\alpha$ for the counts in $m$. By (7) the canonical matrix in the signed normalization and its derivative are

$$
 C=\sum_m w_m v_m v_m^{\mathsf T},\qquad
 B=-\sum_m |m|w_m v_m v_m^{\mathsf T},\qquad
 w_m=\prod_\alpha\frac{(-c_\alpha)^{n_\alpha}}{n_\alpha!},
$$

where $|m|$ counts the factors. The matrix for the single factor $p_\alpha(X)p_\alpha(Y)$ times $\mathcal P_{-1}$ uses $-n_\alpha/c_\alpha$ in place of $-|m|$. For the auxiliary singleton count in the record the multiplier is the number of singleton factors, with a positive sign.

For each shape $C$ is singular and $[t]\det(C+tB)$ is nonzero for all four perturbations in the record. For a square matrix of corank one, expansion in bases adapted to its kernels shows that this coefficient is a common nonzero multiple of the induced pairing on the two null lines. This proves the rank assertions. By Proposition 3 a vector in $K^2$ would pair to zero against the whole kernel under the first derivative, proving the last claim.

For $(14,7,2,2)$ the [direct calculation](routing.py) uses raising equations to find highest vectors, successive column transfers to find the canonical null line and the same transfers on its shifted vectors. It gives all three [ratios to the singleton test](routing.txt) independently of the power-sum evaluation procedure. Both signs occur in the sum over degrees. For example, the degree-two term is $-41\,910\,130\,157\,027\,328$ and the degree-three term is $70\,673\,965\,194\,014\,976$ on the primitive integral generator used there.

## 6. Scope

At equal orders the two ordinary representations agree identically. Section 5 tests whether a uniform family of corrections can detect a genuine loss of the canonical map. At unequal orders the two quotient images in Section 3 need not coincide and the positive square argument in Section 4 loses the cap. The open problem for this method is to control the rank after both restrictions, or to compensate for possible losses between orders in (1).
