# Removing the height restriction in the ordinary Foulkes comparison

18 December 2026. Research draft, pending independent mathematical review. Work in characteristic zero. We use [Sparse](Sparse.md), [Surplus](Surplus.md) and the preceding [separated coordinate argument](../separated-coordinate/Projection.md), denoted by P. We give the changes to P explicitly, including the case where its active-site lower bound fails.

## 1. Result

For $b\ge a\ge2$, $\lambda\vdash ab$, write
\[
 S=[s_\lambda]h_a[h_b],\quad T=[s_\lambda]h_b[h_a],\quad
 \lambda=(ab-|\mu|,\mu),\quad m_i=\mu_i=\lambda_{i+1}.
\]
Use zero for missing parts.

**Proposed theorem.** Suppose $B,k$ are integers and
\[
 \boxed{\quad
 4096\le B\le a^{1/2000},\quad 2\le k\le B,\quad
 m_1\le a B,\quad m_k\ge a/B,\quad m_{k+1}\le a/B^{110}.
 \quad}                                                          \tag{1}
\]
Then $S\le T$. There is no height assumption. The estimate applies also for $b=a+1$.

For $k=1$ the same statement follows separately from the [distributed shear draft](../distributed-shear/Comparison.md), since $a/B^{110}+64\lceil80\sqrt{aB}\log a\rceil+1<a$. With $B\le a^{1/2000}$ and $\log a\le a^{1/10}$ at the indicated onset, this inequality follows even with $a/2$ in place of $a$ on the right. The proof for $k\ge2$ below has no such dependency.

In particular, for every fixed integer $K\ge1$ and $C>0$ we get eventual comparison along every sequence with $a\to\infty$, $b\ge a$, $\lambda_2\le Ca$ and $\lambda_{K+2}=o(a)$. Indeed take $B_1\ge\max(4096,K,C)$ integral, $B_{i+1}=B_i^{110}$, and use the first $1\le k\le K$ with $m_{k+1}\le a/B_k^{110}$. Eventually $a\ge B_K^{2000}$. If $m_1\le a$ the elementary comparison in P, Section 2, suffices. Otherwise $m_k\ge a/B_k$ by minimality. This gives the claim without any conditions on the intermediate rows.

## 2. Two estimates of the difference

The diagonal and $\ell(\lambda)>a$ are immediate, and $m_1\le a$ was dealt with above. Hence assume $b>a$, $\ell(\lambda)\le a$ and $m_1>a$. Set $u=m_{k+1}$, $R=\ell(\mu)$. Then
\[
                |\mu|+m_1\le(k+1)aB+a^2/B^{110}\le a^2 .
\]
With the notation for centered site multiplicities from P, put
\[
 D=I_{a+1}(\mu)-I_a(\mu),\quad
 Z_r=\sum_{\mu/\chi\ {\rm horizontal},\ |\mu|-|\chi|=r}I_a(\chi),
                     \quad Z=\sum_{r\ge a+1} Z_r .
\]
By P, equation (2),
\[
                               T-S\ge D-Z .                         \tag{2}
\]
If $R+1\ge a/B^6$ we already have the result by P. In the other case put
\[
                         n=a+1,\qquad H=\lfloor a/B^3\rfloor .
\]
This $H$ is the support cutoff used in Sparse and Surplus. Below we use $H_0$ for the different scalar cutoff in P.

Use the centered $a$-site space in each $I_a(\chi)$. It is spanned by the images under restriction to the centered locus of independent symmetric profiles with at most $a$ occupied sites and all occupied degrees at least two. This follows by eliminating linear sites as in Section 4 of Sparse. Call a profile small if
\[
      n\le r\le n+H,\qquad l\le H,\qquad
                      2\le d_i\le H\quad(1\le i\le l),            \tag{3}
\]
where $l$ is the number of occupied sites and $d_i$ are their degrees. In each $I_a(\chi)$ take the span of all the other profile images first. Let $Z_{\rm rem}$ be the sum of the dimensions of these spans, counted for their respective $r$. The dimensions of the quotients are bounded by the small profile sums $G_r=[s_\mu]h_r\sum_{l=0}^H P_l(H)$ in this interval, zero otherwise. Write $G=\sum_r G_r$. Thus
\[
                              Z\le G+Z_{\rm rem}.                   \tag{4}
\]

The cap increment $C_r$ of Sparse satisfies $C_r\le Z_r$ since the top site coefficient uses $I_{a-1}(\chi)\le I_a(\chi)$. For $n\le r\le b$ in the small interval, (2) of Sparse gives $K_r\ge G_r$. At $r=n$ the additional term (8) gives another $J$, where $J$ is the quantity in Surplus. To check the hypotheses, $\lceil m_1/(a-1)\rceil\le2B$ and $R<a/B^6$, so even after reserving another $R+1$ sites the remaining count is at least $a/2$. The second Hilbert test in Sparse applies through $H$. Also $H\le\min(a-1,r-H)$ and $m_2\ge a/B>4H+4$. For larger $r$ use $K_r\ge0$. Alternatively, in Surplus replace $Q_j(a)$ by $Q_j(5H+4)$ at each index $j$. All outputs fit this cap. Apply [Blocks](Blocks.md), Section 5 with cutoff $5H+4\le a/100$ to cover $G_n$ and this smaller $J$ simultaneously. For $n\le r\le b$ the cap cost is at most $G_r$ plus its own remaining dimension. Summing gives the second estimate
\[
                T-S\ge J-Z_{\rm rem},\qquad G\le a^{20}J .          \tag{5}
\]
Only one increment contributes the extra term, even when $b$ is large. Surplus covers the entire interval in (3), including values of $r$ beyond $b$.

## 3. The remaining profile images

We show
\[
                            Z_{\rm rem}\le a^{-40}D .               \tag{6}
\]
It is enough to treat three spaces separately. Their images may overlap. The first space has $r>n+H$. The second has $n\le r\le n+H$ and $l>H$. The third has $n\le r\le n+H$, $l\le H$ and some $d_i>H$. In each case take all applicable images together before counting dimensions. Denote the dimension sum for the case by $Z_*$. Suppose $Z_*>0$.

Keep the highest lines of shape $\nu=(m_2,m_3,\ldots)$ in $x_2,\ldots,x_k,Y$ as in P, Section 2.1. Here $\mu=(m_1,\ldots,m_k,\eta)$ with $\eta_1=u$. Profile restrictions are maps of full letter representations. Taking an image on the multiplicity space specifies the corresponding copies of the irreducible, so this selection has dimension $Z_*$. The scalar support bound (3) of P still holds, with
\[
        \kappa_i^0\ge m_{i+1}\ (i<k),\qquad \kappa_i^0\le m_i,
             \qquad |\kappa^0|\le\sum_{i=1}^k m_i-r .              \tag{7}
\]
If several $r$ occur, use the minimum in the size bound.

For the first and second spaces, eliminate one site by centering and specialize $Y=0$ on $k-1$ more sites as in P, Section 4. This is injective on the selected lines, by the shear argument there. In the second space at least $H-k+1$ of the remaining $N=a-k$ sites have total degree at least two in every monomial. Substituting for the eliminated site only increases exponents on other sites. Specialization may kill terms but cannot reduce the degree of a surviving monomial on an unchanged site.

For the third space take an equivariant section of the image from the small-support profiles before centering. Identify each such profile with its version on $N$ sites by omitting empty positions in the symmetric tensor description, valid since $l\le H<N$. The joint map remains injective including across different profiles. Every term now has a site of total degree above $H$, and on every site the $Y$ degree is at most $u$ by Pieri at shape $\eta$. Thus at least one site has scalar degree greater than $H-u$. This use of a section prevents the high site from being lost in a centering substitution.

Now apply the scalar type, count and site choices in P, Sections 4 and 4.1. They preserve the support assertions, since they do not change the total scalar degree or total $Y$ degree at each site. The third space has no initial $k-1$ coefficients to extract, which only improves the count. Use
\[
 H_0=\lfloor a^{41/50}\rfloor,\qquad A=\lfloor H_0/(4B^{90})\rfloor,
             \qquad q=\lfloor a^{6/25}\rfloor .
\]
The resulting space of active highest vectors has dimension at least $a^{-kq/50}Z_*$, shape $\kappa\subseteq\kappa^0$, $d$ active sites, $q$ ordered sites retaining only their $Y$ variables and $e=a-k-q-d$ unused sites. The active degree restrictions are those in P. We use the following replacement for the height bound of P.
\[
 \boxed{\qquad
      d\ge a/(2B^6)\quad\text{or}\quad
           |\kappa|\le\sum_{i=1}^k m_i-a-H/2 .
 \qquad}                                                         \tag{8}
\]
Indeed the first space has this size saving already in (7). In the second, when $d<a/(2B^6)$ at least $H-k+1-q-d$ of the unused sites have total degree at least two and have no $Y$ variables. Their extracted scalar degrees sum to at least $2(H-k+1-q-d)>H/2$. In the third space $H-u>H/2>A$, so the high site is among the ordered sites whose scalar coefficients were removed. In all cases the active type is selected among the types that actually contribute to the coefficient space. Its size is the remaining scalar degree. Enlarging to the full active highest space of this type preserves that size.

## 4. Restoring the sites when few are active

The choice of the separated coordinate in P uses only $\kappa\subseteq\kappa^0$ and (7). Sections 5 to 7 of P apply without a lower bound on $d$. The upper bound in (9) of P is summed using $d\le a$. All dimension estimates there retain their original constants. If the tensor product is empty, the isometry is the identity and the same inequalities hold. Use P, Section 8 up to the addition of the degree-one sites. Thus we have a type $\sigma=\rho+\theta$ in at least
\[
                 a^{-3kq/100-1}a^{0.29kq} Z_*
\]
copies on $d+q$ sites, all with positive total degree, scalar degree at most $H_0$, and no site purely scalar of degree one or two. Recalling the rectangular charge $\Lambda$ of P, put $\beta_i=m_i-\Lambda$. We have
\[
 \begin{aligned}
 &\Lambda\le 2a/B^{110},\quad |\theta|\le 2a^{0.88},\quad
             \sigma_1-\sigma_2\ge q,\quad \sigma_i\le\beta_i-q,\\
 &\sum_i(\sigma_i-\kappa_i)_+
           \le 2a^{0.88}+2a/B^7+3ka/B^{108}.
 \end{aligned}                                                   \tag{9}
\]
The last inequality follows from (14) of P. The horizontal capacity
\[
       C(\sigma)=\beta_1-\sigma_k-\sum_{i<k}(\sigma_i-\beta_{i+1})_+
\]
satisfies $C(\sigma)\ge a-3a/B^7$ by (7), (9) and the calculation of (16) in P.

If $C(\sigma)\ge e+q$, the horizontal strip construction in P finishes the proof. Otherwise $d<a/(2B^6)$, so (8) and (9) give $|\beta|-|\sigma|\ge a+H/3$. Consequently
\[
          \sum_{i<k}(\beta_{i+1}-\sigma_i)_+
            =|\beta|-|\sigma|-C(\sigma)\ge H/3 .                   \tag{10}
\]
This identifies room in the diagram that the original single horizontal strip could not use.

Set $v=\lceil 4a/B^7\rceil$. Here $e>v$ and $C(\sigma)\ge e-v+q$. Choose $i<k$ with $\beta_{i+1}-\sigma_i\ge H/(3k)$. Move left while the preceding gap of $\sigma$ is less than $2v+q$. The final index $j$ has
\[
      \beta_{j+1}-\sigma_j\ge2v+q,\qquad
             j=1\quad\text{or}\quad \sigma_{j-1}-\sigma_j\ge2v+q.
\]
Indeed $H/(3k)\ge k(2v+q)$, and moving left can lose at most $2v+q$ at a time. On $v$ unused sites take pure scalar degree two. Their symmetric factor contains the one-row type of size $2v$ by polarization. Add these boxes in row $j$ by Pieri. The resulting $\sigma'$ retains both $\sigma'_1-\sigma'_2\ge q$ and $\sigma'_i\le\beta_i-q$. Moreover $C(\sigma')=C(\sigma)$ since $j<k$ and the increased part remains below $\beta_{j+1}$.

The pure degree-two and degree-one factors are identifiable by their occupancies, including their zero $Y$ degree. Use a final horizontal strip of size $e-v$ as in P, Section 8.1, first reducing the second-row cap by $q$. This gives a type $\gamma$ satisfying the recovery lemma of P with all $N$ sites present. In either case
\[
                      D\ge a^{kq/5}Z_*.
\]
Summing the three estimates proves (6).

## 5. Conclusion and remaining scope

Taking (2) with weight $a^{-30}$ and (5) with the complementary weight, then using (4) and (6), gives
\[
            T-S\ge (a^{-30}-a^{-40})D+
                       (1-a^{-30}-a^{-10})J\ge0 .                 \tag{11}
\]
In the nontrivial case of Section 2 this gives strict comparison if $Z>0$. Indeed (4), (5) and (6) then force at least one of $J,D$ to be positive. If all parts from $\lambda_3$ onward are even, then $Z>0$ by the centered determinant construction for $\nu$ in P, Section 9.2. The source is also positive since P, Appendix A applies with $\lambda_1-\lambda_2\ge4a$ and the exception is excluded by the drop in (1).

The alternative in (8) is what lets us treat small heights. The width drop itself is still needed. In particular the proof does not settle arbitrary diagrams with many consecutive rows of comparable size, or the unrestricted ordinary conjecture.

### 5.1. Where height would have failed

For example, let $B=\lfloor a^{1/2000}\rfloor$, $k=B$ and $b=a+1$. Take $m_1=\cdots=m_k=2\lfloor aB/2\rfloor$ and follow these by $\lfloor\sqrt a\rfloor$ rows of length $2\lfloor\sqrt a\rfloor$. For sufficiently large $a$ the height is much smaller than $a/B^6$ and all the displayed widths meet (1). The first row is determined by the area and exceeds $m_1$ by at least $4a$. The source is positive and the inequality is strict. This example allows both the number of intermediate rows and the ratio $m_1/a$ to grow. The total area below the first row exceeds $2a+1$.

For comparison, allow a sequence of rows $m_i=\lfloor 2a/i^2\rfloor$ while positive, again with $b=a+1$. These tails have area at most $4a$ by comparison with an integral. For every $2\le B\le a^{1/2000}$ and $1\le k\le B$ we have $m_{k+1}>a/B^{110}$ for all sufficiently large $a$. This illustrates precisely why a bound on the total area by a constant times $a$ does not by itself imply (1). We make no claim here that such a sequence evades other methods.
