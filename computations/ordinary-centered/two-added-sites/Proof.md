# Comparing ordinary multiplicities with at most two added sites

Research draft of 30 December 2026, developed with OpenAI Codex. Work over $\mathbb C$ in stable dimension. Independent mathematical review and formal verification are pending.

## 1. The comparison

**Theorem (proposed).** Let $b>a$ and let $\lambda\vdash ab$ have exactly $a$ parts. Put
$$
        q=\lambda_2=a+s,\qquad s\ge2,\qquad
        P=\sum_{i=2}^a(\lambda_i-a)_+ .
$$
If
$$
                           P+s\le a,                                 \tag{1}
$$
then
$$
               [s_\lambda]h_a[h_b]\ \le\ [s_\lambda]h_b[h_a].
$$

Thus every positive gap is allowed, and the test involves only the tail. Equivalently $2s+\sum_{i\ge3}(\lambda_i-a)_+\le a$. In particular if $\lambda_3\le a$ the entire interval $a+2\le\lambda_2\le\lfloor3a/2\rfloor$ is covered. There is no first-row condition in (1). Here $h_i$ denotes a complete homogeneous symmetric function.

The main issue is the part of the source in which every site outside the low degrees has precisely the minimum active degree. The number of boxes at these sites also bounds the size of all the other contributions. When there is room for both parts of the source we use a one-site test and limit the number of derivatives in the other insertions. When that argument runs out of room the other contributions have already disappeared. We then have two new sites available for a direct test.

We use [A coefficient comparison for every positive gap](../centered-coefficients/Proof.md), abbreviated CC, and [One excess box, Sections A–D](../one-over/Proof.md#a-centering-and-complementing-the-tail), abbreviated OE. In CC notation
$$
 H=s-1,\qquad S=\sum_{i=2}^a(\lambda_i-a-1)_+,\qquad
 T=\#\{2\le i\le a:\lambda_i<a+1\}.
$$
Since $P=a-1-T+S$, (1) is exactly $T\ge S+H$. When $g=b-a=1$ we have $q>b$ and the theorem follows from CC including its [boundary argument](../centered-coefficients/Boundary.md). Henceforth take $g\ge2$. We have $a\ge2s$ since $P\ge s$.

## 2. The spaces and the filtration

Write
$$
 \begin{gathered}
 h=\max(0,q-b),\quad e=\lambda_1-q,\quad
 \rho=(q-\lambda_a,\ldots,q-\lambda_2),\quad
 \epsilon=\operatorname{sgn}^{q},\\
 B=ag-e,\qquad L=a-B,\qquad l=q-B=s+L .
 \end{gathered}
$$
The size of $\rho$ is $as-B$ and its length is at most $a-2$. Summing the rows of $\lambda$ gives
$$
          L=a-P-s+\sum_{i=2}^a (a-\lambda_i)_+\ge0,\qquad
          \rho_1\le l.                                               \tag{2}
$$

Use the ordinary letter model of OE. The source is the highest multiplicity of type $\rho$ in the threshold-$h$ joint kernel on $a$ sites of character $\epsilon$. A simultaneous derivative discards all terms below threshold. This description also holds for $q\le b$, when the original cap is automatic and complementing gives the entire centered space. Threshold zero means the ordinary translation kernel, with constants allowed at a site. For $w\ge1$ use the joint kernel's highest space
$$
 J_w\quad\text{of type } (q^w,\rho)\text{ at threshold }s
                \text{ on }a+w\text{ sites of character }\epsilon .
$$
The target is $J_g$. These spaces have surplus $aw-B\ge0$ over the minimum total degree. Their labels have length strictly less than the site count. Thus each lifts from the full translation kernel by OE, Section B. In odd letters each extra part $q$ adds a determinant. As in CC, Section 2, integration in the full symbol followed by simultaneous contractions proves that $\partial_Z:J_{w+1}\to J_w$ is onto with that twist suppressed. It suffices to use $J_1$ or $J_2$.

For a fixed tail and $g\ge s$ the source is independent of $g$, since $h=0$. The intermediate spaces are also independent of $g$. In particular a comparison at $g=s$ then gives the result for all larger gaps. Reducing to $g=s$ keeps $\lambda_1\ge q$ since $as-B=|\rho|\ge0$.

**Filtration.** Use CC, Section 2. A low site has degree $d_i$ in $[h,s-1]$, and an active site has degree at least $s$. For $j$ low sites set
$$
   k=a-j,\quad r_i=s-d_i,\quad D=\sum_{i=1}^j(r_i-1),\quad
   R=\sum_{i=1}^j r_i=j+D,\quad n=a-R=k-D .
$$
The leading terms, first at the least low count and then at the greatest total degree there, belong to the product of the low-site space with the active joint kernel, with the site character on each group. Thus the sum of the indicated highest multiplicities is an upper bound. Active surplus is $R-B$, and negative surplus contributes nothing.

* At $j=0$ and $B\le0$ the contribution is supplied in $J_1$ by the top-symbol derivative, as in CC.
* At $j>0$ and $R>B$, the method of CC supplies all contributions together in $J_1$, independently of the previous one. The estimates we will use are
$$
       n\ge T-S+1\ge s,\qquad
       \gamma_1\le n+s-1-(T-S)\le n                                 \tag{3}
$$
for each contributing ordinary low-site label $\gamma$, using $\gamma_1=0$ for the empty label. The details and a refinement of the construction are in Section 3.
* The remaining term has $j>0$ and $R=B$, so $B>0$. All active sites are then of size $s$. Summing over the low counts and their profiles gives precisely the highest space $C$ of type $\rho$ and character $\epsilon$ on $a$ sites of degrees between $h$ and $s$. Indeed at the minimum active degree every active entry is in the joint kernel, and fixing the sites of each degree realizes the required character by induction from their stabilizer.

In particular $B\le0$ leaves only the first two cases. Henceforth the last case is at issue. If $L\le s$, then $R>B$ is impossible for a contributing term by (3), since $n<L$. This is the separation between the two arguments below.

## 3. Bounding the sizes in the positive-surplus construction

Let $j>0$ and $R>B$. We detail the use of CC since both the first-row condition and $h\ge1$ from that draft have changed.

The positive surplus gives active length at most $k-1$ in ordinary letters by OE, Section B. In particular $k\ge2$. By Littlewood–Richardson we have $\gamma'_i\ge \rho'_i-(k-1)$, where primes transpose partitions. Since
$$
       \sum_{i\le H}\rho'_i=H(a-1)-S,\qquad \rho'_s=T,
$$
there are at most $S-D$ boxes in $\gamma$ past column $H$. Put $r=\gamma'_s$. Then $r\ge T-k+1$, $r\le S-D$, proving $n\ge T-S+1$. When $\gamma_1\ge s$, the boxes past $H$ include $\gamma_1-H+r-1$ boxes in the first row or column $s$. This proves (3), also immediate for $\gamma_1<s$.

Sections 3–7 of CC apply to these inputs. Indeed the only surplus conditions used there are strict positivity for the correction in Section 5 and $R-B>L_*$ in Section 7, with $L_*=0$ here. The test at each low site has $r_i=s-d_i>0$ tags. It allows $d_i=0$ without change. A zero-degree symmetric factor is a scalar, the corresponding exterior block of size zero is empty, and in the ordinary formula the power of $x_i$ is then $s$. The shifted site contributes the constant polynomial in its lower rows. For $j=1$ the character calculation still uses $q=(s+n)+s-d_1$. No other use of a positive lower bound on $d_i$ occurs.

**Refinement.** For $B>0$ and $L>s$, we can arrange that all sites in the supplied vectors of $J_1$ have size strictly less than $l$, except possibly at $(a,s,L)=(4,2,3)$, treated in Section 6.

In the construction at $R>B$ the insertion sites have size at most $q-R=s+n<l$, including all corrections. At order $v$ in the derivative chain the active sites have total size $ks+R-B+v$, hence their largest size is at most
$$
             s+R-B+v=l-n+v.
$$
It therefore suffices to allow only insertions of mean degree strictly less than $n$ in CC, Section 3. This makes every order $v\ge n$ vanish. The support statement passes between the ordinary and odd realizations since projection on an unordered size profile is a natural map, acting on the same multiplicity spaces after transposition.

The insertions have ordinary type $(q,\gamma)$, with centered first part $q$. Their mean degree is at most $\gamma_1$ by horizontal Pieri, since a removed strip cannot meet a column to the right of $\gamma_1$ while preserving first part $q$. Thus only $\gamma_1=n$ needs attention. In this case (3) gives $T=S+H$ and the inequalities
$$
            n-H+r-1\le S-D,\qquad r\ge T-k+1
$$
are both equalities. All $H$ inequalities on the first $H$ columns of $\gamma$ are saturated. In particular
$$
            \ell(\gamma)=\rho'_1-(k-1)\le j-1.
$$
Here $\ell$ denotes length. This also gives $j\ge2$.

Suppose a nonzero highest marker polynomial $f$ of type $\gamma$ annihilates this smaller collection of insertions under the coefficient map. Include all its site-degree components in $f$ with the normalizations of CC, Section 3. On setting $\sum x_i=0$ in the symmetrized adjoint, the summands of centered first part below $q$ vanish by CC, Section 4. Hence only mean degree at least $n$ can remain. In particular the result vanishes to order at least $n$ when all the other means vanish.

Set $x_0=-\sum_{i=1}^j x_i$, $y_0=0$, $y_i=x_i z_i$ for $i>0$, with $j-1$ lower rows, enough for $\gamma$. After dividing by $\prod_{i=0}^j x_i^s$, the adjoint in CC, equation (4), summed over cosets, becomes
$$
              \left(-\sum_{i=1}^j x_i\right)^n f(z)
                          +\sum_{i=1}^j x_i^n F_i(z).               \tag{4}
$$
Indeed using the transposition $(0,i)$ as representative gives $F_i$ by translating every old column by $-z_i$, with $-z_i$ in position $i$ and the character sign included. Take generic $z_1,\ldots,z_j$, with $f(z)\ne0$. At their generic linear dependence $x=\kappa$ all the $x_i$ including $x_0$ are nonzero. Hence the division is by a unit there. Formula (4) vanishes to order at least $n$ at this point, since the lower mean is proportional to $\sum_i x_i z_i$.

If $n\ge3$, differentiate in two distinct $x$ coordinates. At $\kappa$ the mixed derivative is a nonzero multiple of $f(z)$, impossible.

If $n=2$ then $s=2$ and the marker sites have degrees zero or one. The degree-one sites are symmetrized or alternated. Thus $\gamma_1=2$ forces exactly two degree-one sites with symmetric character, and $\gamma=(2)$. Use just one lower row in (4). If $j\ge3$ the zero-mean subspace $\sum_i x_i z_i=0$ has dimension at least two. Vanishing of the first derivative in $x_i$ there implies the linear identity
$$
                   \left(\sum_m x_m\right) f(z)+x_i F_i(z)=0
$$
on this subspace. The two displayed linear forms $\sum_m x_m$ and $x_i$ are independent on it for generic $z$, again impossible. If $j=2$, then $D=0$ and $a=n+j=4$. The inequalities $s<L<a$ give $L=3$.

This proves the required surjectivity of the smaller coefficient map outside the stated exception. The remaining steps of CC work with this choice of insertions, proving the refinement.

## 4. Testing the zero-surplus part with one added site

Take $B>0$. For $f\in C$ write
$$
   f(Y)=\sum_{\mathbf r} f_{\mathbf r}(Y),\quad
      \deg_{Y_i} f_{\mathbf r}=s-r_i,\quad
      0\le r_i\le s-h,\quad \sum_i r_i=B.
$$
Here $Y_i$ is the column at site $i$. If $f$ is nonzero, its least individual site degree $d$ satisfies $0\le d\le s-1$.

A test is a polynomial of the required ordinary highest type and site character, with all sites of size at least $s$, paired with the invariant space by the factorial pairing. It is the zero functional on $J_w$ precisely when its restriction to the sum-zero site hyperplane is zero. Indeed threshold projection is orthogonal and every vector of the desired type lifts from unrestricted invariants. Orthogonal projection to those invariants subtracts the site mean and commutes with highest conditions and the site character. We may equivalently take conjugate duals throughout.

**Construction.**

For $f\in C$ let $x$ be the first row, with lower columns $y_i$, and use the character projection on all $a+1$ sites of
$$
        x_0^l\sum_{\mathbf r} x^{\mathbf r}
                  f_{\mathbf r}\left((y_i-x_i y_0/x_0)_{i=1}^a\right).
$$
This is a polynomial since $\rho_1\le l$. Indeed each highest $f_{\mathbf r}$ is a linear combination of products of $\rho_1$ initial minors and every shifted minor is a bordered minor divided by $x_0$. The sum has first weight $l+B=q$, is unchanged by adding a multiple of the first row to any lower row, and is highest in the lower rows. Thus its type is $(q,\rho)$. It has a site of size $l$, so it annihilates the vectors of Section 3 whenever the refinement is used. Write $K$ for the kernel of this map to the dual of $J_1$.

Let $0\ne f\in K$ and let $d$ be its least individual site degree. For $L\ge3$ we claim
$$
                           d\ge 2L-3.                               \tag{5}
$$
Write $y_i=x_i z_i$, set $z_0=0$ and impose
$$
               \sum_{i=0}^a x_i=0,\qquad \sum_{i=1}^a x_i z_i=0.
$$
Divide the vanishing character projection by the common factor $\prod_{i=0}^a x_i^s$. The identity distinguished at zero gives $x_0^L f(z_1,\ldots,z_a)$ and the term distinguished at $j>0$ gives
$$
               (-1)^q x_j^L f((z_i-z_j)_{i\ne j},-z_j),
$$
with $-z_j$ in position $j$. These are the coset terms since the old sites already have the required character. Their sum is zero.

Use $a-2$ rows for the $z_i$, sufficient since $\ell(\rho)\le a-2$. Choose a site $j$ attaining $d$. At the other $a-1$ sites take generic independent variable columns $z_i$, and let $\kappa=(\kappa_i)_{i\ne j}$ be a nonzero vector in their one-dimensional dependence space. Generically every $\kappa_i$ and also $\sum_i\kappa_i$ are nonzero. Put
$$
       x_j=-1,\qquad x_i=c_i\ (i\ne0,j),\qquad
       x_0=1-\sum_i c_i,\qquad z_j=w=\sum_i c_i z_i.
$$
This substitution is valid for generic $c$ and then polynomially. The vanishing sum becomes
$$
        (1-\textstyle\sum_i c_i)^L F(w)+G(w)+\sum_i c_i^L G_i(w)=0 .
$$
Here $F$ is $f$ in the chosen column, all other columns fixed, and $G,G_i$ collect the other contributions with their signs. Its homogeneous part $F_d(w)$ is nonzero. Take the component of degree $d+1$ in $c$ to obtain
$$
                -L\left(\sum_i c_i\right)F_d(w)
                        +U(w)+\sum_i c_i^L V_i(w)=0 ,
$$
where $\deg V_i=d+1-L$ and negative degrees mean zero. Differentiate twice in direction $\kappa$, which fixes $w$, to get
$$
                         \sum_i \kappa_i^2 c_i^{L-2} V_i(w)=0.
$$
If $d<2L-3$, then $d+1-L<L-2$, so the individual summands have disjoint monomial supports in $c$. They must all vanish. Now differentiating the degree-$(d+1)$ identity with those terms removed once in direction $\kappa$ gives $(\sum_i\kappa_i)F_d(w)=0$. Since $w$ is arbitrary, this is impossible. This proves (5).

For $L>s$ we have $L\ge3$ and $2L-3\ge s$. Thus $K=0$. Apart from the exception in Section 3 this gives $\dim C$ independent functionals on $J_1$ annihilating all contributions at $R>B$. Adding the dimensions of those contributions proves the comparison in this range. For $L\le s$ only $C$ remains, so the same argument proves the comparison whenever $L\ge3$ and $2L-3\ge s$.

## 5. Testing with two added sites

Suppose $0\le L\le s$. We now construct independent functionals directly on $J_2$ for the whole of $C$ under the conditions
$$
                        B\ge4,\qquad s-h\le B-2.                    \tag{6}
$$
Put $A=\lfloor B/2\rfloor$. For each $\mathbf r$ in Section 4 take every splitting
$$
 \mathbf r=\boldsymbol\alpha+\boldsymbol\beta,\qquad
 |\boldsymbol\alpha|=A,\quad |\boldsymbol\beta|=B-A,\qquad
 \alpha_i\le A-1,\quad\beta_i\le B-A-1,                             \tag{7}
$$
in nonnegative integers. Thus each color occurs at two or more different sites. Such a splitting always exists. The intervals
$$
 \max(0,r_i-(B-A-1))\ \le\ \alpha_i\ \le\ \min(r_i,A-1)
$$
are nonempty since $r_i\le B-2$. For $v=A,B-A$ the sum of $\min(r_i,v-1)$ is at least $v$. If some entry reaches the cap then at least one other entry is positive. Otherwise the sum is $B$. These inequalities put $A$ between the sums of the two endpoints, so we can fill the intervals to that total.

Label the new sites $0,*$. The first two letter rows give columns $X_i=(x_i,z_i)^t$ and brackets $[ik]=\det(X_i,X_k)$. Let $Y_i$ be the column in the next $a-2$ letter rows. Put
$$
         \widehat Y_i=Y_i-
          \frac{[i*]}{[0*]}Y_0-\frac{[0i]}{[0*]}Y_* .
$$
For $f\in C$ take the character projection on all $a+2$ sites of
$$
        [0*]^l\sum_{\mathbf r}\sum_{\text{splittings (7)}}
           \left(\prod_{i=1}^a [i*]^{\alpha_i}[0i]^{\beta_i}\right)
                     f_{\mathbf r}(\widehat Y_1,\ldots,\widehat Y_a).
                                                                    \tag{8}
$$
The shifts preserve highest conditions in the lower rows and make the expression invariant under addition of either of the first two rows to any lower row. The brackets give first-two-row weight $(q,q)$. All denominators clear. Indeed a highest polynomial of type $\rho$ is spanned by products of $\rho_1$ initial minors, by matrix Cauchy and changing columns in a highest vector. Each shifted minor is the corresponding bordered minor divided by $[0*]$ by the Schur complement. Use $\rho_1\le l$. In particular (8) is highest of type $(q,q,\rho)$, and its old sites have degree $s$, with new sites of degrees $l+B-A,l+A$. These are all at least $s$. The old sites already have character $\epsilon$ since we sum all allowable splittings.

**The diagonal test.**

On the centered hyperplane specialize
$$
      X_0=(1,0)^t,\quad X_*=(0,1)^t,\qquad
      \sum_i x_i=\sum_i z_i=-1,\qquad
      Y_0=Y_*=0,\quad \sum_i Y_i=0
$$
with sums on the old sites. Now put $x=z=t$ with generic $t$. We examine the terms of the site projection according to the positions of the two distinguished sites.

If one distinguished site is old and the other is $0$ or $*$, the distinguished bracket is generically nonzero. The brackets from that old site to the other old sites have positive total exponent, since at most one slot of its color can be occupied by a new site. At least one bracket between old sites therefore vanishes, with all shifts finite.

If both distinguished sites are old, say $p,k$, restrict to a generic line transversal to the diagonal. The distinguished bracket vanishes to order one and every other bracket between old sites to order at least one. Let positions $i,j$ in the old list of (8) now be occupied by $0,*$, and write $d_i=s-r_i$, $d_j=s-r_j$. The shifts of columns at old sites stay bounded along the line, since their numerators vanish too. The shifts at the two new sites have at worst simple poles. By the individual degrees in $f_{\mathbf r}$, the vanishing order is therefore at least
$$
                  l+B-r_i-r_j-d_i-d_j=q-2s=a-s\ge2 .
$$
The polynomiality of (8) makes this generic line test sufficient for vanishing on the diagonal.

Only the terms distinguished at $0,*$ remain. Up to a positive normalization the result is
$$
                         \sum_{\mathbf r} N_{\mathbf r}\,
                                 t^{\mathbf r} f_{\mathbf r}(Y),    \tag{9}
$$
where $N_{\mathbf r}$ is the positive number of splittings (7). Indeed swapping the distinguished sites introduces signs $(-1)^l$ from their bracket, $(-1)^B$ from the remaining brackets and $(-1)^q$ from the character. Their product is one. Permutations of the old sites reinforce as well.

For each centered $Y$, vanishing of (9) on $\sum_i t_i=-1$ would imply its identical vanishing in $t$ by homogeneity. Each coefficient would vanish on $\sum_iY_i=0$. But a polynomial $f_{\mathbf r}$ homogeneous separately in the $a$ columns vanishing there vanishes everywhere. A generic tuple of $a$ columns in dimension $a-2$ has a dependence with all coefficients nonzero, so rescale the individual columns by these coefficients. This proves injectivity into the dual of $J_2$ and hence the comparison under (6).

## 6. Closing the small cases

For $s\ge3$, $L=s$ is covered by (5). If $L\le s-1$ then $B=a-L\ge s+1\ge4$. Failure of (6) forces $h=0$, $a=2s$, $L=s-1$. When $s\ge5$ this again gives $L\ge3$ and $2L-3\ge s$. For $s=2$ one has $h=0$, and (6) applies for $B\ge4$. Thus, including the exception of Section 3, the only triples $(a,s,L)$ left to check are
$$
       (4,2,1),\ (4,2,2),\ (4,2,3),\ (5,2,2),\
       (6,3,2),\ (8,4,3).
$$
In the remaining cases at these triples $h=0$, so $g\ge s$ and we may use $g=s$.

For each triple [finite.py](finite.py) lists every positive weakly decreasing tail with first entry $q$ satisfying (1) and (2). The [exact log](finite.txt) shows the source multiplicity is at most $\dim J_1$ in all thirteen cases. We explain the computation to specify the finite step completely.

On $m$ sites with threshold $c$, form the Schur coefficients of the symmetric or alternating power of $\bigoplus_{i\ge c}\operatorname{Sym}^i V$. At a label of length $<m$, the joint kernel multiplicity is obtained by summing those coefficients after removing a vertical strip, with sign $(-1)^v$ for size $v$. Indeed in letter rank $m-1$ the last column in the double complex of OE, Section B, has no Koszul row of index at least $m$. Thus positive Koszul homology vanishes there, and the Euler characteristic gives precisely the kernel by duality and exterior Pieri. For $c=0$ the same conclusion follows directly from the regular sequence of coordinate sums.

The recurrence starts with one copy of the empty partition at $m=0$. To obtain $m$ times the character at $m$, sum over cycle lengths $i=1,\ldots,m$ the character at $m-i$ times
$$
            (-1)^{q(i-1)}\sum_{r\ge c} h_r(X^i).
$$
This is Newton's identity with the site sign, and only terms up to the requested degree are needed. The multiplication uses the alternant rule proved in [CC, Boundary Section 2](../centered-coefficients/Boundary.md#2-finite-check). Evaluate at $(m,c,\eta)=(a,0,\rho)$ and $(a+1,s,(q,\rho))$. For $a\le6$ the script also computes the two original ordinary multiplicities using only the exact site degrees and trivial character. This finishes the comparison. $\square$
