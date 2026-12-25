# Correcting the equations when the core grows

Companion to [Theorem 1](Proof.md). Continue with $d\to\infty$, $d=O(\log a)$, $J\asymp a$ and $E+dL=o(a)$. Let $F=\mathbb C^d$ with basis $x_1,\ldots,x_d$, and let $y_1,\ldots,y_L$ be the row basis. Use the [free site model](Proof.md#2-reduction-and-the-free-spaces). All restrictions of residual coordinates below set to zero every site supported on at most $d/4$ **core** letters. Empty variables $p$ are evaluated separately.

**Lemma.** For each $n_0$, there are at least $N_{n_0}/2$ target solutions with prescribed row and deficit highest types, auxiliary $\mathbb S_{\delta^1}F$, and common site count $n_0+o(a)$. Their core spread is $o(a)$ and they are independent over the field of the pure empty variables. Here solutions impose all three operator families, leaving core invariants to be taken.

We start with the independent free vectors from [the spread lemma](Spread.md), including one fixed small auxiliary vector. These already live on the target core. The first two operations below use $E$ formal deficit names. The third uses the dimension $L$ of the row alphabet, even when a row letter occurs many times.

## 1. Deficit contractions and replacements

Split the $E$ deficit slots into distinct names $w$, each occurring once. For example take the coefficient of $s_1\cdots s_E$ after replacing a deficit letter $z$ by $\sum s_i z^{(i)}$ in separate copies of $W$, and divide by $E!$. On pure tensors keep the arguments $z$ for multilinear evaluation after the operations. This is an equivariant splitting. The names are ordered, and evaluation back gives the original vector. No row polarization is needed.

Let $t_1,\ldots,t_d$ be core directions. Assign names to the directions cyclically, with counts $e_j\le\lceil E/d\rceil$. For a name $w$ assigned direction $t$, apply
$$
 f\longmapsto R_t f-
       \sum_{v=1}^L [t^{d-1}w\,;\,y_v]\, C_{w^*,y_v^*} f,
                      \qquad R_t=p(t^{d-1}).                      \tag{1}
$$
Contraction on $w$ of a coefficient in the sum gives the Kronecker delta times $R_t$. After contraction of $f$ the name is absent. Hence (1) kills all contractions on that name and remains multilinear. The other contractions $C$ pass through by the odd product rule and anticommutation. The identity tensor on $Y$ makes the sum row equivariant. This uses one new site per name.

Next use [the alternating blocks for deficit replacements](../uniform-pairs/Lift.md#3-deficit-replacements-and-corrected-pairs). We recall the construction because (1) has imposed only $C$. Put $f_0=\lfloor d/32\rfloor$ and take
$$
               m_A=2d\left\lceil E/(2 f_0)\right\rceil=O(E+d)
$$
additional empty sites. In paired blocks of $d$ sites, take $d-1$ columns per block, each with one position at every site. For each of $\ell=\lceil\log_2 d\rceil$ digits of the indices $0,\ldots,d-1$ exchange positions between the blocks at indices with that digit one, using a distinct column pair. Alternately sum the basis in each column, ordered by site index. For each name extend a different unexchanged column by the name and the original slot, alternating on $d+1$ positions. Allow at most $f_0$ extensions per block and give the unchanged placement relative coefficient one. Normalize by dividing by $d!$ per pair.

Replacing a name by any core letter vanishes on its alternation. The contractions on a name still vanish. Indeed in each summand a moved name is on a new site with no rows. For the other names their contractions commute with the substitutions of core letters for moved names. This proves $A=C=0$ without assuming any $B$ equation. Evaluate the names back into $W$, preserving these identities by linearity. The operation is equivariant for the two alphabets and contributes the core determinant character to power $(d-1)m_A/d$.

At the empty evaluation
$$
   p^0(x_i^{d-1})=1,\qquad p^0(\text{mixed monomial})=0,
$$
the unchanged blocks contribute one after normalization. An untouched local column forces a permutation of pure powers. Each digit exchange forces the permutations to agree on the corresponding sets of values, hence they agree everywhere. Their signs multiply to one. If any name moves, mark its new site. In a block there are at most $f_0$ marked sites. The unmarked sites must be distinct pure powers. In all untouched local columns the marked sites therefore use only the complementary set of letters. Allowing the extended and exchanged columns gives support at most $2f_0+\ell\le d/4$ eventually on each marked site. The restriction kills such terms.

## 2. All core contractions at once

Take the ordered product of odd entries
$$
          \Omega=\prod_{v=1}^L\prod_{j=1}^d [t_j^d\,;\,y_v].
$$
Multiply the result of Section 1 on the left by $\Omega$. Now apply all $dL$ contractions $B_{x_i^*,y_v^*}$, in the order $v$ then $i$ so that the first operator applied corresponds to the first factor. The result is killed by every $B$ by anticommutation. The $C$ equations persist for the same reason, and the $A$ equations persist since commuting through $B$ gives only $C$. Both $A,C$ kill $\Omega$. The row character $\det_Y^d$ of $\Omega$ cancels $\det_Y^{-d}$ of the operator product. In the core the operators contribute $\det_F^{-L}$, so they cause no spread cost. Site count has increased by $dL$.

For a test, let $t_j=\sum_i Z_{ij}x_i$ with $Z$ block diagonal on ten nearly equal blocks. Apply the empty evaluation and support restriction above. Every untouched factor of $\Omega$ vanishes. Hence every contraction must hit a distinct such factor. For each row the determinant of their derivatives is
$$
     \det\big(d Z_{ij} R_{t_j}\big)_{i,j}
                     =d^d\det Z \prod_j R_{t_j}.
$$
This is the ordinary determinant by the odd product rule. In particular no contraction acts on the expression of Section 1 in surviving terms. Moved names are excluded by the support test, and every correction in (1) is also excluded since its coefficient uses a single block. The argument is termwise in the product rule, which remains valid even if an exterior monomial vanishes by repetition.

Put $f_j=L+e_j$ and multiply in addition by empty entries
$$
                       \prod_j p(t_j^{d-2}x_j)^{l_j}
$$
with integers $l_j\ge0$ chosen below. The same evaluation now gives the restricted original input times the scalar
$$
           d^{dL}(\det Z)^L\Phi(Z),\qquad
          \Phi(Z)=\prod_j\left(\sum_i Z_{ij}^{d-1}\right)^{f_j}
                                  Z_{jj}^{(d-2)l_j}.               \tag{2}
$$
This is an identity for all block matrices, with the same scalar on all inputs. The construction itself is polynomial for arbitrary directions. In column $j$ the true degree is $L+m_j$ where
$$
                         m_j=(d-1)f_j+(d-2)l_j ,
$$
since $\Omega$ uses degree $dL$ in each column. The final letters of the extra empty entries are separate arguments held at $x_j$ in the test.

## 3. Detecting the scalar with small spread

Put $M=dL+E+d$, $K=\max_j f_j$ and $A_0=8(d+1)(1+K)$. Choose $l_j$ minimally so that $m_j\ge A_0$. Then $A_0\le m_j<A_0+d$, $A_0=O(M)$ and $\sum l_j=O(M)$. The total number of sites is
$$
                    n'=n_0+E+m_A+dL+\sum_j l_j=n_0+o(a).
$$

First consider $\Phi$ alone in the dual of the tensor product of column symmetric powers of degrees $m_j$ in their respective blocks. The [column norm argument](../uniform-pairs/Lift.md#6-bounding-the-core-types) gives
$$
                      \left\|\Phi-\prod_j Z_{jj}^{m_j}\right\|=o(1).
$$
Indeed a term choosing $k\ge1$ off-diagonal powers in column $j$ has norm at most $\binom{m_j}{(d-1)k}^{-1/2}\le(k/(8 f_j))^{(d-1)k/2}$ in the tensor metric. Counting $\binom{f_j}k d^k$ possibilities bounds the contribution by $d^{-4k}$ eventually, uniformly in $f_j$. Sum by the triangle inequality over the columns.

The diagonal functional is dual to the unit vector $\bigotimes_j x_j^{m_j}$. Its expectation for the sum of the block Casimirs is
$$
         \sum_{\text{blocks of size }s}\left(
          \sum_{j\text{ in block}}(m_j-\bar m_{\rm block})^2
                        +(s-1)\sum_{j\text{ in block}} m_j\right)
                               =O(d^3+d^2 M).
$$
This follows by applying the diagonal and off-diagonal units to the pure powers. Project in every block to spread at most $C(M+d^3)$. The Casimir lower bound in [the trace estimate](Spread.md#1-a-trace-estimate-with-a-restriction) shows that the squared norm retained is at least $3/4$ for an absolute $C$ large enough. Thus $\Phi$ has nonzero component dual to such block types. Their largest parts are $O(M+d^3)$ since their means are $O(M)$.

Now restore $(\det Z)^L$. Multiplication in the polynomial ring of block matrices is injective and shifts the dual types by one determinant character to power $-L$ per block for the action on functions. Thus (2) is detected on column tensors of degrees $m_j+L$ whose block types on the input side have **all parts increased by $L$**. They still have largest parts $O(M+d^3)$. There is no need for a norm estimate after multiplication by the determinant.

Polarize the construction in all directions. Equation (2) on the indicated block subspaces persists as a linear-map identity. Take a common tensor detecting its scalar in the preceding block types. Under inclusion into the full column tensor product, the core span has largest parts $O(M+d^3)$: by Littlewood–Richardson a type restricting to the chosen block types has first part bounded by the sum of their ten first parts. The separate final letters cost degree $\sum l_j=O(M)$. All other inserted tensors apart from directions and final letters are determinant twists or core invariant operations. The original inputs including the auxiliary have spread $o(a)$, and polarization gives a core equivariant map with those twists. The image therefore has spread $o(a)$.

The restricted outputs at this common column tensor are the original independent restricted inputs times the same nonzero scalar. Thus some coefficient minor over the polynomial ring in $p$ is nonzero, proving the field independence and the lemma. $\square$
