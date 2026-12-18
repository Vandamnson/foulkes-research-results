# Two distinguished sites in the ordinary Foulkes comparison

Local research draft, 16 December 2026. Independent mathematical review pending. Work in characteristic zero, extending scalars to $\mathbb C$.

## 1. Statement

Write $\lambda=(ab-m-p,m,\nu)\vdash ab$ and set
\[
 p=|\nu|,\quad s=\ell(\nu),\quad w=\nu_1,\qquad
 S=[s_\lambda]h_a[h_b],\quad T=[s_\lambda]h_b[h_a].
\]
Use zero for a missing part. Logarithms are natural.

**Theorem A.** There are absolute constants $c>0$ and $a_0$ such that
\[
 \boxed{\quad b\ge a\ge a_0,\qquad
       m\le c\,a^2/(\log a)^4,\qquad w\le c\,a/\log a
               \quad\Longrightarrow\quad T\ge S.\quad}             \tag{1}
\]
There is no further condition on the area or height below the first two rows. For example, fixed $\delta>0$ and the two bounds $\lambda_2\le a^{2-\delta}$, $\lambda_3\le a^{1-\delta}$ suffice for all large $a$.

Here is the more detailed statement that gives (1). It has a larger range on tall diagrams. Put
\[
 H=\lceil100\sqrt m\log a\rceil,\qquad R=H+w+2.
\]
**Theorem B.** Suppose $b>a$ and $a$ is sufficiently large. For $m\ge a$, $s\le a-2$, $R\le a/100$, the ordinary comparison holds whenever at least one of the following tests succeeds.
\[
 \begin{array}{rl}
 {\rm (i)}&p\le a/4,\\
 {\rm (ii)}&s\ge 3R,\\
 {\rm (iii)}&p\ge 5000R\log a .
 \end{array}                                                       \tag{2}
\]
In cases (ii) and (iii) we prove a stronger statement. At the adjacent pair the target of inner degree $a$ already has multiplicity at least the dimension of the unrestricted centered source on $a$ sites. In case (iii) with $s<3R$ the inequality is strict. In case (ii) it is strict if the upper bound $U$ of (6) below is positive. This qualification is relevant, for example, to the equality on column tails.

The diagonal gives equality and more than $a$ rows give zero source by Pieri. If $m\le a$ the degree cap on the target is automatic, as recalled below. In the remaining range, the bounds of (1) imply $R\le a/(20000\log a)$ for $c$ sufficiently small and $a$ sufficiently large. Thus (i) and (iii) overlap, proving Theorem A from B. We do not optimize the constants.

Case (i) is the [earlier partition estimate, Theorem 1](../binary-asymptotics/Partition-shift.md), with its $B,m$ equal to our $m,p$. Indeed $R\le a/100$ implies $m\le(a/(10000\log a))^2$. We give the other two arguments here. They do not require an expansion in the count of sites, or an estimate of the first nonzero term of an alternating sum.

## 2. The dimension to be gained and the possible loss

Put $\mu=(m,\nu)$. Use one scalar coordinate $x$ and $s$ further coordinates $Y$ at each site. Let $H_j$ be the sum-zero subspace of the permutation representation of $\mathfrak S_j$. Write
\[
       I_j(\rho)=\dim(\mathbf S_\rho H_j)^{\mathfrak S_j},
       \qquad D= I_{a+1}(\mu)-I_a(\mu).
\]
We regard $I_j(\rho)$ as the dimension of the space of site-symmetric highest polynomials of weight $\rho$ on the centered locus $\sum_i(x_i,Y_i)=0$. This follows by matrix Cauchy. Equivalently extend off the locus by subtracting the mean from every site. The extensions are precisely the simultaneous translation invariants.

Adjoining a zero site gives a surjection from the larger unrestricted space to the smaller one. Indeed extend by centering, then express a symmetric polynomial as a polynomial in sums of single-site monomials of positive degree. Products of these sums give the sums over distinct sites by subtracting terms with fewer sites, proving generation. The same sums on the larger set restrict to the old ones. This surjection respects the letter group and hence passes to highest spaces by semisimplicity. In particular $D$ is the dimension of the kernel of adjoining a zero.

For a legal partition $(jf-|\mu|,\mu)$ put $M_{j,f}=[s_{(jf-|\mu|,\mu)}]h_j[h_f]$. It is the dimension inside $I_j(\mu)$ with degree at most $f$ in each independent site of the translation-invariant extension. To see this, homogenize with a new initial coordinate at each site. Setting these coordinates to one is invertible in the prescribed site degrees, and the raising operators to the initial letter become simultaneous translation derivatives. In particular a single site's degree is at most $\mu_1$ by one-line branching, including after a linear change of site coordinates. This gives the claim for $m\le a$ by $I_a\le I_b$.

Under the hypotheses of Theorem B we have $2m+p\le a(a+1)$ since $p\le aw$ and $R\le a/100$. Thus the first row is legal at the adjacent pair. Multiplication by a power of the highest vector in $\operatorname{Sym}^a$ in its symmetric algebra gives $T\ge M_{a+1,a}$. Also $S\le I_a(\mu)$. The [one-site cap estimate](../centered-flags/main.tex), recalled here, yields
\[
   T-S\ \ge\ M_{a+1,a}-I_a(\mu)\ \ge\ D-L,\qquad
   L=\sum_{\substack{\mu_i\ge\eta_i\ge\mu_{i+1}\\
                         |\mu|-|\eta|>a}} I_a(\eta).              \tag{3}
\]
Indeed split $H_{a+1}=H_a\oplus\mathbb C v$ with $v=e_{a+1}-a^{-1}\sum_{i=1}^a e_i$. The degree in $v$ is the last-site degree, by taking the top coefficient in the last site's variables. Symmetry makes this one test sufficient. Projecting to the forbidden degrees gives an upper bound for the loss by taking all stabilizer invariants on those summands. The interlacing and the degree $|\mu|-|\eta|$ follow from branching.

Set $N=a-1$ and $J=m-a-1$. By interlacing, every label in $L$ satisfies
\[
          \eta_i\ge\nu_i\ge\eta_{i+1},\qquad
                       0\le |\eta|-p\le J.                       \tag{4}
\]
Hence the whole sum is bounded by the sum through scalar degree $J$ of the $Y$-highest multiplicities of shape $\nu$ on $a$ centered sites. Indeed the restriction of the letter group to the scalar and $Y$ directions contains each indicated branching pair once. Relax permutation symmetry to the subgroup fixing the last site. The remaining $N$ sites are independent coordinates on the centered locus. This gives a useful upper bound with no extra transverse letters.

On $N$ independent sites let $B_d(q)$ count site-symmetric $Y$-highest polynomials of weight $\nu$, by scalar degree, with exactly $d$ sites of positive $Y$-degree in each monomial. Let $B_d^{[H]}$ require additionally that every scalar exponent is at most $H$. These are well-defined subspaces, as all the conditions are preserved by the $Y$-letter group. Define
\[
 U_d=\sum_{0\le t\le J}[q^t]B_d(q),\qquad
 V_d=[q^{J+2+d-2R}]B_d^{[H]}(q),                                 \tag{5}
\]
using zero for a negative index. We prove the second inequality in
\[
             L\le U=\sum_{d=0}^N U_d,\qquad
             D\ge V=\sum_{d=0}^N V_d.                            \tag{6}
\]
The first one follows from (4). Both use the same $N$ independent sites.

## 3. Recovering the input from two distinguished sites

Take the direct sum in $V$. In each monomial multiply by $x_i$ at every site with zero $Y$-degree. This operation preserves the $Y$-highest equations. It is reversible, including across different $d$, by reading the $Y$-degrees. Every resulting polynomial $F$ has scalar degree
\[
               J+2+d-2R+(N-d)=m-2R.
\]
Each scalar exponent is at most $H+1$, and every site has positive total degree in each monomial.

For each ordered pair of distinct sites $A,B$ among the $N+2=a+1$ sites, put the following polynomial on the full array, using $F$ on the other sites.
\[
     x_A^R x_B^R\, F\left(\left(x_i,Y_i-\frac{x_i}{x_A}Y_A\right)
                                                 _{i\ne A,B}\right). \tag{7}
\]
The ordering of the other sites does not matter. The substitution has denominator of order at most $w$. Indeed at fixed scalar monomial, the $Y$-highest space is spanned by products of $w$ initial minors of heights $\nu'_j$, by Cauchy and the orbit of a highest vector under changes of sites. Each minor receives a rank-one perturbation and is affine in its coefficient. Equivalently the powers of $1/x_A$ above $w$ vanish by alternation. Thus (7) is divisible by $x_A^{H+2}x_B^R$.

Sum (7) over the ordered pairs. The sum is site-symmetric. It is $Y$-highest by equivariance and unchanged by $Y_i\mapsto Y_i+x_i z$ for any column $z$. It therefore has highest weight $(m,\nu)$ in the full letter group. Each remaining site retains its total degree in the substitution, and the two distinguished sites have positive degree as well. Consequently its restriction to the centered locus belongs to the kernel counted by $D$.

**Recovery.** Fix two sites $1,2$. On the centered locus take
\[
    x_1=T_0,\quad Y_1=0,\qquad
    x_2=-T_0-\sum_{i\ge3}x_i,\qquad Y_2=-\sum_{i\ge3}Y_i .
\]
Reduce the polynomial modulo $(x_i^{H+2}:i\ge3)$. The displayed divisibility kills all ordered pairs except $(1,2)$ and $(2,1)$. For the former the substitution in $F$ is trivial. For the latter a term of positive order $j$ in the perturbation has degree at most $2R-j$ in $T_0$. Hence the coefficient of $T_0^{2R}$ in the sum is exactly
\[
                              2(-1)^R F .                          \tag{8}
\]
No scalar monomial of $F$ was lost in the quotient. This proves simultaneous injectivity after centering and gives (6). It matters that we use this map in the unrestricted kernel. Its image need not satisfy the cap on the independent variables. The loss from that cap is charged separately in (3).

## 4. Scalar degrees on a fixed set of occupied sites

We show uniformly for $3R\le d\le N$ that
\[
                              U_d\le a^{-10} V_d.                   \tag{9}
\]
Fix the first $d$ sites as those of positive $Y$-degree, and put $e=N-d$. The symmetric space is identified by restriction of monomial support with the space invariant under $\mathfrak S_d\times\mathfrak S_e$ for this choice. Its inverse sums translates over all choices of the set.

Let $W_d$ be the space of $Y$-highest polynomials of shape $\nu$ on these $d$ sites with positive $Y$-degree at each, before imposing site symmetry, using only $Y$. Write $c_\sigma$ for the multiplicity of $[\sigma]$ in this $\mathfrak S_d$-module. By Schur–Weyl duality on the tensor power of the space with basis $1,x,x^2,\ldots$,
\[
 B_d(q)=\sum_{\sigma\vdash d} c_\sigma\,
               s_\sigma(1,q,q^2,\ldots)\,h_e(1,q,q^2,\ldots).      \tag{10}
\]
For $B_d^{[H]}$ use the same $c_\sigma$ and stop both alphabets at $q^H$. The infinite identity follows coefficientwise from the finite one. In particular $B_d=0$ for $d<s$ by Cauchy.

Here are details of the shift in each summand. For a standard tableau $P$ of shape $\sigma$ write $A(P)$ for its descent set, where $i+1$ lies in a lower row than $i$. Set
\[
          h=|A(P)|,\qquad \beta=\sum_{i\in A(P)}(d-i)
                                \ \ge\ h(h+1)/2 .
\]
Standardizing a [semistandard tableau](https://www.symmetricfunctions.com/schur.htm#schurCombinatorial) by ordering equal entries from left to right gives a weakly increasing sequence of nonnegative exponents with strict steps at $A(P)$. Conversely these conditions give exactly the tableaux standardizing to $P$. Indeed consecutive entries in a tie cannot move to a lower row, and an entry strictly below another in a column forces a descent between their numbers. Subtract the number of preceding strict steps at every position. The resulting sequence is weakly increasing with sum reduced by $\beta$ and upper bound $H-h$ in the finite case. Thus each $P$ contributes the counts of pairs of partitions, of lengths at most $d,e$ and total weight equal to the requested grade minus $\beta$. The finite case also bounds their largest parts by $H-h,H$, respectively.

Only $\beta\le J$ is relevant to $U_d$. Then $h\le\sqrt{2m}<H/2$ for large $a$. Let $C(v)$ count such pairs before the bounds on largest parts, with $C(v)=0$ for $v<0$. We use
\[
         C(v-u)\le a^{-40} C(v)
        \qquad (0\le v\le m,\quad u\ge H/2,\quad u\text{ integral}). \tag{11}
\]
To prove this let $P_l(j)$ count partitions of $j$ of length at most $l$. One of $d,e$ is at least $N/2$. Write $l$ for the larger one, so $l\ge H$ for large $a$. By the [Hardy–Ramanujan estimate](https://dlmf.nist.gov/27.14.E8), $\mathsf p(j)\asymp e^{K\sqrt j}/(j+1)$ with $K=\pi\sqrt{2/3}>2$. For $u\le j\le m$,
\[
    \frac{\mathsf p(j-u)}{\mathsf p(j)}
       \le C_0(m+1)\exp\{-Ku/(2\sqrt m)\}
       \le a^{-45}\qquad (u\ge H/2)
\]
eventually. By conjugation a violation of the length bound $l$ is counted by partitions with a part above $l$. Removing such a largest part and summing over its value gives $P_l(j)\ge(1-ma^{-45})\mathsf p(j)$ throughout $0\le j\le m$. Hence $P_l(j-u)\le a^{-40}P_l(j)$. Convolve with the other length factor to get (11).

At weight $v\le m$, failure of either largest-part bound is likewise counted by removing one part exceeding $H/2$. The number of bad pairs is at most $2ma^{-40}C(v)$. Now take
\[
                      v=J+2+d-2R-\beta .
\]
For $d\ge3R$ this exceeds $J-\beta$ by at least $H$. Also $v\le m$ since $d\le a-1$. By (11), the sum of counts over grades through $J-\beta$ is at most $(m+1)a^{-40}C(v)$, whereas the bounded count at $v$ is at least $(1-2ma^{-40})C(v)$. This proves (9) for each such tableau and hence after summation. We used no estimate on the coefficients $c_\sigma$.

If $s\ge3R$, all other $U_d$ vanish. This finishes Theorem B(ii).

## 5. When the area below the first two rows is large

Assume (iii), namely $p\ge5000R\log a$. For now take $s<3R$. Write $D_j(\nu)=s_\nu(1^j)$, taking it as zero for $j<s$. At fixed scalar degree $t$ a symmetric polynomial is determined by the $Y$-polynomial coefficients of the sorted scalar monomials. For each such monomial choose the $d$ sites carrying positive $Y$-degree. Even if we forget their stabilizer and positivity, the dimension of the coefficient space of highest weight $\nu$ is at most $D_d(\nu)$. Consequently
\[
 U_{<}:=\sum_{d<3R}U_d
 \ \le\ (m+1)\mathsf p(m)\,(3R+1)\,a^{3R}D_{3R}(\nu).              \tag{12}
\]
In particular the factor multiplying the dimension is at most $\exp(5R\log a)$ for large $a$, by $H\ge100\sqrt m\log a$.

We get a lower bound from the transverse variables alone on $r=16R$ sites. We have $r\le N$, $w\le r$ and $s<r/2$. The space of symmetric $Y$-highest polynomials there has dimension at least
\[
           \dim(\mathbf S_\nu\mathbb C^r)^{\mathfrak S_r}
                              \ge \frac{D_r(\nu)}{2r!}.            \tag{13}
\]
Here the representation on the sites is the full permutation representation. We include the estimate to specify the normalization.

For unitary $g$, the normalized character is the Haar average over unitary frames $Q$ of the product of the determinants of the leading $h$ by $h$ blocks of $Q^*gQ$, one per column of $\nu$ of height $h$. Indeed the product is the matrix coefficient on the tensor of the initial unit wedges, which generates the irreducible highest summand of label $\nu$. Averaging the translated rank-one projector gives the normalized identity there. Use the lower left $(r-h)$ by $h$ block $B_h$ and put $Z=r^{-1}\sum_h\|B_h\|_{\rm HS}^2$, counting columns with multiplicity. The absolute integrand is at most $\exp(-rZ/2)$ by the determinant of $I-B_h^*B_h$. The function $\sqrt Z$ is $2$-Lipschitz in Hilbert–Schmidt distance, by the triangle inequality on the list of at most $r$ blocks. Thus $|\nabla Z|^2\le16Z$.

The [logarithmic Sobolev inequality on $\mathrm{SU}(r)$, Meckes, Theorem 5.16](https://case.edu/artsci/math/esmeckes/Haar_book.pdf#page=159) gives $\operatorname{Ent}(f^2)\le(4/r)\mathbb E|\nabla f|^2$. Conjugation has the same law here as on the unitary group. For $\phi(t)=\log\mathbb E e^{-tZ}$ take $f=e^{-tZ/2}$. Then $t\phi'(t)-\phi(t)\le-(16t^2/r)\phi'(t)$, so $(1/t+16/r)\phi(t)$ decreases from $-\mathbb E Z$. In particular $\phi(r/2)\le-r\,\mathbb E Z/18$.

Each off-diagonal entry has expected squared modulus $(r-|\operatorname{tr}g|^2/r)/(r^2-1)$. Indeed for a uniform unit vector $u$ the diagonal mean square $\mathbb E|u^*gu|^2=(r+|\operatorname{tr}g|^2)/(r(r+1))$ follows from the second moments of the squared coordinates, by normalizing independent complex Gaussians. Subtract the diagonal contribution from $r$. A permutation moving $k$ sites has trace $r-k$ and hence $r-|\operatorname{tr}g|^2/r\ge k$. Since $\sum_h h(r-h)\ge rp/2$, the normalized absolute character is at most
\[
                   \exp(-kp/(36r)).
\]
This is the [flag estimate](../centered-flags/main.tex) specialized to this input. The sum over nonidentity terms is bounded by $\sum_{k=2}^r(r\exp(-p/(36r)))^k=o(1)$ by (iii). Averaging proves (13).

By the hook-content formula,
\[
           \frac{D_r(\nu)}{D_{3R}(\nu)}
               =\prod_{(i,j)\in\nu}\frac{r+j-i}{3R+j-i}
                    \ \ge\ (13/4)^p.                              \tag{14}
\]
The part of (13) supported on fewer than $3R$ sites has dimension at most $2^r D_{3R}(\nu)$ by summing over subsets. This is $o(D_r(\nu)/r!)$ by (14), since $\log(r!)\le16R\log a$. Decomposing by support as in Section 4, we have proved
\[
                      \sum_{d=3R}^r c_{(d)}
                                  \ge D_r(\nu)/(3r!).              \tag{15}
\]
Indeed the symmetric polynomials with exactly $d$ occupied sites are identified with $W_d^{\mathfrak S_d}$, independently of the ambient number of sites once it is at least $d$.

For these $d$, $0\le J+2+d-2R\le m\le NH$ for large $a$. The lower bound uses $m\ge a$, and the upper one follows from $H\le a/100$ and $H\ge100\sqrt m\log a$. The summand for $(d)$ in (10) has a positive scalar coefficient at each such grade, because $N$ exponents from $0$ through $H$ can realize any sum in this interval and can be sorted within the two groups. Thus $V\ge D_r(\nu)/(3r!)>0$. Combining (12) and (14) gives
\[
                    U_{<}\le 3\exp(21R\log a)(4/13)^p V=o(V).
\]
Together with (9) and (6) this proves $D>L$.

For $s\ge3R$ use case (ii), including when (iii) also holds. This finishes the proof of Theorem B and hence Theorem A.

The result concerns ordinary multiplicities. The map (7) is an injection into a kernel on centered configurations. We have made no assertion about the rank of the canonical Foulkes–Howe map. Shapes with much larger second or third row remain outside (1).
