# A second large site in the ordinary Foulkes comparison

Research draft in characteristic zero, awaiting independent review. Throughout $b\ge a\ge2$ and $\lambda\vdash ab$. Write
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad h=\ell(\lambda).
$$
Use zero for missing parts. The earlier [adding sites argument](../polarized-quotient/Comparison.md) gives $S\le T$ for $\lambda_2+\lambda_3\le a+h$. We study the excess over this bound.

## 1. A row criterion

Set
$$
       m=\lambda_2,\quad w=\lambda_3,\quad v=\lambda_4,\qquad
                        k=m+w-a-h .
$$
For $h>a$ the source is zero by Pieri. For $m\le a$ the preceding argument also gives the comparison. We may take $h\le a<m$.

**Theorem.** Suppose $k\ge1$, $w\le a$, and
$$
           \boxed{\quad h-v\ge5k,\qquad w-v\ge3k .\quad}            \tag{1}
$$
Then $S\le T$ if at least one of the following holds.
$$
          w\le h,\qquad w+k\le a+1,\qquad
                           h-v\ge(k+1)^2+1 .                       \tag{2}
$$
There are no further constraints on the lower rows or on $b$. Section 2 gives a more flexible test. The unrestricted conjecture remains open in this work.

For instance, for $s\ge1$ take $a=40s$, $b=a+1$, and use all remaining boxes in the first row after prescribing the tail
$$
                    \mu=(52s+2,30s,(18s)^{40s-3}).
$$
Here $h=a$, $k=2s+2$ and $|\mu|=720s^2+28s+2$. Section 7 shows that $T>S>0$. The excess grows linearly and the area below the first row is asymptotic to $0.45a^2$.

The main point is to deal with two large degrees simultaneously. The earlier transfer handles one largest degree. We separate its unused target multiplicities by the next largest degree. Increasing the first row of a smaller partition makes an injection into each of these spaces. The second horizontal strip in the output records which contributions are new. This leaves a choice of two integers to distinguish the possible inputs. We give the count and the inverse explicitly.

## 2. A finite test for the two bounds

Fix the nonempty tail $\mu=(m,w,\nu)$ with $\nu_1=v$, and write $d=|\mu|$. Following [Adding sites, Section 1](../polarized-quotient/Comparison.md#1-two-increasing-bounds), put
$$
 \begin{aligned}
 f(r,c)&=[s_{(rc-d,\mu)}]h_r[h_c],\\
 B(r,c)&=f(r,c)-f(r-1,c)-f(r,c-1)+f(r-1,c-1).
 \end{aligned}
$$
Set $f=0$ on the axes and for invalid first rows. The ordinary difference is
$$
             T-S=\sum_{i=a+1}^b\sum_{j=1}^a
                               \big(B(i,j)-B(j,i)\big).            \tag{3}
$$
The earlier proof gives nonnegativity term by term when $j<h$, $i>m$ or $i+j>m+w$. For the other pairs write
$$
                    p=m+w-i-j,\qquad \delta=i-j.
$$

**Proposition.** Take $i>j\ge h$, $m\ge i$, $p\ge0$, $j\ge6$, $4\le w<i$ and $v\ge1$. For each integer $0\le u\le p$ consider the input pairs
$$
             0\le x\le\delta,\qquad u\le z,\qquad x+z\le p .        \tag{4}
$$
Suppose for each $u$ there are at least as many output pairs $(t,q)$ of integers satisfying
$$
 \begin{aligned}
       &t\ge2,\qquad 2t+p+v<j,\\
       &\max(1,i+u-m)\le q\\
       &\hspace{20pt}\le\min(\delta,i+u-w,j+u-v-p-t,w-v-p-t).
 \end{aligned}                                                     \tag{5}
$$
Then $B(i,j)\ge B(j,i)$.

All choices may depend on $u$. One may compare the two counts directly. For (4) the count is $(r+1)(p-u+1)-r(r+1)/2$ with $r=\min(\delta,p-u)$. For (5) sum the lengths of the integer intervals for $q$, using zero for empty intervals. For example $(a,h,m,w,v)=(15,13,19,12,4)$ passes this test for every relevant pair of sides, although $k=3$ and $h-v=9$.

## 3. Where the unused multiplicities are

Use a space of letters $V$ of dimension at least $\ell(\mu)$, write $V_r=\operatorname{Sym}^r V$, and denote the multiplicity of a type $\eta$ in $U$ by $[U]_\eta$. A site is a vector argument. Recall the space
$$
             Q_{r,c}=\operatorname{Sym}^r
                        \left(\bigoplus_{b'=1}^c V_{b'}\right).
$$
We use bracket notation for generators of the symmetric algebra, so a linear bracket is a site of degree one. Let $L_{r,c}$ be the joint kernel of simultaneous derivatives in these spaces. Differentiate inside brackets by the product rule, treating each constant bracket as zero. The spaces form a filtration by the cap $c$.

We use the following consequences of [Adding sites, Sections 2 to 4](../polarized-quotient/Comparison.md#2-translation-equations-on-positive-sites).

* At fixed cap there is an injection $V_i\otimes L_{j-1,c}\to V_j\otimes L_{i-1,c}$. It moves $\delta$ letters from the donor of degree $i$ to linear brackets. It is injective on each associated graded piece for the cap. Indeed on every fixed monomial in brackets of degree at least two it is a power of a two-variable lowering operator, injective since there are at most $j-1$ initial linear brackets. Every higher bracket stays unchanged.
* The first cohomology of the simultaneous derivatives on $Q_{r,c}$ vanishes at type $\eta$ if $|\eta|+\eta_1\le rc+1$ and $|\eta|+\eta_2\le(r-1)c+2$. This is (4) and (6) of that proof. In particular an invariant in a quotient by $Q_{r,c}$ lifts in this type whenever the short exact sequence is compatible with the derivatives.

There is at least one pair in (5) at $u=0$. For any usable $t$ put $l=j-t$. We have
$$
 \begin{aligned}
 d-j+m&\le(i-1)(l-1)+1,\\
 d-j+w&\le(i-2)(l-1)+2,\qquad
 d+m\le(i-1)(j-1)+1.
 \end{aligned}                                                     \tag{6}
$$
Indeed $d\le i+j+p+(j-3)v$, $m=i+j+p-w$ and $w\le j+p$. Insert these into the first two differences of right and left sides, using $v\le j-p-2t-1$. The lower bounds are smallest at $i=j+1$ and are respectively
$$
           w-4+(j-5)p+(j-6)t,\qquad -1+(j-5)(p+t).
$$
Both are nonnegative. The third inequality follows from the first since $(i-1)t\ge j$.

Define
$$
          G=[V_j\otimes L_{i-1,j-1}]_\mu-
                                   [V_i\otimes L_{j-1,j-1}]_\mu .
$$
By [Adding sites, Section 7](../polarized-quotient/Comparison.md#7-what-remains-when-a-second-degree-is-large),
$$
 \begin{aligned}
 B(i,j)-B(j,i)&\ge G-R,\\
 R&=\sum_{x=0}^{\min(\delta,p)}
          [V_i\otimes V_{j+x}\otimes L_{j-2,j-1}]_\mu .
 \end{aligned}                                                     \tag{7}
$$
Indeed the earlier cost has a degree $i$ and at least one more degree at least $j$. There cannot be two further degrees at least $j$, since $i+2j>m+w+v$ by (5). Any three such factors would violate Pieri, by adding them first. The two degrees give $x\le p$ in the same way. If both are $i$ we have enlarged the cost by using ordered factors. This explains the inequality.

Filter both spaces defining $G$ by their cap. Each difference of corresponding graded multiplicities is nonnegative by the first observation above. We use just the levels $l=j-t$ selected in (5). At each such level the contribution to $G$ is at least
$$
 \begin{aligned}
 G_l={}&[V_l\otimes V_j\otimes L_{i-2,l-1}]_\mu\\
       &-[V_l\otimes V_i\otimes L_{j-2,l-1}]_\mu .
 \end{aligned}                                                     \tag{8}
$$

For the subtracted term, in the presence of a degree $i$ there can be at most one degree $l$, by $i+2l>m+w+v$. Extracting that bracket embeds the graded part into the indicated space. In the derivative equation, differentiating that bracket leaves only degrees below $l$.

For the positive term take the subspace of $Q_{i-1,l}$ with at most one degree $l$ per monomial. Modulo $Q_{i-1,l-1}$ this is $V_l\otimes Q_{i-2,l-1}$ with derivatives on the second factor. Every invariant needed after tensoring with $V_j$ lifts, by (6) and the second observation above. Indeed a contributing type before the tensor product has size $d-j$ and first two parts at most $m,w$. The lift gives the required lower bound on the graded multiplicity. This proves (8).

## 4. Two ways to enlarge the first part

Write $\eta+(s)$ for adding $s$ to the first part, with zero padding. Two multiplicity inequalities will be used.

**Adding sites.** For any $\delta\ge0$,
$$
        [L_{r,c}]_\eta\le [L_{r+\delta,c}]_{\eta+(\delta)} .        \tag{9}
$$
Multiply highest vectors by $[X_1]^\delta$ for the first letter $X_1$. Linear brackets are killed by the derivatives and multiplication is injective in the polynomial algebra. The first part on the right may exceed $c$.

**Holding the number of sites fixed.** If $r\ge3$, $s\ge2$, $\eta_1\le c$ and $\eta_1+s\le c'$, then
$$
                [L_{r,c}]_\eta\le[L_{r,c'}]_{\eta+(s)}.             \tag{10}
$$
The cap is automatic on each indicated type by horizontal Pieri. It suffices to work without a cap. Let $I_r$ denote symmetric polynomials on $r$ centered sites, meaning that the vector sum is zero. The uncapped $L_r$ has the character of the kernel of restriction $I_r\to I_{r-1}$ by setting the last site to zero.

To verify this, the sequence adjoining a constant bracket in [Adding sites, (4)](../polarized-quotient/Comparison.md#2-translation-equations-on-positive-sites) gives $\operatorname{ch} L_r=\operatorname{ch} I_r-\operatorname{ch} I_{r-1}$ in each degree by taking a sufficiently large cap. The first-cohomology obstruction vanishes by (6) of that proof. Translation invariants are identified with centered polynomials by subtracting the mean. Restriction is onto since sums of monomials over single sites generate symmetric polynomials. Expand products of such sums and subtract terms with coincidences to recover the sums on distinct sites. Pass to centered configurations by averaging lifts. Every positive-degree sum lifts from $r-1$ to $r$ sites by the same expression.

In this restriction kernel multiply highest vectors by the sum of the $s$th powers of $X_1$ on all $r$ sites. It is nonzero at $(1,1,-2,0,\ldots)$ in the first coordinate, so multiplication is injective on the centered polynomial ring, a domain. The kernel is an ideal. This proves (10). Only characters are transported between models.

### 4.1. The part already needed at level l

Use $\alpha/\beta$ horizontal of size $e$ to mean interlacing $\alpha_r\ge\beta_r\ge\alpha_{r+1}$ in every row and $|\alpha|-|\beta|=e$. The subtracted term in (8) is a sum over the paths
$$
                \mu \xrightarrow{l} \gamma
                                  \xrightarrow{i} \kappa ,
$$
where the arrows remove horizontal strips. The weight of a path is $[L_{j-2,l-1}]_\kappa$. Since $\kappa_r\ge\mu_{r+2}$ and $|\kappa|=|\nu|+p+t$,
$$
                   \kappa_1\le v+p+t<l<j .
$$
Keep $\gamma$ and take $\sigma=\kappa+(\delta)$. Then $\gamma/\sigma$ is horizontal of size $j$, since $\gamma_1\ge i>\kappa_1+\delta$ and $\kappa_1\ge\gamma_2$. Apply (9) with $r=j-2$ to see that the corresponding path for the positive term has at least the needed weight. This assignment is injective. Its outputs always satisfy
$$
                         \gamma_2\le\sigma_1-\delta .              \tag{11}
$$
We will cover the full cost $R$ with paths that violate (11).

## 5. Assigning the second large degree

Fix, separately for every $u$, an injection of the pairs in (4) into those in (5). Take any path in $R$, keeping the order shown even for equal degrees,
$$
               \mu \xrightarrow{i}\chi
                                  \xrightarrow{j+x}\rho .
$$
Define
$$
     z=\chi_1-j-x,\qquad
     u=\sum_{r\ge2}\rho_r-\sum_{r\ge3}\chi_r,\qquad
     K=\rho_1+x .
$$
By interlacing $z\ge0$ and $u\ge0$. Since $\chi_r\ge\mu_{r+1}$, we have $\chi_1\le j+p$. The same two-strip bound used in Section 4.1 gives $\rho_1\le v+p-x$. Comparing sizes gives
$$
      \chi_2=\rho_1+u-z,\qquad u\le z,\qquad K\le v+p .
$$
Thus (4) holds. Take its assigned $(t,q)$, set $l=j-t$, and form
$$
 \begin{aligned}
    \kappa&=\rho+(x+t),\qquad \sigma=\kappa+(\delta),\\
    \gamma&=(i+u-q,\ K+t+q,\ \chi_3,\chi_4,\ldots).
 \end{aligned}                                                     \tag{12}
$$

**The two strips.** The bounds (5) give $m\ge\gamma_1\ge w$ and $\gamma_1\ge K+t+\delta=\sigma_1$. Also $w\ge\gamma_2\ge\chi_2\ge v$, and $\sigma_1\ge\gamma_2\ge\rho_2$. All further interlacings follow from the unchanged rows. Thus $\mu/\gamma$ and $\gamma/\sigma$ are horizontal. The first two parts of $\gamma$ sum to $\delta+t$ more than those of $\chi$, and $|\sigma|=|\rho|+x+t+\delta$. The two strip sizes are therefore $l,j$. Moreover
$$
                        \gamma_2=\sigma_1-\delta+q
                                     >\sigma_1-\delta ,
$$
as required for independence from (11).

**The multiplicities.** We have $\rho_1\le v+p<j-1$ and $\kappa_1=K+t\le l-1$. Since $x+t\ge2$, (10) followed by (9) gives
$$
       [L_{j-2,j-1}]_\rho\le [L_{j-2,l-1}]_\kappa
                                  \le [L_{i-2,l-1}]_\sigma .
$$
The last cap is enforced by linear brackets, also when $\sigma_1>l-1$.

**Recovery.** The level and path $(l,\gamma,\sigma)$ determine $t=j-l$ and $q=\gamma_2-\sigma_1+\delta$. Their unchanged lower parts give
$$
                     u=\sum_{r\ge2}\sigma_r-\sum_{r\ge3}\gamma_r .
$$
The chosen injection at this $u$ recovers $x,z$. Hence $\chi_1=j+x+z$, and $\chi_2$ follows from the size $d-i$ and the known lower parts. Subtracting $x+t+\delta$ from the first part of $\sigma$ recovers $\rho$. This proves that every path is counted at most once.

Each chosen level is used with its own graded multiplicity. Within that level Pieri counts distinct intermediate partitions separately. Consequently $G\ge\sum_l G_l\ge R$ by (8) and the two assignments. This proves the proposition by (7).

### 5.1. An example with positive cost

Take $(i,j)=(8,7)$ and $\mu=(10,5,2,2,2,2)$. Use the two strips with $\chi=(7,2,2,2,2)$ and $\rho=(2,2,2,2)$. This path has weight one. On five centered sites the square of the determinant of the four-dimensional standard representation gives a single invariant, and on four sites the type is too tall. The cap is automatic.

Here $x=z=u=0$ and we can take $(t,q)=(2,1)$. The new path goes through $\gamma=(7,5,2,2,2)$ to $\sigma=(5,2,2,2)$. Its second part $\gamma_2=5$ exceeds $\sigma_1-\delta=4$. Although $\sigma_1=5$, the residual sites still have cap $l-1=4$. The first part was increased from four to five by adjoining a linear site.

## 6. Choosing the pairs uniformly

Under (1) and (2) consider any remaining term of (3) with $p\ge0$, $h\le j$ and $i\le m$. Then $p+1\le k$. We have $h\ge5$, so $v\ge1$, $j\ge6$ and $w\ge4$. In particular
$$
        j-v\ge5(p+1),\qquad w-v\ge3(p+1).
$$
For fixed $u$ let $q_0=\max(1,i+u-m)$. We have $q_0\le\delta$ since $u\le p$ and $w<i$.

**First assignment.** Suppose $w\le j$ or $w+p+1\le i$. Assign
$$
 (t,q)=
 \begin{cases}
      (z+2,q_0+x),&x<\delta,\\
      (p+3+z,\delta),&x=\delta .
 \end{cases}                                                       \tag{13}
$$
The two ranges of $t$ are disjoint and each line is injective. Here $t\le2p+2$, since in the second line $z\le p-1$. Thus $2t+p+v<j$. On the first line $q\le\delta$ if $q_0=1$. Otherwise $q=i+u-m+x\le i+p-m=w-j<\delta$. The lower bound for $q$ holds on both lines.

We have $q\le p+1$ and $t+q\le2p+3$. For the first line use $x+z\le p$ and $q_0\le\max(1,p)$. For the second use $\delta+z\le p$. These estimates give both bounds involving $v$ in (5). Also $q\le i+u-w$, by $q\le\delta$ when $w\le j$, and by $q\le p+1$ in the other case. This proves (5).

**Second assignment.** Otherwise $w>j$, $w+p+1>i$, and (2) forces $j-v\ge(p+2)^2+1$. Take
$$
           t=2+z+\sum_{r=0}^{x-1}(p+1-r),\qquad q=q_0 .
$$
The consecutive ranges of $t$ are disjoint. We have $t\le1+(p+1)(p+2)/2$, giving $2t+p+v<j$. Also $q_0\le t$ since $u\le z$ and $m\ge i$. This gives both bounds involving $v$ since $w>j$. Finally $q_0\le i+u-w$ as $m\ge w$ and $i>w$. All requirements of (5) hold. This completes the proof of the theorem.

## 7. Strict comparison at quadratic tail size

Take the family in Section 1. Its two gaps are $22s$ and $12s$, enough for (1) since $k=2s+2$ and $s\ge1$. All the tail rows are even. For $i=a+1$ and $j=18s+2$,
$$
            d+m=aj+4\le ij,\qquad d+m>i(j-1).
$$
Thus $B(i,j)=f(i,j)$ and $B(j,i)=0$ since $j<h$. The other terms of (3) are nonnegative. We verify that $f(i,j)$ and the original source are both positive.

For each of these two labels, group the diagram columns of height at least two into equal pairs. Their heights counted once per pair sum to $(d+m)/2$. For a pair of height $r$ take the square of a determinant on the first $r$ letters using $r$ distinct sites. Assign the sites in consecutive runs around a cyclic list of the available sites. For $f(i,j)$ there are $i$ sites of even cap $j$, so no site receives more than $j/2$ runs. For the original source there are $a$ sites and $(d+m)/2\le a^2/2$, so no site receives more than $a/2$ runs. Fill the remaining degrees with the first letter. Each product is highest of the required weight. Its site average is positive on generic real inputs with positive initial coordinates. This proves $T>S>0$.

The proof of the proposition uses a gap that excludes three large sites at once. With three such sites the estimate (7) has additional terms. Even when only two are present the number of usable levels in (5) can be too small. No conclusion of failure of ordinary Foulkes follows from failure of this test.

## 8. One extra box without row gaps

**Additional theorem.** With the same notation the ordinary comparison holds when
$$
                       \boxed{\quad m+w\le a+h+1 .\quad}            \tag{14}
$$
There is no requirement on $v$ or on $w$ in this assertion. We use two earlier results at the endpoints, specified next. The main case uses a different way to account for the second degree. Here we actually create two sites of equal degree and average them.

### 8.1. Reduction to a single pair

By the preceding [adding sites proof](../polarized-quotient/Comparison.md), take $m+w=a+h+1$ and $h\le a<m$. Suppose $b>a$. When $v\le1$ we have $d\le a+h+1+\max(0,h-3)\le3a$. Use the [earlier comparison through three times the smaller degree](../triple-degree/Comparison.md). When $v\ge2$ and $m=a+1$, apply [Two missing factors, Theorem 2](../second-width/main.tex). Indeed $w=h\le a$, so the shortest column of the tail has height one, giving the parameter $B=2$ there. Its hypothesis is exactly $\lambda_4\ge2$. If $m\ge a+2$ and $h=4$, then $d\le a+8\le3a$. This exhausts the smaller heights.

Thus take $j=h\ge5$, $i=a+1$ and $2\le v\le w\le j-1$. In (3) the only term still needed is this pair $(i,j)$ since $m+w=i+j$. Put $N=(i-1)(j-1)$ and $c=j-1$. We can assume
$$
                         d+m\le N+j,\qquad d+w\le N+2 .             \tag{15}
$$
To check this put $s=m-i=j-w\ge1$. Then
$$
          d+m-N\le 2i+(j-2)j+(4-j)s-N
                = j+2-(j-3)(i-j-1)-(j-4)s .
$$
For $s\ge2$ this is at most $10-j\le j$, and $m-w\ge5$. For $s=1$ it is at most six. If $i>j+1$ this improves to at most four and $m-w\ge4$. For $i=j+1$, $s=1$ we have $m-w=3$, so only equality at six needs attention.

In that case $\mu=(j+2,(j-1)^{j-2})$. In fact $f(j,i)=0$. The full label is $(3j-4,j+2,(j-1)^{j-2})$. On a square matrix of $j$ homogeneous sites, factoring out the determinant to power $j-1$ leaves label $(2j-3,3)$ and degree two at every site. This factorization follows from matrix Cauchy, since twisting both actions by that determinant power identifies the two whole components. The site symmetry remaining is ordinary for odd $j$ and alternating for even $j$. Specialize the letter space after factoring to two letters, sufficient for the remaining label. In the alternating case the $j$th exterior power of a three-dimensional space is zero. In the symmetric case the binary weights at second indices two and three each have multiplicity two, by counting multisets of $j$ indices in $\{0,1,2\}$ of the given sum. Their difference is zero. Hence $B(j,i)=0$ in this exception.

### 8.2. Two successive quotients

Under (15) the two estimates we need are
$$
 \begin{aligned}
 B(j,i)&\le [V_i\otimes L_{j-1,c}]_\mu+
                 [V_i\otimes V_j\otimes L_{j-2,c}]_\mu,\\
 B(i,j)&\ge [V_j\otimes L_{i-1,c}]_\mu+
                 [\operatorname{Sym}^2(V_j)\otimes L_{i-2,c}]_\mu .
 \end{aligned}                                                     \tag{16}
$$
For the first, extract a bracket of degree $i$ from the actual invariant before killing constants. All other brackets have degree at most $j$ by $m+w=i+j$, so the degree $i$ is unique. The kernel has cap $i-1$. The smaller site count has no multiplicity at height $j$. Every residual type has at least $j-2$ rows by Pieri, so projecting the remaining invariant modulo constant brackets is injective, as in [Adding sites, Section 4.2](../polarized-quotient/Comparison.md#42-removing-the-site-of-degree-i). At most one further bracket can have degree $j$, since $v<j$. Filtering by whether such a bracket occurs gives the upper bound.

For the lower bound let $U_r\subset Q_{i,j}$ allow at most $r$ brackets of degree $j$ in a monomial. Then $U_0=Q_{i,c}$ and
$$
               U_r/U_{r-1}=\operatorname{Sym}^r(V_j)
                              \otimes Q_{i-r,c}\qquad (r=1,2)
$$
with derivatives only on the last factor. By (15) the first cohomology of $U_0$ vanishes in type $\mu$. For $U_1/U_0$ use size $d-j$ and leading parts at most $m,w$ on the remaining factor. We have $d-j+m\le N$ and $d-j+w\le(i-2)c+1$, so its first cohomology vanishes too. Thus $U_1$ has zero first cohomology in this type. Invariants in each of the two successive quotients lift and contribute additively. They lift further before killing constants by $d+m\le(i-1)j+1$, using (4) and (6) in the preceding paper. Modulo the two smaller bounds the two leading degrees are still detected. This proves (16).

### 8.3. Averaging the two equal factors

The first summands of (16) compare by the linear-site injection. For the second pair, transfer $\delta=i-j$ powers from the first donor to linear brackets as before, then symmetrize the two degree-$j$ donors. Both operations preserve the derivative equations. We prove injectivity in type $\mu$.

Fix the number $t$ of linear brackets in the residual $j-2$ sites. Regard the higher brackets as ordered factors, retaining their symmetries. The two donors and all the linear brackets together have character $h_i h_j h_t$. In any contribution to $\mu$, the two donors must first give precisely $(m,w)$, since they have $m+w$ boxes and at most two rows. The linear brackets must then give $(m,w,t)$, with multiplicity one by Pieri. There remain $j-2-t$ higher factors. Since $\mu$ has $j-1$ rows, $j-1\le3+j-2-t$ and hence $t\le2$.

Use variables $A,B,C$ for the two donors and the linear brackets. For the minors on the first two and three letters write $[A,B]$ and $[A,B,C]$. A highest vector of the indicated type is
$$
         F=A_1^{i-w}B_1^{j-w}[A,B]^{w-t}[A,B,C]^t .
$$
The required test is the coefficient of $z^\delta$ in
$$
                  F(A+zC,B,C)+F(B+zC,A,C).
$$
Set the first two coordinates of $C$ equal to those of $A$, allowing a free third coordinate. After removing the original common monomial and determinant factors the coefficient is
$$
                       \binom{i-t}{\delta}
                              +(-1)^w\binom{i-w}{\delta}.          \tag{17}
$$
Indeed the first minor of order two gains the factor $1+z$ in the first term and only changes sign in the second. The order-three minor changes sign on exchange. The common factor can be chosen nonzero. If $w$ is even (17) is positive. If $w$ is odd then $w\ge3>t$, and the first binomial is strictly larger.

Thus the map is injective on the required irreducible, including after tensoring with the higher factors. Different values of $t$ still have different linear bracket counts $t+\delta$ in the output. This tests the entire ambient type before restricting to the derivative kernel, so no splitting of that kernel by $t$ is required. The second summands of (16) compare. This completes (14).
