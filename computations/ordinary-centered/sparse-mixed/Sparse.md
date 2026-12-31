# An exact lower bound from sparsely occupied sites

Research draft of 31 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification are pending. See the [main comparison](Proof.md) and the [return to sparse support](Reduction.md).

Let $n$ be large, $0\le d\le2$, and $p=\dim X\le 2\cdot10^{-5}n$. Use any number of $Y$ letters. Work in the polynomial ring in $x_{vi},y_{wi}$ with $1\le i\le n$ and let $I=(\sum_i x_{vi}y_{wi})_{v,w}$. Use site degree difference $d$, so the $i$th site of $Y$ degree $j$ contributes $h_{j+d}(X)h_j(Y)$. Write $K=\lfloor 2\cdot10^{-5}n\rfloor$. Call a site occupied if $j>0$. Write $\mathcal H_{01}$ for the joint kernel of $\sum_i\partial_{x_{vi}}\partial_{y_{wi}}$ on the indicated sites with $0\le j\le1$.

**Sparse support lemma.** At any total $Y$ degree, the following space maps injectively to the quotient by $I$. Sum over choices of sites of degrees $j\ge2$ and of these degrees, taking their entire polynomial space tensored with $\mathcal H_{01}$ on the other sites. Retain summands with at most $K$ occupied sites, counting the degree-one sites too. The result is equivariant in the two alphabets and under permutations. Invariants therefore give an additive lower bound with the usual grouped symmetric powers of the high sites.

The projected Laplacian in the [mixed cutoff proof](../mixed-cutoff/Cutoff.md) suffices to compute the low characters. For $d+1$ as cutoff use the ordinary factorial metric. A ground site contributes $1+P$ in the notation of that proof. A singleton contributes $-PQ\ge -(d+1)$. If there are $h$ high sites and at most $l$ singletons the sum is at least $n-h-(d+2)l-(p-1)>0$. Consequently the low character on $v=n-h$ sites after site invariants is
$$
 \left.\mathcal E(XY)h_v[h_d(X)+h_{d+1}(X)Y]\right|_{\deg Y=l}.
$$
For $d=0$ and $0<l\le K$ it vanishes. For $d=1$ at label $\rho=(c-t,\nu)$ with $|\rho|=v+l$ and $c-t>2l$, it is $[s_\nu(Z)]h_l[h_2(Z)Y]$ by branching off the first letter. Indeed in each exterior degree $e$, $v-l+e$ ground sites give one row of that length and the remaining degree is at most $2l$. Pieri with $c-t>2l$ gives the substituted coefficient in $1+Z$ in each term. Then $\mathcal E((1+Z)Y)$ cancels the $1+Z$ in $h_2(1+Z)$. For $d=2$ use the two-row formula of the [mixed comparison](../mixed-cutoff/Proof.md) with $C=3$ under the degree and size conditions there. The global estimate there for all profiles is unnecessary for this claim.

## 1. A complex on distinct labels

Write $A=(a_i)$ for the $p\times n$ matrix of $X$ variables, and $m_0=\lfloor n/5\rfloor$. Use any subset $J$ of $m\ge m_0$ labels and any $l\le K$. For $0\le q\le l$ define $C_q$ to be the direct sum over sets $Q$ of $q$ missing slots among $l$ and injective assignments of the other slots to $J$. Each summand has a tensor factor $\mathbb C^p$ per missing slot. The boundary fills one missing slot with a fresh label $i$ using the linear functional $a_i^\top$ on that factor. Use the alternating sign of its position in the ordered list of missing slots. Then $\partial^2=0$.

Two facts will be used.

1. For generic $A$ these complexes are exact in positive degrees, simultaneously for all $J,l$.
2. Over $\mathbb C[x_{vi}]$ the cokernel of $\partial_1$ is torsion-free.

Here is a proof. With the standard Hermitian metrics assume for the moment that
$$
 \sum_{i\in J}a_i a_i^*\ge .4m I,\qquad
 \sum_{i\in T}a_i a_i^*\le .05m I\quad(T\subset J,\ |T|\le K).
$$
For the Laplacian $\partial^*\partial+\partial\partial^*$, filling and deleting the same missing slot contributes at least $.35m$ per missing slot using the conjugate Gram matrix on that tensor factor. Deleting and refilling the same occupied slot gives a positive semidefinite operator, allowing any fresh replacement label. Cross terms for different slots cancel when the filling uses a label not previously occupied. What remains exchanges a missing slot $s$ with a filled slot $t$ of label $i$. This rank-one term on the moving factor is, up to sign, contraction by $a_i^\top$ followed by insertion of $\overline a_i$. Bounding the two directions of the exchange by $2|uv|\le |u|^2+|v|^2$ bounds the total absolute quadratic correction on each component by the sum over $s\in Q$ of the conjugate Gram matrix of its occupied labels on factor $s$. This is at most $.05mq$. Hence there is no positive homology.

The bad locus for exactness has codimension greater than $l$. To see this, choose an $(l+1)$-parameter random family $A(t)=\sum_{j=0}^l t_j A_j$ on $J$ with independent standard complex Gaussian entries in each $A_j$. For fixed unit $t,u$, the $|u^*a_i(t)|^2$ are independent exponential variables of mean one. Use $1/16$ nets of the unit spheres in $\mathbb C^{l+1}$ and $\mathbb C^p$, with product cardinal at most $33^{2(l+1+p)}$. These nets exist by taking maximal separated sets and comparing volumes of disjoint balls of radius $1/32$ inside the ball of radius $1+1/32$. With positive probability the total on $J$ lies in $[.75m,1.25m]$ on both nets, and every $K$-subset total is at most $.03m$ there. The failure probability per pair is at most
$$
 2e^{-.026m}+\binom mK e^{-.015m}2^K .
$$
This is the exponential moment bound for the full sum and the parameter $1/2$ bound for the subset. Since $K/m,p/m\le .000101$ eventually, the union bound works. In fact the log of the net size is eventually below $.0015m$, and $\log\binom mK\le K\log(em/K)<.0011m$. For each norm $\|A_T(t)^*u\|$ the supremum over both spheres is at most $(1-2/16)^{-1}$ times its supremum on the nets, by approximating one argument and then the other. For $T=J$ the lower bound on the whole sphere is therefore at least $(\sqrt{.75}-(2/16)\sqrt{1.25}/(1-2/16))\sqrt m$. These estimates imply the two stated Gram bounds uniformly over unit $t$. This gives a projective $l$-plane disjoint from the bad locus, which is a closed cone by the rank criterion. The codimension assertion follows by projective dimension. The case $p=0$ is immediate.

Outside that cone the complex splits locally by invertible minors, so the polynomial complex has no positive homology and its degree-zero cokernel is locally free there. If positive homology or torsion in the cokernel exists, localize at a prime minimal in the union of their supports. The resulting regular local ring has depth at least $l+1$, and those modules now have finite length. Starting at $C_l$ and descending, $\operatorname{coker}(\partial_{j+1})$ has depth at least $j+1$, by the [depth lemma](https://stacks.math.columbia.edu/tag/00LE) and vanishing of the higher homology already proved in the induction. It has no nonzero finite-length submodule, eliminating $H_j$ for $j>0$ and torsion for $j=0$. This contradiction proves both facts.

## 2. Extending tests

Now specialize to a generic $A$. Set $D_l(J)=\ker\partial_1^\top$. These are functions on injective tuples, extended by zero to repeated labels, with every one-coordinate contraction by $A$ zero. Equivalently these are tensors in $(\ker A_J)^{\otimes l}$ supported on injective tuples.

If $J=S\sqcup R$ with $|R|\ge m_0$, prescribe arbitrary function values on the injective tuples in $S$. They extend to an element of $D_l(J)$. Indeed, solve in descending order of the number of slots fixed in $S$. At each step fix their positions and distinct values. On the remaining slots one needs a function on injective tuples in $R$ whose $\partial_1^\top$ cancels the known one-slot contractions using a further label in $S$. The prescribed right side lies in $\ker\partial_2^\top$. To see this, decompose the dual boundary into contractions over $S$ and over $R$. They square to zero separately and anticommute. The preceding equations say the contraction over $R$ on the previously fixed values equals minus the contraction over $S$ from the preceding layer. Hence the new right side is closed. Exactness on $R$ gives the extension.

The same argument for $S=\{i\}$ allows arbitrary already closed slices in $D_{l-1}(J\setminus\{i\})$ on tuples having the label $i$ in any one specified slot, independently for each slot. Thus $D_l(J)$ is spanned by elements supported on sets of at most $m_0+l$ labels. Prove this by induction on $l$, then $|J|$. If $|J|>m_0+l$, decompose all slices at $i$ by the induction for $l-1$. Each piece can be extended on a set of $m_0+l-1$ labels enlarged by $i$, taking zero data in the other slots for $i$. Extend these by zero on the rest of $J$. Subtraction leaves an element of $D_l(J\setminus\{i\})$, as required. For $l=0$, use the scalars.

## 3. The sparse support test

Polarize the $Y$ variables in a purported relation, ordering the $Y$ occurrences and keeping their letter indices separate. In each word the occurrences specify site labels. At fixed $A$, a relation in the trace ideal is killed by all tensors of tests from $\ker A$ on the site indices, since each generator has a row of $A$ in one such slot.

Fix the largest support size $k$ occurring in a nonzero relation, and a pattern of $h$ repeated blocks of size at least two with prescribed distinct labels $s_1,\ldots,s_h$ forming $S$. The $l=k-h$ remaining slots are singletons. Use any test $u\in D_l([n]\setminus S)$ supported on $E$ of size at most $m_0+l$. Choose disjoint $m_0$-sets $R_1,R_2$ outside $S\cup E$.

On the first occurrence of each repeated block use jointly an element of $D_h(R_1\cup S)$ extending the indicator of the prescribed ordered tuple on $S$. On second occurrences use such an element with $R_2$. For each further occurrence of block $j$ use a test in $\ker A$ supported on $R_1\cup\{s_j\}$ taking the value one at $s_j$. All these are allowed tests by §2. The singletons use $l$ distinct labels of $E$ and each of the first two joint tests requires $h$ distinct labels outside $E$. Since the relation uses at most $k$ labels, both sets must be exactly $S$. The ordered tuple tests and remaining occurrences force the prescribed pattern. This argument includes $h=0$ and $l=0$.

It follows that the selected coefficient vector on injective singleton words is annihilated by every such $u$ and hence by $D_l([n]\setminus S)$. Thus for generic $A$ it belongs to $\operatorname{im}\partial_1$. By torsion-freeness it belongs to that image over the polynomial ring. This argument holds for every fixed list of polarized $Y$ letters.

Finally, in the factorial metric for the $X$ variables the adjoint of $\partial_1$ on a labelled singleton slot is contraction by the corresponding $X$ derivatives summed over fresh labels. Its kernel condition on the coefficient vector follows from the low $\mathcal H_{01}$ condition. Indeed with all other ordered letters and sites fixed, filling the missing singleton with a prescribed $Y$ letter and summing the $X$ derivatives is exactly its low mixed contraction. Polarizing the singleton $Y$ occurrences gives a common factorial normalization independent of the injective assignment. The selected vector is thus both in $\operatorname{im}\partial_1$ and orthogonal to it, so is zero. This contradicts the choice of a nonzero largest-support coefficient and proves the claim.

## 4. Relations with coefficients in a mixed ring

We need a version of the test with more coefficients, for just one distinguished negative letter. Keep the matrix $A=(a_i)$ and write
$$
      R'=\mathbb C[A,V]/(AV^{\mathsf t})
$$
where $V$ has $r\le K$ rows and $n$ columns. Take $J_0=[n]$ or $[n-1]$.

**Relation lemma.** In $R'[z_i:i\in J_0]$ consider the linear forms $L_v=\sum_{i\in J_0} A_{vi}z_i$. Suppose $Q$ is in the ideal they generate. For each monomial in $z$, write $k$ for the number of occupied indices and $m$ for its largest exponent (zero for a constant). Suppose termwise that $k\le k_*\le K$, $m+k\le M_*$. Then
$$
                         Q=\sum_v L_v G_v
$$
where each $G_v$ satisfies the same two bounds. If $k_*>0$, it is enough to use $k\le k_*-1$ in the $G_v$.

First, $R'$ is a Cohen–Macaulay domain. Over $A$ of rank $p-e$ the dimension of the total stratum is
$$
                    (p-e)(n+e)+r(n-p+e).
$$
Indeed the space of rank $p-e$ matrices has the first dimension by factoring through a space of dimension $p-e$ and changing basis there. Each additional row lies in a kernel of dimension $n-p+e$. Thus the open set of full rank is a smooth irreducible vector bundle over the full-rank matrices, and each rank drop costs $e(n-p-r+e)$ in dimension. There are $pr$ equations of codimension $pr$, so the quotient is a complete intersection. In more detail, no component can have larger codimension than the number of equations. Hence all components meet the smooth full-rank locus, giving just one component. At any prime containing the ideal its generators form a regular sequence by the [Cohen–Macaulay criterion](https://stacks.math.columbia.edu/tag/00N7). The quotient is Cohen–Macaulay and has no embedded primes. Being [generically reduced with no embedded primes](https://stacks.math.columbia.edu/tag/031R), it is reduced, proving the assertion.

The complex of §1 on any allowed $J$ still has torsion-free degree-zero cokernel over $R'$. In fact the locus where the fiber complex has positive homology has codimension greater than $l$ over the full-rank locus by the vector bundle description and the bound in §1. The rank-deficient locus has codimension $n-p-r+1>l$. At a prime minimal in the supports used in §1, the local ring therefore still has depth at least $l+1$. The same descending argument applies with this coefficient ring.

Take $Q$ homogeneous in $z$ by handling one degree at a time. For a largest occurring support size $k>0$, polarize the $z$ variables as in §3. Over the fraction field of $R'$ the same tests apply on $J_0$, since $A$ is generic and the loss of at most one index leaves room for the sets $R_1,R_2$. Fix the repeated blocks with their values, and take the vector of coefficients of injective singleton assignments outside those values. This vector is in the image of $\partial_1$ over the fraction field, hence over $R'$ by torsion-freeness. When there are no singletons it is zero.

Thus in each pattern all coefficients of support $k$ can be produced by filling one missing singleton slot using a column of $A$ with a fresh label. Use the same preimages but fill at **all** labels in $J_0$, and then set the polarized variables equal. This is a sum of multiples of the forms $L_v$. More explicitly, a preimage fixes all labels except the missing one and has a vector of $p$ coefficients. Multiplying each coefficient by the monomial on the fixed slots and by its $L_v$ implements the unrestricted filling. Take the polarization normalized so that setting the slots equal recovers the initial polynomial. The coefficients on fresh labels reproduce exactly the terms of support $k$. No symmetry assumption on the preimages is necessary.

The multipliers use $k-1$ indices and no larger exponent than the corresponding pattern. Terms where the added label was already present have support $k-1$ and increase the largest exponent by at most one. Hence $m+k$ does not grow. Subtract and proceed downward in support. A constant in this homogeneous linear ideal is zero. This proves the relation lemma. $\square$
