# A bound above the last threshold in selected determinant products

Research draft of 29 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending, including for the earlier inputs.

## 1. Statement

Use the [ordinary adjacent setting](../threefold-threshold/Proof.md#1-statement). In a sequence of failures with $b=a+1$ and $a\to\infty$, let $F$ be any nonzero letter highest vector witnessing the failure of injectivity of the averaged transfer
$$
                  M=\operatorname{Av}_{a+1}\prod_{i=1}^a E_{ui},
                  \qquad E_{ij}=z_i\cdot\partial_{z_j}.
$$
Specifically, $F$ has the failing type $\lambda$ in the space of polynomials symmetric in $a$ vector slots of degree $b$ each with $a$ letter coordinates, and $MF=0$. The ordinary failure is the strict inequality $[s_\lambda]h_a[h_b]>[s_\lambda]h_b[h_a]$.

Fix $r\ge2$. Use signed determinant differentials $[I]$ on the first $a-r$ letter coordinates and the slots outside the ordered $r$-set $I$. The determinant uses increasing column order and the sign lists $I$ first. No projection is made. Let $\mathcal D$ denote the products nonzero on $F$ infinitely often up to relabeling. At order $k$ each $d_i$ counts the occurrences of $i$ in the $k$ omitted sets. Put $N_i=\#\{v:d_v\ge i\}$, so $\sum_{i\ge1}N_i=rk$.

Fix a positive integer $R$ and positive rationals
$$
       1>\theta_1>\cdots>\theta_R>0,\qquad
       b_i>0,\quad a_i>0,\qquad \sum_{i=1}^R a_i<\min_i b_i .
$$
Here $b_i$ are weights unrelated to $b=a+1$. At each order, set $K_i=\lceil\theta_i k\rceil$ and maximize
$$
              P=\sum_{i=1}^R
                \bigl(b_i\min(N_i,K_i)-a_i(N_i-k+1)_+\bigr) .          \tag{1}
$$
Call a level $i$ unsaturated if $N_i<K_i$.

**Theorem 1.** First maximize (1) over **all** members of $\mathcal D$ at each order. Among the resulting maximizers having at least one unsaturated level, $N_{R+1}$ is bounded independently of $k$.

In particular we may take $R=r+1$ and $\theta_R>r/(r+1)$. Then every large-order maximizer has an unsaturated level by the total degree, and $N_{r+2}$ is bounded on all of them.

The preceding [triple-occurrence theorem](../threefold-threshold/Proof.md#1-statement) gives another choice. If $\mathcal D$ has unbounded orders, let $m$ be the largest integer for which $N_m\ge k$ occurs at arbitrarily large orders. Then $3\le m\le r$ and
$$
                        N_{m+1}\le (1-c)k+O(1)
$$
for some $c>0$ by the [finite template argument](../threefold-threshold/Proof.md#11-preparations) at threshold $m+1$. Taking $R=m+1$ and $\theta_R>1-c$ bounds $N_{m+2}$ on all maximizers. One can arrange linearly many positions of exact degree $m$ on these maximizers at the orders admitting $N_m\ge k$. Indeed take $b_i=1$ for $i\le m$ and $b_{m+1}$ and all $a_i$ so small that $b_{m+1}+r\sum a_i<c/4$. Compared with a profile having $N_m\ge k$, the total shortfall at the first $m$ caps is then at most $ck/4+O(1)$. Choosing $\theta_{m+1}>1-c/4$ then gives $N_m-N_{m+1}\ge ck/2-O(1)$, with $c$ decreased if necessary.

The bound does not say that $N_R$ is bounded or that every surviving product has bounded $N_{R+1}$. It leaves the ordinary conjecture open. The key problem in the proof is an unmarked donor becoming the receiver, with no exponent at the new slot. A local count inside a small group of determinants excludes that contribution.

## 2. Choice within the maximizing profiles

Suppose the result fails. We work only with orders where the required profiles exist. The family admits [simultaneous splitting](../simultaneous-splitting/Proof.md#6-omission-products) and [semilinear degree profiles](../surviving-profiles/Proof.md#1-three-profile-results).

By semilinearity the maximum $N_{R+1}$ over the specified profiles grows as $\rho k+O(1)$ for some $\rho>0$ on an arithmetic progression of orders. After maximizing (1) restrict to its maximizers with at least one unsaturated level. This restriction is semilinear. Within the restriction maximize
$$
                             Q=\sum_{i=1}^D w_i N_i                   \tag{2}
$$
with $w_{R+1}=1$ and all other weights positive of total less than $\rho/(2r)$. By the [weighted extension theorem](../surviving-profiles/Proof.md#44-a-consequence-for-replacing-one-large-degree) we can choose a fixed $D>R+1$ and such weights making $N_D$ bounded on these new maximizers. First take the indicated weights through $R+1$ with the other weights of sum less than $\rho/(4r)$ and extend by weights of sum less than $\rho/(4r)$. As $N_i\le rk$, all the selected profiles still have $N_{R+1}\ge\rho k/2-O(1)$. Finally minimize $W=\sum_v d_v^2$ in the remaining ties.

Pass to a subsequence. Exactly $p$ degrees tend to infinity and the remaining degrees are bounded by a fixed constant, since only boundedly many reach $D$. Call the $p$ positions centers. Fix a degree $t\ge R+1$ whose multiplicity tends to infinity, possible by the lower bound for $N_{R+1}$. Write $j+1$ for the first unsaturated level, fixed on this subsequence. Then $0\le j<R$.

Choose a set $A$ of the $k-1$ highest degrees, padding with zeros as necessary. There are linearly many positions of degree $j$ in $A$. For $j=0$ this follows from $N_1<K_1$, and otherwise from $N_j\ge K_j$, $N_{j+1}<K_{j+1}$ and the separation of the caps. Every position of degree greater than $j$ is in $A$. These statements use only the chosen subsequence, and all constants are fixed before the passage back to the original failures.

## 3. Grouping the selected factors

By the [bounded-degree decomposition with centers](../surviving-profiles/Proof.md#31-bounded-degrees-outside-fixed-positions), replace the chosen monomial by a surviving one of the **same multidegree**, factored into pieces of bounded order on disjoint labels apart from the centers. Indeed one keeps the centers as vectors and takes the other labels as symmetric tensor inputs. Finite generation on fixed short lists followed by multilinearization gives the pieces, and expansion in brackets has at least one surviving term. Include positions of degree zero in $A$ as separate pieces of order zero. Give each piece the integer
$$
           \text{order of the piece}-
                \#\{\text{noncenter positions of } A\text{ in the piece}\}.
$$
These integers are bounded in absolute value and sum to $p+1$.

Find $t$ disjoint groups of pieces, each of bounded total size, each containing a degree-$t$ label and each with sum at most zero. Indeed the number of pieces containing degree-$t$ labels tends to infinity. If at least $t$ of them already have a nonpositive value, use those pieces. Otherwise arbitrarily many have positive values, forcing unboundedly many negative pieces by the fixed sum. Use $t$ positive candidates and add sufficiently many negative pieces separately to each. All size bounds here are independent of the order.

Choose one degree-$t$ position in each group as a special donor. Mark every position of $A$ except the centers and these $t$ donors. Then
$$
           h=p+t+1,\qquad \#\{\text{marks}\}=k-h .
$$
All marked positions are main positions, with protected degree $j$. Use the special donors and the new slot $u$ as the auxiliary argument. Other unmarked positive positions, including the centers, are ordinary, split into individual vector occurrences before identification. Denote the resulting old product by $G$, with the splitting understood when discussing tensor inputs. Each of the selected groups of order $k_0$ has at least $k_0-1$ actual marks. Their occurrences are now disjoint even at centers.

### 3.1. A vanishing condition on the old polynomial

Let $U$ have dimension $r$ and regard $G$ as a multilinear form on inputs $\operatorname{Sym}^{d_i}U$ at the positive positions after splitting, using scalar inputs for marked zeros. For each special donor $w$ and each nonzero $v\in U$ impose the following test.

* The input at $w$ is $v^t$.
* Every marked input of degree $d$ lies in $v\operatorname{Sym}^{d-1} U$, except at most $t-2$ arbitrary marked inputs. Use the zero subspace at degree zero.
* All other inputs are arbitrary.

Then $G$ vanishes. In the group chosen for $w$, after polarizing the powers, each term contains at least
$$
                   t+(k_0-1)-(t-2)=k_0+1
$$
copies of $v$. One of the $k_0$ determinants has two copies, unless the term already vanishes by a zero scalar. This proves the test, including for tensor inputs by linearity. We will use the test uniformly over all main entries, without needing to retain the grouping in the coefficient spaces.

## 4. Receiver comparison

Use the [output rule](../bounded-pieri/Proof.md#7-three-disjoint-sets) with an extra row above the old $r$ rows of the formal brackets. Assign output degrees $d_i$ plus the mark on old positions and $h$ on $u$. At a receiver $w$ extract the full extra-row exponent, with exponents zero or one elsewhere and total $k$. When $w\ne u$ let $\epsilon$ be the exponent at $u$ and $e$ the original degree at $w$. The replacement $u$ has old degree $h-\epsilon\ge t$. The target has full $u$ and precisely the designated marks. The old coefficients act on $F$ before the transfers, so we need only keep patterns whose multidegrees occur in $\mathcal D$. Nonmembers vanish eventually over each fixed finite set of choices, including after any relabeling.

Exclude the receiver from all change counts. At old degree $i$ write $m_i$ for missed marks and $x_i$ for new marks outside $A$. Put $y_i={\bf1}_{e<i}$ at $w\ne u$ and $y_i=0$ at $u$. Use $v_0,c_0$ for the numbers of newly marked special donors and centers respectively. The latter changes leave degrees at least $R$. Hence for $1\le i\le R$,
$$
       N_i'=N_i+m_{i-1}+y_i-x_i ,
       \qquad
       m:=\sum_{l\ge0}m_l=\sum_{l\ge1}x_l+v_0+c_0+
       \begin{cases}
          0&w=u,\\
          e-h+\epsilon&w\ne u .
       \end{cases}                                                    \tag{3}
$$
The sum over $x_l$ already stops at $j$.

Whenever $x_i>0$, at least one degree-$i$ donor lies outside $A$, so $N_i\ge k$, $m_{i-1}=0$ and $x_i\le N_i-k+1$. Thus the cap stays attained for large $k$ and the change of the penalty term in (1) contributes $a_i(x_i-y_i)$. Whenever $m_{i-1}>0$, all positions at degree at least $i$ are in $A$ and $N_i+m_{i-1}\le k-1$. Thus no clipped count can drop, and in every case the penalty contribution is at least $a_i(x_i-y_i)$.

A protected miss $m_j>0$ or a receiver of old degree at most $j$ earns at least $b_{j+1}$ at the first unsaturated level, since $x_{j+1}=0$. This exceeds all possible losses. Both cases are impossible. This proves in particular that the same level stays unsaturated. For all remaining receivers $y_i=0$ through $j+1$.

A potential loss at any higher level would require $y_i=1$ there, so $w\ne u$ and $e<R$. The comparison with the primary maximum gives
$$
                       \sum_i a_i x_i\le\sum_i a_i
$$
and hence only boundedly many changes outside $A$. By (3) all misses are bounded in this situation. But $N_i\le N_{j+1}<K_{j+1}$ is below $k$ by a linear margin, so no such loss occurs. Consequently
$$
                    x_i=0\text{ for all }i,\qquad m_j=0,\qquad P'=P . \tag{4}
$$
These comparisons tie the first choice and preserve the restriction in Section 2. Thus (2) and then the choice of $W$ apply.

A center receiving with degree $e\to\infty$ forces $e+O(1)$ missed marks by (3). All but boundedly many have original degree below $D$ and each of these contributes a fixed positive gain to (2). The changes at the receiver and at at most $t+p$ unmarked positions have bounded total cost in (2). This excludes a receiving center. At $w=u$ with $v_0=0$, marking any center cannot lower (2) since the loss there is above $D$. If (2) ties, $W$ strictly decreases since only boundedly many bounded degrees increase. Therefore the target is then unchanged. At all remaining receivers there are only boundedly many changes by (3).

## 5. The coefficient prescriptions

We justify a single output polynomial giving $G$ at the target and zero for every other remaining pattern. Use the [simultaneous coefficient construction](../threefold-threshold/Proof.md#6-simultaneous-coefficients) with main degrees fixed and bounded, protected degree $j$, and ordinary vector inputs obtained by splitting. With $D'=\mathbb Cz\oplus U$ the auxiliary input is
$$
       \left(\operatorname{Sym}^h D'\otimes
              (\operatorname{Sym}^t D')^{\otimes t}\right)
                            \otimes\det_{D'}^{-h}.
$$
At the target we require all $h$ letters at $u$ on $z$ and no $z$ letters on the special donors. The integer $j$ can be any fixed nonnegative degree here. At a minimum with a nonzero protected entry, the infinitesimal maps out of a common line act injectively on that entry since they multiply its residual form by a linear factor. This is the only degree requirement in [choosing the normal complement](../ternary-degree-growth/Proof.md#22-the-choice-of-a-normal-complement) for normal misses off $j$. In particular we require no correction at a protected miss.

The main receiver of degree $e\ge2$ gives a normal direction of weight $e$ and each main miss a normal direction of weight $-1$. Positive ordinary directions have weight one and can require tangent corrections. A full degree-one main receiver is treated as an additional weight-one direction. By (4) all ordinary changes are marks on centers, hence at most $p$ positive ordinary directions.

### 5.1. The required zeros

Use the normal polynomial at a good minimum, a sum over common lines with projection of the auxiliary input onto the target prescription transported to each such line. First consider directions in the normal complement. Throughout, include all operations obtained by deleting sublists of directions of total weight zero, leaving the auxiliary exponents unchanged.

1. At full $u$, any remaining change has $v_0>0$. Only the original line can supply the full power at $u$, and there the positive exponent on a special donor is wrong.
2. At $\epsilon=1$ the exponent at $u$ is mixed. This automatically excludes all common lines, including for a special receiver.
3. At $\epsilon=0$ with a marked receiver of degree $e\ge2$, we have $m\le e-1$ by (3)–(4) and $h=p+t+1$. The full receiver persists through all allowed deletions. It has weight minus one on every other common line, and the original line is excluded by $u$. If a marked receiver has degree one, then $j=0$ by (4). There is a nonzero degree-zero main entry at a good minimum, so the only common line is the original one.
4. At $\epsilon=0$ with an unmarked special receiver $w$, (3) gives
$$
                  m=t-h+v_0+c_0\le t-2                             \tag{5}
$$
since $v_0\le t-1$. The original line is excluded by $u$. On another common line $\mathbb C v\subset U$, the unchanged main entries at the formal base have one $z$ letter. Projection to weight zero on $\mathbb C v$ keeps one $v$ letter and still leaves this $z$ letter. Transporting by the corrected interchange of the two lines and removing the marking letter gives old main inputs divisible by $v$. The special receiver input $z^t$ gives $v^t$. At most $t-2$ main positions can fail the divisibility test by (5), including after deletions. Section 3.1 therefore kills this contribution as well. A projection giving zero is harmless.

Here the formal base means the minimum plus a formal variable in the weight-zero normal subspace for scaling $z$, so it remains in the fixed list space. In the fourth case the main entries need only be projected to one letter on the other line. They need not already have that letter at the formal base.

### 5.2. Several positive directions

For clarity we give the induction justifying the tangent corrections at the formal base. As in the [normal lifting argument](../receiver-jets/Proof.md#4-a-polynomial-on-the-normal-space), the equivariant normal polynomial has equivariant polynomial lifts matching it to arbitrarily high order on the normal space. We use infinitesimal equivariance at a point, then keep the linear map used there fixed while differentiating the identity in the other argument directions.

For the local calculation allow the potentially nonnormal positive directions to vary in the whole weight-one space of the lists, and allow also extra normal directions of weights at least two. This enlargement is used only in the local induction. In case 4 count any extra direction that could change a main input against the $t-2$ exceptions **only if it could contribute on the other line**. We explain this point separately below.

Resolve a weight-one argument into normal and tangent parts. The tangent has the form $T$ applied to the base with $T:U\to\mathbb Cz$ killing $z$, by the weight decomposition of the Lie algebra. The decomposition is available over formal series by an invertible minor at the minimum. For the tangent identity the other weight-one arguments may be kept arbitrary. Acting on one of them or on a higher-weight argument gives a direction of weight at least two, hence normal. It kills a distinguished full receiver. Acting on the input can only raise exponents, by one in total. Acting on a missed main direction gives a weight-zero base derivative of the operation with that pair of directions removed. That lower operation vanishes to arbitrarily high order along the fixed space by induction. This follows first on the weight-zero normal slice and then along the fixed space by the centralizer action, since the direction spaces and input conditions in the induction are stable under the centralizer. Thus no derivative of a varying choice of normal projection is needed.

For cases 1–3 this proves the induction on the number of weight-one arguments. At full $u$ the wrong positive special exponent persists. At mixed $u$ it remains mixed since the exponent can rise at most to $1+p+1<h$, counting even a possible degree-one receiver. At zero exponent it cannot reach $h$, and either the distinguished full receiver remains or the common line is unique. All these vanishings include operations after the allowed deletions.

In case 4 the full special input is killed by $T$ and is unchanged in every nonzero term. If the exponent at $u$ becomes positive it stays mixed, since there are only $p$ positive arguments available. Otherwise consider transport from $\mathbb C v$ again. A main component of positive weight contains **at least two** $z$ letters before transport. When it survives the projection it therefore still supplies a factor $v$ in the old input. This also holds for all extra higher-weight arguments produced in the induction. Only the original negative directions can use an exception. For a polynomial on fixed short lists this last assertion is the derivative version of the test in Section 3.1, as specified next. Thus the induction applies in the fourth case too.

### 5.3. Uniformity for restricted target polynomials

On the fixed lists of the coefficient argument require of the desired old functions the following condition for every nonzero $v\in U$ and each special donor $w$. At $w=v^t$, on the subspace of main entries divisible by $v$, all derivatives of orders zero through $t-2$ in arbitrary main directions vanish, with the other inputs arbitrary. This implies the same vanishings after differentiating along the divisibility subspace or in the ordinary variables. These are exactly the conditions used in case 4 at the old transported input. For multilinear polynomials the condition is the test of Section 3.1.

This subspace is a graded submodule over the smaller invariant ring on the fixed lists, by the product rule including all lower derivatives. It is closed under list mixing within each type and restriction, and is finite as a submodule of the finite coefficient module. The other features of the [product-rule argument](../ternary-bound/Proof.md#33-the-module-action) are unchanged. All zero-weight deletions have been included. A zero with full $u$ retains a wrong special exponent and all other zeros have exponent at $u$ different from $h$. Thus the desired data supported at the target still form a submodule for the product-rule action. The local approximation just proved kills their obstruction at each good point by the same filtration comparison, Rees argument and Krull intersection. A fixed power of the bad-image ideal consequently kills their obstruction everywhere.

The only bad condition is the zero protected list. By the [uniformity proof](../ternary-degree-growth/Proof.md#24-uniformity), the invariant restriction is finite and the requisite bad-ideal powers can be supplied by sufficiently high protected degree. To see why the extra condition persists, use homogeneous generators of the restricted target submodule over the smaller invariant ring. Products expressing high protected degree must have arbitrarily many factors of positive protected degree from a fixed finite homogeneous generating set of that ring. Such factors vanish on the bad locus. Pulling them out leaves the target in the restricted submodule. The same short-list reduction and multilinearization work since all the conditions are stable under mixing, and the number and degrees of the special positions are fixed. This gives the claimed output polynomial after passing to column powers and identifying the split ordinary positions. In particular a mark at a center is a sum over the corresponding single ordinary changes.

## 6. Conclusion

Choose a sufficiently large fixed order from this sequence. By the common signs at the target in the output rule, the identity left from $MF=0$ is
$$
                \prod_{i\ {\rm unmarked}} E_{ui}\,g=0,\qquad g=GF .
$$
For arbitrarily large original indices $g\ne0$, whereas the fixed finite exclusions hold eventually. Put $D_0=b-k$. The slot degrees of $g$ are $D_0+d_i$. Use the $a-(k-1)=D_0$ donors outside $A$ first. Their degrees are at least $D_0$, so each step is strict. Then use the $t$ special donors of degree $D_0+t$, all strict. Finally use the $p$ centers, strict since their test degrees $d_i$ exceed $t+p$, giving slot degrees $D_0+d_i>D_0+t+p$ on $g$. Each strict step is injective by factorial adjunction and the transfer commutator. This contradicts the identity and proves Theorem 1. $\square$
