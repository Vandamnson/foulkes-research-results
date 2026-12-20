# What survives averaging in the Foulkes comparison

Research draft of 20 December 2026. We identify the square coefficients that can mix when the extra arguments of a Foulkes transfer are averaged with the original ones. We then give a condition under which a prescribed group of columns must survive the transfer. Together these give a finite ordinary comparison at growing degree gaps, including examples with last part two. The unrestricted conjecture remains open.

## 1. Two tests on the diagram

Work over $\mathbb C$. Write $S^j$ for symmetric power and $[U]_\lambda$ for the Schur multiplicity in $U$, in stable dimension. Put $b=a+g$, where $a\ge2$ and $g\ge1$. The desired inequality for $\lambda\vdash ab$ is
$$
              [S^a(S^b V)]_\lambda\le [S^b(S^a V)]_\lambda.          \tag{1}
$$
We may restrict to $\ell(\lambda)\le a$ by Pieri. Pad by zeros to $a$ parts.

Choose $1\le r\le a$ and write
$$
 \eta_i=\min(\lambda_i,r),\qquad \theta_i=(\lambda_i-r)_+,
                       \qquad d=a+1-r .
$$
Thus $\eta$ consists of the first $r$ columns and $\theta$ is the part to their right. Use zeros beyond the diagram as well.

**Theorem 1.** Suppose that for some $1\le k\le d$,
$$
       \boxed{\qquad\sum_{i=2}^{k+1}\theta_i
                                  < kd-\binom{k}{2} .\qquad}         \tag{2}
$$
If also
$$
          \boxed{\qquad\sum_{i=a-j+1}^a\eta_i>j^2
                       \quad (1\le j\le\min(a,g)),\qquad}           \tag{3}
$$
then the averaged marked transfer is injective on the whole type $\lambda$. In particular (1) holds.

The two strict inequalities serve different purposes. Condition (2) forces the transfer to retain a coefficient containing $\eta$. Condition (3) prevents any changed choice of receiving arguments from contributing there. The first assertion works at every height. The second requires $\lambda_a\ge2$ already at $j=1$.

**A convenient form.** Take $1\le g<a$ and $r=g+1$. Condition (3) follows from just
$$
                        \lambda_a\ge2,\qquad\lambda_{a-1}\ge g+1 .     \tag{4}
$$
Indeed the margin is at least $(j-1)(g+1)+2-j^2=1+(j-1)(g-j)$. With (4), a sufficient version of (2) at $k=d$ is
$$
          \sum_{i=2}^a(\lambda_i-g-1)_+<\binom{a-g+1}{2}.            \tag{5}
$$
For fixed $g$ the right side is $a^2/2+O_g(a)$. In particular when $\lambda_a\ge g+1$ one can use $ab-\lambda_1<(a-1)(g+1)+\binom{a-g+1}{2}$. The separate prefix tests can reach larger diagrams.

For example, take $(a,b)=(17,24)$ and $\lambda=(246,48,8^{14},2)$. The left side of (5) is $40$ and the threshold is $55$. Section 5 gives a source multiplicity of at least three. Section 6 gives an additional test for shorter partitions by intersecting the exchanged coefficients with the kernel at the square.

## 2. Changing the receiving arguments

Put $W=S^a V$, $G=S^a W$, $Y_n=S^n W$ and $X=S^a(S^b V)$. Regard symmetric powers as symmetric tensors with normalized symmetrization and use the induced tensor metric. Use brackets $[z]$ for one factor of $S(W)$ represented by $z\in W$. The multiplication and its adjoint are
$$
        m:Y_g\otimes G\longrightarrow Y_b,\qquad
                  \iota=m^*:Y_b\longrightarrow Y_g\otimes G .
$$
Here $\iota$ regards a fully symmetric tensor as symmetric in the first $g$ and last $a$ arguments separately.

For $l_i\in V$ write $L=\prod_{i=1}^a l_i$ and $x=\prod_{i=1}^a[l_i^b]\in X$, where the outer brackets here are in $S(S^b V)$. Define
$$
      \delta x=[L]^g\otimes\prod_{i=1}^a[l_i^a],\qquad M=m\delta .     \tag{6}
$$
These $x$ span. To see the linear construction, take $a$ covector arguments $v_i$ of degree $b$ and $g$ empty arguments $u_j$. Up to a fixed positive scalar $\delta$ is the product
$$
                 D=\prod_{j=1}^g\prod_{i=1}^a
                               (u_j\cdot\partial_{v_i}) .
$$
Indeed applying it to the polarized product gives (6). Each step is injective by the two-slot commutator. Even for the last receiver each donor starts with degree at least $a+1$ and the receiver reaches at most $a-1$ before a step. Full averaging can lose information, as in the [earlier example](../common-refinements/Refinements.md#4-a-vector-lost-and-recovered).

For a tensor in $Y_g\otimes G$, its square coefficients are the values in $G$ obtained by contracting the first factor against arbitrary linear functionals. Define $U_j\subseteq G$ for $1\le j\le\min(a,g)$ as the span of
$$
             [L]^j\prod_{i=1}^{a-j}[l_i^a],
                         \qquad L=l_1\cdots l_a .                    \tag{7}
$$
Write $U=U_1+\cdots+U_{\min(a,g)}$.

**Proposition 2.** The square coefficients of the operator
$$
                         \binom bg\iota M-\delta                     \tag{8}
$$
span exactly $U$. Consequently for every $F\in\ker M$ one has $\delta F\in Y_g\otimes U$.

**Proof.** In $\binom bg\iota M x$ select the $g$ receiving factors of the product in (6). Selecting the original copies of $[L]$ gives $\delta x$. A choice replacing $j$ of them by the factors indexed by $I\subseteq[a]$, $|I|=j$, gives
$$
       \binom gj
         [L]^{g-j}\prod_{i\in I}[l_i^a]\ \otimes\
         [L]^j\prod_{i\notin I}[l_i^a].                             \tag{9}
$$
This proves containment. For independent $l_i$ the $a+1$ forms $L,l_1^a,\ldots,l_a^a$ are independent by inspection in a basis. The first factors in (9) are distinct monomials in these forms, so each second factor can be isolated by a linear functional. Independent tuples suffice by density.
For completeness this works even in smaller dimension. When $\dim V\ge2$ the $l_i^a$ are generically independent by the binary Vandermonde determinant. The form $L$ is either outside their span or generically has every coefficient nonzero in this basis. In fact in the second case the coefficients are rational functions on the independent locus and symmetric relabeling permutes them, so none is identically zero. To separate (9) in this case, evaluate a proposed relation among its first factors on a functional supported on a single basis vector. This kills all terms except the corresponding singleton. Continue by increasing subset size. On a given subset $I$ choose a functional nonzero on all its basis vectors and on $L$, vanishing on the other basis vectors. The smaller terms are already gone and the coefficient at $I$ must vanish. When $\dim V=1$, both spans are the same line by (9). This proves the proposition.

**The shape restriction.** The space $U_j$ is an image of
$$
                S^{a-j}(S^{a+j}V)\otimes S^j(S^j V) .               \tag{10}
$$
Indeed (7) has degree $a+j$ in each of the first $a-j$ variables and degree $j$ in each of the last $j$, with separate symmetries. Every type $\nu$ of $U_j$ must therefore satisfy
$$
                         \sum_{i=a-j+1}^a\nu_i\le j^2 .              \tag{11}
$$
The first factor in (10) has at most $a-j$ rows by Pieri. Its diagram is contained in $\nu$ by Littlewood–Richardson, leaving only $j^2$ boxes to add.

There is a useful refinement when $j>1$ is odd. Then $\nu_a<j$. Otherwise (11) forces all the last $j$ parts to be $j$, with the entire skew diagram a $j$ by $j$ rectangle in those rows. This would require $(j^j)$ in $S^j(S^j V)$. In $j$ letters the corresponding polynomial is a multiple of the $j$th power of a determinant, alternating for odd $j$. Thus in (3) at an odd $j>1$ we may instead use $\eta_a\ge j$.

## 3. Retaining columns before averaging

Let $\pi_\eta$ project the square $G$ onto all its isotypic components whose partitions contain $\eta$. The next assertion gives the role of (2) in any height.

**Theorem 3.** Under (2),
$$
           (1\otimes\pi_\eta)\delta
                 \quad\text{is injective on the entire type }\lambda. \tag{12}
$$
There is also a version without (2). One may take $\eta$ to be the diagram formed by any selection of columns of $\lambda$ if
$$
                   \sum_{i=1}^j\eta_i<j(a+2-j)
                                      \quad(1\le j\le a).             \tag{13}
$$
In particular all selections of at most $a$ columns with fewer than $2a$ boxes qualify.

We first prove the step about one receiver. It allows different degrees in the original arguments, which will occur after differentiating selected columns.

**Lemma 4.** Let $a$ donors have degrees $c_i\ge d\ge1$. On their polynomial space use one empty receiver $u$ and $T=\prod_i (u\cdot\partial_{v_i})$. If $\ker T$ contains a type $\gamma$, then
$$
       \sum_{i=2}^{k+1}\gamma_i\ge kd-\binom{k}{2}
                                   \qquad(1\le k\le\min(a,d)).       \tag{14}
$$

**Proof.** We adapt the [partial extraction argument](../alternating-recovery/Recovery.md#2-what-a-repeated-factor-forces). Take a nonzero highest vector $H$ of type $\gamma$ in the kernel. Sort the exponents of the first letter $x$ in any monomial of $H$ as $r_1\le\cdots\le r_a$. We show $r_{j+1}\le j$ for $0\le j\le\min(a-1,d)$.

Write $S$ for the positions of the $j$ smallest exponents. Partial transfer from $S$ is injective by the two-slot commutator, since each donor has degree at least $j$ and the receiver starts each step with at most $j-1$. In the result $H_S$ the coefficient of the specified monomial outside $S$ is therefore nonzero.

Put $e=(1,0,\ldots,0)$, $v_i=(x_i,z_i)$ and $u=(u_1,u')$. Each monomial of $H_S(e;v)$ has a zero first exponent at some position outside $S$. Otherwise differentiating once in $x_i$ at every remaining position gives a surviving term of $(TH)(e;v)$, with no possible cancellation. By the highest vector equations,
$$
     H_S(u;v)=u_1^j H_S\left(e;(x_i,z_i-x_i u'/u_1)_{i=1}^a\right).
$$
Only terms of degree at most $j$ in $u'$ survive, so a zero outside exponent can increase by at most $j$. This proves the asserted bound, also for $j=0$.

Fixing all first exponents is equivariant on the transverse alphabet. A nonzero projection of $H$ is highest of weight $(\gamma_2,\gamma_3,\ldots)$ there. Multiply the symmetric powers at the $k$ selected positions first. They have degrees at least $d-r_1,\ldots,d-r_k$ in the corresponding order and give at most $k$ rows by Pieri. The other factors cannot decrease the sum of these rows. Summing $r_i\le i-1$ proves (14).

## 4. Differentiating selected columns

**Proof of Theorem 3.** We may work with $a$ letters. More generally write $\lambda=\eta+\theta$ by separating whole columns into two groups. The space of highest vectors of weight $\lambda$ on the matrix of donors is spanned by products of initial row minors of the prescribed column lengths. This follows from matrix Cauchy decomposition, or by taking the span under column changes of the product of principal minors. Keep just the multidegree $(b^a)$ by taking its component in this spanning family.

Let $F$ be a nonzero highest vector of type $\lambda$ in the supposed kernel of (12). Use the Fischer product on the polynomial ring, with orthogonal monomials and squared norms given by the exponent factorials. In the expansion just described some product $A B$ has nonzero pairing with $F$. Here $A$ uses the selected columns, has type $\eta$ and multidegree $(m_i)$, and $B$ has type $\theta$ and the remaining multidegree. The constant-coefficient operator $A^*$ adjoint to multiplication by $A$ therefore gives $A^*F$ with a nonzero component of type $\theta$.

On the other hand $A^*$ kills every square coefficient of $\delta F$. Indeed multiplication by $A$ can only give types containing $\eta$ by Littlewood–Richardson. Since $A^*$ commutes with every transfer to a fresh argument, we have
$$
                              D A^* F=0 .                             \tag{15}
$$
Thus $D$ kills a nonzero donor vector of type $\theta$, by equivariance. The use of column groups ensures this particular residual type occurs, even if $A^*F$ has other components.

Take the first $r$ columns. Each $m_i\le r$. Process the $g$ receivers in order and consider the first step at which the chosen vector becomes zero. The old donor degrees just before that step are at least $b-r-(g-1)=d$. The other receivers are spectators for this step. Decompose the donor kernel into types $\gamma$. At least one of them, tensored with the spectator factors, contributes to $\theta$. Hence $\gamma\subseteq\theta$. Lemma 4 contradicts (2).

For the alternative (13), order the $m_i$ decreasingly. We have $\sum_{i=1}^j m_i\le\sum_{i=1}^j\eta_i$, since each selected minor of length $l$ uses at most $\min(j,l)$ of these donors. Thus $m_j\le a+1-j$. Even at the last receiver the $j$th donor in this order starts with degree at least $j$. All transfers are injective, contradicting (15). The last assertion follows because $j(a+2-j)\ge 2a$ for $2\le j\le a$, and the $j=1$ condition allows width $a$.

**Proof of Theorem 1.** By (3) and (11), $\pi_\eta U=0$. Projecting (8) now gives
$$
                \binom bg(1\otimes\pi_\eta)\iota M
                                  =(1\otimes\pi_\eta)\delta .         \tag{16}
$$
The right side detects the entire type by Theorem 3. This proves injectivity and (1). The argument applies as well to the odd refinement after (11).

## 5. Two families with last part two

Let $n\ge2$ be even and $g=2n-1$. In the following two choices put $b=a+g$, $r=2n$,
$$
 \begin{array}{c|ccc}
        &a&s&q\\ \hline
   \mathrm{I}&4n+1&2n&n\\
   \mathrm{II}&4n^2+1&a-2n-1&0
 \end{array}
$$
and define
$$
 \begin{aligned}
 z&=2n(q+1),\qquad p=(a-2)s+2+z,\\
 \lambda&=(ab-p,\ s+z,\ s^{a-3},\ 2).
 \end{aligned}                                                       \tag{17}
$$

**Corollary 5.** On both families
$$
              n/2+1\le [X]_\lambda\le [Y_b]_\lambda .
$$
In family I, $g/a\to1/2$ and $p/(ab)\to5/12$. In family II, $g\to\infty$ and $p/(ab)\to1$.

**Proof.** In both cases $s$ is even and $s\ge r$. The size is $ab$ and direct substitution gives $ab-p\ge s+z$. Condition (4) holds. In I we have $p=10n^2+2$ and $d=2n+2$. Condition (5) reads
$$
                   2n^2+2n<\binom{2n+3}{2}.
$$
In II we have $\lambda_2=a-1$, so (2) holds at $k=1$. This proves the upper comparisons. The limits follow from (17).

For the lower bound use the following polynomials on $a$ slots with first letters $x,y$. Start with the full determinant squared. Use one initial minor of length $a-1$ to the power $s-2$ and $q$ initial two-row minors each raised to the power $2n$, using disjoint pairs for the latter. Pad each slot with $x$ to degree $b-2n$ and symmetrize. This is possible since $s+2n\le b-2n$ in I and $s\le b-2n$ in II. Every summand is highest. Since the determinant powers are even, the sum is positive on generic real points with positive first coordinates.

For $z_i=y(v_i)/x(v_i)$ write $P_j=\sum_{i<l}(z_i-z_l)^j$. Multiply the common polynomial by each of
$$
                \left(\prod_i x(v_i)^{2n}\right)
                      P_2^{n-2t}P_4^t,\qquad 0\le t\le n/2 .
$$
These are symmetric polynomials of degree $2n$ per slot. Simultaneous translation invariance gives the highest weight property. The extra second weight is $2n$, which together with the two-row minors gives the increment $z$. On a tuple with $i$ ones and $a-i$ zeros the ratio $P_4/P_2^2$ equals $1/(i(a-i))$. The values for $1\le i\le n/2+1$ are distinct, so a Vandermonde matrix proves independence of the displayed factors. The common nonzero multiplier preserves it. This completes the proof.

## 6. Intersecting with the kernel at the square

The diagram test (3) discards all changes of receivers at once. We next keep their actual images, including at shorter heights. Write $H:G\to G$ for the canonical square map, $K=\ker H$ and $C:X\to Y_b$ for the canonical map. These send a polynomial on degree-$a$ or degree-$b$ forms to its values on products of linear forms.

Transpose the $a$ by $a$ array of tensor positions and project back to the slot symmetries to obtain $H$. The transposition is a self-adjoint involution, so its compression $H$ is self-adjoint in the tensor metric. Evaluating on the generators of (6) gives
$$
      \iota C=(1\otimes H)\delta,\qquad
      C^*M=\delta^*(1\otimes H)\delta=M^*C .
$$
Indeed $C x=[L]^b$ and $H(\prod_i [l_i^a])=[L]^a$. Thus
$$
           \ker(C+\mathrm i M)=\ker C\cap\ker M
               \quad(\mathrm i^2=-1)
$$
by expanding the squared norm. This recalls the [two-map argument](../common-refinements/Refinements.md#5-a-correction-compatible-with-the-canonical-map). Define
$$
              B_g=K\cap U,\qquad
              Z_g=\ker\big(m:Y_g\otimes B_g\longrightarrow Y_b\big).
$$

**Theorem 6.** For every $g\ge1$, $\delta$ embeds the common kernel into $Z_g$. Whenever Theorem 3 applies, the following estimates hold at $\lambda$,
$$
 \begin{aligned}
 [\ker C]_\lambda
    &\le [Y_g\otimes\pi_\eta K]_\lambda,\\
 [X]_\lambda-[Y_b]_\lambda
    &\le [\ker(C+\mathrm i M)]_\lambda
        \le [(1\otimes\pi_\eta)Z_g]_\lambda .
 \end{aligned}                                                       \tag{18}
$$
In particular injectivity of multiplication on $Y_g\otimes B_g$ suffices for the ordinary comparison for this pair, in all heights.

**Proof.** The square coefficients lie in $K$ by the factorization of $C$, and in $U$ by Proposition 2. Multiplication kills the marked tensor by (6). Since $\delta$ is injective we have the embedding. The projected bounds follow from (12) and rank-nullity. The projection in the last expression acts on the space of relations after forming it. Projecting before taking relations could destroy cancellations.

One can always use the first column in Theorem 3. With this choice (13) holds for every $\lambda$. Thus a nonzero vector of height $h$ in the common kernel forces a square type of **exactly height $h$** in $B_g$. Indeed the projected square types have height at least $h$, and all contributing types are contained in $\lambda$.

The space $B_g$ is a square calculation. Let $R$ be the sum of the maps (10), meaning a map from their direct sum to $G$. On each multiplicity space one has
$$
                  [B_g]_\nu=\operatorname{rank} R[\nu]
                                      -\operatorname{rank}(H R)[\nu] . \tag{19}
$$
This follows by restricting $H$ to the image. Even when $B_g$ is nonzero, (18) can still settle a comparison because it uses relations among its elements.

## 7. An exact calculation at the singular square

Here is a test of the reduction on an actual singular square. We use [Cheung, Ikenmeyer and Mkrtchyan, Theorem 6(b)](https://arxiv.org/pdf/1509.03944#page=3) for the eight types of $K$ at $a=5$, each with multiplicity one. Their Theorem 6(a) already proves canonical injectivity at $(5,6)$. The separate question here concerns multiplication on the whole space selected by the exchange test, whether or not a relation can arise by transfer.

**Proposition 7.** At $a=5$, $g=1$, the intersection consists of exactly two copies,
$$
       B_1\simeq\mathbf S_{(14,7,2,2)}V\ \oplus\
                        \mathbf S_{(9,7,6,3)}V .
$$
The map $W\otimes B_1\to S^6 W$ given by multiplication is injective.

**The intersection.** Here $R$ sends $V\otimes S^4(S^6 V)$ to $S^5(S^5 V)$. In polynomial arguments give slot zero degree one and the other four degree six. Transfer one letter from each of the four to slot zero and then average the five slots. Up to a common scalar this is (7) at $j=1$, by testing on products of powers.

For clarity the entries below are ranks on highest vector spaces. Write $u=[G]_\nu$ and $v=[V\otimes S^4(S^6 V)]_\nu$. The [square calculation](square.txt) gives
$$
 \begin{array}{c|rr|rr|r}
 \nu&u&v&\operatorname{rank}R&\operatorname{rank}HR&[B_1]_\nu\\ \hline
 (14,7,2,2)&4&4&4&3&1\\
 (13,7,2,2,1)&1&0&0&0&0\\
 (12,7,3,2,1)&2&1&1&1&0\\
 (12,6,3,2,2)&1&0&0&0&0\\
 (12,5,4,3,1)&1&0&0&0&0\\
 (11,5,4,4,1)&1&0&0&0&0\\
 (10,8,4,2,1)&3&2&2&2&0\\
 (9,7,6,3)&2&2&2&1&1
 \end{array}
$$
The dimensions come from the Newton recurrence on characters. In each nonempty domain the [listed products of initial minors](square.py) are averaged over the four equal slots and verified independent by rational elimination. They span by the dimension count. Differentiation and averaging give the columns for $R$. Evaluation at eight explicit split forms gives a lower bound on the rank of $HR$. This bound reaches $\min(\operatorname{rank} R,u-1)$ in every row. The second upper bound uses precisely the stated multiplicity of $K$. Thus the rank conclusions do not require a generic sampling assumption.

**The multiplication.** Write $\mu$ for either surviving partition and let $P$ be a highest vector in its copy, computed from the one-dimensional nullspace of the evaluations. By Pieri, $W\otimes\mathbf S_\mu V$ is multiplicity free. Its types $\lambda$ have $\lambda/\mu$ horizontal of size five. The two lists are disjoint. The fourth part is at most two for the first list and at least three for the second.

We give a recurrence to test these summands without constructing large irreducible matrices. Use five letters, write $\alpha=\lambda-\mu$, and express a highest vector as
$$
                \sum_{|\beta|=5} u^\beta P_\beta,\qquad P_\alpha=P .
$$
The normalization is possible. A minimal nonzero first-factor exponent in dominance order has a highest second-factor coefficient by the raising equations, so it must be $\alpha$. All other exponents dominate it. Write $E_{ij}$ for the letter operator replacing $j$ by $i$ on the square, and put
$$
                c(t)=\sum_{i=1}^5 t_i(t_i+6-2i).
$$
For $\beta\ne\alpha$ of admissible weight the recurrence is
$$
  P_\beta=
    \frac{-2}{c(\mu)-c(\lambda-\beta)}
        \sum_{\substack{i<j\\\beta_i>0}}
                (\beta_j+1) E_{ji}P_{\beta-e_i+e_j}.                 \tag{20}
$$
Set inadmissible coefficients to zero. In particular the decreasing rearrangement of $\lambda-\beta$ must be dominated by $\mu$ and no entry can be negative.

Indeed the equation for the raise $i<j$ is $E_{ij}P_\beta=-(\beta_j+1)P_{\beta-e_i+e_j}$ for $\beta_i>0$ and zero on the right otherwise. Apply $E_{ji}$ and sum. The quadratic Casimir $\sum_{i,j}E_{ij}E_{ji}$ acts on the copy by $c(\mu)$, as follows by commuting each raise to the right on the highest vector. On weight $t$ it is $c(t)+2\sum_{i<j}E_{ji}E_{ij}$. The denominator in (20) is positive. Sorting can only increase $c(t)$, and strict dominance strictly increases it on partitions of equal size. Equality requires $t=\mu$.

Multiplication averages the six slots. At an ordered word $(N_0,\ldots,N_5)$ of degree-five monomials, six times the resulting coefficient is
$$
             \sum_{i=0}^5 [N_0\cdots\widehat N_i\cdots N_5]\,
                                      P_{\operatorname{exp}(N_i)} .   \tag{21}
$$
The brackets extract one ordered coefficient. The [certificates](branches.txt) give a nonzero value for each of the $46+67=113$ summands. Thus multiplication is injective on the entire indicated space. The [review](REVIEW.md) explains the coefficient conventions and additional checks.

## 8. Remaining question

Theorem 6 reduces a sufficient condition at every gap to the relations on $B_g$. The switched terms share the $a-j$ linear factors in (7), a restriction lost by replacing their span with all the types allowed by (10). Even when $B_g$ is nonzero the relations may vanish, as in Proposition 7. In general only relations lying in the transfer image can obstruct the two maps. The comparison outside the stated ranges is open in this work. The proofs and [calculations](README.md) await independent review and formal verification.
