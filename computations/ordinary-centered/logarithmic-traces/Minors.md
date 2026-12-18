# Large first rows and adding a coordinate

Local research draft. We give an ordered comparison that works even when a single row contains a fixed fraction of all the boxes. The method uses positive operators coming from minors. It separates the issue of adding a site from that of taking permutation invariants.

Let $N=ab$, $2b/3\le a\le j<b$, $d=N/j$, $H=\log b$, and let $\lambda\vdash N$ have length at most $j$. Write $m_h=\sum_{i>h}\lambda_i$ and $K_j^*$ for the maximum weight multiplicity in rank $j$. Put $v=v_j(\lambda)$ as in [Comparison](Comparison.md). For a fixed $\delta>0$ and all sufficiently large $b$ we have
\[
 v\ge\delta d^2,\qquad 1\le l\le\lceil H\rceil,\qquad s=l+2
 \quad\Longrightarrow\quad
 \frac{K_{j+1}^*}{K_j^*}\ \ge\
       \left(\frac{c_\delta}{s^4}\right)^s
                  \prod_{h=1}^{l-1}\frac{m_h}{j-h}.                  \tag{1}
\]
Here and below empty products are one. In particular for each fixed $c_0>0$ and each fixed $A>0$, the two conditions
\[
                v\ge c_0 H^{11/2},\qquad
                m_{\lceil H\rceil}\ge b H^5                        \tag{2}
\]
give $K_{j+1}^*/K_j^*\ge b^A$ for sufficiently large $b$. This leaves the conversion to invariants as a separate problem.

## 1. Positive operators on sets of coordinates

Here is a proof of the needed column case of the Capelli identity. For the general shifted Schur framework see [Okounkov and Olshanski, Shifted Schur Functions](https://arxiv.org/abs/q-alg/9605042). Work in the polynomial algebra on variables $X_{iu}$ with $j$ rows and at least $j$ columns, and use its unitary form with multiplication adjoint to differentiation. Set $E_{ij}=\sum_u X_{iu}\partial_{ju}$, using indices here independently of the ambient rank. For an increasing $l$-subset $I=(i_1,\ldots,i_l)$ put
\[
                 C_I=\sum_{|U|=l}\det(X_{I,U})\det(\partial_{I,U}).
\]
It is positive semidefinite and preserves all row weights. In the enveloping algebra of the indicated rows it is the column determinant of
\[
                   (E_{i_p i_q}+(l-q)\delta_{pq})_{p,q\le l},
\]
where the factors are multiplied in order of increasing column. To verify this introduce exterior generators $e_p$, write $A_u=\sum_p e_p X_{i_p u}$, and put $B_q=\sum_u A_u\partial_{i_q u}$. The product of the factors $B_q+(l-q)e_q$ in increasing order equals
\[
       \sum_{u_1,\ldots,u_l} A_{u_1}\cdots A_{u_l}
                         \partial_{i_1u_1}\cdots\partial_{i_lu_l}.
\]
Indeed prepending $B_q$ to the already ordered suffix gives one contraction for each later position. In such a term move the contracted $e_q$ to the front and the initial $A$ to that position. The sign is minus, so the shift cancels their sum. Extracting the coefficient of $e_1\cdots e_l$ proves the claim.

The sum over $I$ commutes with the row group by the invariant pairing of the exterior powers of the row space and its dual. On a highest vector of weight $\lambda$ only diagonal terms in each column determinant act, since the rightmost changed column in any other permutation is a raising operator with diagonal factors to its right. Thus on every copy of the module of type $\lambda$,
\[
              \sum_{|I|=l}C_I=c_l(\lambda)\,\mathrm{Id},
       \qquad c_l(\lambda)=\sum_{i_1<\cdots<i_l}
                         \prod_{p=1}^l(\lambda_{i_p}+l-p).           \tag{3}
\]
Such copies exist by Cauchy decomposition. The same calculation on $I$ alone gives the eigenvalue $\prod_p(\alpha_p+l-p)$ on a local label $\alpha$ of those $l$ coordinates. In particular all these calculations apply on the single irreducible and on a fixed weight therein.

Discarding the shifts in (3) and summing the unshifted products in all orders gives
\[
             \frac{c_l(\lambda)}{\binom jl}\ge
                            \prod_{h=0}^{l-1}\frac{m_h}{j-h}.        \tag{4}
\]
After any $h$ distinct choices the sum of the available parts is at least $m_h$. This proves (4) by successive summation.

## 2. A large pair disjoint from the minor

Use the weight space $Z$ of a most balanced integral weight $\eta$ in rank $j$. For $p\ne q$ let $A_{pq}=(E_{pq}E_{qp}+E_{qp}E_{pq})/2$ on $Z$. These operators lie between zero and $(d+2)^2$ by two-coordinate strings. Their sum over ordered pairs equals
\[
       (j^2-1)v-\sum_i(\eta_i-d)^2
\]
times the identity by the Casimir, as in [Ordered, Section 2](../balanced-flags/Ordered.md). For any $I$ of size $l$, the average over ordered pairs outside $I$ is at least $\delta d^2/2$ for large $b$, by subtracting at most $2lj$ terms. This average commutes with $C_I$. If $P_{pq}$ denotes the spectral projection of $A_{pq}$ onto values at least $\delta d^2/4$, then the average of the $P_{pq}$ outside $I$ is at least $c'_\delta$ times the identity. This follows from $A_{pq}\le(\delta d^2/4)\mathrm{Id}+(d+2)^2 P_{pq}$.

Multiply by $C_I$ and take normalized traces. Averaging over $I$ and using (3), we get a fixed $I$ and disjoint pair $p,q$ with
\[
            \operatorname{tr}_{Z,\mathrm{norm}} C_I P_{pq}
                       \ge c'_\delta\, c_l(\lambda)/\binom jl .     \tag{5}
\]
The projection and the minor commute because the coordinate sets are disjoint. No independence of labels is needed.

## 3. Enlargement on the union

Branch on $I\cup\{p,q\}$ of size $s$, fixing the remaining weights. In a local label $\mu$ the commuting operators in (5) are diagonal after further branching to the two indicated groups and fixing weights. Whenever $P_{pq}$ is nonzero there, the spread $P=\mu_1-\mu_s$ is at least $c''_\delta d$. Indeed the two-coordinate string has spin $J$ with $J(J+1)\ge\delta d^2/4$, and its label has spread $2J\le P$ by interlacing. On that whole $\mu$ the minor is bounded above by $\prod_{i=1}^l(\mu_i+s)$, since $\alpha_i\le\mu_i$ by interlacing.

Enlarge to $s+1$ coordinates with the local total unchanged, using the same most balanced new weight for every $\mu$. The number of possible weights there is at most $\binom{s(d+1)+s}{s}$ with the top rounded up, hence at most $(C d)^s$. By [Enlargement, (2)](Enlargement.md), Weyl dimension and maximality of the balanced weight, the ratio of the new multiplicity to the old local multiplicity on a contributing $\mu$ is at least
\[
       (C d)^{-s}\left(\frac{1+P}{C s^3}\right)^{s-1}
                   \prod_{i=1}^s(1+\mu_i/(s+1-i))
       \ \ge\ \frac1d\left(\frac{c'''_\delta}{s^4}\right)^s
                                                \prod_{i=1}^l(\mu_i+s).
\]
Here the Weyl factors are bounded below by $(\mu_i+s)/s$. The multiplicities with complementary weights persist upon adding the coordinate by the Schur function decomposition on two alphabets. Thus after summing over local labels the trace in (5) is a lower bound for the mean of the product on the right restricted to contributing labels. Balancing all $j+1$ weights only increases the multiplicity. Using (4), the factor $d$ for $h=0$ cancels the displayed denominator. This proves (1).

For (2) take $l=\lceil H\rceil$ in (1) in the large variance case. The log gain is at least $H\log H-O_\delta(H)$ for large $b$. For $v\le d^2/\lceil H\rceil^2$ use [Enlargement](Enlargement.md). Between these two ranges use Section 1 of [Changing-rank](Changing-rank.md) with a sufficiently large fixed subset size $s_0$ in place of 4096. Take $s_0/32>A+4$, then choose $\delta$ small in terms of $s_0$. The same discarded fraction bound is $O(s_0\delta)$ of the mean, and the gain after the selection cost is at least a constant times $d^{s_0/32-1}/\lceil H\rceil^{s_0+1}$. This gives the claimed exponent.

