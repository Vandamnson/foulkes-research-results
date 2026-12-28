# Singletons and zeros in the adjacent Foulkes transfer

Research draft of 28 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending.

## 1. The comparison

Let $b=a+1$, $\lambda\vdash ab$ and $\ell(\lambda)\le a$, padding to $a$ parts. A longer diagram has zero source multiplicity by Pieri. Put
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
 \delta=\lambda_a,\qquad w=\lambda_1-b .
$$

**Theorem 1.** Suppose $a\ge18$ and $\lambda_{a-1}\ge19$. Then the ordinary comparison $S\le T$ holds for all sufficiently large $a$, with no condition on the first row. There is also a finite conclusion at every $a\ge18$ in the following ranges.
$$
 \begin{array}{c|c}
   b\text{ odd}& b\ge7w-6\\
   b\text{ even}& b\ge6w+4
 \end{array}                                                            \tag{1}
$$
For $\delta=0$ one can use $\lambda_{a-1}\ge18$. For $\delta\ge2$ the [two-column theorem](../four-slot-transfer/Four.md#1-statements) already gives the comparison without these tests.

The unrestricted ordinary conjecture remains open here. The point of (1) is that the penultimate row need only pass a constant threshold. The allowed excess in the first row can grow linearly at both parities. The [earlier omission bound](../omission-blocks/Proof.md#1-a-finite-comparison-from-two-rows) required a penultimate row growing with $w$ and used a quadratic size test at odd $b$.

Here is the stronger restriction on the map. In dimension $a$, on symmetric polynomials of degree $b$ per vector argument on $a$ slots, write
$$
      E_{ij}=z_i\cdot\partial_{z_j},\qquad
      MF=\operatorname{Av}_{a+1}\prod_{j=1}^a E_{uj} F
$$
with a new argument $u$. Injectivity on the isotypic component of type $\lambda$ implies $S\le T$.

**Theorem 2.** Suppose $a\ge18$, $0\le\delta\le1$ and $\lambda_{a-1}\ge18+\delta$. If $M$ has a nonzero kernel on this type, then

* for even $b$, both $\lambda_9\le b$ and $\lambda_{a-8}\ge b$,
* for odd $b$, among the first $a-1$ rows there are at most $2-\delta$ rows longer than $b+1$ and at most $2-\delta$ shorter than $b+1$.

In particular, for odd $b$ with last part one, **all rows from the second through the third from last** must equal $b+1$ in a possible loss. This is a statement about a specified map. No injectivity of the canonical Foulkes–Howe map is assumed.

**Theorem 1 from Theorem 2.** We can suppose $\delta\le1$ and $M$ loses a nonzero vector. In particular $w\ge2$ since the last row alone contributes deficit $b-\delta>a-1$.

Theorem 2 gives a length occurring at least $a-16$ times. Indeed at even $b$ only the first eight and the last eight rows can differ from $b$. At odd $b$ at most five rows can differ from $b+1$. Apply the [bounded-exception theorem](../reverse-growth/Theorem.md#1-statement) at fixed gap one and exception count 16. This is the only step with a nonexplicit onset, and it is used only for the eventual assertion.

For the finite tests proceed directly.

For even $b$, set $g=\sum_{i<a}(b-\lambda_i)_+$. The first conclusion of Theorem 2 gives
$$
                 g+b-\delta=\sum_i(\lambda_i-b)_+\le 8w .
$$
Thus $4b\ge24w+3\delta+10$ gives $b\ge3g+10$. Apply the [even-width comparison](../column-derivatives/Proof.md#1-a-bound-independent-of-overlap).

For odd $b$, among the first $a-1$ rows let $v$ count the total excess and $s$ the total deficit from $b+1$. The second conclusion gives
$$
               v\le(2-\delta)(w-1),\qquad s=v-2+\delta.
$$
Apply the [finite correction comparison](../binary-correction/Comparison.md#1-a-comparison-below-the-stabilization-threshold). It suffices that $4b\ge7(s+v)+16+\delta$. The right side is bounded by $28w-26$ for $\delta=0$ and $14w-4$ for $\delta=1$. Both tests follow from (1). $\square$

## 2. Selecting eighteen derivatives

We recall the ingredients needed from the [omission argument](../omission-blocks/Proof.md). Fix $k=18$ and $D=b-k\ge1$. Let $F\ne0$ have type $\lambda$ with $MF=0$. From now on in the even case assume $\lambda_9>b$ or $\lambda_{a-8}<b$, aiming at a contradiction.

Use the same alternating form of order $a-1$ on derivative columns in all the following cofactors. Let $D_j$ denote the determinant derivative on the old slots other than $j$, in increasing order with sign $(-1)^{j-1}$. For lists $v$ of nonnegative integers of total $k$ put
$$
                g_v=\operatorname{pr}_{\theta}\prod_i D_i^{v_i} F,
                       \qquad \theta=\lambda-(k^{a-1},0).
$$
The projection is to the indicated letter type. Some choice of form makes some $g_v$ nonzero. The partition condition uses $\lambda_{a-1}\ge k+\delta$. Indeed, the common kernel over the forms and lists in the full matrix component is stable under both general linear groups. On slots the signed cofactor span transforms as the defining module times the inverse determinant. On letters the changes just change the form. The component is jointly irreducible by Cauchy, and the adjoints include multiplication of a highest polynomial of type $\theta$ by the $k$th power of the leading minor of order $a-1$, giving a highest polynomial of type $\lambda$. Keep such a form fixed.

Write
$$
 H=\{i:v_i\ge2\},\qquad I=\{i:v_i=1\},\qquad Z=\{i:v_i=0\},
$$
and $h,l,z$ for their sizes. Let $e=\sum_i(v_i-1)_+$. Thus $l=k-h-e$, $z=D-1+e$. The degree of slot $i$ in $g_v$ is $D+v_i$. A permutation acts on the family by permuting the entries, since the sign power $k$ is even.

We use one unprojected consequence of the [twelve-derivative calculation](../omission-blocks/Proof.md#3-twelve-derivatives),
$$
           h+l\ge6,\quad h\ge3,\quad e\ge6
                       \quad\Longrightarrow\quad g_v=0 .               \tag{2}
$$
For precision, that lemma was stated with additional size hypotheses. The proof of this implication only needs $a\ge12$ and, at even $b$, the row alternative assumed at the start of this section. Indeed select twelve of the factors on six positive positions as there. The three disjoint pairs give equation (6) of that argument with $N=a-6$, $d=b-12=N-5\ge1$. Its commutations give vanishing for odd $b$. At even $b$ a nonzero product forces the character $\det^b$ on $a-8$ slots of $F$, which requires $\lambda_9\le b$ and $\lambda_{a-8}\ge b$. Any extra determinant derivatives commute, and projection preserves vanishing.

Among nonzero $g_v$ maximize $h$, and subject to this **minimize** $e$. We next show that there are at least $h+3$ singleton slots even when $w$ is large compared to the number of derivatives.

## 3. A graph on a small support

Use the [graph rule](../omission-blocks/Proof.md#2-a-graph-of-determinant-derivatives) on the $a+1$ output slots. For a graph of $k$ edges, apply one determinant derivative per edge on the complement of its two endpoints. Choose the receiver $r$. Each edge missing $r$ must choose one endpoint, distinctly over these edges. At an old slot put $v'_j$ equal to the graph degree minus one if chosen and equal to the graph degree otherwise. This contributes the projected derivative $g_{v'}$ with transfers to $r$ from the unchosen old labels. The sum over assignments and receivers, with the cofactor signs, is zero. The only sign feature needed here is that interchanging the two choices on a double edge preserves their product. These rules follow by expanding on symmetrized products of powers of linear forms, as in the reference, since the letter projection commutes with slot transfers.

We claim
$$
                                l\ge h+3 .                                \tag{3}
$$
If $h\ge3$ and $h+l\ge6$, (2) gives $e\le5$ and $h\le5$, so $l\ge18-2\cdot5=8$. Thus to prove (3) we need only consider $h\ge1$ and
$$
                     s=h+l\le6,\qquad e=k-s\ge12 .
$$
Indeed, if $h=1,2$ and (3) fails, then $s\le2h+2$.

**Support of size one.** We recall a contraction to exclude this case and to use again at the end of Section 5. Set $d_0=D-\delta\ge0$. Divide every $g_v$ by the full determinant of the old matrix to the power $\delta$, obtaining $p_v$ of slot type $\theta-(\delta^a)$. This is polynomial by Cauchy. As in [the contraction identity (10)](../omission-blocks/Proof.md#5-a-bound-from-the-zero-slots), in dual slot variables $y_i$ we have
$$
       \sum_j \partial_{y_j}\partial_{(z_j)_c}
                    \sum_{|t|=k}\frac{y^t}{t!}\,p_t=0
                 \qquad\text{for every letter coordinate }c.             \tag{4}
$$
Here $t!=\prod_i t_i!$. In fact the polynomial before contraction is obtained by taking the $k$th power of the signed cofactor paired with $y$, projecting and dividing by the determinant twist, up to normalization. This intertwines the slot action with input twist $\det^{-k-\delta}$. The resulting highest weight has last coordinate $-k$. The equivariant contractions take values with just $k-1$ dual letters and a polynomial factor, so no weight there has a coordinate below $-(k-1)$.

If $s=1$ and $v=k\epsilon_i$, use the coefficient of $y_i^{k-1}$. Adding a unit at any slot other than $i$ gives another list with $h=1$ and smaller $e$. Those coefficients vanish by the extremal choice. It follows that every derivative in slot $i$ kills $p_v$, impossible since its degree there is $d_0+k>0$.

**Support of size two through six.** Write $A=H\cup I$. On $A$ take a connected graph consisting of a double edge and attached trees, with degrees $t_i$ such that
$$
              t_i\le v_i\quad(i\in H),\qquad t_i\le2\quad(i\in I).
$$
Here is a construction. For $h\ge2$ start the double edge on two repeated vertices including a largest one. The largest has degree allowance at least three because $k=18>2s$. Attach all other repeated positions one at a time, using one free incidence at an earlier position. Each new repeated position leaves at least one free incidence. The total free count on the repeated positions is now $18-l-2h\ge l$, enough to attach all the singletons. For $h=1$ use the double edge between the repeated position and one singleton and attach all others to the repeated position. Its allowance $18-l$ suffices.

There are $s$ edges on $A$. Increase the degrees on $A$ to $v_i+1$ as follows. Reserve one extra edge to a separate leaf in $Z$ at **every** repeated position. We still have
$$
                         k-s-h\ge6
$$
free incidences to add. Use three of them for edges to $u$ and the rest for further distinct leaves in $Z$. The total number of leaf labels is $e-3$. Their complement $J$ in $Z$ has size $D+2$, and the edge count is $k$.

Any receiver outside $H\cup\{u\}$ forces $u$ and all $h$ old repeated positions to be repeated, a contradiction. A receiver in $H$ again forces at least $h$ repeated positions, counting $u$. All other positions of $A$ remain positive since their graph degrees are at least two. Moreover, the reserved leaf of this receiver is unchosen, so it too is positive. Thus the new support size is strictly larger than $s$. Either the number of repeated positions increases or it stays equal and $e$ decreases. Both are excluded. This is the reason for minimizing the excess at fixed maximal $h$.

Only receiver $u$ contributes. In its assignments the double edge consumes both endpoints and hence every attached tree must choose each successive child. All leaves are forced. The two assignments on the double edge add, with exactly the desired cofactor list $v$. Varying the leaf labels gives
$$
                       \prod_{j\in J}E_{uj}g_v=0
                    \quad(J\subset Z,\ |J|=D+2).                         \tag{5}
$$
Now $z=D-1+e\ge D+5$ and $g_v$ is symmetric on $Z$ of degree $D$ per slot. Use the same [commutations after (6) in the twelve-derivative argument](../omission-blocks/Proof.md#3-twelve-derivatives). They need only $D+5$ available positions to give $E_{ij}E_{pq}E_{pr}g_v=0$ for arbitrary disjoint $\{i,j\},\{p,q,r\}\subset Z$ with $i\ne j$ and $p\notin\{q,r\}$, allowing $q=r$. At odd $b$, $D$ is odd. A first transfer on a symmetric pair is injective, so all types on $Z$ have first part at most $D+1$. Complementing at width $D+1$ gives the symmetric multilinear type $(z)$, impossible since $z>D+1$. At even $b$ take $q=r$. Vanishing of the second transfer on a symmetric equal pair at even degree implies vanishing of the first. Thus either $g_v$ itself or some nonzero $E_{ij}g_v$ transforms by $\det^D$ on $z-2$ positions. Interlacing with $\theta$ gives $\lambda_{s+3}\le b$ and $\lambda_{a-s-2}\ge b$. Since $s\le6$ this is excluded by the even row alternative. This proves (3).

## 4. Redirecting one edge

For an old set of labels $B$ write $T_B=\prod_{i\in B}E_{ui}$. We prove, with $g=g_v$,
$$
 \begin{array}{rl}
            T_J T_P g=0 & (J\subset Z,\ |J|=D-1,\ P\subset I,\ |P|=3),\\
            T_J T_P g=0 & (J\subset Z,\ |J|=D,\ P\subset I,\ |P|=2)
                                          \quad\text{if }e\ge1 .
 \end{array}                                                             \tag{6}
$$
The second identity is what lets the first control transfers from zero positions.

For the first line of (6), pair each vertex in $H$ to a distinct partner of $I\setminus P$ by a double edge. Give each repeated vertex $j$ another $v_j-1$ edges to its own distinct leaves, using $Z\setminus J$. Join $u$ by one edge to each of the three members of $P$. If an odd number of singleton slots remain, put one into an arm from $u$ to $P$ by subdividing it. Pair the others by double edges.

For the second line use the same rule, except that one leaf edge from a repeated vertex goes to $u$ instead of to a zero slot. This uses exactly $e-1$ zero slots outside $J$. There are only two arms to $P$ now. Any subdivision uses one of those two arms. The redirected edge stays intact. In both constructions (3) gives enough singleton slots and the edge count is $2h+e+(l-h)=k$.

For any receiver different from $u$, the vertex $u$ is repeated in $v'$ since its graph degree is three. Every old repeated vertex other than the receiver is still repeated. If a repeated vertex is the receiver, its double-edge partner is unchosen and becomes repeated. This gives more than $h$ repeated vertices in all cases, so the terms vanish.

For receiver $u$ the double edges consume both endpoints. All leaves must be chosen and the inner vertex of a subdivided arm must also be chosen, since otherwise the number of repeated positions would increase. The result is $v'=v$ in either construction. The donors are exactly $J\cup P$, and the assignments only interchange parallel edges. This proves (6).

## 5. The character on all other slots

Use distinct $p,q,r$ in $I$ and $D-1$ labels $J$ in $Z$. Put
$$
                            W=T_J E_{up}E_{uq}g .
$$
The $D-1$ donors of degree $D$ followed by two of degree $D+1$ are strict transfers into $u$. For the factorial monomial metric,
$$
     \|E_{ij}f\|^2-\|E_{ji}f\|^2
                    =(\deg_j f-\deg_i f)\|f\|^2 ,
$$
so every strict step is injective. By (6), $E_{ur}W=0$. The two degrees are now equal to $D+1$, so $E_{ru}W=0$ as well.

For $j\in Z\setminus J$ the second line of (6) gives $E_{uj}W=0$ since here $e\ge1$. Also $E_{us}W=0$ for any $s\in I\setminus\{p,q\}$. Take the commutator with $E_{ru}$, then commute the resulting root operator through the strict steps and cancel them. We obtain
$$
            E_{rj} g=0\quad (r\in I,\ j\in Z,\ e\ge1),\qquad
            E_{rs} g=0\quad (r,s\in I,\ r\ne s).                        \tag{7}
$$
The first assertion as written requires $e\ge1$ to choose $J$ avoiding $j$. The second requires four singletons, available by (3) for $h\ge1$ and by $l=18$ otherwise. Thus the group on $I$ acts by $\det^{D+1}$. Transpositions there act trivially on $g$ since $k$ is even, so $D+1$ must be even. This rules out even $b$.

At odd $b$ we treat the possible $e=0$ exception separately below. First let $e\ge1$. For the group on $I\cup Z$ use the ordering with $I$ first. All types present on $g$ have the form
$$
                        \big((D+1)^l,\nu\big),\qquad \nu_1\le D+1,
$$
where $\nu$ gives a type on $Z$. Indeed (7) kills the operators from $Z$ into $I$. Taking highest vectors on $Z$ in this kernel gives highest vectors on the whole group. The weight on $Z$ is $(D^z)$ with trivial permutation character. Dualize the type there and twist by $\det^{D+1}$. This is polynomial with weight $(1^z)$ and trivial permutation character, since $D+1$ is even. By the multilinear case of Schur–Weyl duality the complementary type is $(z)$. Hence the only possible type on the $a-h$ slots is
$$
                 \big((D+1)^{a-h-1},D+1-z\big)
                   =\big((D+1)^{a-h-1},2-e\big).
$$
Interlacing with $\theta$ gives $e\le2-\delta$ and
$$
       \theta_{h+1}\le D+1,\qquad \theta_{a-h-1}\ge D+1 .
$$
Since $h\le e$, this is precisely the claimed restriction on deviations from $b+1$.

Finally $e=0$ is impossible. Every nonzero list is then squarefree, by maximality of $h=0$. For $i\in I$ take the coefficient corresponding to $v-\epsilon_i$ in (4), multiply by the coordinates of $z_i$ and sum. With $p=p_v$ this gives
$$
             (d_0+1)p+(-1)^{k+\delta}\sum_{j\in Z} E_{ij}s_{ij}p=0 ,
$$
where $s_{ij}$ interchanges two arguments. All moves onto another singleton give zero. On the determinant space of $I$ in $p$, with character $\det^{d_0+1}$, the compression of $E_{ij}s_{ij}$ has norm at most one. This is [formula (12) of the omission calculation](../omission-blocks/Proof.md#5-a-bound-from-the-zero-slots), using only the determinant character and the degree $d_0$ at $j$. More explicitly, the types on $I\cup\{j\}$ are $((d_0+1+m),(d_0+1)^{l-1},d_0-m)$ for $0\le m\le d_0$, and the compressed scalars have magnitudes $(l+m)/\binom{l+m}{l-1}\le1$ at $l=18$. Taking the inner product with $p$ requires $d_0+1\le z=D-1=d_0+\delta-1$, impossible for $\delta\le1$. This completes Theorem 2. $\square$

## 6. A bound on lost copies at odd width

Continue under the hypotheses of Theorem 2 at odd $b$. Put $c=b+1$. Write $\alpha$ and $\sigma$ for the ordered positive excesses and deficits from $c$ among the first $a-1$ rows. If the length tests of Theorem 2 fail, no copy of type $\lambda$ is lost. Otherwise pad both lists to two entries. Let
$$
                 m=\min(\alpha_1-\alpha_2,\sigma_1-\sigma_2).
$$
If $\delta=0$, let $B$ count the integers $j$ with
$$
                    0\le j\le m,\qquad
                    \alpha_2+D+1-\sigma_1+j\text{ even}.
$$
If $\delta=1$ set $B=0$. Put $A=1$ if the type $\big((D+1)^{a-2},1\big)$ interlaces $\theta$ under deletion of one slot, and $A=0$ otherwise.

**Proposition 3.** The multiplicity of type $\lambda$ in $\ker M$ is at most $A+B$. In particular $S-T\le A+B$, with $A+B\le1$ if $\delta=1$ and $A+B\le 2+\lfloor m/2\rfloor$ otherwise.

Use highest vectors $F$ on the letter side. The single form using the first $a-1$ letter coordinates now suffices for detection. Indeed expand any product of cofactors by the missing letter coordinates. If coordinate $i$ is missed $n_i$ times, the residual weight is $\lambda-(k^a)+(n_i)_i$. Dominance by $\theta$ is necessary after projection. Already the first $a-1$ coordinates force $n_a=k$. Thus only the stated form can contribute. Its projections are highest vectors of weight $\theta$, identified with the slot module $\mathbf S_\theta$ by Cauchy.

On the kernel, the maximum possible $h$ is two, and it is at most one for $\delta=1$. If this maximum for an input is two, the minimum $e$ at $h=2$ is two by Section 5. Consider the linear map evaluating at one fixed list with two twos and all other positive entries one. Permutation symmetry and the minimum assertion show that an input lost by this evaluation has $h\le1$ for every nonzero projection. Any nonzero evaluation on the full kernel has, on the $a-2$ nonrepeated positions, the type
$$
                        \chi=((D+1)^{a-3},0)
$$
and the fixed vector conditions of (7). They specify a single line in that type. Indeed its block highest space has the determinant on $I$ and the complement of a row on $Z$, with multiplicity one at the required weight. To see the block assertion, the common kernel of all operators from $Z$ to $I$ in an irreducible is generated by its highest vector under the two diagonal blocks. Their highest vectors there are highest for the full group as well.

For $\delta=0$ the multiplicity space of $\chi$ on the remaining two labels has skew character $s_{\theta/\chi}$. The diagram is a disjoint union on separate rows and columns of $\alpha$ and
$$
                  \beta=(D+1-\sigma_2,D+1-\sigma_1) .
$$
Indeed rows three through $a-3$ of $\lambda$ equal $b+1$. Thus this character is $s_\alpha s_\beta$. In two variables its summands have second part $\alpha_2+\beta_2+j$ for $0\le j\le m$, once each, by the two-variable product rule. Their total degree is $2(D+2)$. On the weight $(D+2,D+2)$ a transposition acts by the sign of the parity of the second part, by factoring out the determinant. The two repeated labels are interchangeable, giving exactly the upper bound $B$.

On the remaining kernel of this evaluation, or on the whole kernel for $\delta=1$, a nonzero input has maximum $h=1$. Its minimum $e$ is one. Indeed if $v_i\ge3$ is the unique repeated entry at this minimum, take the coefficient corresponding to $v-\epsilon_i$ in (4). Adding a unit on $I$ raises $h$, and adding one on $Z$ lowers $e$ at fixed $h$. We would again obtain zero derivatives in slot $i$, which is impossible. Thus evaluation at one list with a single two and all other positive entries one is injective here. The same single-line argument on the other $a-1$ labels, now of type $((D+1)^{a-2},1)$, gives the bound $A$ by one-step interlacing. This proves Proposition 3. $\square$

## 7. Examples with positive source

For $w\ge17$ take $b=7w-6$ if $w$ is odd and $b=6w+4$ if $w$ is even. Put $r=14$ or $13$ respectively and $q=(b-3-r)/2$. Start with $q+r$ rows equal to $b+w$ and $q$ equal to $b-w$. Reduce one of the long rows by $30$ or $w+10$ respectively, sort, and append $18,0$. The total is $ab$, the first row has excess $w$ and the penultimate row is exactly 18. All parts are even, with more than eight above $b$, so both the finite comparison and the map test apply. For odd $b$ there are more than two above $b+1$.

For positivity use the diagram of half the row lengths. Label its boxes cyclically from 1 to $a$, going down the columns in sequence. Each column uses distinct labels. Take the product of the corresponding minors on the initial letter rows, square and average over the slots. The result is highest of type $\lambda$, has degree $b$ at each label and is nonzero by evaluation on general real arguments.

Here are two smaller instances with the same penultimate row. Zeros are shown explicitly.
$$
 \begin{array}{c|c|r|r}
 (a,b)&\lambda&S&T\\ \hline
 (27,28)&(30^{24},18,18,0)&1&219\\
 (38,39)&(42^{34},18^3,0)&407&7\,615\,378\,811\,506
 \end{array}
$$
The [Python calculation](examples.py) and [C++ calculation](odd.cpp) use complementary partitions at the even width $\lambda_1$. For the source, take the complement in $a$ rows and extract its multiplicity in $h_a[h_w]$. For the target take the complement in $b$ rows and use $h_b[h_{w+1}]$. This follows by dualizing the slot type, taking the determinant twist by $\lambda_1$ and using Cauchy on the equal-weight permutation invariants. The even twist preserves their permutation character. After complementing, count monomials in a symmetric algebra and alternate the weights with the Weyl denominator.
