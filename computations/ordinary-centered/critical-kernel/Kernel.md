# The first relations among polarized products on a centered configuration

18 December 2026. Research draft in characteristic zero, pending independent mathematical review. The proof uses the finite argument in [Foulkes multiplicities by pairs and triples](../sparse-increments/Blocks.md), abbreviated B. The [second part](Next.md) extends the comparison of Section 1 to $2a+3$ boxes below the first row. We make no claim about injectivity of the canonical Foulkes–Howe map.

## 1. The result

We compare ordinary plethysm coefficients $[s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a]$ for $a\le b$ in characteristic zero. Throughout, B denotes the companion paper [Foulkes multiplicities by pairs and triples](../sparse-increments/Blocks.md). Let $V$ be a space of letters, with $V_j=\operatorname{Sym}^j V$. Write $S_\xi V$ for the irreducible of shape $\xi$. On $n$ vector arguments $v_i$ with $\sum_i v_i=0$, let $R_n$ be the ring of polynomials symmetric in the sites. For $f\in V_n$ write $e(f)$ for its symmetric multilinear polarization evaluated on the $n$ sites and $p(f)=\sum_i f(v_i)$. The maps extend to variables in a larger tensor product by leaving the other variables alone. Consider ordinary multiplication
\[
        M_n: V_n\otimes (R_n)_n\longrightarrow (R_n)_{2n},
                         \qquad f\otimes h\longmapsto e(f)h .
\]

**Proposed kernel theorem.** For $n\ge4$,
\[
       \boxed{\quad
       \ker M_n=(1\otimes e)\bigwedge^2 V_n
                \ \oplus\ (1\otimes p) S_{(n,n)}V .
       \quad}                                                       \tag{1}
\]
The rectangle is taken in $V_n\otimes V_n$. The result holds without a bound on $\dim V$. It also holds for the map into the positive-site quotient in B, Section 7.

The first kernel in (1) follows from commutativity. For the second, write $[xy]=x_1y_2-x_2y_1$. Polarizing $[xy]^n$ in $x$ gives $\prod_i[v_i y]$, which vanishes at every $y=v_i$. The two maps $e,p$ are independent, since on one coordinate with values $1,1,-2,0,\ldots,0$ only $p$ is nonzero, while $e$ is nonzero on a generic centered tuple. This also separates the two copies of the rectangle for odd $n$. Missing irreducibles are understood to be zero.

**Consequence for ordinary Foulkes multiplicities.** For $b\ge a\ge2$ and $\lambda\vdash ab$ the first step gives the comparison if
\[
                    ab-\lambda_1\le 2a+2 .                          \tag{2}
\]
The new degree is $2a+2$. The preceding proof reached $2a+1$. Section 7 takes the next step to $2a+3$. Section 6 explains why the characters of the two relations in (1) are exactly the corrections needed at this step.

## 2. Products of power sums

Use $P_D$ for the degree $D$ part of the free symmetric algebra on $\bigoplus_{j\ge2}V_j$, with the indicated internal degrees. A profile $\pi$ is a partition of $D$ into parts at least two. In its component write a tensor as a polynomial
\[
               F_\pi(x;y_1,\ldots,y_l)
\]
of degree $n$ in $x$ and degrees $\pi_i$ in the $y_i$, symmetric under interchanging slots of the same degree. We map this to the sites by polarizing $x$ and summing each $y_i$ independently over all sites. Thus distinct $y_i$ may use the same site.

For $D\le n$ the map $P_D\to (R_n)_D$ is an isomorphism. Indeed products of power sums generate by expanding on distinct sites and inducting on coincidences. The linear sums vanish. Through degree $n$ the character of all symmetric polynomials on independent sites is that of the free symmetric algebra on $\bigoplus_{j\ge1}V_j$, by counting occupied sites. Splitting off their mean cancels the algebra on $V_1$. This gives the assertion by dimension. In particular we can work at $D=n$ on the direct sum of all profiles.

For $G(x;y)$ of degrees $(n,n)$ use $\Delta_\pi G$ for polarization of the $y$ letters into the indicated groups, normalized by equality on the diagonal. We will use that the components of $(1\otimes e)G$ in this description are
\[
          c_\pi\Delta_\pi G,\qquad
          c_\pi=\prod_{j\ge2}\frac{((-1)^{j-1}/j)^{m_j}}{m_j!},
                         \quad m_j=\#\{i:\pi_i=j\}.                \tag{3}
\]
All constants are nonzero. This follows by expanding the product of $1+tL(v_i)$ as the exponential of its formal logarithm for every linear form $L$. Its linear logarithmic term vanishes. Powers $L^n$ span $V_n$.

For later use, when the number of sites is $N$ and $0\le D\le N-2$, the analogous product map on $V_N\otimes P_D$ is injective on centered configurations. To see this, the change from products to distinct-site sums is triangular by the number of sites and has nonzero diagonal. The tests in B, Sections 2 and 3 apply since condition (3) there holds automatically. For these tests the implication from centered vanishing to vanishing after division follows by using nonzero scales first and then taking a polynomial identity. More precisely, one can impose the scales of the unused sites to tend to zero with their directions arbitrary, balancing the resulting error by changing the actual vector at a position with nonzero limiting scale. After division the expression is polynomial in the scales and directions. For $D=0$ all sites are singletons and $e$ is injective by irreducibility. This argument also justifies unused positions in Section 5 below.

## 3. What a pair or a triple detects

Let $n\ge7$ and assume (1) for smaller numbers of sites down to four. Take a relation $F$ and let $d=2$ or $3$, $m=n-d$. Make a group of $d$ sites equal to $t c_i z$ with $(c_1,c_2)=(1,-1)$ or $(c_1,c_2,c_3)=(1,1,-2)$. The remaining $m$ sites are arbitrary and centered. Since the donor $x$ uses every site once, the relation is divisible by $t^d\prod c_i$. After division, take the coefficient of $t^d$.

Only one power sum of degree $d$ can have contributed to that coefficient. Every degree is at least two. The block contribution of this power sum is nonzero because $\sum c_i^d$ is $2$ or $-6$. Thus we have a relation on the remaining sites, with an extra independent variable $z$ of degree $2d$. Its profile $\rho\vdash m$ comes only from $\pi=(d)\cup\rho$. Up to a nonzero constant including the multiplicity of $d$ in $\pi$, its tensor is
\[
       A_d F_\pi=[t^d]F_\pi(x+tz;z,y_2,\ldots,y_l),               \tag{4}
\]
with the chosen $d$ in the first slot. The coefficient in (4) differs from the normalized evaluation of $d$ donor positions at $z$ by $\binom nd$. This step is injective on that input tensor. Indeed $A_d$ is $E_{zx}^d/d!$ on degrees $(n,d)$ with the chosen slot renamed $z$, and $n-d\ge d$ gives injectivity by the two-position $\mathfrak{sl}_2$ strings. Here $E_{zx}=z\cdot\partial_x$.

For $\rho$ of length at least two, only the alternating summand of (1) at $m$ can contribute. Its value in that profile is the nonzero scalar in (3) times a full polarization of the second argument of a skew tensor $G_d(x;y;z)$ of degrees $(m,m,2d)$. In particular we obtain both of the following conclusions.

* In $F_\pi$ all the letters in the slots other than the chosen one are symmetric together. Indeed the output of (4) has this symmetry. In a tensor realization $A_d$ acts only on the donor and chosen slot, so its injectivity passes the symmetry back.
* If even one of these output profiles is zero, $G_d$ is zero. The diagonal recovers its value. All $F_\pi$ with a part $d$ and at least three parts then vanish.

### 3.1. Subtracting just one alternating tensor

Use $\pi=(2,2,n-4)$ and apply the first conclusion to each of its two indicated pairs. The groups of symmetric letters overlap in the $n-4$ remaining letters. Their transpositions generate the full symmetric group on the $n$ remaining letters. Thus $F_\pi=c_\pi\Delta_\pi G$ for a unique tensor $G(x;y)$ of degrees $(n,n)$.

We claim $G$ is skew. After the test of a pair, set all remaining $y$ slots equal. Up to nonzero scalar the result is
\[
                 B_2G=[s^2 t^2]G(x+sz;y+tz).
\]
It is skew in $x,y$ by induction. The operator $B_2$ commutes with exchanging the arguments and is injective. In fact $V_n\otimes V_n$ is multiplicity free and a highest polynomial in each summand is
\[
                     x_1^{n-j}y_1^{n-j}[xy]^j,\qquad 0\le j\le n .
\]
Take $x=(1,0)$, $y=(1,1)$ and $z=(1,1/2)$. Its coefficient is that of $s^2t^2$ in
\[
                   (1+s)^{n-j}(1+t)^{n-j}(1+(s+t)/2)^j .
\]
It is positive since $2\max(0,2-n+j)\le j$ for $n\ge4$. In one letter use $j=0$. Thus the symmetric part of $G$ vanishes.

Subtract $(1\otimes e)G$ from $F$. The profile $(2,2,n-4)$ is now zero. The second conclusion kills all profiles of length at least three containing a two. In particular $(2,3,n-5)$ is zero. Apply that conclusion for $d=3$ to remove all profiles of length at least three containing a three. This is where $n\ge7$ allows the same argument for both sizes.

## 4. The two-part exceptions

We still have to remove $(d,m)$ for $d=2,3$. By the subtraction in Section 3.1, the alternating term in the smaller test is zero. Consequently the tensor after (4) belongs to
\[
                       S_{(m,m)}V\otimes V_{2d} ,
\]
with $x,y$ the two arguments of the rectangle and $z$ the extra argument.

The intersection of this subspace with the image of $A_d$ is zero whenever $m>d$. Indeed
\[
             \Omega=\partial_{x_1}\partial_{z_2}
                        -\partial_{x_2}\partial_{z_1}
\]
commutes with $E_{zx}$. Since the original $z$ degree is only $d$, the operator $\Omega^{d+1}$ kills the image. On the other hand the rectangle times $V_{2d}$ is multiplicity free by Pieri, with labels $(m+2d-i,m,i)$ for $0\le i\le\min(m,2d)$. In each occurring summand a highest polynomial is
\[
                      [xy]^{m-i}[xyz]^i z_1^{2d-i},               \tag{5}
\]
where the last bracket is the determinant in the first three coordinates. It belongs to the rectangle in $x,y$, since it transforms by the $m$th determinant power under mixing those two arguments.

Set $y=e_1+e_3$ and keep only the first two coordinates of $x,z$. For $i=0$ use $y=e_1$ if only two letters are available. Up to sign, (5) becomes $x_2^{m-i}[xz]^i z_1^{2d-i}$. Apply $\Omega^{d+1}$ and evaluate at $x=e_2$, $z=e_1$. A term with $j$ copies of $x_1z_2$ from the bracket requires exactly $j$ copies of $\partial_{x_1}\partial_{z_2}$ in the operator. All nonzero terms have the same sign $(-1)^{i+d+1}$ apart from the overall sign. The term $j=0$ survives since $m,2d\ge d+1$. Thus no highest line lies in the image. The intersection is a letter submodule, so it is zero. The one-letter case has no rectangle. Since $A_d$ is injective, both two-part exceptions vanish.

## 5. Finishing the induction

All remaining parts are at least four. If some profile of length at least two is still present, choose the smallest part $d$ across the remaining profiles. It satisfies $d\le n/2$. Put $k=2$ for even $d$ and $k=3$ for odd $d$. Use the same centered collinear block as in Section 3 on $k$ sites but extract excess $d$. By minimality only a single part $d$ contributes, with scalar $2$ or $2-2^d$. The transfer to it is injective since $n-k\ge d$. The residual excess is $n-d\le(n-k)-2$. The injectivity in Section 2 removes every profile with that part, a contradiction.

Only the single power sum of degree $n$ remains. For this tensor of degrees $(n,n)$ the rectangle is killed. The other highest polynomials
\[
                x_1^{n-j}y_1^{n-j}[xy]^j,\qquad 0\le j<n,
\]
survive the first transfer from $x$ to $y$, with coefficient $n-j$ because the bracket is unchanged. For clarity put $p=n-1$ and use the three directions $(1,t_i)$ where $(t_1,t_2,t_3)=(0,1,-1)$ with scales $c=(2,-1,-1)$. Use direction $(1,T)$ at the remaining sites, with scales zero after division as justified in Section 2. As in B, formula (5), the test on the transferred polynomial is a nonzero normalization times
\[
      \sum_{i=1}^3 c_i^n [z^j]\,
         (1+(T-t_i)z)^{p-2}\prod_{h\ne i}(1+(t_h-t_i)z).
\]
For $j\le p-2$ the leading coefficient in $T$ is $\binom{p-2}j(2^n+2(-1)^n)$. For $j=p-1,p$ set $T=1$. The respective values are
\[
        -2^n(p-2)+(-1)^n(p+1)2^{p-2},\qquad
        -2^n+(-1)^n2^{p-1}.
\]
Both are negative for $n\ge7$. In one letter only $j=0$ is needed, with all directions one. This leaves exactly the rectangular summand of the single profile and proves the inductive step.

### 5.1. The three base cases

The following are integer rank certificates over a prime field, with the computation included in this package. Use $r=1+\lfloor n/2\rfloor$ letters. The columns are the products of one coefficient of $\prod_{i=1}^n\langle t,v_i\rangle$ and a monomial in the power sums $\sum_i v_i^\alpha$ with $|\alpha|\ge2$, of combined weight $w$. The latter monomials have total degree $n$. The rows are evaluations on centered tuples, the last site being the negative sum of the others. The ranks modulo $8191$ are
\[
 \begin{array}{c|c|r|r|r}
 n&w&\text{columns}&\text{rank}&\text{forced nullity}\\ \hline
 4&(4,2,2)&24&19&5\\
 5&(5,3,2)&52&45&7\\
 6&(6,2,2,2)&342&328&14
 \end{array}
\]
In each row $w_1=n$ and the other coordinates split $n$ as evenly as possible. By Pieri every possible source type has first row at least $n$ and length at most $r$, so it dominates $w$. This follows by balancing the later parts after moving any excess in the first part to those rows. Thus every possible extra kernel summand has a nonzero weight space at $w$.

The alternating square has weight multiplicity $\lfloor\prod_{i>1}(w_i+1)/2\rfloor$ by counting unordered unequal splittings into two weights of size $n$. The rectangle contributes one by semistandard tableaux. The table attains the corresponding rank upper bound. Each modular evaluation lifts to an integer evaluation, so the ranks are lower bounds in characteristic zero. This excludes any additional kernel. The same proof works on every alphabet because every possible highest line lives on the first $r$ letters. The [one-weight argument](../sparse-increments/Critical.md) gives more detail. The additional checks here use ordinary row elimination at the primes $1{,}000{,}003$ and $65{,}537$, with the normalized donor columns of Section 10.1. In this one-weight test either normalization gives the same rank.

## 6. From the kernel to the comparison

The product passes through the quotient of positive-site polynomials by the sums of letters with multipliers positive at every site. Indeed the donor supplies at least one letter on every site. Both forced modules already vanish in this quotient. For the rectangle this holds before taking the quotient. For the alternating square, changing a representative of a centered polynomial adds a combination of the linear sums. The donor makes every multiplier positive. Commutativity then gives the relation. Conversely, all these quotient relations vanish on the centered locus. This proves (1) also for the positive-site quotient.

Put $n=a+1$ and $\lambda=(ab-|\mu|,\mu)$ with $|\mu|=2n$. Assume $a\ge5$ and $b>a$. For fixed $\mu$ let $M_{j,c}=[s_{(jc-|\mu|,\mu)}]h_j[h_c]$ and use the increments
\[
          K_r=M_{r,a}-M_{r-1,a},\qquad C_r=M_{a,r}-M_{a,r-1}.
\]
The first rows are legal since $4a+4\le a^2$. Write $U$ for the degree $2n$ character of the positive-site quotient at $n$ sites, $P$ for the character of $P_n$. The exact correction in B, Section 7 is
\[
                K_n-C_n=[s_\mu]\big(U-h_nP+e_2[h_n]+s_{(n,n)}\big).
                                                                    \tag{6}
\]
Indeed the outer cap removes $h_{n+1}h_{n-1}+h_n s_{(n-2,2)}$ from $U$. The inner cost is $h_n(P-2h_n-s_{(n-2,2)})+h_2[h_n]$. Subtract and use $h_n^2-h_{n+1}h_{n-1}=s_{(n,n)}$. By (1) the right side of (6) is the multiplicity in the cokernel, hence nonnegative.

For $r\ge a+2$ the residual excess $D=2a+2-r$ satisfies $D\le a$ and $D\le r-2$. The cost and the block tests in B, Sections 1 to 3 and Appendix A give $K_r\ge C_r$. In the case $D=a$ there are again only $a-1$ residual sites, the size cap is at least $a$, and the count removes exactly the single part $a$ in the cost formula. Summing proves (2) in the additional degree. Smaller degrees follow from B, and the diagonal is equality.

Section 12.1 gives the small cases for both new degrees.
