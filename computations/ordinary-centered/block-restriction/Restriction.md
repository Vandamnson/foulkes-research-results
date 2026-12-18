# Centered blocks and ordinary Foulkes multiplicities beyond twice the smaller degree

18 December 2026. Research draft in characteristic zero, developed with OpenAI Codex. The arguments and programs await independent review. We use [Foulkes multiplicities by pairs and triples](../sparse-increments/Blocks.md), abbreviated B. The new estimates do not use the rank computations of the [two kernel paper](../critical-kernel/Next.md).

The [one-site paper](One-site.md) gives a wider ordinary comparison by a different argument. The purpose of this note is the separate restriction on individual donor coefficients in the free algebra. Its proof uses the small base case in Appendix C of B.

## 1. Results and notation

For a partition $\lambda$ of $ab$ put $\mu=(\lambda_2,\lambda_3,\ldots)$ and $u=\sum_{i\ge4}\lambda_i$. Write $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$. We propose the following finite comparison with a varying excess $s$.

**Comparison.** Suppose $b\ge a\ge2$, $s\ge2$ is an integer and $|\mu|=2a+2+s$. Then $S\le T$ under any one of the following hypotheses.
\[
\begin{array}{c|c}
 \text{smaller degree} & \text{shape condition}\\ \hline
 a\ge 2s+7 & \ell(\lambda)>s+3\\
 a\ge 3s+6 & u>\lfloor 5s/2\rfloor+3\\
 a\ge\lfloor 11s/2\rfloor+7 & u>2s
\end{array}                                                        \tag{1}
\]
The conditions include $b=a+1$. There is no asymptotic onset. For example the height condition reaches $s=\lfloor(a-7)/2\rfloor$. The two earlier degrees $s=0,1$ are treated without shape restrictions in the companion paper. The unrestricted ordinary conjecture remains open in this work.

The main ingredient is a bound on the power sums that can enter a relation. For a space $V$ of letters put $V_j=\operatorname{Sym}^jV$. Let $P$ be the free symmetric algebra on $\bigoplus_{j\ge2}V_j$ with the indicated degrees. On $n$ vector arguments, called sites, summing to zero, let $R_n$ denote the ring of polynomials symmetric in the sites. Evaluate a generator $p(f)$ of $P$ by $\sum_i f(v_i)$. For $f\in V_n$ let $e(f)$ be its symmetric multilinear polarization on the $n$ sites, with diagonal value $f$. Consider
\[
  M_{n,D}: V_n\otimes P_D\longrightarrow (R_n)_{n+D},\qquad
       f\otimes g\longmapsto e(f)g(v_1,\ldots,v_n).
\]
We call the first factor the donor. In a tensor $F$ view its coefficients in a basis of the donor as elements of $P_D$. For a partition $\theta$ put $v(\theta)=|\theta|-\theta_1$.

**Restriction theorem.** Let $t\ge2$ and $0\le D\le n+t$. Every coefficient of every $F\in\ker M_{n,D}$ belongs to the sum of the isotypic components of $P_D$ satisfying the corresponding restrictions below.
\[
\begin{array}{c|c}
 n\ge 2t+8 & \ell(\theta)\le t+1\\
 n\ge 3t+7 & v(\theta)\le\lfloor 5t/2\rfloor+3\\
 n\ge\lfloor 11t/2\rfloor+8 & v(\theta)\le 2t
\end{array}                                                        \tag{2}
\]
These restrictions apply to the free algebra before imposing any relations among the power sums. The kernel need only be invariant under the simultaneous letter action. We do not assume it is invariant under a separate action on the second factor.

## 2. The dual of a centered restriction

Use the graded dual $A$ of $P$ with multiplication dual to the coproduct making every generator primitive. It is the free symmetric algebra on $V_j^*$ for $j\ge2$, with the usual factorial pairing on powers. For $k\ge2$ let $A_{d,k}\subset A_d$ be the image of $(R_k)_d^*$, equivalently the span of evaluations on centered $k$-tuples in degree $d$. If the sites have been partitioned into centered blocks, evaluating on their union corresponds to multiplying the block evaluations, taking the degree part wanted on each block. This is just additivity of power sums.

For $d=k+e$ with $e\ge1$ we have the two inclusions
\[
    (A_d)_\theta\subset A_{d,k}
       \quad\text{if}\quad v(\theta)>2(e-1)
                \quad\text{or}\quad \ell(\theta)>e .             \tag{3}
\]
Subscripts for dual spaces denote dual isotypic components. To prove (3), the evaluation $P_d\to (R_k)_d$ is surjective by expanding products of power sums into sums on distinct sites and inducting on coincidences. Before centering, the free algebra allowing degree-one generators has the character of arbitrary multisets of occupied sites. Restricting to $k$ sites removes exactly the counts $l\ge k+1$. Centering multiplies both characters by $W=\sum_{i\ge0}(-1)^i e_i$, since polynomials in the mean split off. At degree $d$, with $i$ boxes from $W$, excess over the $l$ positive sites is $h=d-i-l\le e-1-i$. There are at most $h$ nonsingletons, and at least $l-h$ singletons, symmetric together. Their one-row representation shows that the number of boxes below the first row is at most $2h+i$. The number of rows is at most $1+h+i$ by Pieri. These estimates on every term, regardless of sign, give (3).

### 2.1. Transferring a centered block

Let $x$ be a donor of degree $N$, and write $z_1,\ldots,z_{k-1}$ for independent vectors and $z_k=-\sum_{i<k}z_i$. Define
\[
                 L=\prod_{i=1}^k(z_i\cdot\partial_x).
\]
On polynomials of degree $d$ in the block variables together, this transfer is injective when
\[
                        k\le d,\qquad N\ge d+3.                   \tag{4}
\]
First apply the factor for $z_k$. Take it as a coordinate in a new basis of the independent vector positions. In its individual degrees at most $d$, this first transfer is injective by the two-position $\mathfrak{sl}_2$ strings. Return to the original coordinates. The block now has total degree $d+1$ and the donor has degree $N-1$. Different multidegrees in those independent positions give different final multidegrees. For each multidegree separately we can commute the remaining transfers into decreasing order of the initial degrees $b_i$. At the $i$th step we need $N-1-i\ge b_i$. Indeed
\[
        i+b_i\le i+(d+1)/i\le d+2\qquad (1\le i\le k-1).
\]
This proves (4). In the special case of a collinear block $z_i=c_i z$ with all $c_i\ne0$ and $\sum c_i=0$, the single operator is a nonzero multiple of $(z\cdot\partial_x)^k$. It is injective if $N\ge d+k$.

### 2.2. A product test

For a list of blocks of degrees $d_i$ on $k_i$ sites let $e_i=d_i-k_i>0$. Suppose in some order
\[
 \sum e_i>t,\qquad m=n-\sum k_i\ge4,\qquad
 n-\sum_{j<i}k_j\ge d_i+3 .                                       \tag{5}
\]
For a collinear block one may use $d_i+k_i$ on the right and take just the span of the collinear evaluations. Then each coefficient in $P_D$ of a relation annihilates
\[
             A_{d_1,k_1}\cdots A_{d_l,k_l}\, A_{D-\sum_i d_i}.     \tag{6}
\]
A negative remaining degree means zero.

To see this, evaluate a relation on the indicated centered blocks and an arbitrary centered configuration of $m$ further sites. Scale each block separately, extracting total degree $k_i+d_i$ there. The donor puts one letter on every site. The residual expression is thus a relation on the $m$ remaining sites with residual excess
\[
                    D-\sum_i d_i\le m+t-\sum_i e_i\le m-1.
\]
Here the residual excess means the degree outside the donor. The residual map is injective by B, Sections 2, 3 and 3.1. The change between products of power sums and distinct-site sums is triangular with nonzero diagonal. In applying the divided evaluation in B one first uses nonzero scales, then lets unused scales tend to zero, balancing the error at one site with nonzero limiting scale. This justifies the free directions at unused sites. With no extra degree, polarization itself is injective.

Thus the residual tensor is zero, as a polynomial in all the block variables. Up to nonzero scalar its construction was first to take the corresponding coproduct of the power-sum factor and evaluate on the selected blocks, then to apply the donor transfers in Section 2.1. Each transfer is injective by (5), leaving all the other variables as parameters. Undoing them proves (6) for each individual donor coefficient. This step allows us to work entirely in $A$ in the rest of the proof.

## 3. A spanning set for the dual algebra

We call an element of $A_{d,k}$ a test of cost $d-k$ when $d>k$. Its cost measures how much it reduces $t$ in (5). Write $q,r$ for the generator spaces $V_2^*,V_3^*$ of $A$. We use the following types of factors.

* For $j\ge4$ let $H_j$ be the span of the degree $j$ evaluations on a collinear pair $(z,-z)$ for even $j$ or a collinear triple $(z,z,-2z)$ for odd $j$. Write $k_j=2,3$ respectively. This gives a copy of $V_j^*$ at cost $j-k_j$.
* Let $B_6=A_{6,3}$ with cost three. Its types have at most two rows since the three centered sites have only two independent positions.
* Allow any number of $q$ factors and at most one $r$ factor without assigning them a cost.

These products span $A_D$ in every degree. Indeed the projection from $H_j$ onto the generator $V_j^*$ is a nonzero multiple of the identity, with scalar $2$ or $2-2^j$. The remaining products in the evaluation involve only generators of smaller degree. This gives a triangular change of generators.

In degree six the projection of $B_6$ to the product of two cubic generators is surjective. Dually, $\operatorname{Sym}^2 V_3=S_{(6)}V\oplus S_{(4,2)}V$ injects on centered triples. A collinear triple detects the first type. For the second, in two letters $X,Y$ write $p_{ij}$ for the power sum of $X^iY^j$. The highest vector $p_{30}p_{12}-p_{21}^2$ takes value $-1$ on $(1,0),(0,1),(-1,-1)$. The possible other profiles at degree six are $(6),(4,2),(2,2,2)$. Their generators of degrees six and four can be replaced by $H_6,H_4$ and lower products without introducing any cubics, since odd power sums vanish on an opposite pair. Thus two $r$ factors can always be replaced by terms with no individual $r$ factors. Repeating proves the spanning assertion.

### 3.1. The cost of the selected tests

Consider the subspace of $A_D$ annihilated by all donor coefficients of all relations, and within it the sum of the test spaces (6) proved to be annihilated. These test spaces are letter submodules, even if the annihilator is considered without any separate invariance. We will cover all excluded isotypic components by such modules. We can test the types one spanning product at a time, by equivariance and complete reducibility.

Assume $n\ge2t+8$. An $H_j$ with $j\ge n-2$ forces $\theta_1\ge j$ by Pieri. This gives $v(\theta)\le t+2\le2t$ and $\ell(\theta)\le1+\lfloor(t+2)/2\rfloor\le t+1$, since every remaining generator has degree at least two. Such products cannot contribute to the excluded types.

For all other products write $c$ for the total cost of the $H_j$ and $B_6$ factors. Each has cost at least two and uses at most three sites. If $c>t$, test the factors by nonincreasing cost up to the first crossing of $t$. The number of sites already used before any step is at most $3t/2$. The first step satisfies (5) by $j\le n-3$ or by $n\ge12$ for $B_6$. At each subsequent step the current cost $h$ is at most $t$. If $h\ge3$, all previous site counts are at most their costs, hence at most $t$ sites in total have been used. The current test needs at most $h+6$ donor letters. If $h=2$ it needs at most eight. These requirements hold by $n\ge2t+8$. At least $n-3t/2-3\ge4$ sites remain at the end. Thus (6) kills the entire product.

Henceforth $c\le t$. When we test these factors first, the same checks apply. There remain at least $n-3c/2$ sites, and additional cost at least $t-c+1$ will complete (5). Every factor in this first group has degree at most $5/2$ times its cost. Its number of rows is at most its cost.

## 4. The height bound

Set $h=t-c$. The remaining product consists of quadratics and possibly a single cubic. For a type $\theta$ of length greater than $t+1$, at least $h+2$ rows must occur in this remaining product, since row counts are subadditive under tensor product. By Schur–Weyl duality the required part of the remaining product is spanned by the images of tensors alternating on $h+2$ letters. Indeed a Young symmetrizer with a column this long gives these alternations, and one takes all assignments of the tensor positions.

Any nonzero such term uses $h+2$ distinct generator slots for these letters by symmetry inside each slot. Take the entire slots they touch, of total degree $d$ between $2h+4$ and $2h+5$. Their image is supported on shapes of length at least $h+2$. In fact the exterior power on those letters already has this length and the other positions can only add boxes. Apply (3) to the product of these slots, with $e=h+1$, $k=d-e$. This is a single test using at most $h+4$ sites. There are at least $n-3c/2\ge2h+8$ sites before this test, enough for (4) and four remaining sites. The combined cost is $t+1$. This proves the first line of (2).

## 5. The bound from quadratic generators

Here assume $n\ge3t+7$. In the remaining quadratic factors use the decomposition
\[
           \operatorname{Sym}^i(\operatorname{Sym}^2 V^*)
                      =\bigoplus_{\delta\vdash i} S_{2\delta} V^* .
\]
One can see the decomposition on a symmetric matrix of variables. The highest vectors are products of its initial principal minors $\Delta_j$. On the open set with nonvanishing initial minors, triangular elimination makes the matrix diagonal by unitriangular congruence. A highest vector is determined there by one diagonal monomial, and its decreasing weight must be even in each coordinate. The product of initial minors with that weight gives the desired extension. Here and below highest weights on the dual side are labeled using $V^*$ as the letter space.

For $\delta$ put $b'=i-\delta_1$, the sum of $j-1$ over the columns of heights $j$ of $\delta$. If $b'>h=t-c$, extract a total of $h+1$ units from these columns, using at most $j-1$ from a column of height $j$. For a choice of $l\ge1$ units there, expand $\Delta_j$ by the first $l+1$ rows. Each minor of order $l+1$ so produced is alternating on $l+1$ letters. It has degree $d=2(l+1)$ and lies in $A_{d,l+2}$ by (3), with cost $l$. The other minor in the expansion is left as an arbitrary factor. This also applies to a whole selected determinant.

Each test uses $l+2\le3l$ sites. With $p$ units already used in these minors there remain at least $3h+7-3p$ sites, enough for $2l+5$ donor letters since $p+l\le h+1$. At least four sites remain after all the tests. Therefore the highest vector times the other factors is in the span of (6). This covers the entire type by changing the letters of the quadratic product while taking arbitrary vectors in the other factors. More explicitly the sum of products of the selected test spaces and arbitrary residual factors is a module. It contains the highest vector times the full other factors, so also all its translates times those factors.

We may now assume $b'\le t-c$. By Pieri or Littlewood–Richardson every resulting shape satisfies
\[
             v(\theta)\le 2b'+3+\lfloor 5c/2\rfloor
                          \le\lfloor 5t/2\rfloor+3 .
\]
This proves the second line of (2).

## 6. A bound using all the columns

Assume $n\ge\lfloor11t/2\rfloor+8$. As in Section 3 we may take $c\le t$. This time we use the slots of the whole spanning product together. Each factor is regarded as a letter-equivariant image of a tensor power, or of a direct sum of tensor powers in case of multiplicities. Use a separate slot for every factor, including each occurrence of a quadratic. The sum of their degrees above two per slot is bounded by
\[
                  \sum_{\text{slots }j}(d_j-2)
                              \le \lfloor 3t/2\rfloor+1.           \tag{7}
\]
Indeed there is at most one unpaired cubic. Each selected test factor contributes at most $3/2$ times its cost, including $B_6$.

Suppose $v(\theta)>2t$. Use the spanning tensors obtained by alternating down the columns of $\theta$ and taking every assignment of the positions to slots. This suffices because a Young symmetrizer with column alternation applied last generates a copy of the irreducible, and translating its positions under the symmetric group spans the isotypic component. These translates can then be passed through the letter-equivariant maps to the required product.

For each column choose a tree on its letter positions. Map its edges to the slots containing their endpoints, retaining loops and repeated edges. The resulting graph on slots has $v(\theta)$ edges. A connected component with $p$ edges can supply any integer $l$ from one to $\lceil p/2\rceil$ by choosing a connected set of $2l-1$ edges. To see this, start with one edge and extend through incident edges until the desired count is reached. This works also for a single vertex with loops. Since the total is at least $2t+1$, choose components and integers $l$ with sum exactly $t+1$.

In one chosen component take all slots touched by the selected edges. There are at most $2l$ such slots. Inside those slots the column alternations force at least $2l-1$ boxes below the first row. Indeed for each column having $p'$ selected edges their original endpoints include at least $p'+1$ letter positions because the original edges form a forest there. Alternating on these positions gives an exterior power. A tensor product of such exterior powers and the unrestricted remaining letters can have first row at most one per exterior power plus the number of remaining letters. This is Pieri applied successively. The bound persists under the maps on the selected slots. The alternating argument is valid with all outside positions left as tensor coefficients. The selected slot sets are disjoint, so all these restrictions hold simultaneously.

Let $d$ be the combined degree of this slot set and put $k=d-l$. By (3) the product on these slots lies in $A_{d,k}$. Here $k\ge2$. In fact $d\ge2l$ by the endpoint count. When $l=1$ a loop on a slot symmetric in its letters would give zero, so a nonzero term with a loop and no other touched slot must use $B_6$. All other single-edge selections touch two slots.

Let $g$ be the contribution of these slots to (7). We have
\[
                         d\le4l+g,\qquad k\le3l+g .
\]
If the preceding blocks used $p$ units of cost, there are at most $3p$ sites plus their own contributions to (7) already used. Thus in the notation of (5) the required initial donor degree at this step is at most
\[
                   3p+4l+\lfloor3t/2\rfloor+1+3
                          \le\lfloor11t/2\rfloor+8.
\]
The number of sites left at the end is at least $n-3(t+1)-\lfloor3t/2\rfloor-1\ge4$. The cost is $t+1$. Applying (6) to the chosen slot sets proves the last line of (2). In this argument none of the costs in $c$ is charged a second time. We used $c$ only to deduce (7).

## 7. Applying the restriction theorem

Put $n_0=a+1$, $L=2n_0+s$ and allow increments at all $n=n_0+j\le b$. The previous first rows are legal since $2L\le a^2$ by $a\ge2s+7$. For fixed $\mu$ of size $L$ use
\[
 M_{i,d}=[s_{(id-L,\mu)}]h_i[h_d],\qquad
 K_n=M_{n,a}-M_{n-1,a},\qquad C_n=M_{a,n}-M_{a,n-1}.
\]
We prove $K_n\ge C_n$ at each step. The diagonal is equality and summing gives (1).

Use $I_i(r)$ for the degree $r$ character of $R_i$ and use $P_r$ also for the character of the free algebra. Set $D=L-n$. The first inequality below is the usual top coefficient bound, and the second follows from surjectivity.
\[
                C_n\le [s_\mu]h_n I_{a-1}(D)
                           \le [s_\mu]h_n P_D .                    \tag{8}
\]
Indeed dehomogenize at an initial letter as in B, Appendix A. Symmetric translation-invariant polynomials with cap $n$ map to their degree $n$ term at the last site. Vanishing of this term gives cap $n-1$ everywhere by symmetry. Its coefficients are translation-invariant on the other $a-1$ sites. This proves (8) by exactness of taking multiplicities. A negative $D$ gives zero and $K_n\ge0$ by multiplication by the pure initial form.

For $D\ge0$ write
\[
                           U=I_n(L)-I_{n-1}(L).
\]
This is the character of the kernel of restriction to one zero site. The restriction is surjective by the power-sum generators. Since the donor uses every site, the image of $M_{n,D}$ lies in that kernel. This observation avoids any quotient lifting requirement for the outer increment.

At every increment with $D\ge0$ use (2) with $t=s$. Its hypotheses hold since $D=n+s-2j\le n+s$ and $n\ge a+1$. Tensoring its allowed $\theta$ with the donor adds a horizontal strip, so a possible kernel type $\mu$ has
\[
                   \ell(\mu)\le1+\ell(\theta),\qquad
                       \sum_{i\ge3}\mu_i\le v(\theta).
\]
Each alternative in (1) therefore excludes $\mu$ from the kernel. We conclude
\[
                          [s_\mu]U\ge [s_\mu]h_nP_D .              \tag{9}
\]

### 7.1. The cap and the first increment

We must compare (9) to the capped increment $K_n$. Extract the first row by the Weyl formula in B, Appendix A. Before taking the degree $L$ term, $U$ uses the character of exactly $n$ positive sites multiplied by $W$. Indeed subtracting the corresponding counts on $n-1$ sites cancels all smaller positive counts. The capped increment uses the same expression with every site of degree at most $a$.

Suppose one positive site has degree $q\ge a+1$. After taking it out, the excess on the $n-1$ other positive sites before the Weyl factor is
\[
                e=L-q-(n-1)\le s+1-j .
\]
Negative excess has no contribution. At least two such sites would require degree at least $2a+n>L$ in our range. In every degree of the Weyl factor the count of nonsingletons on the remaining sites is bounded as in (3). Hence their contribution including $W$ has length at most $e+1$ and at most $2e$ boxes below its first row. Adding $h_q$ gives length at most $e+2$ and at most $2e$ boxes below its first two rows. All cases with $e\le s$ therefore vanish at the types in (1).

The only remaining term is $j=0$, $q=n_0$, $e=s+1$. Its exact character is
\[
                   h_{n_0}\big(I_{n_0-1}(D)-I_{n_0-2}(D)\big).
\]
By (8) the cost is at most the multiplicity in $h_{n_0} I_{n_0-2}(D)$. Combining the two terms and using (9) gives
\[
       K_{n_0}-C_{n_0}\ge
              [s_\mu]\big(U-h_{n_0}I_{n_0-1}(D)\big)
              \ge [s_\mu](U-h_{n_0}P_D)\ge0 .                    \tag{10}
\]
For $j\ge1$ every loss already vanished and (8), (9) apply directly. This completes (1).
