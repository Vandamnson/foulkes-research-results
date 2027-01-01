# Restoring two skew shapes in harmonic multiplicities

Research draft, 1 January 2027. Work over the complex numbers. Independent mathematical review and formal verification are pending.

## 1. Statement

Use two sets of commuting variables $x_i,y_j$ at each site and a fixed degree difference $d\in\mathbb Z$. The space at a site, as a representation of the two row groups, is
$$
 E_d=\bigoplus_{v\ge\max(0,-d)}\operatorname{Sym}^{v+d}X
                                    \otimes\operatorname{Sym}^vY .
$$
Write $F^+ E_d=\operatorname{Sym} E_d$ and $F^- E_d=\bigwedge E_d$. The ordinary degree $n$ counts sites. In ordered variables these mean the trivial and sign characters for simultaneous permutations of the $n$ sites. Each contraction
$$
          L_{ij}=\sum_{l=1}^n\partial_{x_{il}}\partial_{y_{jl}}
$$
acts as the degree-zero derivation induced by the corresponding single-site operator. We call the joint kernel harmonic. Define $H_n^\epsilon(\alpha,\beta;d)$ to be the multiplicity of the row types $(\alpha,\beta)$ in this harmonic space for sign $\epsilon$. Ranks may be enlarged to fit the types. This does not change the multiplicities, by realizing them on highest vectors. We take $|\alpha|-|\beta|=nd$. See [harmonic multiplication](../harmonic-products/Algebra.md#1-harmonic-realization) and [the mixed coefficient formula](../mixed-center/Mixed.md) for the relation with ordinary Foulkes coefficients.

For skew shapes $D$, let $l(D)$ be the largest height of a column, and $u_h(D)$ the number of boxes remaining after deleting the first $h$ boxes of each column, or the whole column if shorter. This convention applies to the boxes of the skew shape itself.

**Restoration theorem.** Take a large parameter $a$ and
$$
 t=\lfloor a^{0.01}\rfloor,\qquad J=\lfloor a^{0.22}\rfloor,\qquad
 m=tJ,\qquad h=\lfloor a^{0.03}\rfloor .
$$
Suppose $n\ge m,\ |d|\le a^{0.01}$, and $\rho\subseteq\alpha,\ \tau\subseteq\beta$ satisfy $|\rho|-|\tau|=(n-m)d$. Set $D=\alpha/\rho,\ B=\beta/\tau$. Assume
$$
 \begin{split}
 |\alpha|+|\beta|&\le a^{1.01},\\
 \min(|D|,|B|)&\ge a^{0.875},\\
 l(D)+l(B)&\le m-2J,\qquad u_h(D)+u_h(B)\le a^{0.40}.
 \end{split}                                                       \tag{1}
$$
For all sufficiently large $a$, for either sign, one has
$$
 \boxed{\displaystyle H_n^\epsilon(\alpha,\beta;d)
             \ \ge\ \exp(-a^{0.54})\,H_{n-m}^\epsilon(\rho,\tau;d).} \tag{2}
$$

In particular there is no cap on the two individual degrees of a main site. A single site can have much larger degree than every site used in the correction. The estimate allows both row ranks to be large. The slack $2J$ concerns the sum of two column heights. The [sampling lemma](Sampling.md) and [simultaneous removal](Removal.md) give one way to obtain slack of this kind. A [projection estimate](Cross.md) controls further changes to the two shapes.

The proof uses the smallest occupied degrees in a common ordering of site histograms. An auxiliary harmonic vector can have terms containing very small degrees. Only its first histogram will need separation from the main one.

## 2. Ordering the site degrees

Use the nonnegative $Y$ degree $v$ at a site to record its two degrees. A histogram is the list $(n_v)_{v\ge0}$ of numbers of sites of the respective degrees. Order histograms first by increasing $\sum_v v^2 n_v$ and then lexicographically beginning at $v=0$. The order is preserved by addition. Every row operation preserves each histogram space.

For a nonzero vector its initial component means its projection onto the first nonzero histogram. For a row submodule take the associated graded space for this order by using vectors zero on all preceding histograms and projecting to the current one. The sum of multiplicities is preserved, since all spaces in the filtration are row submodules. We work at fixed total degrees so there are finitely many steps.

There are at most $\exp(a^{0.53})$ histograms at the main size. Indeed they are determined by the partition of $|\tau|$ into positive $Y$ degrees, the number of sites determining the number with degree zero. A partition of $N$ can be recorded by the multiplicities at sizes through $\lfloor\sqrt N\rfloor$ and the list of at most $\sqrt N$ larger parts. This gives log count $O(\sqrt{N+1}\log(N+2))$, sufficient by (1).

Take a histogram $C$ retaining at least the fraction $\exp(-a^{0.53})$ of the main multiplicity, assumed positive. By complete reducibility there is a submodule of this many copies on which projection to $C$ is injective and all earlier projections are zero. We will attach row modules on further sets of sites, also with injective initial projections. Whenever the supports in $v$ of the initial histograms of all factors are pairwise disjoint, multiplication is injective on their entire tensor product. Indeed the first possible histogram in the product is their sum, and its component is the product of just the initial components. On disjoint sets of degrees multiplication identifies the tensor product with its image in either the symmetric or exterior algebra. For the exterior algebra fix an order of the factors. The contraction equations survive by the derivation rule.

## 3. Small blocks with nearly equal initial degrees

Suppose $\gamma,\eta$ are two partitions with $|\gamma|-|\eta|=td$, $l(\gamma)+l(\eta)\le t$, where $l$ here denotes the usual number of rows. Suppose
$$
 |\gamma|,|\eta|\ge a^{0.62},\quad
 |\gamma|-\gamma_1,\ |\eta|-\eta_1\le a^{0.40}.                         \tag{3}
$$
We claim that either permutation character on $t$ sites has a harmonic copy of this pair with initial $Y$ degrees in
$$
              \left[|\eta|/t-4t^3,\ |\eta|/t+4t^3\right].             \tag{4}
$$

Here is the construction. Put $q=3t(t-1)$. Subtract $q$ from the first row of each partition. Take any balanced $Y$ degrees of sum $|\eta|-q$, differing by at most one, and the same degrees plus $d$ on $X$. They are nonnegative. In each alphabet the diminished partition dominates the sorted list of its degrees, because it is a partition of that sum with at most $t$ parts. The tableau criterion for Kostka numbers gives a product $P$ of initial row minors, one per tableau column in each alphabet, with these degrees and the diminished highest weights.

Use the incidence equations
$$
                  \sum_l x_{il}y_{jl}=0 \qquad(i,j).                 \tag{5}
$$
There is a point of (5) at which $P\ne0$ and the numbers $z_l=x_{1l}y_{1l}$ are distinct with nonzero power sums $p_2(z),p_3(z)$. In fact use full ranks $l(\gamma),l(\eta)$. This locus is a single orbit of $\mathrm{GL}_t$ on the site indices, acting contragrediently on one alphabet. It is irreducible. Each chosen minor is nonzero on some full-rank point by using coordinate rows and completing in the annihilator. To separate the $z_l$, take the first $X$ row all ones and the first $Y$ row generic distinct numbers summing to zero, then complete in the annihilators. The rank inequality makes this possible. Unused rows can be set to zero.

Write $z_l^*$ for the values at this point. Multiply $P$ by
$$
       \prod_{l=1}^t\prod_{j\ne l}
           \left(z_l p_2(z)-z_j^*\frac{p_2(z^*)}{p_3(z^*)}p_3(z)\right).  \tag{6}
$$

The two nonvanishing power sums are possible on the sum-zero hyperplane for $t\ge3$, as seen already at $(1,1,-2,0,\ldots,0)$. Expression (6) has degree $q$ in the $z_l$, uses only first rows and keeps every site difference unchanged. It is nonzero at the chosen point and vanishes at every nonidentity permutation of that point. Projection of the product to either site character therefore has nonzero value on (5). It is row highest of types $(\gamma,\eta)$.

Take the orthogonal projection to the harmonic space in the factorial monomial inner product. It intertwines the row groups by unitary equivariance and complexification. The orthogonal complement of the harmonic space is the sum of the images of the adjoints, which multiply by the left sides of (5). Hence the harmonic projection is nonzero. Its inner product with the starting signed polynomial is its own squared norm. It thus has a nonzero component on some histogram from that polynomial.

In those histograms the degrees differ from $|\eta|/t$ by at most $q+1$. For fixed sum, ordering first by sum of squares is the same as ordering first by sum of squared deviations from the mean. Thus the first histogram of the harmonic projection has every deviation at most $\sqrt t(q+1)\le4t^3$. The irreducible module it generates projects injectively there by irreducibility. This proves (4).

## 4. Splitting a large skew shape

For a skew shape $D$ write $A(D)$ for the conjugate of the decreasing rearrangement of its column heights. The skew Schur function of $D$ contains the type $A(D)$. Indeed put $1,2,\ldots$ down each column. The top occupied position moves weakly upwards from left to right, so rows weakly increase. In the reading word every letter above one has its predecessor earlier in the same column. This is a Littlewood–Richardson filling. In particular $l(A(D))=l(D)$ and the sum of its rows below $h$ is $u_h(D)$.

Use $A=A(D),\ A'=A(B)$. Keep the first $h$ rows of each as partitions $P,P'$, deleting trailing zeros. Distribute the remaining rows of the two shapes among $J$ blocks in any way with at most $t-2$ rows in total at each block. This is possible by (1). Write $R_j,R'_j$ for the resulting pairs of partitions in decreasing order. The sizes of all these pieces together are at most $a^{0.40}$.

Choose positive integers $w_j$ of sum $|B|$, each within a factor two of $\bar w=|B|/J$, such that the intervals
$$
                 [w_j/t-4t^3,w_j/t+4t^3]                              \tag{7}
$$
are pairwise disjoint and avoid the support of $C$. Here are details. In the wider range $\bar w/(3t)\le v\le3\bar w/t$ there are at most $3a^{1.01}t/\bar w=O(a^{0.365})$ occupied degrees, using $\bar w\ge a^{0.655}$. Each forbids $O(t^4)$ integer values of $w_j$, as does each previous block. Partition the $J$ indices into pairs with one triple if needed. Assign to each group a sum within one of its size times $\bar w$, with total exactly $|B|$, by rounding. In a pair vary the first entry within $\bar w/10$ of $\bar w$ and obtain the second by subtraction. In a triple first choose one entry within $\bar w/20$ of $\bar w$, then use the same pair rule. The condition that the two paired intervals avoid each other excludes another $O(t^4)$ values. At every choice the total excluded is $o(\bar w)$, proving existence.

Set
$$
           v_j=w_j+td-|R_j|,\qquad v'_j=w_j-|R'_j|.
$$
These numbers are positive, sum respectively to $|P|,|P'|$, and are each at most $3\bar w$. The tensor product of one-row representations of lengths $v_j$ contains $P$. Indeed the first $i\le l(P)$ rows of $P$ have sum at least $i|P|/h>3i\bar w$ for large $a$, since $|P|\sim J\bar w$. This is the Kostka criterion. The same argument applies to $v'_j,P'$.

The product of the types $P,R_1,\ldots,R_J$ contains their sorted row union $A$, by transposing the Cartan product of their conjugates. Apply the same argument for $A'$. Consequently we may choose constituents
$$
 \gamma_j\subset_{\rm LR}(v_j)\otimes R_j,\qquad
 \eta_j\subset_{\rm LR}(v'_j)\otimes R'_j
$$
so that their respective products contain $A,A'$. Here the notation means positive Littlewood–Richardson coefficient. By Pieri each chosen pair has sum of lengths at most $t$, total sizes $w_j+td,w_j$, and sizes below the first rows at most $|R_j|,|R'_j|$. These satisfy (3).

## 5. Reassembly

Take the modules of Section 3 for all the chosen pairs with the same sign as the main term. Their first histograms are supported in (7). By Section 2 the product with the retained main module therefore embeds the whole tensor product into the harmonic space on $n$ sites. This applies also to exterior powers, since the multiplication uses disjoint initial degrees and the signs are imposed within each factor.

The auxiliary product includes $(A,A')$. By the skew occurrences at the start of Section 4, each retained main copy gives at least one copy of $(\alpha,\beta)$. This proves (2), with the slightly smaller loss from Section 2. $\square$

The theorem is a multiplicity comparison across different numbers of sites at fixed $d$. It does not by itself supply the initial main space or the size conditions (1). The unrestricted ordinary Foulkes conjecture remains open in this work.

## 6. What remains for the ordinary comparison

Here is a precise sufficient condition using these estimates. Work with $b=a+g$, $1\le g=a^{o(1)}$ and $\Lambda\vdash ab$ padded to $a$ rows. Suppose $\sum_{i\le a}|\Lambda_i-a|\le a^{1+o(1)}$. Take a most frequent length $c$. Then at least $a^{1-o(1)}$ rows equal $c$, since half the rows lie within twice the average deviation of $a$. The same total deviation bound gives $1+|c-a|\le a^{o(1)}$. Let $\lambda$ be the positive deficits below $c$ in decreasing order, $\kappa$ the positive excesses above $c$, and $\alpha=(c^g,\lambda),\ \beta=\kappa$. The determinant twist followed by duality and [mixed Cauchy](../mixed-center/Mixed.md) give
$$
       S=[s_\Lambda]h_a[h_b]=H_a^\epsilon(\lambda,\kappa;c-b),\qquad
       T=[s_\Lambda]h_b[h_a]=H_b^\epsilon(\alpha,\beta;c-a),
                     \qquad \epsilon=(-1)^c.
$$
Assume $S>0$. Use [simultaneous removal](Removal.md#1-a-simultaneous-removal) with $k=m-g$ to find a pair $\mu,\nu$ at $N=b-m=a-k$ with multiplicity at least $S\exp(-a^{0.31})$. In the target alphabets use $h_1,h_2$ leading letters and fix $h_1\ge g,\ h_1+h_2\le a^{0.02}$. Use the low highest types
$$
                \sigma=\mu_{>h_1-g},\qquad\theta=\nu_{>h_2}.
$$
The low ranks can be just their lengths. These row ranks together with the leading letters leave slack $N-a+a^{1-o(1)}=a^{1-o(1)}$ in the sense of a lower bound.

Suppose one can construct a space $F$ on the **same** $N$ sites with signed degree $c-a$, the required permutation character, these low highest types and all low-low contraction equations. Suppose its two total degrees $M_1,M_2$ are fixed, with
$$
          |\alpha|-M_1,\ |\beta|-M_2\ge a^{0.875},\qquad
          \dim F\ge \exp(a^{0.55})H_N^\epsilon(\mu,\nu;c-b).
$$
It suffices that projection onto the site types $(\rho;\tau)$ satisfying
$$
             \rho_i\le\alpha_i\ (i\le h_1),\qquad
             \tau_j\le\beta_j\ (j\le h_2)                              \tag{8}
$$
have rank at least $\dim F/2$.

Indeed [the arbitrary-loss estimate](Cross.md#6-a-version-without-a-bound-on-the-total-loss) supplies a pair in this projection with multiplicity at least $\frac12\exp(-a^{0.54})\dim F$. The low tails lie inside $\sigma,\theta$, proving full containment by (8). In each skew shape the leading rows contribute at most $h_1$ or $h_2$ boxes per column, and the additional low loss after removal contributes at most $h_1+h_2$. Thus the two maximum column heights sum to at most
$$
                   k(1-2a^{-0.006})+3(h_1+h_2)\le m-2J
$$
eventually. After the first $h$ boxes per column are deleted, at most $a^{0.29}$ boxes altogether can remain, by the original removal bound. These are numerical counts per column, independent of the order in which the losses occurred. The two size differences are at least $a^{0.875}$, since the contractions only remove additional boxes. All hypotheses of (1) hold, so (2) gives $T\ge S$ eventually.

This is conditional. Producing $F$ and obtaining (8) are the unresolved steps of this reduction.
