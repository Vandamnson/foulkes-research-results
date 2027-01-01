# A height bound and the exact squarefree contraction criterion

Research draft in characteristic zero. For a partition $\lambda=(A,B,\nu)\vdash ab$ put $q=\nu_1=\lambda_3$, $l=\ell(\nu)$, with missing parts taken as zero. Write
$$
 S_b=[s_\lambda]h_a[h_b],\qquad T_b=[s_\lambda]h_b[h_a].
$$
The ordinary Foulkes comparison asks whether $S_b\le T_b$ for $b\ge a$.

**Theorem A.** Let $b\ge a\ge4$. At every height,
$$
             \boxed{\quad 2B+q\le3a+3\quad\Longrightarrow\quad S_b\le T_b .\quad}  \tag{A}
$$
The comparison also holds under the following more detailed test:
$$
 \boxed{\qquad
 \begin{gathered}
   B+q\le2a,\qquad\text{and either}\\
   l\ge B-a\qquad\text{or}\qquad
   B+i+\nu_i\le 2a+2\quad\text{for all }1\le i\le q .
 \end{gathered}
 \qquad}                                                          \tag{B}
$$
When $q=0$ the row conditions are empty.

The two alternatives in (B) come from different linear maps. [The height argument](Height.md) separates the singleton columns by evaluating on selected differences. It proves surjectivity onto the uncapped space in its range. The second alternative uses simultaneous differentiation in several marked determinants. We first characterize exactly when their contraction maps span a prescribed Schur module. This is a criterion for one step of a construction. Failure of the criterion does not decide an ordinary multiplicity comparison.

The arguments are proposed for independent review. The unrestricted conjecture remains open here. The ordinary comparison and the proof of (A) are in Section 6.

## The contraction problem

Let $M=\dim U$, let $\ell_1,\ldots,\ell_N\in U^*$ be independent with $1\le h\le N\le M$, and take $M\ge d_1\ge\cdots\ge d_h\ge1$. Write $\delta$ for the partition with column heights $d_1,\ldots,d_h$. For $|I|=h$, $I\subseteq\{1,\ldots,N\}$, consider
$$
 C_I:\bigotimes_{j=1}^h\bigwedge^{d_j+1}U
       \longrightarrow\bigotimes_{j=1}^h\bigwedge^{d_j}U,
 \qquad
 C_I=\sum_{\sigma:\{1,\ldots,h\}\xrightarrow{\sim}I}
             \bigotimes_{j=1}^h\iota_{\ell_{\sigma(j)}} .
$$
Each interior product has the first-slot convention. There is no extra sign for the bijection.

**Theorem C.** Projecting to the Cartan component $S_\delta U$, the images of the $C_I$ span that component exactly when
$$
                     \boxed{ d_j+j\le N\quad (1\le j\le h). }       \tag{1}
$$
For $M=N$ the complementary diagram in the $h$ by $M$ rectangle then contains the staircase $(h,h-1,\ldots,1)$.

## 1. The obstruction

Extend the independent covectors to a basis of $U^*$. If $d_j>N-j$, the nonzero dual Cartan tensor
$$
          T_0=\bigotimes_{v=1}^h
                   (\ell_1\wedge\cdots\wedge\ell_{d_v})
$$
is killed by every $C_I^*$. Indeed the first $j$ factors all contain $\ell_1,\ldots,\ell_{N-j+1}$ and at most $j-1$ distinct assigned covectors can avoid this list. Thus every summand of the transpose is zero on $T_0$.

## 2. Duality and the first letter

Assume (1). Let $T$ be a tensor in the dual Cartan component killed by every transpose. The dual Cartan component is the image of the transpose of the Cartan projection, inside $\bigotimes_j\bigwedge^{d_j} U^*$. Choose a volume element $\omega\in\bigwedge^M U$ and use the isomorphisms
$$
 \bigwedge^d U^*\longrightarrow\bigwedge^{M-d}U,\qquad
 \alpha\longmapsto \iota_\alpha\omega .
$$
For decomposable forms we use $\iota_{v_1\wedge\cdots\wedge v_d}=\iota_{v_d}\cdots\iota_{v_1}$. Thus wedging a covector on the left maps to contraction up to sign $(-1)^d$. The product of these signs is independent of the summand in $C_I^*$. The isomorphisms are equivariant with a determinant twist, and applying them to all factors and reversing their order sends the dual Cartan component to the Cartan component of column heights
$$
                  c_j=M-d_{h+1-j}\qquad (1\le j\le h).
$$
Indeed its type is $S_\delta U^*\otimes(\det U)^h$, the irreducible module of shape $\mu=(h-\delta_M,\ldots,h-\delta_1)$. The Cartan component has this type with multiplicity one. All $c_j\ge1$, hence $\mu_1=h$. Denote the resulting tensor by $\widetilde T$.

Use $D=M+1$ letters, including an initial letter $y$. In a basis dual to the chosen covectors, write $z_{i,k}$ for letter $k$ at site $i$ and $y_i=z_{i,1}$. For $u\in U$ write $z_k(u)=\sum_i\ell_i(u)z_{i,k}$. In each tensor factor take the minor on its vectors, with rows $z_1,\ldots,z_{c_j}$, then multiply over factors. By linear extension let $F$ be this polynomial on $\widetilde T$. The map is injective on the Cartan component. It is equivariant in the site space and nonzero on the product of nested initial wedges. In the letters, $F$ is highest of weight $\mu$.

The product $\prod_{i\in I}\partial_{y_i}$ on $F$ must differentiate each minor exactly once. Expansion down the initial row gives the product of minors on $z_2,\ldots,z_{c_j}$ evaluated on
$$
               \left(\sum_{\sigma:\{1,\ldots,h\}\xrightarrow{\sim} I}
                         \bigotimes_j\iota_{\ell_{\sigma(j)}}\right)
                      \widetilde T .
$$
This tensor is zero by the transpose hypothesis and the volume isomorphisms. Since the total first-letter degree is $h$, this says that $F$ belongs to the monomial ideal
$$
             \mathfrak a=(y_1^2,\ldots,y_N^2,y_{N+1},\ldots,y_M)
                      \subset R=\mathbb C[z_{i,k}] .                \tag{2}
$$
Only the surviving squarefree monomials on the first $N$ sites could be detected by those derivatives.

## 3. Koszul resolution in highest weight

Let $\mathfrak n$ be the strictly upper triangular Lie algebra of letter raises, with a raise $E_{ij}$ replacing a letter $j$ by a letter $i<j$. Each generator of (2) is killed by these raises. The generators on distinct variables form a regular sequence, so the graded Koszul complex truncated onto the ideal is an exact resolution
$$
       0\longrightarrow K_M\longrightarrow \cdots
          \longrightarrow K_2\longrightarrow K_1
          \longrightarrow\mathfrak a\longrightarrow 0
$$
of $\mathfrak n$-modules with diagonal torus actions. For an $r$-subset of generators using $t$ squares, the summand in $K_r$ is $R$ with weight shift $(r+t,0,\ldots,0)$, the extra line carrying trivial $\mathfrak n$ action. Work in total degree $|\mu|$, so the relevant polynomial part has degree $|\mu|-r-t$ and is a finite-dimensional polynomial letter representation, zero for negative degree.

To rule out $F$, it suffices to show $H^{r-1}(\mathfrak n,K_r)_\mu=0$ for every $1\le r\le M$. Indeed the long exact sequences then make $H^0(\mathfrak n,\mathfrak a)_\mu$ inject successively into the first cohomology of the first kernel, the second cohomology of the next kernel, and finally $H^{M-1}(\mathfrak n,K_M)_\mu=0$. For $M=1$ only $K_1$ is needed.

For this summand the required weight before the shift is
$$
                    \chi=(h-r-t,\mu_2,\ldots,\mu_D).
$$
By the full flag case of [Kostant's theorem, §4.5](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/05B04F7EE47628E3EFFD49B04DD152AA/S0010437X0200074Xa.pdf/div-class-title-local-intersection-cohomology-of-baily-borel-compactifications-div.pdf#page=11), a contribution in degree $r-1$ would require
$$
              \chi+\rho=w(\gamma+\rho),\qquad
              \rho=(D-1,D-2,\ldots,0),\qquad \ell(w)=r-1
$$
for a dominant polynomial weight $\gamma$. The entries on the right are pairwise distinct. On the left all but the first are in strictly decreasing order. Thus the first entry must move past exactly $r-1$ entries to sort the list. Since $r+1\le D$, one must have
$$
                h-r-t+D-1>\mu_{r+1}+D-r-1,
                \qquad\text{or}\qquad h-t>\mu_{r+1}.             \tag{3}
$$
If $t\ge h$ this is impossible. For $t<h$, at most $M-N$ chosen generators are linear, so $r\le M-N+t$. By (1), for every $j\ge t+1$,
$$
                    M-d_j\ge M-N+j\ge r+1 .
$$
Consequently at least $h-t$ columns of $\mu$ reach row $r+1$, contradicting (3). This proves all the vanishings. Hence $F=0$, so $T=0$ and the theorem follows. $\square$

## 4. Scalar quadratics with one extra place

We give the scalar calculation needed to apply (1) when $x=2$. On $r\ge4$ sites, let one variable have cap 4 and all others cap 3. Then the product of the $r$ partial derivatives maps centered polynomials of degree $r+2$ within these caps onto all centered quadratics.

Label the distinguished variable by 0. For $r=4$ put $D_{ij}=y_i-y_j$ and
$$
        E=\tfrac13 D_{01}^3 D_{02}D_{23}^2,\qquad
        G=D_{01}^2 D_{02}D_{03}D_{12}D_{23}.
$$
Both satisfy the caps. Write $R=\prod_{i=0}^3\partial_{y_i}$. In the order $01,02,03,12,13,23$ the coefficients of $y_i y_j$ in $RE/4$ and $RG/4$ for $i<j$ are, respectively,
$$
         v=(-2,-2,1,2,-1,0),\qquad w=(1,1,1,-2,1,-2).
$$
These follow by extracting $y_i y_j\prod_{k=0}^3 y_k$ in $E,G$. For the first five lexicographic permutations $p$ of $1,2,3$, fixing 0, take the rows $(v_{p(i)p(j)})_{i<j}$ with unordered subscripts. Append $w$. The determinant is
$$
 \det\begin{pmatrix}
 -2&-2& 1& 2&-1& 0\\
 -2& 1&-2&-1& 2& 0\\
 -2&-2& 1& 2& 0&-1\\
 -2& 1&-2& 0& 2&-1\\
  1&-2&-2&-1& 0& 2\\
  1& 1& 1&-2& 1&-2
 \end{pmatrix}=54.
$$
Centered quadratics are determined by their off-diagonal coefficients since the simultaneous derivative is zero. This proves surjectivity on four sites.

Either seed has degree two at site 3. Its translates have degree two at the corresponding site. For larger $r$, extend each translated seed by a product of differences along a path from that site through the $r-4$ new sites. Each new site has degree at most two and the starting degree rises to three. Differentiating from the final site backwards along the new path recovers the original seed up to sign. For any pair of labels choose four sites including the pair and the distinguished site. This gives every squared difference, and these span the centered quadratics.

## 5. Application to the simultaneous determinant lift

In the notation of [the simultaneous determinant lift](../squarefree-wedges/Proof.md#2-the-construction-on-centered-sites), take $x\ge2,\ q>g\ge2,\ s=x+q,\ h=q-g$. Use the scalar support reduction of the simultaneous determinant lift to take $N=q$ absent independent coordinate covectors. For the last $h$ transverse columns, (1) becomes
$$
              \nu'_{g+j}\le q-j\qquad (1\le j\le q-g).             \tag{4}
$$
The scalar condition is automatic for $x\ge3$ since $r=x+g\ge5$. For $x=2$, fix $I$ and expand the enlarged minors in difference wedges based at any one site. The last marked minor has $d_h\le g$ by (4), hence uses at most $g+2$ sites including the base point. Every term contributing after the marked differentiations must involve at least one site of $I$ in this minor, so at most $g+1$ complementary sites occur there. Since $r=g+2$, at least one complementary site is absent. All $q$ determinants together therefore leave scalar cap at least $s+1-q=3$ everywhere on those sites and at least 4 at the absent one. The scalar lift of Section 4 applies separately to each retained term. The product of the marked derivatives kills the discarded terms and leaves the transverse products scalar-independent. Thus the determinant lift works throughout (4) without an additional small-parameter comparison for $x=2$.

## 6. The ordinary comparisons

Assume $b\ge a\ge4$. The diagonal gives equality. By Pieri the source vanishes for $\ell(\lambda)>a$, so let $l\le a-2$. For $B\le a+1$ use the [first-width comparison](../full-first-width/main.tex), including arbitrary ties. For $B=a+2$ the hypotheses of either (A) or (B) imply $q\le a-1$ and [Theorem 1 of the second-width comparison](../second-width/main.tex) applies. If $q\le1$ use [the column specialization](../polarized-quotient/Comparison.md#5-endpoints). Thus take $B\ge a+3,\ q\ge2,\ b>a$.

For (B) put $k=B-a$. If $l\ge k$, the [height theorem](Height.md) applies directly with $H=1+l\ge k+1$. Assume the other alternative of (B). At the adjacent step set
$$
            x=B-a-1,\quad s=x+q,\quad g=a+1-s=2a+2-B-q.
$$
Here $x\ge2,\ s\le a-1,\ g\ge2$. If $g<q$, the row inequalities in (B) are equivalent to (4). Indeed their failure means there is a box of $\nu$ in row $i\le q$ and column $c\le q$ with
$$
                           i+c>q+g .
$$
Such a column must have $c>g$, giving a violation of (4) at $j=c-g$. Conversely a violation there produces such a box in row $q-j+1$. If $g\ge q$ the inequalities hold automatically.

At each step, with current larger parameter $n$ from $a+1$ to the desired $b$, use $x=B-n,\ s=x+q,\ g=n-s$. Until $n>B$, $s$ decreases by one per step and $g$ increases by two, so the box inequalities used for (4) persist. By the [reduction to positive sites](../squarefree-wedges/Proof.md#4-comparing-first-differences), the difference $T_n-T_{n-1}$ is at least $I_{a-1}(x,\nu)=S_n-S_{n-1}$. Here the differences use fixed $(B,\nu)$, with zero for an illegal label. More explicitly, that reduction includes the cases $g\ge q$ and $l\ge s-1$. For $x=0,1$ its auxiliary adjacent comparison works without a restriction on $\nu_{g+1}$. For the remaining cases $x\ge2,\ q>g$ we use Section 5 in place of the sufficient scalar and wedge hypotheses there. It supplies exactly the lift on $s$ sites of cap $s+1$ and shear degree at most $g$. Formula (8) of that draft puts it in the positive kernel on $n$ sites and the markers compare the remaining terms. This explains why the weaker row hypotheses suffice. Above $B$ the source is constant by Pieri and the target can only increase on multiplying by the pure initial-letter generator. Summing from the diagonal proves (B).

Finally under (A) with $B\ge a+3$ we have $B+q\le2a$. If $l\ge B-a$, apply the first alternative of (B). Otherwise $l\le B-a-1$. For $1\le i\le q$ with $\nu_i>0$,
$$
                     B+i+\nu_i\le B+l+q\le2B+q-a-1\le2a+2.
$$
When $\nu_i=0$, use $B+i\le B+q\le2a$. This proves the second alternative and completes (A). $\square$
