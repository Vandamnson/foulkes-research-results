# A polynomial bound from bounded matching in rank two

Research draft of 30 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification are pending. Work over $\mathbb C$.

## 1. The conditional bound

Let $a\ge3$, $b=a+g$, $g\ge3$, and $G=g+1$. For $\lambda\vdash ab$ of length at most $a$, append zeros to reach $a$ parts. Consider
$$
 \mathcal M=\operatorname{Av}_b\prod_{\alpha=1}^g\prod_{j=1}^a
   (X_{u_\alpha}\cdot\partial_{X_j}),
 \qquad
 \operatorname{Sym}^a(\operatorname{Sym}^b V)
     \longrightarrow\operatorname{Sym}^b(\operatorname{Sym}^a V).
$$
Let $F$ be a nonzero letter highest vector of type $\lambda$ in its kernel. Set $n=a-2$. The bracket $[ij]$ is the determinant differential on the first $n$ letter coordinates in all old slots other than $i,j$ in increasing order, signed by listing $i,j$ first and the complement second. A loopless multigraph on old labels denotes the product of its edge brackets, oriented arbitrarily. Call it viable when the product acts nontrivially on $F$. Viability is unchanged by relabeling and is preserved by deleting edges. We use the binary bracket identities by exterior duality.

**Theorem 1.** Fix $m\ge1$. If every viable graph has matching number at most $m$, then
$$
              \lambda_{a-2}<K+100G+3,\qquad
              K=O\!\left(m^3 g^3(g^2+m)\right),                              \tag{1}
$$
with the explicit $K$ below. In particular if $m=O(g)$ the threshold is $O(g^8)$. By deletion and relabeling the hypothesis only requires that a product of $m+1$ disjoint edges annihilate $F$, or that there be too few labels for it.

The proof first bounds the number of distinct neighbors of any vertex, then concentrates many edges at a pair of vertices. A new use of the determinant coefficient in the second step permits arbitrarily many different neighbors. This avoids a second loss depending on the size of the graph.

### 1.1. Parameters

Write $\pi_+(x)$ for the least prime strictly greater than $x$. Use the parameters of the [linear penultimate-row bound](../linear-penultimate/Proof.md), abbreviated LP,
$$
\begin{aligned}
 M&=\pi_+(G)-1,\qquad
 Q=\begin{cases}6&g=3,\\ M&g\ge4,\end{cases}\\
 B&=3Q+G,\quad C=2Q+G-1,\quad H=2M\left\lceil B/(2M)\right\rceil,\quad
 R=\pi_+(2B-2)-1,\quad S=R+4M+g+2 .
\end{aligned}
$$
For controlling distinct neighbors set
$$
\begin{aligned}
 J&=M\left\lceil gmG/M\right\rceil,\qquad P_0=(m+5)M,\\
 \Delta&=M\left\lceil\big((B+1)J+S+mg+3g+4\big)/M\right\rceil,\\
 T&=P_0+m\Delta-3g-2,\qquad s_*=2mT.
\end{aligned}
$$
For the final test set
$$
\begin{aligned}
      A&=\pi_+(3g)-1,\qquad B'=(g+1)(Q+1),\qquad
      L=M\left\lceil 2m/M\right\rceil,\\
      N&=4g(3g+M),\qquad D_*=2N+A+B'+L+4M.
\end{aligned}
$$
Take $K$ least with $K\ge s_* D_*$ and $K\equiv A+B'\pmod M$.

### 1.2. Inputs from earlier proofs

We use the coefficient formula from [Fixed gaps, Section 7.1](../fixed-centers/Proof.md) in rank two, summarized in [Repeated omissions, Section 2](../omission-chains/Proof.md). In particular a viable old product exists at every order $k\le\lambda_n$ by the initial-minor argument. In an output bracket of rank $g+2$ each actual receiver is a full hit of its own color. Every old slot supplies distinct color marks and some number of old letters in a two-plane $U$, with at most one copy of each color per old label. At a fixed mark pattern the coefficient is a binary bracket polynomial, followed by one transfer for every absent mark. We call the term surviving if this coefficient acts nontrivially on $F$. A unique surviving term whose transfers all go to strictly smaller degrees contradicts the kernel equation.

The arguments below also use the determinant coefficients, the projections on two arguments, and the two test constructions of LP, Sections 3–6. They are used as polynomial tests. In particular their local forcing arguments apply without a separate lower bound on $\lambda_{a-1}$.

## 2. A large star forces one common omitted label

Suppose the $T$-leaf star is viable. For $1\le t\le T$ let $p(t)$ be the maximum number of disjoint edges, disjoint also from the star, in a viable product of a star on $t$ distinct leaves and those edges. This nonincreasing function takes values in $[0,m-1]$. Write $P_i=P_0+i\Delta$ and $t_i=P_i-3g-2$, for $0\le i\le m$. There is an index $i<m$ with $p(t_i)=p(t_{i+1})=p$. Put $P=P_i$. We have a viable product of a star at a center $c$ with $t_{i+1}$ distinct leaves and $p$ disjoint extra edges, and
$$
                t_{i+1}\ge P+(B+1)J+S+mg+2.
$$

For $0\le v\le B+1$, say a profile $d$ is available at level $v$ if the star product $\prod_j[c,j]^{d_j}$ is viable together with $P+vJ$ additional star edges at $c$ on distinct new leaves and $p$ disjoint extra edges off all these labels. The extra edges are called spectators. Availability is downward closed in the entries and in $v$. Every singleton profile through order $S$ is available at every level.

Here is how to lift a rank-$G$ LP test of order $k=H+B$ or $S$ at any level $0\le v\le B$. Put $P'=P+vJ$. Append $P'/M$ independent ordinary LP passive blocks of size $M$ each, on separate new labels. Prepend the same center $c$ to every determinant of the test and these blocks to obtain rank $g+2$. Finally append $p$ disjoint single determinants of rank $g+2$ on fresh labels, one per spectator. The overall order is $k+P'+p$. All labels and degrees fit. In fact the assumed star with spectators gives $a\ge1+t_{i+1}+2p$. The construction uses at most $1+P'+S+g+1+p(g+2)$ output labels and $J\ge gpG$. The same bounds give nonnegative common donor counts below.

Consider a surviving coefficient in the rank-two omission identity. The old coefficient is a binary bracket polynomial in old labels. Expand separately on the disjoint padding blocks with their common center, the active test with center, and the spectator determinants, distributing any center marks among them. Some monomial product survives. Each spectator gives one old edge on two of its own labels, regardless of receiver hits there. If $c$ is full, each padding block gives a positive-order product on its own labels. One edge per such block gives a matching of size $P'/M>m$. Hence $c$ is old.

If $c$ has a mark then among the $k+P'$ nonspectator edges at least one avoids $c$, and at most $g$ do, by the old degree of $c$. Each old padding label has positive old degree, since its output degree is $G$. There are at least $P'-g$ of these, and at most $2g$ are incident to edges avoiding $c$. Thus there are at least $P'-3g$ distinct padding neighbors of $c$. After avoiding the endpoints of one chosen edge off $c$, at least $t_i$ neighbors remain. Together with the chosen edge and the spectators this contradicts $p(t_i)=p$. Consequently every surviving coefficient has $c$ old and unmarked.

At an unmarked $c$ we have exactly the rank-$G$ LP coefficient on the active part and padding, replacing each old $x$ at label $j$ by the binary bracket $[c,j]$, up to a fixed sign. This is immediate on each determinant with a prepend by expanding on all color rows, leaving the old two-by-two determinant. The spectator factors give their own old brackets and signs.

A full hit in the padding would put all $g$ hits inside one such block by LP §3.1. The active $H+B$ test rules this out using the two protected expressions of LP §4.2, since all its passive labels would be untouched. The active $S$ test rules it out by the local count in LP §6.1, since all its probes and designated receivers would be old. Hence all padding labels are fully marked and supply exactly the $P'$ disjoint extra star leaves. It follows that any surviving active profile is available at level $v$. The proofs in LP for the active test remain valid even if some hits occur on the spectator labels, since those proofs allowed actual receivers outside the active labels.

## 3. Recovering one spectator pattern

Suppose the active test forces the designated receivers and one precise active mark pattern with nonzero scalar coefficient, and the corresponding active profile is available at level $v+1$. We get a contradiction.

All spectator positions are now old. A spectator determinant uses one mark in each color on distinct labels and has two remaining old labels, giving their bracket up to sign. Any such choice has nonzero scalar. Each color has $h=p(g+1)$ donors among spectator labels. Apply those transfers first in each term. After these transfers each spectator slot has degree $D+1-g$, independent of its marks, where $D$ is defined below. All other transfers are common and can be canceled in the LP order. To see the counts, put
$$
                         D=b-(k+P'+p).
$$
In the first test the $k-1$ occupied old active labels consist of fully marked labels and the special $T,Y$ positions. The number of unoccupied donors plus the center is
$$
              a-P'-(k-1)-p(g+2)=D-g+1-h.
$$
This brings the receivers from degree $h$ to $D-g+1$. In the second test there are $k+1$ occupied old active labels, so add $X,T_1$ to obtain the same count. Every common donor begins with degree at least $D$, including the center. All remaining transfers are the strict active schedules of LP §§4.3 and 6.3.

Fix one spectator mark pattern. For every color $\alpha$ and each of its prescribed spectator donors $j$ take the cofactor vector $c_{\alpha j}$ of slot $j$ in $[c,l_{\alpha j}]$, with $gh\le J$ distinct fresh labels $l_{\alpha j}$. The cofactor has
$$
 c_{\alpha j}\cdot\partial_j=[c,l_{\alpha j}],\qquad
 c_{\alpha j}\cdot\partial_i=0
$$
for every other spectator slot $i$. Substitute $u_\alpha=\sum_j \tau_{\alpha j}c_{\alpha j}$ and extract the product of all $\tau$ variables, as in fixed-centers §9. This isolates the prescribed spectator donors separately in each color and thus the entire mark pattern, multiplying its old coefficient by the $gh$ fresh star edges. There are enough fresh labels even off all spectator labels. Indeed $a\ge1+t_{i+1}+2p\ge 1+P'+gh+S+2+p(g+2)$ since $gh\le J$ and $v\le B$. Availability at level $v+1$ implies nonvanishing after the extra edges by downward closure and permutation symmetry. This contradicts the zero identity.

## 4. Ruling out the large star

At every level $1\le v\le B+1$ any available active profile of support at least $H$ and entries bounded by $C$ has excess less than $B$. Otherwise perform LP Lemma 2 at level $v-1$ using the first test. Its combinatorial allocation gives a unique active profile obtained by decreasing the hypothesized profile, so available at level $v$. Section 3 gives the contradiction.

For $v=1,\ldots,B+1$, maximize the excess among available profiles of order $S$ with support at least $H$ and entries bounded by $C$. This class contains the singleton profile. The maxima are nonincreasing and belong to $\{0,\ldots,B-1\}$, so two consecutive levels $v,v+1$ have equal maximum. Use a maximizing profile at $v+1$ in the second test at level $v$.

By Section 2 every surviving term at this test has the required padding and an available active profile at level $v$. The passive block in the active test cannot have a hit by the local $x$ count. As in LP §6.1, every surviving active profile has entries bounded by $C$ and support at least $H$, since all $R-E$ positive passive labels remain positive and at least $4M-g$ probes are old. Its excess is bounded by the chosen one, so every nonpassive old active label has at most one old letter. LP §6.2 forces exactly the intended pattern. The chosen profile is available at $v+1$, contradicting Section 3.

Thus no viable graph has a vertex with $T$ distinct neighbors. The endpoints of a maximal matching form a vertex cover of size at most $2m$. Each covers fewer than $T$ distinct edges, so there are at most $s_*=2mT$ distinct edges and at most $2m+2m(T-1)=s_*$ vertices of positive degree.

## 5. Producing two sets of neighbors

Suppose $\lambda_{a-2}\ge K+100G+3$. The area bound $\lambda_{a-2}\le ab/(a-2)\le3b$ first gives $a-2>2(g+2)$ by the sizes of the parameters. Then
$$
       \frac{ab}{a-2}=b+2+\frac{2(g+2)}{a-2}
           \quad\Longrightarrow\quad b\ge K+100G+1.
$$
LP Theorem 1 gives $\lambda_{a-1}+\lambda_a<100G$ for the hypothetical kernel vector.

Choose a viable graph of order $K$ with maximum support $s$. Since it has at most $s_*$ distinct edges, some pair $[uv]$ occurs at least $D_*$ times. We may move the endpoint $v$ in one copy to another label while preserving viability. In fact apply the cofactor identity
$$
                         \sum_j\partial_j^0 [u j]=0
$$
to the product with that copy removed, acting on $F$. Here $\partial_j^0$ is the vector of derivatives in the first $n$ coordinates. The term at $v$ is nonzero because in the full viable derivative the degree remaining among those coordinates in slot $v$ is at least $b-K-\lambda_{a-1}-\lambda_a>0$. Another term must therefore be nonzero. This proves the assertion.

Since a copy of $[uv]$ remains, support cannot drop in such a move. Maximality ensures that it stays unchanged. Make $N$ moves of the endpoint $v$ and then $N$ moves of $u$ in other copies. At least $A+B'+L+4M$ copies of $[uv]$ remain. On each side the new edges have one of two useful properties.

* Some other neighbor occurs at least $3g+M$ times.
* At least $4g$ distinct other neighbors occur.

This follows from $N=4g(3g+M)$. The resulting graph is still viable with support $s$.

## 6. The passive block

We construct an order-$A$ bracket on $A$ labels in rank $g+2$ of degrees $g+w_i$, where $\sum w_i=2A$. Its labels of positive $w_i$ will be called anchors. All other positions are auxiliary. At the intended mark pattern every slot is old and marked in all $g$ colors. Its old coefficient $H_*$ must be usable in place of $A$ edges of the graph, in the following precise sense.

We will exhibit a product $V_*$ of $K-A$ edges, with $H_*V_*$ acting nontrivially on $F$ and having the support and profile of a maximum-support graph. At $u,v$ we will have $w_u=w_v=A-g$. Each of them, and each other anchor with $w_i>1$, will be an endpoint of a specified edge with at least $M$ copies in $V_*$. The edge $[uv]$ will still have at least $B'+L+4M$ copies in $V_*$. Other anchors are allowed to have $w_i=1$ without further incident edges.

### 6.1. Prescribing a binary monomial

Take any desired $w_i$ with $g+w_i\le A$. In the $A$th power of an $A$ by $A$ determinant prescribe ones in the top $g$ rows. Prescribe any two additional exponent rows of sum $A$ with column sums $w_i$. Complete the column deficits to row sums $A$ in the bottom rows and extract those bottom exponents. By LP Section 3.1 the desired monomial has nonzero coefficient modulo $A+1$. The result of extraction is a rank-$(g+2)$ bracket and its fully marked old coefficient contains the prescribed binary monomial. In fact for fixed bottom exponents each such coefficient is congruent to the common numerator $(A!)^A$ divided by the product of factorials of the entries of the entire exponent matrix, modulo $A+1$.

### 6.2. At least one often used neighbor

Suppose, exchanging $u,v$ if needed, that $[uc]$ has at least $3g+M$ copies among the new edges. If $[vc]$ also has at least $g$ copies, take the triangle
$$
                     H_0=[uv]^{A-2g}[uc]^g[vc]^g.                           \tag{2}
$$
The positive weights are $A-g,A-g,2g$. They fit since $A\ge3g$. On three labels the degree constraints uniquely determine the three edge multiplicities, so Section 6.1 gives a nonzero multiple of $H_0$. Reserve $[uc]$ for the third anchor and $[uv]$ for the first two. The rest of the graph is $V_*$.

Otherwise choose $2g$ edges $[vd_i]$ with $d_i\ne c$, either all at the same neighbor $d$ having at least $3g+M$ copies, or at distinct neighbors by Section 5. Among all subsets of these $2g$ edges take one of maximum size $j$ such that simultaneously making the exchanges
$$
                         [uc][vd_i]\ \longmapsto\ [ud_i][vc]
$$
on that subset leaves the whole graph viable. The empty choice is allowed. The profile does not change. There are still at least $g+M$ copies of $[uc]$. If $j\ge g$, use (2) in the resulting graph.

If $j<g$, choose $g$ of the unexchanged edges, indexed by a set $D$, and take
$$
                H_0=[uv]^{A-2g}[uc]^g\prod_{i\in D}[vd_i].
$$
Let $V_*$ be the remainder after removing this product. Section 6.1 gives a fully marked coefficient $H_*$ which has nonzero value at
$$
                u=d_i=(1,0)^{\mathsf T},\qquad v=c=(0,1)^{\mathsf T}.
$$
Here the notation assigns a binary vector to each indicated label. The prescribed monomial is the unique one nonzero at this specialization.

Every binary bracket polynomial of this multidegree is spanned by the products obtained from $H_0$ by the indicated exchanges on subsets of $D$. Indeed any edge between two labels outside $u,v$ can be removed together with one $[uv]$ by the two-dimensional Plücker identity. With $h$ such edges there are $A-2g+h$ copies of $[uv]$ by the degree equations. After the removals there are $g$ remaining neighbor positions on each side besides $[uv]$, giving exactly the stated possibilities. The specialization kills every product except the empty exchange. Its coefficient must therefore be nonzero. Each nonempty exchange annihilates $F$ after multiplication by $V_*$, by maximality of the original subset. Thus $H_*V_*$ acts nontrivially. The repeated neighbors $c$ and, when applicable, $d$ each retain at least $M$ copies of $[uc]$ and $[vd]$ respectively in $V_*$.

### 6.3. Many distinct neighbors on both sides

Choose disjoint sets of $2g$ other neighbors on each side, possible by Section 5. Call their union $W$. For a $2g$-subset $I\subset W$ put
$$
                Z_I=\prod_{i\in I}[ui]\prod_{i\in W\setminus I}[vi].
$$
With a fixed remaining product, one such $Z_I$ gives a viable graph.

We first record a spanning fact. For disjoint $D,E\subset W$ of sizes $2g,g$ respectively, form the sums
$$
                  \sum_{\substack{J\subset D\\ |J|=g}} Z_{E\cup J}.           \tag{3}
$$
They span every $Z_I$. It suffices to prove the assertion for formal basis symbols $Z_I$. Fix a target $I_0$. Average (3) over permutations preserving $I_0$, taking $E\subset I_0$ and $|D\cap I_0|=h$ for $h=0,\ldots,g$. The averages are linear combinations of orbit sums with intersection sizes $|I\cap I_0|$ between $g$ and $g+h$, and the coefficient at $g+h$ is positive. These triangular relations span the orbit sum at $2g$, which consists only of $Z_{I_0}$.

Thus some (3) acts nontrivially with the fixed remaining product. We will realize its varying $2g$ edges with $[uv]^{A-2g}$ as one passive block. Prescribe weights $A-g$ at $u,v$, weight one at each label of $D$ and zero elsewhere. These $2g+2$ anchors fit since $A\ge3g$ and $g\ge3$. In Section 6.1 specialize $u=(1,0)^{\mathsf T}$, $v=(0,1)^{\mathsf T}$ and all labels of $D$ to $(1,1)^{\mathsf T}$. The $\binom{2g}{g}$ surviving monomials have the same nonzero coefficient modulo $A+1$ because their factorial denominators coincide. Their sum is nonzero modulo that prime since $A\ge3g$.

Average the block over all permutations of $D$. The old coefficient stays nonzero by this specialization. After removing edges between outer labels by Plücker as before, symmetry makes it a nonzero multiple of
$$
         [uv]^{A-2g}\sum_{\substack{J\subset D\\|J|=g}}
                   \prod_{i\in J}[ui]\prod_{i\in D\setminus J}[vi].
$$
Take the outside factors of (3) together with the other remaining edges as $V_*$, deducting the displayed copies of $[uv]$. This gives the required nonzero $H_*V_*$. Only $u,v$ need reserved edges here. In all cases the degree list and support were preserved, and $V_*$ is itself viable by commutation.

## 7. A test tolerant of misplaced marks

We modify the rank-$g$ construction in LP Section 4. Use the same determinant rows
$$
      [u_1,\ldots,u_i,T_i,\ldots,T_{g-1}]\quad(1\le i\le g),
                \qquad [Y,u_2,\ldots,u_g].
$$
The designated receivers $u_i$ are all distinct from the two anchor labels $u,v$. Use the rank-$g$ guards of LP Section 3.3, including the corrected six-probe guard at $g=3$. Guard the first two $u_1$ positions, then the second output with the third $u_1$ position. For each $u_i$, $2\le i\le g$, guard its occurrences in row $g$ and the final row. No other comparison is needed. These $g+1$ guards have separate probes. Their composition gives a bracket expression of order $B'=(g+1)(Q+1)$. Prepend the same two anchor labels $u,v$ to every determinant of a fixed expansion.

When the prepends supply only old letters, the rank-$g$ projection applies. With clean probes, all $u_i$ have to be true receivers since old positions cannot repeat a color. To exclude full probes recall the bound $f(g-f)\le2$ in a guard with $f$ full probes and the rest clean. With $g$ hits there, another same-label guard away from that guard's chain is clean and forces a true receiver. At $g=3$ exactly one hit is excluded by the corrected guard. If one guard has two hits the others are clean. When the affected guard is on the $u_1$ chain both $u_2,u_3$ must be true. Otherwise the guard with two hits requires identical inputs of the remaining color by weights, so again both $u_2,u_3$ must be true. This leaves too few receivers. At the designated set the last row forces $Y$ to take the color of $u_1$, and the same unique marks and nonzero scalar as in LP Section 4.1 follow.

We need a further property when **every label in this test is old**, but the prepends may also carry colors. If at most $g$ of the $2B'$ prepended positions supply colors, the expression vanishes.

Indeed, by the weight of $U$, there are at most $g$ old letters in all nonprepended positions. Fix their marks first. It suffices to prove vanishing for common generic vector inputs in the two anchor positions before extracting any of their marks. Quotient by the span of those vectors. When their projections onto $U$ are independent, this identifies the quotient with the color space and fixes the $z_i$. Each old letter becomes an arbitrary color-space vector. All determinants, including the guards, are evaluated in this one quotient up to a common frame factor, as in [Repeated omissions, Section 3.1](../omission-chains/Proof.md). Polynomiality then gives the vanishing for every choice of anchor marks.

For $i\ge2$, the guarded pair on $u_i$ together with its probes needs at least one old letter. Otherwise all its probes are clean and its two original colors distinct. The two guards on $u_1$ together with their three input positions need at least two old letters. With at most one old letter among the three inputs and none in the probes, two distinct original colors cannot pass the chain of equalities. If the only old letter is in a probe of the second guard, the first guard already kills its distinct inputs.

If the old letter is in a probe of the first guard, write $Z=z_1\cdots z_g$. By linearity that probe supplies $Zz_i/z_j$. When $i=j$ it is clean. Otherwise its effect is proportional to the derivative in that direction. By equivariance this derivative is the commutator of the shear $z_i\partial_{z_j}$ with the clean projection, also for the corrected ternary guard. Applied to distinct colors $z_p,z_q$, it vanishes or returns a multiple of a square of one of these two colors. The third input is a different original color, so the second clean guard kills the result. This proves the lower bound of two. The total requirement is at least $(g-1)+2=g+1$, a contradiction.

## 8. Completing the test

Start with the passive block from Section 6. Assign $B'$ copies of $[uv]$ from $V_*$ as the prepends of Section 7. Every other edge of $V_*$ will be prepended to a determinant in a rank-$g$ polarized $J_M$ block on $M$ labels of degree $g$. Their number $K-A-B'$ is divisible by $M$. Each block uses each of its assigned edges once per determinant product, with orientations fixed.

**Reserved blocks.** Use one block entirely on auxiliary labels with $[uv]$ prepended throughout. For each other anchor of weight greater than one, use one further such block with its prescribed reserved edge. This uses at most three blocks in all.

**The vertex cover.** Since $V_*$ is viable, fix a vertex cover of its graph of size at most $2m$ by taking the endpoints of a maximal matching. Use $L$ more determinants in blocks supplied throughout by $[uv]$ to mark every nonanchor in the cover. Each such label occupies one degree-$g$ position. Fill all unused positions with new auxiliary labels. These cover labels have not occurred yet, since all preceding prepends used only anchors.

**Other labels.** Use one additional block supplied by $[uv]$, then group the remaining edges in any order into blocks of $M$. Each of these latter groups can introduce at most $M$ previously unseen nonanchor labels, since every edge meets the cover. Use the preceding block to mark each such label in a separate degree-$g$ position. Fill all remaining positions with fresh auxiliary labels. Thus each supported label outside the passive block receives its color positions before its first use as an endpoint. This is the assignment principle of [Repeated omissions, Section 4](../omission-chains/Proof.md).

The required copies of $[uv]$ outside the passive block number at most $B'+L+2M$, and its supply is at least $B'+L+4M$. The other reserved edges have their own supplies. All supported positions have degree $g+d_j$ with $d_j$ the original graph degree, so remain positive in any old profile whenever they are old.

### 8.1. Ruling out incorrect receivers

As in LP Section 3.1 any full hit in the passive block forces all $g$ hits there. A color whose receiver is absent from that block could not otherwise occur $A$ times on fewer than $A$ old positions.

If a full hit were an anchor of weight greater than one, a corresponding reserved block would have that hit color in every determinant via its prepends. Its $M$ auxiliary labels are old and cannot use the same color there, so each needs at least one old letter. At most $g$ supported positions could have been lost, whereas $M>g$. This contradicts maximum support at order $K$.

If there is any hit in the passive block, every hit there now has weight at most one. In a hit's color the full label supplies $g+w_i$ copies in that block. Exactly $w_i$ of the $A-g$ remaining old labels consequently miss that color within the block. Over all colors there are at most $g$ missed marks. In particular $u,v$ are old and together have at most $g$ color letters left for all their outside occurrences. The test of Section 7 has all its labels old with at most $g$ colors in the prepends, and vanishes. This also treats hits at auxiliary labels. Thus no passive hit is possible.

### 8.2. The resulting coefficient

All anchors must now use each color inside the passive block. Therefore they supply only old letters outside it. Section 7 forces the designated receivers, so the other blocks have only old positions. Proceed through these blocks in the prescribed order. As their prepends supply only old letters, every degree-$g$ marker supplies every color in its own block. The remaining expression is the indicated binary bracket product times the nonzero scalar of each polarized $J_M$. Shared labels have all marks forced in a single block, so the resulting unique coefficient is a nonzero multiple of $H_*V_*$.

Outside the designated receivers and the staircase positions $T_i,Y$, the labels are fully marked and number
$$
                   A+(g+1)Q+K-A-B'=K-g-1.
$$
The total occupied count $K+g-1$ fits by Section 5. The schedule of LP Section 4.3 is unchanged because all the marked and unmarked roles there are the same. This contradicts the coefficient identity, proving the implication in (1).

Finally $J=O(mg^2)$, $\Delta=O(mg^3)$, $T=O(m^2g^3)$, $s_*=O(m^3g^3)$, and $D_*=O(g^2+m)$. These estimates give (1). There is no upper bound on the matching number proved here.
