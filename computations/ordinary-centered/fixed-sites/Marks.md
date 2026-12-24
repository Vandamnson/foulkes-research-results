# Longer cycles with a variable number of labels

Supporting proof for [the fixed-site comparison](Sites.md), 23 December 2026. Research draft pending independent review. We use the recurrence of [the cycle calculation](../cycle-sums/Cycles.md#4-the-recurrence-at-a-distinguished-letter) and its [two-color version](../moving-center/Center.md#4-two-sets-of-labels). Here the ratio of the number of labels to the scale may diverge. We keep track of moving positions and separate collisions which create a fixed point.

## 1. A bound from diagonal hooks

Write $f^\lambda$ for the dimension of the Specht representation $[\lambda]$, and $F_\lambda=f^\lambda/|\lambda|!$. Let $b(\lambda)=\max(\lambda_1,\ell(\lambda))$, zero at the empty shape.

**Lemma 1.** For $\lambda\vdash t>0$ and a permutation $\pi$ with no fixed point,
$$
        \frac{|\chi^\lambda(\pi)|}{f^\lambda}
             \le (C b(\lambda)/t)^{t/2}                                      \tag{1}
$$
for an absolute constant $C$.

**Proof.** Let $(a_i\mid c_i)_{i=1}^k$ be the Frobenius coordinates, put $n_i=a_i+c_i+1$, and set
$$
             E(n)=t\log t-\sum_i n_i\log n_i
$$
with $0\log0=0$. The diagonal hooks partition the diagram. Each box in the $i$th one has hook length at most $n_i$. Thus the hook formula gives $f^\lambda\ge\exp(E(n)-t)$.

Expand the Giambelli determinant. A term for a permutation $\omega$ of the $k$ columns has hook sizes $m_i=a_i+1+c_{\omega(i)}$. Its character is induced from the product of the corresponding hook representations. The character at $\pi$ sums over assignments of its distinguishable cycles to the $k$ bins of sizes $m_i$. Each assignment contributes absolute value at most $2^t$ by the hook dimension formula. For nonnegative $x_i=\sqrt{m_i/t}$ and a cycle of length $l\ge2$ one has $\sum_i x_i^l\le1$. Multiplying these bounds over cycles shows that the number of assignments is at most $\prod_i x_i^{-m_i}=\exp(E(m)/2)$. Splitting the $n_i$ into $a_i+1,c_i$ raises $E$ by at most $t\log2$ by binary entropy. Recombination in any order cannot increase it. Hence $E(m)\le E(n)+t\log2$.

Finally $k^2\le t$, so $\log(k!)\le t$. Dividing the determinant bound by the dimension gives $\exp(O(t)-E(n)/2)$. Use $n_i\le 2b(\lambda)$ to get (1). $\square$

The same proof gives the bound $(C b(\lambda)/t)^{t(1-1/l)}$ if all cycles have length at least $l\ge2$, on using $x_i=(m_i/t)^{1/l}$. Only (1) is needed here.

## 2. An analytic estimate with two sets of labels

Let $N\to\infty$, let $u\ge1$ grow at most as a fixed power of $\log N$, and take shapes $\gamma,\eta$ of total size $D$ such that
$$
            D\le u N,\qquad b_*=\max(b(\gamma),b(\eta))=o(N/u^2).             \tag{2}
$$
One or both shapes may be empty. Use two alphabets $P,R$ with power sums $p_l,q_l$. Put
$$
 \mathcal P_{\gamma,\eta}(G)=
 \frac{[s_\gamma(P)s_\eta(R)]\,e^{p_1+q_1}G}{F_\gamma F_\eta},\qquad
 B=\sum_{\rho,\xi} N^{1-b} c_{\rho,\xi} p_\rho q_\xi,\qquad b=|\rho|+|\xi|.
$$
The sum in $B$ uses $b>0$, with shapes of cycle lengths having all parts at least two, and
$\sum_{|\rho|+|\xi|=b}|c_{\rho,\xi}|\le C^b$ at every degree. In addition allow the three monomials $p_1,q_1,p_1q_1$ with their respective $c_{\rho,\xi}$ bounded by $C/\sqrt N$. The constant $C$ may be any fixed number.

**Lemma 2.** Uniformly over these complex coefficients and all subshapes, $Z_{\gamma,\eta}=\mathcal P_{\gamma,\eta}(e^B)$ is nonzero. For deletion of one box in either shape, denoted by a minus sign,
$$
       Z_{\gamma,\eta}/Z_-=1+o(1/u),\qquad
                       \log Z_{\gamma,\eta}=o(D/u).                           \tag{3}
$$
The logarithm is analytic continued from zero coefficients and vanishes for empty shapes. For the ratio with an insertion one has
$$
 \left|\frac{\mathcal P_{\gamma,\eta}(e^B p_\rho q_\xi)}
                    {Z_{\gamma,\eta}}\right|
           \le (8uN)^b \tau^{v},\qquad v=\text{number of moving letters},     \tag{4}
$$
where $\tau=\theta/(8u)$ for any sufficiently small fixed $\theta>0$ and all sufficiently large $N$. In (4) arbitrary parts of size one are allowed, and a cycle of length $j\ge2$ contributes $j$ to $v$.

### 2.1. The expansion

Use a unitary representation $[\gamma]\otimes[\eta]$ of the product of the two symmetric groups. A subset $A$ of the labels inherits both colors. On each subset use the central element $Z_A$ obtained by summing over disjoint unordered blocks, leaving unused letters fixed. On a prescribed block of $b$ labels with color counts $|\rho|,|\xi|$ use the sum, over cycle types of the right sizes, of
$$
       N^{1-b} c_{\rho,\xi}\,|\rho|!\,|\xi|!\,
                           \operatorname{Av}(\rho)\operatorname{Av}(\xi),
$$
where each average is uniform over its class in that color. The two linear terms from the base exponential are represented by unused letters. By distributing the labels in the exponential and using the Frobenius character formula, the scalar on the entire set is precisely $Z_{\gamma,\eta}$. On subsets it is the corresponding scalar on each branch of the restriction. All constituent shapes are subshapes.

Let $\pi$ be a color-preserving permutation on $j$ ordinary named positions and possibly one additional distinguished label $i$ of fixed color outside $A$. Write $v(\pi)$ for the number of moving positions, including $i$ if moved. For injections $\phi$ of the ordinary positions into $A$ preserving colors define
$$
        M_\pi(A)=\sum_\phi \pi_\phi
                           Z_{A\setminus\operatorname{im}\phi} Z_A^{-1}.
$$
For closed patterns this is the insertion in (4), as seen by summing the injections first and taking normalized trace. We show for all patterns
$$
           \|M_\pi(A)\|\le (UN)^j \tau^{v(\pi)},\qquad U=8u .                  \tag{5}
$$

### 2.2. A maximum argument

Assume up to a given subset size that the elements are invertible and the inverse ratios for single deletions have norm at most two. Let $K$ be the maximum of one and the left side of (5) divided by its bound over all these subsets and patterns. Remove an ordinary singleton by first fixing its label and restoring the deleted ratio on the right. For a closed nonempty pattern first fix an ordinary position and make it distinguished on the smaller set, again restoring that ratio. Both operations preserve $v$ and cost at most $(2u/U)K$ in the normalization. A fixed distinguished letter may simply be omitted. Hence a maximum above one must have a moving distinguished letter and no other fixed letters.

For $j\ge\alpha N$ with small fixed $\alpha>0$, condition on the image sets and the labels used by the distinguished cycle. The resulting permutation average is the product of class averages on at most three disjoint sets, the distinguished cycle and the two remaining colors. A uniform cycle through the fixed label is the uniform full cycle on that set. The factors $Z_{A\setminus\operatorname{im}\phi} Z_A^{-1}$ depend only on the image sets and have norm at most $2^j$. Apply (1) to **all** nonempty classes, of lengths in letters $t_1,\ldots,t_m$ totaling $j+1$. Their product has norm at most
$$
        \prod_{i=1}^m(C b_*/t_i)^{t_i/2}
                 \le (3C b_* /(j+1))^{(j+1)/2}
$$
by entropy. This applies on restriction even if a set is small. Since there are at most $(u N)^j$ injections, the normalized result is less than one by (2) for any fixed $\theta,\alpha$.

For $1\le j<\alpha N$, let $x$ precede $i$ in its cycle and write $\pi=(i\,x)\pi^-$ where $\pi^-$ omits $x$. With $J_i$ the sum of transpositions $(i\,b)$ over labels in $A$ of the color of $i$, use
$$
 \begin{aligned}
 J_i M_{\pi^-}(A)={}& M_\pi(A)
       +\sum_b M_{(i\,b)\pi^-}(A)\\
       &+\sum_{\rho,\xi}N^{1-h} c_{\rho,\xi}
                         \sum_l l\, M_{\pi(l,\rho,\xi)}(A),\qquad h=|\rho|+|\xi|.
 \end{aligned}                                                               \tag{6}
$$
In the first sum $b$ runs over ordinary positions in $\pi^-$ of the correct color. In the second, $l$ runs with multiplicity over the cycles of that color in the block. The pattern splices the selected cycle into the distinguished cycle of $\pi^-$ and adds all other cycles as separate cycles. This follows by letting the transposition hit an unused letter, a named position or a block on the complement, respectively. For the last possibility name the struck letter first on its side. If that side has size $k$, its factorial cancels all but $k$ after summing the other orders. The selected cycle has probability $l/k$ and the opposite factorial cancels exactly. This proves (6) with the indicated order of the operators.

The [Jucys–Murphy content formula](../cycle-sums/Cycles.md#3-a-sum-of-permutations-with-no-marked-fixed-points) bounds $\|J_i\|\le b_*$ after putting $i$ last among these labels. The left side of (6) thus costs at most $b_*K/(UN\tau^2)=o(K)$. In the collision sum, if $i$ is fixed in $\pi^-$, hitting any ordinary position moves $i$ and loses just one moving position relative to $\pi$. Otherwise only a predecessor or successor of $i$ can create a fixed point when the transposition acts. There are at most two such collisions and they lose at most three moving positions relative to $\pi$. Thus all collisions cost at most
$$
                  K\left(\frac{\alpha}{U\tau}+\frac{2}{UN\tau^3}\right).
$$
For a block with no fixed points the number of ordinary positions and the number of moving positions both increase by $h-1$ relative to $\pi$. Hence these terms cost at most
$$
                     K\sum_{h\ge2} h C^h (U\tau)^{h-1}.
$$
The three additional monomials cost $O(K(1+U)/\sqrt N)$, since the struck singleton moves in the new distinguished cycle. Choose $\theta$ small then $\alpha$ small. Together the bounds are strictly less than $K$, a contradiction. This proves (5).

### 2.3. Closing the induction

Insert a new label $i$ into $A$. In $Z_{A\cup\{i\}}Z_A^{-1}$ the unused case gives one. For a block containing it the coefficient is again $N^{1-h}l c_{\rho,\xi}$, with the selected cycle using $i$ and $l-1$ ordinary positions. Thus (5) bounds the norm of the difference from one by
$$
             \sum_{h\ge2}h C^h U^{h-1}\tau^h+O((1+U)/\sqrt N)
                             =O_C(\theta^2/U)+o(1/u).
$$
This is less than $1/2$, proving the next inverse bound. Start on the empty set. The ratios act by the corresponding scalar quotients on branching edges. Since $\theta$ can be taken arbitrarily small, summing their logs near one proves (3). All estimates are uniform on the indicated coefficient domains. This proves Lemma 2. $\square$

### 2.4. Consequences used in the comparison

If an array of ordinary coefficients changes by at most $\delta C^b$ in total at each degree $b$, with $\delta=O(1)$, the log in (3) changes by $o(\delta D/u)$. Interpolate along the change on a disk of radius at least $2+c/\delta$ and use Cauchy's estimate, with a larger fixed coefficient bound. For changes of the three additional coefficients the same argument uses their bounds after multiplication by $\sqrt N$. In particular the estimates hold for derivatives of analytic arrays on smaller fixed neighborhoods.

For any series in the power sums inserted after scaling the alphabets by $1/L$, with $L\asymp N$, (4) permits the absolute coefficient norm with weights $C_1 u$ on $p_1,q_1$ and $\epsilon^j$ on $p_j,q_j$ for $j\ge2$, with any small fixed $\epsilon>0$ and sufficiently large fixed $C_1$. Indeed a monomial scales by $L^{-b}$. Terms beyond the two prescribed degrees vanish. This applies also at complex $L$ of comparable modulus.
