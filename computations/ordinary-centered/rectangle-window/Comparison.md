# Moving a row and more from a Foulkes rectangle

Research draft of 19 December 2026. Independent mathematical review is pending.

## 1. How far the boxes move

Let $1\le a\le b$ and $\lambda\vdash ab$. We compare the ordinary multiplicities
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a]
$$
over the complex numbers. Here $h_i$ is the complete symmetric function and the inner brackets denote plethysm. By Pieri we may suppose $\lambda$ has at most $a$ rows. Pad to exactly $a$ rows and let $q=b-a$. Write
$$
 M=\sum_{i=1}^a(\lambda_i-b)_+=\sum_{i=1}^a(b-\lambda_i)_+.
$$
This is the number of boxes to move from the rectangle $(b^a)$ to obtain $\lambda$. An empty last row costs $b$. The next assertion permits that row to disappear and a growing number of further boxes to move, distributed arbitrarily.

**Theorem 1.** Suppose $q\ge1$ and $K$ is a nonnegative integer. Then
$$
 \boxed{\quad M\le b+K,\qquad \sqrt b\ge10^6\big(K+(q+1)^2\big)
              \quad\Longrightarrow\quad S\le T.\quad}                 \tag{1}
$$

**Corollary 2.** Uniformly in $a\le b$, for all sufficiently large $b$ one has
$$
             M\le b+\frac{\sqrt b}{2\cdot10^6}
                         \quad\Longrightarrow\quad S\le T.          \tag{2}
$$
For odd $b$ the increment $\sqrt b/(2\cdot10^6)$ in (2) can be increased to $b\exp(-C_1\sqrt{\log b})$ for a suitable absolute $C_1>0$. For odd $b$ at fixed gap a positive fraction of $b$ is possible, as detailed in Section 12.

There is no numerical onset claimed for (2). The constants in (1) allow slack in counting partitions.

Theorem 1 uses [the disjoint transfer comparison, Theorem 2](../disjoint-transfer/Surplus.md) for $\lambda_a\ge13q$. We give the argument for $\lambda_a<13q$ here. Both parities use the [mixed character identity](../mixed-center/Mixed.md) and the [quadratic stabilization theorem of OpenAI](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex). We use the latter in the following form. For $d\ge2$ and $n\ge d(d-1)$ there is a surjection
$$
  \operatorname{Sym}^n(\operatorname{Sym}^d H)
        \longrightarrow\operatorname{Sym}^d(\operatorname{Sym}^n H). \tag{3}
$$
It evaluates polynomials on products of $d$ linear forms. Indeed the map is multiplication after embedding each degree-$d$ symmetric tensor in $H^{\otimes d}$ by averaging.

To obtain (2), equality holds for $q=0$ and for $a=1$. For $0<q\le b^{1/5}$ use (1) with $K=\lfloor\sqrt b/(2\cdot10^6)\rfloor$. For the remaining gaps we may take $a>\sqrt b$ by (3). The number $N$ of boxes in the first $b$ columns is $ab-M\ge(a-2)b$. Thus $qN/b^2\ge q(a-2)/b$ is at least a constant times $b^{1/5}$, since $\max(q,a)\ge b/2$. This eventually exceeds $\exp(C\sqrt{\log b})$ for any fixed $C$. Apply [the interpolation draft, Theorem A](../slot-interpolation/main.tex). This last dependence is confined to the uniform corollary. We return to its stronger odd case in Section 12.

For even $b$ the proof compares spaces of polynomials supported on many sites, using derivatives to detect relations. Splitting degrees gives enough room for the remaining inputs. For odd $b$ we change the reference width. Alternation at the old width bounds the degrees needed to perform an exact projection at the new one. This approach leaves the unrestricted conjecture open. For example, emptying two rows already costs $2b$.

## 2. Matrix and polynomial models

A site is a column. To compute $[s_\lambda]h_n[h_f]$ choose a reference width $c\ge f$ and pad $\lambda$ to $n$ rows. Let $\gamma$ list the positive differences $c-\lambda_i$ in decreasing order and $\delta$ the positive differences $\lambda_i-c$ in decreasing order. Take matrices $B,X$ with $n$ columns and respectively $\ell(\gamma),\ell(\delta)$ rows. The coefficient counts joint highest vectors of types $\gamma,\delta$ in
$$
   \mathbb C[B,X]/(BX^{\mathsf T}),\qquad
   \deg B_i-\deg X_i=c-f\quad(1\le i\le n),                         \tag{4}
$$
with simultaneous column character $\operatorname{sgn}^c$. Subscripts here denote columns. We let variables transform as letters and take the first rows to be highest.

For clarity, matrix Cauchy identifies the coefficient with the permutation invariants in weight $(f^n)$ of the site module of type $\lambda$. Dualize and twist by $\det^c$. This gives weight $((c-f)^n)$ and the stated character in the rational module of highest weight $(\gamma,0,\ldots,0,-\delta^{\mathrm{rev}})$. The quotient realizes that module on joint highest vectors by [rational Cauchy](../mixed-center/Mixed.md). Indeed the relations indexed by rows $i,j$ have coprime leading monomials in columns $i+j-1$, using entry weights $4iu-u^2$ and $4(j-1)u-u^2$ in column $u$ after total degree. They form a regular sequence, giving exactly the contraction factor in the character identity. The sum of row counts is at most $n$.

Give monomials orthogonal norms squared equal to the products of their exponent factorials. The orthogonal complement of the ideal in (4) is the joint kernel of
$$
              \sum_i\partial_{B_{ti}}\partial_{X_{si}}              \tag{5}
$$
for all row pairs. The projection respects the row actions by unitary equivariance and complexification. In particular this kernel gives an equivalent model for (4). We call its elements harmonic.

Before imposing (5), form the vector space of single-column monomials in $B,X$ of degree difference $c-f$. We call each monomial a mode and write it in square brackets when it is an algebra generator. Symmetric columns give the site-degree $n$ piece of the polynomial algebra on these modes. Alternating columns give the exterior power of degree $n$. The operators (5) act as derivations, applying the one-site operator inside each bracket in turn. The same holds for row raising operators. In a calculation with fixed total degrees only a finite set of modes is needed.

Set $c=b$ and write $\alpha,\beta$ for the lists of positive excesses and deficits respectively. Let $r=\ell(\alpha)$, $l=\ell(\beta)$ and $e=\lambda_a$. From here on assume the hypotheses of (1) with $e<13q$. Put
$$
 U=K+(q+1)^2,\qquad u=M-\beta_1=M-b+e .
$$
In particular
$$
 \beta_1=b-e,\quad 0\le u\le K+13q,\quad l\le1+u,\quad
                         b/2\le M\le b+K.                           \tag{6}
$$
For $S$ the positive letters are $Y$ of type $\beta$ and the negative letters $X$ of type $\alpha$. For $T$ insert $q$ positive rows $A$ before $Y$, of joint positive type $(b^q,\beta)$. The site degrees are zero and $q$, respectively.

## 3. A restriction lemma

The following estimate controls a whole space of polynomials at once. The columns can have arbitrary vector dimension.

**Lemma 3.** Let $C$ be a complex $p$ by $n$ matrix with every $p$ columns independent, $1\le p\le n$. Let $F(X)$ be homogeneous of degree $M$. Suppose every monomial uses at least $L$ columns and all its nonzero column degrees are at least two. Restriction to $CX^{\mathsf T}=0$ is injective on this space if
$$
                         L>M-n+3p-2.                                \tag{7}
$$

**Proof.** Suppose $F$ is nonzero but restricts to zero. Take the least order $j\ge1$ of a derivative with nonzero restriction. At each point of the linear space, the $j$th differential vanishes if any argument is tangent, by differentiating a lower derivative along that space. Fix any $p$ pivot columns. Directions supported on those columns span the normal quotient, so we can choose a nonzero restriction of a $j$th partial derivative entirely in the pivots.

Apply the first $j-1$ partials to $F$. Along the space the gradient of the resulting polynomial lies row by row in the row span of $C$, using the bilinear pairing. If any $p$ free columns are zero, all entries of this gradient in those columns vanish. Indeed the previous differentiations were in the pivots and a single derivative leaves a factor in any free column it hits. Independence of the chosen $p$ columns forces the entire gradient to vanish there.

Eliminate the pivots. The nonzero restricted $j$th derivative is a polynomial of degree $M-j$ in $n-p$ free columns, vanishing when any $p$ of them are zero. Thus each monomial uses at least $n-2p+1$ free columns. This bound is automatic if fewer than $p$ are free. At least $L-p$ free columns also have degree at least two in each surviving monomial, since eliminating the pivots cannot decrease degrees already present in the free columns. Consequently
$$
                M-1\ge M-j\ge n-2p+1+L-p,
$$
contrary to (7). This proves the lemma.

For the application $C$ is itself a matrix of variables. A nonzero polynomial in $C,X$ stays nonzero as a polynomial in $X$ for generic $C$. Lemma 3 therefore detects it in the quotient (4) whenever the support conditions hold in $X$.

## 4. Source profiles for even width

Assume $b$ even through Section 7. Call a partition $\rho$ of $M$ with all parts at least two a profile. Its length $t$ is the number of occupied sites. Write $H(\rho)$ for the dimension of the joint highest space of types $\beta,\alpha$ on $Y,X$ in $t$ columns, of column degrees $\rho_i$ in each matrix separately, invariant under simultaneous permutations of equal parts.

In the source harmonic algebra set the ground generator $[1]$ to one. This is injective in fixed site degree as its exponent is recovered from the other factors. Set the generators $[Y_i X_j]$ to zero as well. This second restriction is injective on harmonic polynomials. Indeed the commuting derivations (5) exponentiate, and at $[1]=1$ their action on dual points translates these selected coordinates independently. Every point with this ground value can be taken to the slice where the selected coordinates vanish. Every polynomial in the joint kernel is unchanged along the orbits. The two restrictions respect the two row actions.

Grouping the remaining monomials by their list of site degrees gives
$$
                         S\le\sum_\rho H(\rho).                     \tag{8}
$$
The symmetric product at a repeated degree is exactly the invariance in the definition of $H$. In fact $t\le M/2\le a$ in our range.

Call a profile marked if it has two consecutive parts each occurring exactly once. Use any one such pair, fixed throughout for that profile. Put $L=100U$. We will prove
$$
             T\ge\sum_{\ell(\rho)\ge L}
                      (1+\mathbf 1_{\rho\ \mathrm{marked}})H(\rho).  \tag{9}
$$
The extra summands will cover the omitted short profiles.

## 5. Two target polynomials

Let $m$ be the least even integer at least $\max(q(q+1),K+2q)$. We use
$$
  L\ge m+2u+2,\qquad L>K+3(q+l)-2,\qquad b-m\ge 6q+2,                \tag{10}
$$
which follow from (1) and (6). Partition the $b$ sites into a first block of size $m$ and subsequent even blocks of sizes between $q$ and $2q$. Make the first subsequent block of size the least even integer strictly greater than $q$. For the rest, divide into blocks of the least even size at least $q$ and add the even remainder to the last one. Fix these sizes. The actual sites in each block may vary.

**The first block.** On the first block take a symmetric polynomial $D^+(A,Y_1)$ of column degree $q+1$ and row character $\det^m$ in $q+1$ letters, such that
$$
                 D_0(A)=\left[\prod_{i\ \mathrm{in\ first\ block}}
                                  Y_{1i}\right]D^+(A,Y_1)\ne0.      \tag{11}
$$
Here the brackets extract a coefficient. To see existence, apply (3) with $d=q+1$, $n=m$. On $q+1$ linear forms the $m$th power of their determinant is symmetric and nonzero at the tuple of coordinate forms. By complete reducibility it lifts in the same determinant character. Evaluating the lift at their product tests the same squarefree monomial in every site, up to a nonzero normalization. That coefficient occurs in (11). The polynomial $D_0$ is symmetric, of column degree $q$ and row character $\det^m$ in $A$.

**The other blocks.** On each subsequent block $j\ge1$ of size $m_j$ choose a nonzero symmetric polynomial $D_j(A)$ of column degree $q$ and character $\det^{m_j}$, using the [ground invariant lemma](../unequal-rows/Ground.md). Define
$$
          D_* = D_0 D_1 D_2\cdots,\qquad
          D=\operatorname{Av}_{\mathfrak S_b}D_* .
$$
The average is nonzero since it is multiplication in the polynomial ring on $\operatorname{Sym}^q\mathbb C^q$. It is independent of the assignment of sites to blocks.

For a marked profile let $i,j$ be the positions of the chosen degrees $s,s+1$, in that order. Put both positions in block 1, the first block after the initial block 0. Set
$$
 E_{ji}=\sum_{h=1}^q A_{hj}\partial_{A_{hi}},\qquad
 D'_* = D_0(E_{ji}D_1)D_2\cdots,\qquad
 D'=\operatorname{Av}_{\mathrm{fix}(i,j)}D'_* ,                    \tag{12}
$$
where the average fixes both sites individually. The polynomial $E_{ji}D_1$ is nonzero. Otherwise symmetry would give vanishing for every off-diagonal column operator, hence invariance under the special linear group on the $m_1$ columns. It acts transitively on full row rank matrices since $m_1>q$, contradicting positive degree. Treat the two distinguished columns as coefficients and multiply in the symmetric algebra on the other columns. This is still a domain, so $D'\ne0$. It depends on the two positions but no other assignment of sites.

**The maps.** Pad the profile with zeros to length $b$ and let $f$ range over its $H(\rho)$-dimensional space. In the marked case take an independent second input $\tilde f$. The two polynomials are given below, with the second omitted in the unmarked case.
$$
               D\,f(Y,X),\qquad D'\,\tilde f((i\,j)Y,X).           \tag{13}
$$
Here $(i\,j)$ swaps the two $Y$ columns alone. The swap adds one $Y$ letter at $i$ and removes one at $j$, exactly offset by (12). Thus both polynomials have site degree $q$. Average over all simultaneous site permutations. Then project orthogonally onto invariants of the shears $Y\mapsto Y+P A$ for arbitrary matrices $P$.

This projection commutes with the actions of $GL(A)$ and $GL(Y)$ by unitary equivariance and complexification, with permutations, and with the separate $X$ column degrees. It preserves total positive degree at each site. The inputs are highest in each row group, and the invariance supplies all raising equations between $A$ and $Y$. It remains to check injectivity after both this projection and the quotient in (4).

## 6. Testing the projection

Fix the ordered $X$ degrees. Before shear projection only permutations preserving these degrees contribute to this component of the average. They fix both polynomials in (13), since the marked positions are unique. Thus the component is their sum times a common nonzero scalar. Different profiles have disjoint lists of $X$ degrees, and the projection acts on the positive letters only.

Take one $X$ monomial coefficient of the sum. It has the form
$$
                             Dg(Y)+D'g'(Y),                         \tag{14}
$$
with one term omitted if unmarked. Each $Y$ polynomial has highest type $\beta$, with column degrees $\rho$ or its interchange. Choose a nonzero summand to test. We show its pairing with a shear-invariant polynomial can be made nonzero while the other summand pairs to zero.

Expand the chosen $Y$ polynomial into products of $\beta_1$ minors on initial rows of $Y$, of the required column degrees. Indeed a product with the column heights of $\beta$ gives a nonzero highest vector using the first columns at each height. Its column group orbit spans by matrix Cauchy. Expand by Cauchy–Binet and retain the desired degrees. Fix one such product $G$.

**Ordering the sites.** At most $2u$ column occurrences belong to minors of height at least two, since $u$ counts the boxes below the first row. By (10) we can choose $m$ occupied sites outside these occurrences and outside the marked pair. Each has a factor $Y_{1i}$. Make them block 0. Order all remaining occupied sites next, starting with the marked pair if present, and then the empty ones. Use the prescribed block sizes in this order. The choice can depend on $G$ because $D,D'$ are independent of it.

Remove one factor $Y_{1i}$ at each site of block 0. In the remaining blocks expand $D_j$, or $E_{ji}D_1$ in the modified block, as sums of products of maximal minors of $A$, retaining the column degrees. This follows by the same Cauchy argument. Each block of size $m_j$ supplies $m_j$ determinant factors. Assign every remaining $Y$ minor to a different $A$ determinant in a strictly later block than every site of the minor.

To justify the assignment, process the latest required blocks first. For a subsequent block starting at position $k\le t$, the number of $Y$ minors touching that block or a later one is at most $M-2(k-1)$. Indeed the original degrees sum to at least $2(k-1)$ in the earlier sites and the marked pair stays together. Strictly later blocks supply at least $b-k-2q+1$ determinants, sufficient since $k\ge m+1$ and $m\ge K+2q$. Blocks starting beyond $t$ have no requests. For block 0 the total remaining demand is $\beta_1-m\le b-m$. These nested inequalities give the assignment.

**The invariant test.** Put $D^+$ on block 0 in place of $D_0$ and the removed factors. For each assigned pair of minors replace
$$
 \det(A_I)\det(Y_{[h],J})
  \quad\text{by}\quad
 \det\begin{pmatrix} A_I & A_J\\ Y_{[h],I}&Y_{[h],J}\end{pmatrix}. \tag{15}
$$
The columns of $I$ lie strictly later than those of $J$, so the two sets are disjoint. All factors are now shear invariant. In expansion the original term has coefficient one and every correction strictly increases the sum of the $Y$ degrees weighted by block number. In (11) all $Y$ letters remain in block 0. Both terms in (14) have the same total $Y$ degree per block. Therefore all corrections from (15) are orthogonal to (14).

In the terms still contributing, individual $Y$ degrees outside block 0 agree with $G$. This excludes the other summand because the marked pair has unequal degrees in block 1. Inside block 0 the remaining $Y$ minors have fixed column degrees, so the required degrees force exactly one $Y_{1i}$ at each site from $D^+$. By (11) this leaves precisely $D_0$. Thus the pairing is the pairing of $G$ with the chosen $Y$ polynomial times
$$
       \langle D_*,D\rangle=\|D\|^2
       \qquad\text{or}\qquad
       \langle D'_*,D'\rangle=\|D'\|^2 ,
$$
respectively, since the averages are orthogonal projections. Combining these tests linearly with the coefficients of the chosen polynomial gives its squared norm times the nonzero factor. In particular the coefficient in (14) cannot be orthogonal to all shear invariants. This proves injectivity jointly before (4).

Finally every $X$ monomial in the images has at least $L$ occupied sites with no degree one. Apply Lemma 3 with $C$ the stack of $A,Y$, $p=q+l$, $n=b$, using (10). This preserves the whole direct sum in the quotient, proving (9).

## 7. Splitting the short profiles

Put $J=\lfloor\sqrt M/100\rfloor$ and $H=1000J$. By (1) and (6) we have $J\ge1000$ and $L\le J/10$. For each profile with $t<L$ we construct many marked profiles of length at least $L$ by splitting its parts. All newly created parts will be distinct and avoid the retained parts.

Retain all parts below $H$. For each part $k\ge H$, use $\lfloor k/H\rfloor-1$ blocks of size $H$ and one of size $H+(k\bmod H)$. The total number $N$ of blocks satisfies
$$
          9J\le 10J-t\le N\le 10(J+1)^2/J\le11J.
$$
Indeed each original part loses less than one in rounding down its quotient by $H$. Since $N>t$ there is a block of size $H$.

Split one such block as $x,x+1,H-2x-1$ with $x$ in the integer interval $[H/8,H/4]$. At most $3t$ choices meet retained parts. Fix one admissible triple, whose entries are distinct. Order the other blocks arbitrarily. For each of their sizes $z$ choose the split $y,z-y$ with $y$ in the same interval. Forbid every retained or previously created value for either entry. At most $2(t+2N+3)$ choices are lost per step, so at least $70J$ remain. The two new entries are distinct by their sizes. Thus the consecutive parts $x,x+1$ remain unique.

After deleting the retained parts and the fixed triple we can recognize all small entries $y$ by size. An assignment of these to the ordered blocks fixes the entire splitting. Consequently for this one input there are at least
$$
              (70J)^{N-1}/(N-1)!\ \ge\ 6^{N-1}\ \ge\ 6^{8J}
$$
different output profiles. Each has at least $L$ parts and at most $M/2$.

There are fewer short inputs altogether. Adding a staircase of size $t(t-1)/2$ makes the parts distinct, so each partition gives $t!$ ordered compositions. With $\mathrm e$ denoting the base of the natural logarithm, the number is at most
$$
 \sum_{1\le t\le J/10}\frac{\binom{M+t^2}{t}}{t!}
 \ \le\ \sum_{1\le t\le J/10}
                  \left(\frac{\mathrm e^2\,40001J^2}{t^2}\right)^t
 \ \le\ J(4\cdot10^7)^{J/10}<6^{8J}.
$$
The middle summand increases up to $J/10$ by logarithmic differentiation. Choose distinct output profiles greedily.

Finally if $\rho'$ is the chosen output of $\rho$, then $H(\rho')\ge H(\rho)$. Polarize the $Y$ and $X$ degrees at each split site separately to the prescribed new degrees. Restricting the new columns of each group back to their diagonal recovers the input up to a nonzero product of multinomial coefficients. The map respects the two row groups. Equal parts in the output can only come from untouched sites, so their required symmetry is preserved. The second copies in (9) now cover every omitted term of (8), proving (1) for even $b$.

## 8. Odd width and a change of reference

Assume $b$ odd. We first derive a finite comparison that also applies independently of the bounds (1) and (6). For $a\ge2$, $q\ge1$ and $\ell(\lambda)\le a$, let
$$
 \begin{aligned}
   c&=b+1,\qquad d=q+1,\qquad e=\lambda_a,\\
   \sigma&=\text{positive parts of }(c-\lambda_{a-1},\ldots,c-\lambda_1),\\
   \theta&=\text{positive parts of }(\lambda_1-c,\ldots,\lambda_a-c),\\
   h&=|\sigma|,\quad v=|\theta|,\quad w=h+v .
 \end{aligned}
$$
The size identity gives $e+v-h=d$.

**Proposition 4.** With $b$ odd and this notation,
$$
             b\ge d(2d+2)w+d(d-1)\quad\Longrightarrow\quad S\le T. \tag{16}
$$

Here is why it suffices. At the old reference $b$ the source was alternating. Suppose $S>0$. In a nonzero monomial of its exterior model there is at most one degree-zero mode. Of the $a$ modes at most $M-a+1$ have $X$ degree at least two. Thus at least $2a-2-M$ have degree one. At most $u$ of the latter use a $Y$ letter other than the first. Distinctness of the remaining modes $[Y_1X_j]$ forces $r\ge2a-2-M-u$. Consequently
$$
 v=M-r\le 3K+15q+2,\qquad w=2v+e-d\le6K+43q+4.
$$
In particular $w\le50U$, $d^2\le U$ and (1) more than implies the size hypothesis of (16).

At the new reference $c$ both models are symmetric. Use core letters $x$, further positive letters $Z$ of type $\sigma$ and negative letters $X$ of type $\theta$. The source has just one core letter, with required weight $c-e$, and site degree one. The target has $d$ core letters of joint type $(c^{d-1},c-e)$ and site degree $d$. This accounts for the $q$ appended zeros. To extract the target core type we tensor with an auxiliary copy of $\operatorname{Sym}^e\mathbb C^d$ and extract $\det^c$ in the combined action. This is exact because $\det^c\otimes(\operatorname{Sym}^e\mathbb C^d)^*$ has the desired highest weight. The auxiliary factor does not participate in the other equations.

## 9. Normalization with a degree bound

We detail the normalization used in the [earlier slice argument](../reverse-growth/Seed.md). Write $D=1$ in the source and $D=d$ in the target. A mode of bidegree $(s,t)$ in $Z,X$ has the form
$$
             [p(x)Z^\eta X^\nu],\qquad
       |\eta|=s,\quad |\nu|=t,\quad \deg p=D+t-s\ge0.
$$
The modes $(0,0)$ are the ground modes. Work with a finite truncation $s\le\max(1,h)$, $t\le\max(1,v)$, using all the indicated core letters. The equations beyond the highest conditions within each alphabet are the derivations induced on single modes by
$$
  A_{ij}=x_i\partial_{Z_j},\quad B_{ik}=\partial_{x_i}\partial_{X_k},
             \quad C_{jk}=\partial_{Z_j}\partial_{X_k}.              \tag{17}
$$
They lower $s$ or $t$. Their only nonzero commutators up to reversal are $[B_{ik},A_{i'j}]=\delta_{ii'}C_{jk}$. Thus ordered exponentials of the three families give the group they generate.

The algebra is a polynomial ring on the modes, viewed as functions on the dual space. Put $m_D=x_1\cdots x_D$ and let the ground point $F$ take the coefficient of $m_D$. On a dual point with ground component $G$ select the coordinates
$$
      [(m_D/x_i) Z_j],\qquad [m_D x_i X_k],\qquad
                         [m_D Z_j X_k].                              \tag{18}
$$
The first two translation matrices, with row $i$ and column $i'$, have entries
$$
          G(x_{i'}m_D/x_i),\qquad G(\partial_{x_{i'}}(m_D x_i)).
$$
At $G=F$ these matrices are the identity and twice the identity. The third family translates by $G(m_D)$ times its parameter. Absent alphabets require no operations. Let $P,Q,R$ be the determinants of the two matrices and the last scalar, respectively. Normalize $\Delta=PQR$ by a constant so $\Delta(F)=1$. It has degree $2D+1$ in ground coordinates.

Where $\Delta\ne0$, use the first two families to set the first two sets in (18) to zero. They do not disturb each other's selected coordinates. Then set the third set to zero by the last family. These ordered parameters are unique, hence normalization is constant on every orbit. It commutes with both smaller row groups since the same matrices are used for every letter.

The first two parameter families have denominators $P,Q$. On the third set before the final translation the expression involves at most one parameter from each of the first two families in any term, since the bidegree is $(1,1)$. Thus the final parameters have denominator dividing $PQR$. All parameters have total site degree zero as rational functions. A normalized mode of type $(s,t)$ uses at most $s+t$ parameters per term, so $\Delta^{s+t}$ clears its denominators and it has site degree one before clearing. This gives a uniform degree bound for lifting polynomials from the slice.

In the source set $G=F$ and (18) to zero. Restriction is injective on harmonic highest vectors of the fixed site degree $a$. There is a single ground coordinate, so homogeneity and the orbits just described cover the dense open set of nonzero ground. At $D=1$ all modes of the three bidegrees in (18) have been removed. A remaining monomial consists of $k\le w$ nonground modes, of total bidegree $(h,v)$.

## 10. Putting the source on the target slice

For each remaining source mode multiply its core monomial by $x_2\cdots x_d$ inside the bracket, giving the required target mode. Tensor the product of modes with $x_1^e$ in the auxiliary factor. For a monomial with $k$ factors the combined core weight is
$$
                 (k+v-h+e,k,\ldots,k)=(k+d,k,\ldots,k).
$$
Apply the product of the $d-1$ operators $x_i\partial_{x_1}$, $2\le i\le d$, acting on all modes and on the auxiliary factor together. Average over core permutations. Each term now has weight $((k+1)^d)$. The result is fixed by core permutations and by the determinant-one diagonal torus.

This linear map on source slice polynomials is injective. On each monomial all coefficients in these operations are nonnegative and at least one is positive, since there are $k+d$ copies of $x_1$ initially. The three bidegrees of (18) are absent throughout, so no terms are killed on the target slice. Forgetting the core monomials in each factor recovers the multiset of $Z,X$ monomials, and this determines the source slice monomial because the source core had dimension one. Distinct inputs therefore have disjoint supports in this basis. The construction commutes with the $Z,X$ groups.

For each $k$ pull back the resulting polynomial by the normalization at $D=d$. Multiply by $\Delta^w$, and pad by a power of the ground coordinate $[m_d]$ to the common site degree
$$
                            b_0=(2d+2)w.                            \tag{19}
$$
Indeed after clearing denominators the site degree is $k+(2d+1)w\le b_0$. The multipliers have value one at $F$. The lifted polynomial $P_0$ is killed by (17), since it is invariant on the open set, and it remains highest in $Z,X$. Its combined core degree, counting the auxiliary factor, is $db_0+v-h+e=d(b_0+1)$. Its restriction to the slice over $F$ is still the injective image just constructed.

It remains to reach site degree $b$ and extract the required determinant. A projection could in principle annihilate vectors. The next lemma shows how to choose a single multiplier so that projection recovers the entire restriction.

## 11. An exact projection using products of forms

Let $H=\mathbb C^d$, $d\ge2$, and $F$ the coefficient functional used above. Write $F\cdot g$ for the functional on $\operatorname{Sym}^d H$ sending $p$ to $F(gp)$. On a pure power $z^d$ it takes the value $d!\prod_i(gz)_i$. Thus it is, up to a fixed scale, the product of the rows of $g$ viewed as linear forms.

**Lemma 5.** Let $m,n\ge0$ and $n\ge\max(d(d-1),(d-1)m)$. Let $\mathcal L$ be the subgroup of monomial matrices in $SU(d)$ and $\chi(l)$ the sign of the underlying permutation. There is a single $Q_0\in\operatorname{Sym}^n(\operatorname{Sym}^d H)$ such that for every homogeneous polynomial $f$ of degree $dm$ in matrix entries,
$$
       \int_{SU(d)} Q_0(F\cdot g) f(g)\,dg
                   =\int_{\mathcal L}\chi(l)^n f(l)\,dl.            \tag{20}
$$
Both Haar measures are normalized to mass one.

**Proof.** Write $f_{\mathcal L}(g)=\int_{\mathcal L}\chi(l)^n f(lg)\,dl$. This is the orthogonal projection onto the indicated left character. Suppose $f$ pairs to zero on the left of (20) for every possible multiplier. We claim that $\overline{f_{\mathcal L}(g)}$ on $SU(d)$ is itself an allowed multiplier evaluated at $F\cdot g$.

On $SU(d)$ replace each conjugated entry by its cofactor. This gives a homogeneous polynomial of degree $d(d-1)m$. Average the polynomial over the determinant-one diagonal unitary group on the left, which leaves its values on $SU(d)$ unchanged. All surviving monomials have degree $(d-1)m$ in each row. Multiply by $\det(g)^{n-(d-1)m}$, again without changing the values there. The result $R_0$ has degree $n$ in each row.

We may symmetrize $R_0$ in its rows. Indeed for each permutation matrix $P_\pi$ choose a diagonal unitary $D_\pi$ of determinant $\operatorname{sgn}\pi$. Then $D_\pi P_\pi\in\mathcal L$ and on $SU(d)$
$$
 (\operatorname{sgn}\pi)^n R_0(P_\pi g)
       =R_0(D_\pi P_\pi g)=(\operatorname{sgn}\pi)^n R_0(g).
$$
The symmetric polynomial therefore still has the required values. By (3) it comes from a ground polynomial of degree $n$ evaluated on the product of the rows, absorbing the fixed scale in $F\cdot g$. This proves the claim.

The assumed vanishing now implies
$$
       0=\int_{SU(d)}\overline{f_{\mathcal L}(g)}f(g)\,dg
                           =\|f_{\mathcal L}\|_2^2 .
$$
Thus $f_{\mathcal L}(1)=0$. On the finite-dimensional space of such $f$ the right functional in (20) vanishes on the common kernel of all left functionals. It is in their span, which is already their image by linearity in $Q_0$. This proves the lemma.

**Completing Proposition 4.** Take $m=b_0+1$, $n=b-b_0$. The bound in (16) gives $n\ge(d-1)b_0+d(d-1)$, sufficient for Lemma 5. Multiply $P_0$ by $Q_0$ in the ground variables and take the $SU(d)$ average in the combined core action. The joint kernel in (17) is core stable and preserved by ground multiplication. The result has site degree $b$ and combined core degree $d(m+n)=dc$, so this average selects precisely $\det^c$.

Evaluate on the slice with ground $F$, leaving the other free coordinates and the auxiliary factor arbitrary. Each coefficient of the averaged polynomial is the left side of (20), with $f(g)$ the corresponding coefficient of $gP_0$ restricted to the slice. These are homogeneous polynomials of degree $dm$ in $g$. For $l\in\mathcal L$ write $l=\zeta k$ with $\zeta^d=\chi(l)$. Then $k$ is a permutation times a determinant-one diagonal matrix. It fixes $F$ and preserves the slice since the sets in (18) are carried into themselves up to scaling. By Section 10 the restricted polynomial is $k$-invariant. The scalar acts by $\zeta^{dm}=\chi(l)^m$, so $f(l)=\chi(l)^m f(1)$. Since $m+n=c$ is even, the right side of (20) is exactly $f(1)$.

The target average therefore recovers the entire injected polynomial on the slice. Removing the auxiliary factor by the determinant multiplicity identity of Section 8 gives $T\ge S$. This proves Proposition 4 and completes Theorem 1.

## 12. A linear allowance at fixed gap for odd width

For $b$ odd and $q\ge1$ set $d=q+1$. The proof of Section 8 gives the following finite version, with $K\ge0$ integral.
$$
 \begin{aligned}
 M&\le b+K,\\
 b&\ge 2d(d+1)(6K+43q+4)+d(d-1)
 \end{aligned}
 \qquad\Longrightarrow\qquad S\le T .                              \tag{21}
$$
Indeed use the disjoint transfer comparison for $e\ge13q$. Otherwise $u\le K+13q$, and the exterior count gives $w\le6K+43q+4$ without using a lower bound on $b$ beyond the hypotheses here. Apply Proposition 4. At a fixed gap this allows $K=\lfloor b/(24d(d+1))\rfloor$ eventually.

For the uniform odd case let $C$ be the positive constant of the interpolation theorem used in Section 1. If $q\ge\exp((C+1)\sqrt{\log b})$ then the same argument with $M\le2b$ gives the comparison for large $b$. Otherwise take $C_1=3(C+1)$ and $K=\lfloor b\exp(-C_1\sqrt{\log b})\rfloor$. For $q\ge1$ the right side of the lower bound on $b$ in (21) is $O(q^2 K+q^3)=o(b)$ uniformly in this remaining range. This proves the claimed improvement.

## 13. Two families with positive source

Take $a=b-1$ and $s\ge1$. The following examples both have $e=0$. Their number of rows shorter than $b$ grows with $s$.

**Even width.** Let $r=b/2+s$ and take
$$
         \lambda=((b+2)^r,b^{a-r-s-1},(b-2)^s,0).
$$
Here $M=b+2s$. Suppose $r+s+1\le a$. In (4) the types are $\alpha=(2^r)$ and $\beta=(b,2^s)$. On $r$ sites take the square of an $X$ determinant. Multiply by the square of a $Y$ determinant on the first $s+1$ sites and by $Y_{1i}^2$ on each other site of the $r$. Symmetrize over all $a$ sites. This highest polynomial remains nonzero on $YX^{\mathsf T}=0$. Choose real $Y$ with every $s+1$ columns independent and first row nowhere zero. The remaining $a-r$ sites span the row-letter space of $Y$, so take $X$ equal to the identity on the first $r$ sites and solve linearly for the other columns. The identity term is positive and all terms are nonnegative. Thus $S>0$ throughout this family. In (1) we may let $s$ grow on the scale of $\sqrt b$ with a sufficiently small constant.

**Odd width.** For $b\ge48s+26$ take
$$
       \lambda=((b+3)^{s+1},(b+1)^{a-2s-2},(b-1)^s,0).
$$
Now $M=b+s$, $\sigma=(2^s)$, $\theta=(2^{s+1})$, $w=4s+2$, and (16) applies. On the source slice of Section 9 take $s$ factors of bidegree $(2,2)$ and one of bidegree $(0,2)$. In the corresponding ordered columns use a squared determinant on the first $s$ columns of $Z$ and a squared determinant on all $s+1$ columns of $X$. Supply the core powers $1$ on each of the first $s$ columns and $3$ on the last. The polynomial is symmetric on the first $s$ columns, hence gives a nonzero polynomial in the indicated free modes. It is highest of the required two types. Normalize at $D=1$, clear by $\Delta^w$ and pad by the ground generator to site degree $a$, possible since $s+1+3w\le a$. Restriction recovers the original polynomial. The single core weight is $a+v-h=c$, as required. Thus $S>0$ also in this family.

For instance, at $b=75$, $s=1$ the computed pair $(S,T)$ is $(2,17)$. At $b=123$, $s=2$ it is $(3,122)$. The calculation expands the mixed character in the smaller alphabets and counts the remaining pure core monomials directly. These values illustrate the bounds and are not used in their proofs.

## 14. What limits the argument

The two constructions have different quantitative constraints. For even width, (7) charges one occupied column for each unit by which $M$ exceeds $b$, in addition to the cost of the positive rows. Our splitting argument supplies distinct new degrees, which limits the number of new sites to order $\sqrt M$. For odd width the exact projection works with no support hypothesis, but the cost in (19) is proportional to the degree left after changing the reference. A second empty row can make that degree comparable to $b$.

There is a further restriction on the possible loss in Lemma 3. It applies even without the lower bound $L$ and can distinguish the difficulty of the two steps at even width.

**Proposition 6.** Suppose the nonzero polynomial $F$ in Lemma 3 is highest of type $\alpha$ in its row letters and all its nonzero column degrees are at least two. If its restriction is zero, then
$$
                     \sum_{i>p}\alpha_i\le 2(M-n+2p-2).             \tag{22}
$$
Thus any type violating (22) survives the quotient step for arbitrary support.

**Proof.** Use the first nonzero restricted derivative of order $j$ from Lemma 3 and any fixed $p$ pivots. Pick a monomial of the restricted derivative with nonzero coefficient. It uses at least $n-2p+1$ columns. In an original monomial contributing to it let $H$ be the total degree in the pivots and $t_0$ the number of occupied free columns. Eliminating the pivots can add at most $H-j$ new columns. Hence
$$
       n-2p+1\le t_0+H-j,\qquad M\ge H+2t_0.
$$
Writing $B=M-n+2p-2$, this gives $t_0\le B$ and $M-H\le B+t_0\le 2B$.

The original column degree component is still highest of type $\alpha$. By Pieri its shape can be built by adding the column degrees as horizontal strips, taking the pivots first. After the first $p$ strips the intermediate shape has at most $p$ rows and size $H$, so $\sum_{i\le p}\alpha_i\ge H$. This proves (22).

For example, when $M=b+K$ and $p=q+l$, a loss in the last step of Section 6 forces all but at most $2K+4p-4$ excess boxes into the first $p$ rows. This leaves the earlier shear projection as a separate constraint.

The projection lemma itself is independent of these estimates. It converts an injection on the selected slice into a determinant projection at a finite degree. To use it much farther from the rectangle one would need a smaller degree cost for the lift, or a choice of ground and slice that keeps more of the large rows in the core.
