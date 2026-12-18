# Full-length ordinary comparisons by adjoining binary points

Research draft, 13 December 2026. Characteristic zero. The proofs below need independent review. They use the labelled interpolation of [Marked-line.md](Marked-line.md), Sections 1–2, and do not require the cluster character formula or any finite rank assumption.

## Statement

Let $3\le a<b$, $d=b-a$, and $\lambda=(A,B,\nu)$ be a partition of $ab$ with exactly $a$ positive rows. Write
\[
    \nu=(1^{a-2})+\tau,\qquad t=|\tau|,\qquad h=\tau_1,
\]
using zeros for missing parts. In each of the following cases the ordinary Foulkes comparison holds for every valid $A,B$.
\[
 \boxed{\quad
 \begin{array}{ll}
 \text{I.}&\nu_1\le2,\quad\text{with no restriction on the gap or parity},\\
 \text{II.}&t+h\le a-2,\quad\text{and at least one of }a\text{ odd, }b\text{ even, }t\text{ odd, or (8)},\\
 \text{III.}&\text{The even last-part family in Section 6.}
 \end{array}\quad}                                               \tag{1}
\]
In particular II permits arbitrary partitions $\tau$ of size at most $\lfloor(a-2)/2\rfloor$ under its parity condition. The width of $\nu$ is unbounded here. For example, for $a=2s+3$, $b>a$, one may take $\tau=(s)$ or any partition of $s$. Partitions with more than $a$ rows have zero source by Pieri. Formula (1) leaves other full-length cases and general shorter shapes unresolved.

Write $U_l=\mathrm{Sym}^l\mathbb C^2$, $V=U_a$, $S_i=\mathrm{Sym}^i V$ with $S_i=0$ for negative indices. We identify binary representations with their duals when interpreting their elements as polynomials. The tensor symbol is sometimes suppressed. All comparisons $\preceq$ are inclusions of binary characters. The desired assertion is $K_{a,b}^\nu\preceq K_{b,a}^\nu$ with the notation of the marked-line draft.

## 1. Removing a Vandermonde square

Set $m=a-2+t$, $H=\mathbf S_\nu U_{a-3}$. In the labelled model for $K_{a,c}^\nu$ the polynomial vanishes whenever any two of the $a$ black points coincide. Indeed the specialization has a bracket with their common point in **every** mark by (5) of the marked-line draft. Removing these leaves mark degree $a-4$ in each. For $a=3$ this is already impossible, and otherwise $\ell(\nu)=a-2>\dim U_{a-4}$. The factors removed are invariant under mark permutations. Black symmetry forces double vanishing, as seen in midpoint coordinates. Thus the black Vandermonde square divides the polynomial.

For $j=c-a+t$ divide by that square and write the residual space as
\[
            L_j\ \subseteq\ S_j\otimes H.                      \tag{2}
\]
Here the black polynomial after division is symmetric of degree $j$ in each point, hence a degree-$j$ polynomial on binary degree-$a$ forms by factorization into linear factors. The residual condition at each black pair and set $T$ of marks is order at least $\max(0,|T|-2)$ along their diagonal. These orders are necessary and sufficient, since the square has order exactly two at the generic point of each diagonal in question. For clarity one can define $L_j$ by those conditions for every $j\ge0$, taking the $[\nu]$ multiplicity space after imposing them, and put $L_j=0$ for negative $j$. Multiplication by polynomials in the binary form makes $L$ a graded module over $\mathrm{Sym}(V)$.

For $\nu_1\le2$ the conditions are automatic. Column alternation in the marks gives order at least $|T|-2$ as proved in Section 4 of the marked-line draft. Thus
\[
         L_j=S_j H,\qquad H\simeq\wedge^t U_{a-3}               \tag{3}
\]
as binary representations, since the full first column is a determinant and has trivial binary special linear character.

## 2. The target contains a quotient

We claim for every full-height tail that
\[
        K_{b,a}^\nu\ \succeq\
                L_t S_d-L_{t-1}S_{d-1}.                       \tag{4}
\]
Use $a$ black points $X$ and $d$ further black points $W$. Start with $P(X;v;W)\in L_t S_d$. In the second factor we use binary forms of degree $a$ at each of the $d$ symmetric points. Take the polynomial
\[
 \operatorname{Sym}_{X\cup W}
 \left(\Delta(X)^2\,P(X;v;W)
                  \prod_{w\in W,\ell}[w,v_\ell]\right).         \tag{5}
\]
All black degrees are $a+m$ and mark degrees are $b-3$. The pair tests inside $X$ hold by (2), and any pair meeting $W$ satisfies them by the extra brackets. These operations commute with mark permutations and the binary action.

Evaluate (5) on configurations with exactly $a$ distinct points, allowing all repetition counts. A surviving assignment puts one of each point into $X$. All surviving terms agree since $P$ is separately symmetric. Removing the common factors at generic points gives the restriction of $P$ to those $W$ whose points lie among $X$. Every such multiset is tested. Thus the rank of (5) is at least the rank of this restriction.

The kernel of restriction on $S_t H S_d$ is the image of $S_{t-1}H S_{d-1}$ under multiplication by the universal incidence equation. To see this, write $f_X(w)=\prod_{x\in X}[x,w]$, viewed as a degree-$a$ binary form with coordinates linear on the projective base $\mathbb P(V)$. For distinct $X$ the evaluation quotient of $U_a$ on those points has kernel the line generated by $f_X$. On all of $\mathbb P(V)$ take the quotient bundle $Q$ by this tautological line. The exact sequence
\[
 0\longrightarrow S_{d-1}\mathcal O(t-1)
   \xrightarrow{\ \cdot f_X\ } S_d\mathcal O(t)
   \longrightarrow \mathrm{Sym}^d Q(t)\longrightarrow0
\]
follows by splitting locally. In the last term the twist applies after the symmetric power. Vanishing on the dense distinct-root open set implies the quotient section is zero everywhere. Left exactness on global sections proves the kernel assertion, also with coefficients $H$. The map on polynomials symmetrizes one factor $f_X(w)$ among the $d$ extra points.

The kernel intersects $L_t S_d$ in precisely the image of $L_{t-1}S_{d-1}$. Indeed along the generic point of any marked pair collision, multiplication by the vector $f_X$ is still injective on the polynomial algebra in the extra-point factors. Its specialization is a nonzero binary form even at repeated roots. On the leading normal Taylor term this is the same injective multiplication with coefficients in the field of the diagonal. Hence it preserves the order of vanishing, proving the assertion by (2). This argument can be made before extracting the Specht type, since the incidence map does not use marks. This proves (4). We need no claim that the restriction kernel is the entire kernel of (5).

## 3. An injection into the kernel of multiplication

The source equals $L_{t+d}$. Suppose first that multiplication
\[
              L_t S_d\longrightarrow L_{t+d}                   \tag{6}
\]
is onto. A sufficient condition for the comparison by (4) is an equivariant injection of $L_{t-1}S_{d-1}$ into the kernel of (6). In this section write $X,Y$ for independent **coefficient vectors** in $V$, with degrees in them the respective indices of $L$ and $S$. Multiplication (6) is restriction to $X=Y$. The inclusion into its kernel need not agree with the incidence map used in Section 2.

If $t=0$ nothing needs to be injected. The binary invariant pairing on $V$ is nondegenerate, alternating for odd $a$ and symmetric for even $a$, by taking the $a$-fold product of the binary determinant. Write it as $(\ ,\ )$.

**Odd $a$.** Multiply by $(X,Y)$. This vanishes on the diagonal and is a nonzero scalar polynomial, so multiplication is injective and respects the module $L$.

**Even $a$, even $d$.** For $r=d-1$ send $F$ to
\[
                (X,Y)F-\frac{(Y,Y)}r\,D_X^{Y}F,                \tag{7}
\]
where $D_X^{Y}$ differentiates the $Y$ variable in direction $X$. This increases both degrees by one and respects $L$ because there is no derivative in $X$. Euler's identity gives diagonal vanishing. For a fixed generic $X$ with $(X,X)=1$ after scaling, write $Y=zX+Z$ with $Z\perp X$. A kernel polynomial $f(z)$ would satisfy
\[
            (z^2+(Z,Z))f'(z)=rz f(z).
\]
For generic $Z$ the quadratic has two simple nonzero roots. At either root a nonzero solution must have vanishing order $r/2$, impossible for odd $r$. This works componentwise, and scaling covers all nonisotropic directions. Hence (7) is injective.

**Even $a$, odd $d$, case I.** By (3) the coefficients are unrestricted. If $t$ is positive even, interchange $X,Y$ in (7) and use $r=t-1$. If $t$ is odd, $H=\wedge^t U_{a-3}$ has only odd torus weights. Define $\mu(X,Y)\in\mathfrak{sl}_2$ by
\[
           \operatorname{tr}(\mu(X,Y)Z)=(ZX,Y)
                  \qquad (Z\in\mathfrak{sl}_2).
\]
This is alternating and equivariant. Apply $\mu(X,Y)$ to the $H$ factor of $F$. The resulting matrix polynomial vanishes on the diagonal and is generically invertible. At a highest and lowest pair in $U_a$ its value is a nonzero Cartan element, since raising and lowering pair to zero and the Cartan pairs nontrivially. It acts invertibly on odd weights. This proves the injection. The use of a binary moment map is related to [orthogonal.txt](../../ordinary-1015/orthogonal.txt) in the earlier local work.

For case I surjectivity of (6) follows at once from (3). This proves I at every gap. In II, $a$ odd or $b$ even ensures that one of the first two constructions applies. When both fail, Section 5 handles odd $t$ and the more general test (8). It remains to prove surjectivity in the claimed range.

## 4. Generating the source in case II

We give the needed argument to account for the sign of the site permutation after stripping a determinant. This uses the binary multiplication technique of [occupied-ternary.txt](../../ordinary-1015/occupied-ternary.txt), here in its range before averaging.

Work with $a$ letter coordinates, two binary and $a-2$ transverse, and $a$ sites. Interpret $K_{a,c}^\nu$ as transverse highest vectors of weight $\nu$ invariant under the shears. This equals the Specht multiplicity model by polarization, naturally for multiplication by symmetric multilinear binary forms. Concretely the two models take the highest line or the multiplicity of $[\nu]$ in the respective transverse Schur factors. The interpolation and Vandermonde division in Section 1 commute with this same multiplication by (3) of the marked-line draft.

The determinant of the full square matrix of site variables divides all these vectors. Indeed, first take highest weight also on the two binary letters. Products of initial-row minors with arbitrary distinct site labels and the prescribed multidegree span such vectors by matrix Cauchy decomposition and the semistandard tableau construction. The first column has height $a$, giving that determinant. Applying the binary group spans the whole slice, preserving divisibility. Conversely multiplication by the determinant adds one to every row, preserves shear invariance and changes the site character by the sign. We obtain exactly the alternating site space at degree $c-1$ with transverse highest weight $\tau$. The inverse division preserves all these requirements, including the transverse highest equations, since the determinant is fixed by the raising unipotents.

For $c\ge a+1$ put $l=c-1\ge a$. We show that the alternating site space just described in degree $l$ is generated from degree $l-1$ by symmetric multilinear binary forms. Before alternation a spanning product consists of $h$ large minors, of heights $2+\tau'_j$ for $1\le j\le h$, times a binary polynomial filling the site degrees. This follows from the same initial-minor description, with the first two rows left as binary variables. Each large minor can be required to contain site one. If a minor omits it, there is a free binary linear factor at site one in every expanded monomial because $l>h$. Multiply the minor by this factor and expand the determinant with the extra site and the repeated linear combination of its first two rows. The resulting identity exchanges site one into the minor, moving the free linear factor to the displaced site. Iterate without altering previously chosen minors.

Let $e_i$ count the large minors using site $i$. Then
\[
           e_1=h,\qquad e_i\le h,\qquad
           \sum_{i>1}e_i=t+h\le a-2.
\]
On $(\mathbb P^1)^a$ let $\mathcal A=\mathcal O(1,\ldots,1)$ and $\mathcal F=\mathcal O(l-e_1,\ldots,l-e_a)$. The symmetric multilinear system $U_a$ is basepoint free, since a single linear form avoiding every point gives a nonzero product there. The Koszul complex, twisted by $\mathcal F$, proves surjectivity of
\[
 U_a\otimes H^0(\mathcal F\mathcal A^{-1})\longrightarrow H^0(\mathcal F)
\]
if $H^p(\mathcal F\mathcal A^{-p-1})=0$ for $1\le p\le a$. This follows by successive connecting maps through the images of the exact complex. By the cohomology of the line and Künneth, nonvanishing would require at least $p$ indices with $e_i\ge l-p+1$. For $p=1$ this is impossible since $h<a$. For $2\le p\le a$ at least $p-1$ such indices would be outside site one, forcing
\[
                  t+h\ge(p-1)(a-p+1)\ge a-1,
\]
a contradiction. This also covers $h=0$.

Multiply the resulting binary decompositions by the chosen minors, then alternate the sites. Each symmetric multilinear factor comes out of the alternation. The other factor has exactly the required degree, transverse highest weight and shear invariance. Restoring the determinant and iterating from $c=a+1$ to $b$ proves (6), since products of $d$ degree-one factors span $S_d$. This finishes II.

## 5. Reducing odd gaps to one scalar test

Assume $a$ even, $d$ odd, and that (6) is onto. Put $M=L_{t-1}$. The following condition is sufficient for the same comparison at **every** such gap where (6) is onto.
\[
              [U_2]M\ \ge\ [U_0]M.                             \tag{8}
\]
Here $M=K_{a,a-1}^\nu$ depends only on $a,\nu$. In particular (8) is automatic when $t$ is odd, since the binary central element $-1$ acts on $M$ by $(-1)^{a(a-1)-m}=(-1)^t$. An equivalent numerical check is a comparison of the multiplicities of the valid shapes with first two parts $(r+1,r-1)$ and $(r,r)$ in $h_a[h_{a-1}]$, where $2r=a(a-1)-m$ when this number is even. An invalid partition contributes zero.

First, for $d=1$, $U_2\otimes M$ embeds into the kernel of multiplication $L_t V\to L_{t+1}$. Identify $U_2$ with $\mathfrak{sl}_2$ and use
\[
             Z\otimes F \longmapsto (ZX,Y)F(X).
\]
This is injective because at generic $X$ the three infinitesimal orbit vectors are independent. Indeed a binary form of degree $a\ge4$ with distinct roots has no nonzero infinitesimal stabilizer, since a projective vector field fixing all these roots has at least three zeros. Equivalently one can check at the sum of the two pure powers, where the two shifted monomials and the difference of pure powers are independent. Diagonal vanishing follows from invariance of the symmetric pairing. By Clebsch–Gordan, $U_2\otimes U_i$ contains $U_i$ for every $i\ge1$ and only $U_2$ among the $U_i$ contributes a scalar after tensoring with $U_2$. Hence (8) gives an injection
\[
           J:M\hookrightarrow\ker(L_t V\to L_{t+1}).
\]

In fact **any** such injection $J$ suffices for higher odd $d$. Write $d=2s+1$, $s\ge1$, and $Q(Y)=(Y,Y)$. Use (7) with $r=2s$. At fixed nonisotropic $X$, normalize as in Section 3. The polynomial solutions of the differential equation there are exactly $Q(Y)^s$ times a coefficient independent of $Y$, since the degree in $Y$ is $2s$. In detail, differentiation of $f/Q^s$ in $z$ gives zero. Its constant in $z$ is the coefficient of $z^{2s}$ in $f$ and is independent of $Z$. Thus globally the kernel is $Q(Y)^s M$, as can also be seen by extracting any fixed nonzero coordinate of the polynomial $Q^s$ in the second factor.

On a binary-equivariant complement of this kernel keep (7). On $Q(Y)^s M$ instead use
\[
                Q(Y)^s F(X)\longmapsto Q(Y)^s J(F)(X,Y).
\]
Both images vanish on the diagonal. They are disjoint. Otherwise, componentwise at generic normalized $X$ and generic $Z\perp X$, a polynomial $f(z)$ would satisfy
\[
      \frac{d}{dz}\frac{f(z)}{(z^2+(Z,Z))^s}
                   =-\frac{2s\,J(F)(X,Z)}{z^2+(Z,Z)} .
\]
Here $J(F)(X,zX+Z)=J(F)(X,Z)$ by linearity and diagonal vanishing. A derivative of a rational function has zero residue at each finite pole. The right hand side has a simple pole with nonzero residue if the numerator is nonzero. Thus $J(F)$ vanishes for generic $X,Y$, giving $F=0$. Normalizing $X$ is legitimate by homogeneity. This proves the claim.

## 6. Even last parts and arbitrarily large tails

**Case III.** Write $q=\lambda_a$ and $\nu=(q^{a-2})+\sigma$. Suppose $q$ is even and $2\le q\le a$.

* If $\sigma$ is empty, the comparison holds at every gap.
* Otherwise suppose $|\sigma|+\sigma_1\le a-q-1$. The comparison holds under the same alternatives as in II, namely $a$ odd, $b$ even, $t$ odd, or (8).

Here $q$ may grow proportionally to $a$, so even the part below the first two rows can have quadratic size. For instance take $a=4s+1$, $q=2s$, $\sigma=(s)$ for $s\ge1$, and any $b>a$. As throughout, the assertion is a multiplicity inequality and makes no assertion of strict positivity.

First consider nonempty $\sigma$. We prove surjectivity of (6) in this new range. Strip $q$ full determinants as in Section 4. This leaves **symmetric** sites and transverse type $\sigma$. For $c\ge a+1$ put $l=c-q$. The common first-site argument applies since $\sigma_1<l$. The new counts satisfy
\[
              \sum_{i>1}e_i=|\sigma|+\sigma_1
                           \le a-q-1\le l-2.
\]
At least $q$ sites are unused by the large minors. In the Koszul calculation for $p=1$ the threshold $l$ is impossible. For $2\le p\le\min(a,l-1)$ the outside count would be at least $(p-1)(l-p+1)\ge l-1$. At $p=l$ any unused site gives the acyclic degree $-1$. At $p>l$ all degrees are at most $-2$, so only $p=a$ can contribute.

If $p=a>l$, take the subgroup permuting the unused sites. The obstruction group is a tensor product containing one copy of $H^1(\mathcal O(l-a-1))$ per unused site, of individual dimension $a-l\le q-1$. Permutations of these degree-one cohomology factors carry the Koszul sign, so invariants require their exterior power of order at least $q$. It is zero. The other factors, including the exterior power of the symmetric multilinear system, are fixed by this subgroup. The cokernel of binary multiplication injects equivariantly into this last possible obstruction group by the successive connecting maps, or vanishes if the group is absent. Thus averaging a free binary factor over the unused sites puts it in the multiplication image. This averaging does not affect the subsequent full symmetrization since the large minors omit all those sites. Restoring the determinant power proves generation and Sections 3 and 5 finish the comparison.

For empty $\sigma$, stripping the determinants leaves symmetric binary sites only. By binary factorization this identifies $L_{t+j}$ with $S_{a-q+j}$ for $j=-1,0,\ldots,d$, with the usual multiplication, including the zero case at a negative index. Thus $a-q$ plays the role of $t$ in the free-module argument of Section 3 with scalar coefficients. When $a$ is even, $a-q$ is even, allowing the swapped derivative if positive and needed. At $a=q$ the correction term is zero. This proves the first assertion.

## 7. A genuine obstruction to the generation step

For $a\ge3$, take $b=a+2$ and $\nu=(3^{a-2})$. The ordinary partition of interest is
\[
      \left(3+\binom a2,\ 3+\binom a2,\ 3^{a-2}\right).
\]
Dividing by three full determinants leaves alternating binary polynomials. At degree $c=a$ each residual site has degree $a-3$, too small for the alternating Vandermonde, so $L_t=0$. At $c=a+2$ the residual degree is $a-1$, exactly enough for the Vandermonde. Thus $L_{t+2}=U_0$ and (6) is not onto. This failure concerns the proposed source generation step. It gives no negative ordinary gap. For an approach through (5) the orbit of a single block of $a$ separated black points is insufficient here.

Equation (4) remains valid for every full-height tail. At shorter lengths the whole source need not have a Vandermonde square. The cluster filtration helps isolate which terms still have one. The finite checks in [full.py](full.py) test the target quotient, the scalar criterion and the source estimate separately. They do not certify the general proof.
