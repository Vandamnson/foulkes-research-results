# Bounding the number of cycles at one vertex

Research draft of 28 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending.

## 1. Statement

Use the setting of the [two determinants](../common-receiver/Proof.md#1-a-restriction-on-the-surviving-matchings). Thus $b=a+1$, $[ij]$ is the signed determinant derivative of order $a-2$ omitting old slots $i,j$ on the first $a-2$ letter coordinates, and
$$
          MF=\operatorname{Av}_{a+1}\prod_{j=1}^a E_{uj}F,\qquad
          E_{ij}=z_i\cdot\partial_{z_j}.
$$
Consider any sequence of failures of the ordinary comparison at partitions $\lambda\vdash ab$ with $a\to\infty$ and $\lambda_{a-2}\to\infty$. Choose any nonzero letter highest vector $F$ of that type in the kernel of $M$ at each index. The row hypotheses and [double matching result](../double-matchings/Proof.md#1-statement) are used here as in the two-determinant argument.

A fixed product is persistent if for every fixed $n$ it is nonzero on $F$ infinitely often after multiplication by $n$ doubled edges on fresh, mutually disjoint pairs. Fix a persistent product $P$ of the largest possible number of factors
$$
           T(i,j,k)=[ij][jk][ki],\qquad
           W(i,j,k,l)=[ij]^2[kl]^2-[ik]^2[jl]^2
$$
on mutually disjoint sets. Its number of factors is between zero and two. These properties and the following residual family are from [Section 6 of the preceding draft](../common-receiver/Proof.md#6-a-residual-family-with-equal-pairings). A graph $G$ on fresh labels survives if $P$ times the product on its edges is persistent.

**Theorem 1.** In this residual family no graph containing seven doubled edges at one common vertex with seven different other ends survives. Every surviving graph satisfies
$$
              \max_{A}\big(|G[A]|-|A|\big)\le 5,                         \tag{1}
$$
where $G[A]$ is the set of edge occurrences internal to the vertex set $A$. Its subgraphs of minimum degree at least two consist of even cycles with at most one common vertex, and at most six cycles can meet there.

This is an absolute bound for the specified family. It is conditional on the availability of arbitrarily many additional doubled edges and the fixed product $P$. It does not assert a bound for every nonzero unprojected derivative. In particular the families of disjoint cycles still need to be understood.

## 2. Small coefficient spaces

For an ordered ternary column write $v_i=(x_i,q_i)$, with $q_i$ binary. On $n$ labels use $n$ ternary brackets with every label occurring three times. We need to span all binary invariant products of degree two at every label by taking the coefficient of $x_1\cdots x_n$.

**Lemma 2.** This span assertion holds for $n=5,6$.

A small self-contained certificate is given in [slots.py](slots.py). The binary space has dimension
$$
                    [t^n](1-t)(1+t+t^2)^n
$$
by subtracting the two adjacent weight dimensions for the binary special linear group. These dimensions are 6 and 15. The script forms products of triples with the required degrees and sums over all ways of choosing one distinct label from each triple using
$$
              [ijk]=x_i[jk]-x_j[ik]+x_k[ij].
$$
Here binary brackets stand for the corresponding binary minors before being replaced by differential operators. The script evaluates the resulting binary coefficients on integer columns and obtains ranks 6 and 15 modulo 10007. The nonzero minors give the same lower bounds over $\mathbb Q$, which suffices. No upper bound relies on the modular calculation. $\square$

Thus six labels can give any three doubled pairs or a $W$ together with one doubled pair, and five labels can give a $T$ and a doubled pair. Each such set with its own triples will be called a block. If the receiver is outside a block, its triples have to choose all block labels exactly once. This applies even when a block label also appears in a different triple. In taking linear combinations we hold its multidegrees fixed.

## 3. Seven doubled edges

Assume seven such edges survive. We work with the original $MF=0$. In particular we do not assume any kernel property for a vector obtained by applying $P$ or by differentiating further.

Take a block $A$ of six labels with distinguished member $c$. Use its coefficient to produce three doubled edges, one from $c$ to a label in $A$. Add six labels $x_i,y_i$ for $i=1,2,3$. On these and $c$ the other six desired doubled edges are
$$
                     \prod_{i=1}^3 [cx_i]^2[cy_i]^2.
$$
For each factor of $P$ use its own block as in Section 2, adding one fresh doubled pair. Use a sufficiently large fixed number of further six-label blocks for groups of three more doubled pairs each. All blocks are disjoint, and only $c$ is used outside its own block. Write $S$ for all block labels together with the six $x_i,y_i$. In addition to the block triples use
$$
               [c x_i y_i]^2,\qquad [c x_i u],\qquad [c y_i t_i]
                   \qquad (i=1,2,3),                                    \tag{2}
$$
where $u$ is the new argument and $t_1,t_2,t_3$ are distinct positions outside $S$ among the old arguments. Each square means two copies of a ternary bracket. Put $k=|S|+6$, the total number of triples.

Apply the [coefficient rule for the output](../common-receiver/Proof.md#2-the-output-rule-as-a-coefficient-calculation). For any receiver, each triple avoiding it must choose one label, with all choices distinct. Deleting the receiver or choice from each triple gives an old bracket. All unchosen old labels donate once to the receiver.

* A receiver outside $A\cup\{u\}$ misses $A$ and at least two of the three groups (2). The block $A$ consumes $c$ as well as the rest of its labels. On each intact group the doubled triple must choose $x_i,y_i$, so both intact triples through $u$ would have to choose $u$. This is impossible. In particular no receiver can disturb a block supplying $P$.
* For a receiver in $A$, exactly three of its six internal triples contain it. The other three choose three of the remaining five labels. Thus the six internal brackets have degrees $(3,3,2,2,2)$ on the five remaining labels. This product vanishes in the residual family by [the cubic degree argument](../common-receiver/Proof.md#7-a-single-possible-vertex-of-degree-above-two). More precisely, each of the finitely many products on this list, times $P$, is eventually zero after sufficiently many further doubled edges. All the other blocks use only private labels and must supply their own coefficients, so they give exactly $P$ and those further doubled edges. This is why a fixed sufficiently large number of additional blocks was chosen. The triples outside the blocks give further commuting derivatives, followed by transfers. Even at receiver $c$ the same exclusion applies.
* At receiver $u$, every block consumes its own labels. Each doubled triple in (2) consumes $x_i,y_i$ in either order, with equal signs. It supplies a nonzero multiple of $[cx_i][cy_i]$. The triple through $u$ gives $[cx_i]$, and the remaining triple has to choose $t_i$, giving $[cy_i]$.

Write $g$ for the resulting derivative at $u$ before the transfers, dropping a common nonzero scalar. It is independent of the three $t_i$. By the assumed persistence, the number of additional doubled edges just chosen permits $g\ne0$ infinitely often. Set $D=b-k$ and $Z=[a]\setminus S$. Since $|Z|=D+5$, varying the three $t_i$ gives
$$
               \prod_{j\in J} E_{uj}g=0
                     \quad(J\subset Z,\ |J|=D+2).                        \tag{3}
$$
Here $g$ has degree $D$ per position on $Z$ and transforms there under permutations by $\operatorname{sgn}^k$.

For clarity, (3) implies the same [commutation conclusion](../common-receiver/Proof.md#4-consequences-on-the-other-slots) whether $k$ is even or odd. For distinct $i,j$ outside $\{p,q,v\}$ and $q,v\ne p$, allowing $q=v$, it gives
$$
                         E_{ij} E_{pq} E_{pv} g=0.
$$
Indeed after $D+1$ transfers the four remaining positions cannot be used for a further transfer, bounding the first part on those positions and $u$ by $D+1$. The two operators into $p$ therefore kill that result. Moving them past the transfers, use the two possible last donors $i,j$ after $D$ common strict steps. At equal degrees the reverse transfers vanish too, so their commutator gives $E_{ij}$, and the strict steps can be cancelled.

On a pair of degree $D$ with swap sign $(-1)^k$, the two-row types $(2D-l,l)$ have $l\equiv k\bmod 2$. If $b$ is even, vanishing of the square of a transfer implies vanishing of the first since $D-l$ is even. Thus $g$ or some nonzero $E_{ij}g$ transforms by $\det^D$ on at least $|Z|-2$ slots. Every cofactor differentiates on all of these slots, giving $\det^b$ on this many slots of $F$. Interlacing bounds the number of parts different from $b$ by $2|S|+4$. This is impossible along the chosen sequence by the [bounded-exception comparison](../reverse-growth/Theorem.md#1-statement).

If $b$ is odd, the first transfer on the pair is injective. Hence all $E_{pq}E_{pv}$ kill $g$ on $Z$, bounding all first parts there by $D+1$. Complementing at this width gives a polynomial type of multilinear weight and permutation character $\operatorname{sgn}^{k+D+1}=1$. Its diagram must be a row of length $|Z|=D+5$, impossible at width $D+1$. Thus $g$ is again zero. This proves the exclusion of seven doubled edges at a common vertex.

## 4. The bound on all subgraphs

By [the residual graph restriction](../common-receiver/Proof.md#7-a-single-possible-vertex-of-degree-above-two) a subgraph of minimum degree at least two is a union of even cycles, with at most one vertex shared between cycles. If at least seven cycles meet at $c$, keep just seven of them. Expand each such cycle separately by the binary degree-two pairing expansion. Terms with a triangle vanish in the residual family. In each remaining term every cycle supplies a doubled edge at $c$ and disjoint doubled pairs on the other labels. The seven neighbors at $c$ are different since the cycles share only $c$. This is excluded by Section 3. The use of separate expansions requires no substitutions identifying labels in a residual relation.

From any induced subgraph remove vertices of degree zero or one successively. This cannot decrease the difference of edge and vertex counts. If nothing remains the original difference was nonpositive. Otherwise every separate cycle has difference zero and $m$ cycles meeting at one vertex have difference $m-1$. The preceding bound $m\le6$ gives (1). $\square$
