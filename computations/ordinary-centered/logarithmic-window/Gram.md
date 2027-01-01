# Simultaneous Schur projections from a matrix estimate

This lemma replaces the quadratic dependence on the number of short rows in [the earlier projection argument](../carrying-exponents/Stages.md). We prove the assertion for a finite catalogue of possible assignments, so a choice can be recorded with few bits.

Suppose
$$
 a\to\infty,\quad a/4\le K\le a(\log a)^5,\quad Q\asymp a,\qquad
 1\le L=O(\log a),\qquad \log a=o(T),\qquad T\le(\log a)^5 .
$$
Use positive integers throughout. Set
$$
    \delta=10^{-3},\qquad \alpha=\frac{\delta T}{1000\sqrt K}.
$$
Take $0=f_0<f_1<\cdots<f_J=9/10<f_{J+1}=1$, using the geometric progression of ratio $1.1$ on $f_1,\ldots,f_J$ with $\alpha/1.1<f_1\le\alpha$. Thus $J=O(\log a)=o(T)$. Put $\gamma_s=\max(\alpha,f_s)$ for $0\le s\le J$.

Let $\mathcal I$ be a fixed set of at most $K^2$ possible indices. A time list assigns an independent uniform $U_i\in(0,1)$ to each index. Specify in advance at most $\exp(K^4)$ measurable events in this probability space, each of probability at least $1/25$. We will call these the allowed events. They can encode different scalar constraints for different input data.

**Lemma.** There is a catalogue of at most $K^{10}$ time lists with the following property for every allowed event. Use any $I\subseteq\mathcal I$ of size $h\le5\sqrt K$, any complex spaces $Z_i$ on these occupied indices, and $Z=\bigoplus_{i\in I} Z_i$. Let $\omega$ have width at most $q$, where $q\ge Q$, and at most $L$ rows longer than $q-Q$.

Use all lists in the catalogue satisfying the chosen event, and for each list all exceptional sets $F\subseteq I$ with $|F|\le\delta T$. At each such choice use the nested spaces
$$
             Z(s)=\bigoplus_{i\notin F,\,U_i>f_s} Z_i
                              \qquad(0\le s\le J).
$$
Here the sum is over $I$. Take in $S_\omega Z$ the simultaneous projection to the types on $\mathrm{GL}(Z(s))$ satisfying
$$
                  (\mu_s)_1\le q-0.9\gamma_s Q\qquad(0\le s\le J).   \tag{1}
$$
**These projections are jointly injective.** The exceptional set may depend on the list and the vector. The catalogue is independent of $Z_i,\omega$ and the vector.

All isotypic projections are orthogonal for the inner products from a unitary realization with the blocks orthogonal. They commute for a nested set of groups, since the larger group's projector commutes with the action of the smaller group. We may shrink each $Z(s)$ to any sum of its blocks, maintaining nesting, even with choices depending on the list and $F$. Indeed branching can only decrease the first row, so this enlarges each good subspace. The projectors commute with the block general linear actions and hence with coordinate tori and permutations internal to each block.

## 1. A finite catalogue for matrices

Adjoin a dummy index $*$. For each occupied index and the dummy take a positive semidefinite $L\times L$ matrix $B_i$, with these $h+1$ matrices summing to the identity. Define
$$
 D_s=\{*\}\cup F\cup\{i\in I:U_i\le f_s\}.
$$
For any fixed system and allowed event, a random time list has probability at least $1/50$ eventually of satisfying the event and admitting $F$ as in the lemma with, simultaneously,
$$
   |D_s|\le 20(T+f_s\sqrt K),\qquad
   \sum_{i\in D_s}B_i\succeq 0.99\gamma_s I_L \qquad(0\le s\le J).   \tag{2}
$$
Indeed apply [the matrix lemma](Barrier.md) with $\eta=1/100$ and the initial bound $\alpha$ to all the matrices, giving the dummy an independent time. It is included regardless of the time, so the assertion about existence holds on the real indices alone. The number of exceptions after ignoring the dummy is at most
$$
                C_\eta L+\lceil\alpha(h+1)\rceil\le\delta T
$$
eventually. The probability cost is at most $1/100$. For the count in (2) the exponential moment at one of the number of occupied times through $f_s$ is at most $\exp(5(\mathrm e-1)f_s\sqrt K)$. Thus exceeding $18(T+f_s\sqrt K)$ at any stage has probability $o(1)$. Add the dummy and the exceptions.

Round the real and imaginary parts of every matrix entry to a grid of mesh $K^{-6}$, retaining one exact admissible system per occupied cell. The entries have modulus at most one, so for fixed $I$ there are at most $\exp(O((h+1)L^2\log K))$ representatives. Include the at most $2^{K^2}$ choices of $I$ and the allowed events. The probability of missing a particular requirement in $K^{10}$ independent samples is at most $\exp(-K^{10}/50)$. The union bound gives one catalogue for all requirements. Moving within a cell changes any subset sum by operator norm at most $2(h+1)LK^{-6}=o(\alpha)$. Thus for every system we have a catalogue choice satisfying the given event, the count in (2), and the matrix bound there with $0.98$ in place of $0.99$.

## 2. A determinant polynomial and its Gram matrices

Set $\chi_i=(\omega_i-q+Q)_+$ and $\zeta_i=\min(\omega_i,q-Q)$, so $\ell(\chi)\le L$. Use the Cartan inclusion
$S_\omega Z\subseteq S_\chi Z\otimes S_\zeta Z$ as in [the earlier reduction](../carrying-exponents/Stages.md#3-passing-to-the-high-part-of-the-diagram). It suffices to prove joint injectivity on $S_\chi Z$ with residual first row at most $(1-0.9\gamma_s)Q$ for each stage. Indeed the corresponding good subspace tensored with the second factor lies in the good space for the diagonal action by Littlewood–Richardson, since $\zeta$ has width at most $q-Q$. The same holds on intersections. The diagonal isotypic projections preserve the Cartan summand, and joint injectivity survives tensoring with the identity.

Fix a nonzero vector. We may map every $Z_i$ into a space of
dimension $L$ while keeping the vector nonzero. Indeed realize
it as a polynomial on matrices of $L$ rows, then evaluate at one
matrix of full input width where the value is nonzero. Its column
blocks give those maps, by evaluating the compressed polynomial
on copies of the identity. Each subspace-sum type projector
commutes with such maps in the natural sense, since it selects
a Schur summand in the direct-sum decomposition. More explicitly,
in a tensor realization one first specifies which slots lie in
the subspace sum, and then uses the central symmetric-group
projector on those slots. This also proves compatibility with
products of such projectors. Thus nonzero simultaneous projection
after compression suffices.

Adjoin one more $L$-dimensional summand marked $*$. Tensor the
compressed vector with any nonzero vector of type
$\chi^c=(Q-\chi_L,\ldots,Q-\chi_1)$ there. Embed this product
in the type $(Q^L)$ at rank $n=(h+1)L$ by the direct-sum branching
rule. The multiplicity is one by determinant duality in rank $L$.
This embedding intertwines every projector on groups of the original
classes. Realize the result as a nonzero polynomial $F(X)$ on
complex $L$ by $n$ matrices with
$$
                   F(gX)=\det(g)^Q F(X).
$$
Use the probability density proportional to
$|F(X)|^2\exp(-\operatorname{tr}XX^*)$ for Lebesgue measure.
Write $X_i$ for its column blocks of width $L$ and $G_i=X_i X_i^*$.

With probability $1-o(1)$,
$$
                       G=\sum_i G_i\succeq 0.99 Q I_L.               \tag{3}
$$
Indeed for any fixed unit vector $u$, the quantity $u^*G u$ has
exponential moment $(1-z)^{-n-Q}$ for $z<1$, by rotating $u$
to the first coordinate and rescaling that row. Each direction
thus differs from $n+Q$ by more than $0.004(n+Q)$ with probability
at most $2\exp(-c(n+Q))$, by taking $z$ sufficiently small of
either sign. A $1/4$-net on the unit sphere has at most $9^{2L}$
points by packing disjoint balls of radius $1/8$. Testing on this
net bounds the operator norm of a Hermitian matrix by twice the
maximum absolute quadratic form tested, proving (3).

Normalize $B_i=G^{-1/2}G_iG^{-1/2}$, including $*$. By (3) and the catalogue version of (2),
for each such matrix $X$ there is an admissible catalogue choice
satisfying the allowed event and the count in (2) and
$$
        \lambda_{\min}\left(\sum_{i\in D_s}G_i\right)
                            \ge 0.97\gamma_s Q\qquad(0\le s\le J).
                                                                    \tag{4}
$$
The choice may depend on $X$, but only finitely many choices exist.

## 3. Forcing a simultaneous projection

Fix one such choice, including $F$, whose actual stage counts
satisfy Section 1. Write $D=D_s$ and let $l=L|D|$ be its number
of columns. Uniformly in all these choices and stages,
$$
         l=O(L(T+f_s\sqrt K))=o(\gamma_s Q)
$$
by the parameter range and $\alpha=\delta T/(1000\sqrt K)$.
The type $\sigma$ on the complementary columns and the type
$\tau$ on $D$ must be complementary in $Q^L$, by the same
determinant duality as above. Thus a bad residual first row
$\sigma_1>(1-0.9\gamma_s)Q$ entails $\tau_L<0.9\gamma_s Q$.

Let $P$ be any polynomial in this bad subspace. Its squared norm
for the Gaussian measure restricted to the event in (4) at this
single stage is at most
$$
                   \exp(-c\gamma_s Q)\,\|P\|^2 ,                       \tag{5}
$$
where the right side uses the full Gaussian norm. Indeed the event
on the $D$ block is invariant under both left $\mathrm U(L)$ and
right $\mathrm U(l)$. By the multiplicity-free matrix Cauchy
decomposition, restricting the Gaussian inner product to the event
acts by one scalar on each such type $\tau$ of that block, with
the remaining columns as spectators. To bound this scalar take
a matrix coefficient of highest weight in the row variables.
Its last-row homogeneous degree is $\tau_L$, so the last-row
squared norm under its normalized squared polynomial density has
moment $(1-z)^{-l-\tau_L}$ by rescaling. The event requires that
squared norm to be at least $0.97\gamma_s Q$. Since
$l+\tau_L\le0.91\gamma_s Q$ eventually, a fixed small positive
$z$ in the exponential bound proves (5), including arbitrary
sums by orthogonality.

Suppose the simultaneous good projection is zero for this choice.
The nested projectors commute, so decompose $F(X)$ orthogonally
in the Gaussian norm by the first bad stage. By Cauchy–Schwarz
the square of the sum is at most $J+1$ times the sum of squares.
Applying (5) at the corresponding stage to each summand bounds
the probability of all of (4) by
$$
                    (J+1)\exp(-c\alpha Q).
$$
There are at most $K^{10}(K^2+2)^{1+\delta T}$ choices of time
list and exceptions. Their logarithmic count is $O(T\log K)$,
whereas $\alpha Q\asymp Ta/\sqrt K\gg T\log K$ with divergent
quotient. If every admissible choice had zero simultaneous good
projection, their union would have probability $o(1)$,
contradicting Section 2. This proves joint injectivity. $\square$
