# The first two rows on the scale of the lower-row variation

Research draft, 1 January 2027. Work in characteristic zero. The proof is a proposed extension of earlier project drafts. Independent review and formal verification are pending.

Let $b=a+g\ge a\ge4,\ \lambda=(A,B,\nu)\vdash ab$. We call
$$
              S=[s_\lambda]h_a[h_b]>[s_\lambda]h_b[h_a]=T_b
$$
a failure. By Pieri a failure has height at most $a$. For such shapes pad $\nu$ to length $m=a-2$, let $z$ be a median of these rows and put
$$
                     M=\frac1a\sum_{i=1}^m|\nu_i-z|,
                  \qquad P=1+M+g .
$$

## 1. Statement and reduction

**Proposed theorem.** Along all failures as $a\to\infty$,
$$
                    \boxed{\quad A=O(aP).\quad}                    \tag{1}
$$
In particular $B=O(aP)$, and $|a-z|=O(P)$ as well. There is no condition on the third row or on the rate of growth of $M$. The constants and onset are not evaluated. This is an ordinary multiplicity comparison.

**Absolute consequence.** In particular at every height and gap, all sufficiently large failures satisfy
$$
             A=O(a^{3/2}),\qquad A=O(\lambda_3+a^{4/3}).              \tag{1a}
$$
Indeed [the absolute row estimates, Corollary 2](../absolute-rows/Absolute.md#1-a-product-and-a-family-of-bounds) give $aM=O(a^{3/2})$ by starting at row three. Starting at row four gives $aM\le|\lambda_3-c|+O(a^{4/3})$ for some $0\le c\le2a$. In each case minimizing over centers can only decrease the bound. Use $g=a^{o(1)}$ from the [polynomial-gap corollary](../corner-response/Proof.md#1-statements). Thus (1) implies (1a). The first conclusion makes the first part at most a fixed multiple of $a^{3/2}$ even when both the second and third rows exceed $a$.

The [finite middle-interval theorem and its consequences](../middle-interval/Proof.md) give
$$
          |a-z|=O(P+B/a),\qquad A=O(B+aP).                           \tag{2}
$$
We first use the lower median there. Any other median differs from it by $O(M)$ since at least half of the rows lie on either side of a median. We will eliminate the dependence on $B$ from (2).

Write $K=B-a-1,\ k=K/a,\ q=\nu_1,\ e=a-q$. If $B/(aP)$ is unbounded on failures, pass to a sequence with $P=o(k)$. We have $g\ge1$ by equality at $b=a$. By the [polynomial-gap corollary](../corner-response/Proof.md#1-statements),
$$
 \begin{gathered}
 k\longrightarrow\infty,\qquad k=o(a),\qquad z\sim a,\qquad
        g=a^{o(1)},\\
 Q=\lfloor19a/20\rfloor,\qquad
 L=\max(1,\#\{i:\nu_i\le Q\})=a^{o(1)} .
 \end{gathered}
$$
In addition $L=O(P)$, since $z-Q$ is at least $a/25$ eventually. By the explicit implication $a-z<128L_{\rm mid}$ of [the middle-interval argument](../middle-interval/Proof.md#4-consequences-and-a-family) when the lower median is below $a$, we have $a-z\le 200k$ eventually. Here $L_{\rm mid}=1+(B-z+aM+(g+1)z)/a=(1+o(1))k$. Use
$$
          T=\lfloor\sqrt{kP}\rfloor,\qquad
          P=o(T),\qquad T=o(k),\qquad k\le 4T^2 .
$$
The width satisfies $Q\le q\le z+aM=o(aT)$. Thus $q=o(K)$ and $T\to\infty$. We have
$$
                       (g+1)\log a=o(T\log(a/T)).                 \tag{3}
$$
For $T\le\sqrt a$ this follows from $g=o(T)$, and otherwise from $g=a^{o(1)}$.

We modify the [two-projection argument](../logarithmic-window/Large.md), denoted below by Large. It previously required $M+g=O(\log a)$ and $k/\log a\to\infty$. The [assignment lemma](Clocks.md) handles short initial intervals even for slow growth, and also allows $k$ near the top of its range $o(a)$. A new term in the permitted scalar degrees will absorb the cost of rare batches.

## 2. The intermediate dimension

Use the [binary model](../transverse-weights/Binary.md#1-binary-columns-and-complementary-weights) with the first two letters as the leading ones, and all other letters transverse. The target has $b$ labels consisting of two anchors $z_1,z_2$, the $m$ ordinary labels and $g$ further marks $y_1,\ldots,y_g$. Put
$$
     \omega=(q-\nu_m,\ldots,q-\nu_1),\qquad
         \beta=(q^g,\omega),\qquad
     W=\operatorname{sgn}^q S_\beta(\mathbb C^{b-2})^* .
$$
Take the coordinate covectors at the nonanchors as the basis directions for the Schur functor. At weight $w$ counting these directions put $D_i=e+w_i$. The twist refers to ordinary permutations. Include as separate indexing data a set $I$ of ordinary labels. Use the whole direct sum of the following weights and sets, permuted simultaneously,
$$
 \begin{array}{ll}
     D_{y_j}\ge0.2a,&1\le j\le g,\\
     0\le D_i\le1000T+4000+g,&i\in I,\\
     D_i\ge1000T,&i\text{ ordinary outside }I.
 \end{array}                                                         \tag{4}
$$
The scalar caps at the marks are zero. At the ordinary labels put
$$
 m_i=\begin{cases}
      \min(D_i,2T),&i\in I,\\
      \lfloor0.88\min(D_i,2k)\rfloor+
              \lfloor0.01(D_i-1000k)_+\rfloor,&i\notin I .
     \end{cases}                                                     \tag{5}
$$
Let $\mathcal J$ be the ordinary permutation invariant dimension of the direct sum pairing the spaces in (4) with all scalar monomials under (5), without a condition on total scalar degree.

By majorization the effective list on the $m$ ordinary source labels at any weight of $S_\omega$ is in the convex hull of permutations of $(a-\nu_m,\ldots,a-\nu_1)$. Its mean is
$$
                     \frac{A+B-2a-ag}{m}\ge (2-o(1))k ,
$$
and its mean absolute deviation about its mean is at most $2aM/m$. For the target add $g$ entries equal to $a$ before applying majorization. The mean stays at least $(2-o(1))k$, and the mean absolute deviation is $O(M+g)=o(k)$. Consequently on either side all but $o(a)$ ordinary labels have effective degree at least $1.9k$. In particular $|I|=o(a)$ in (4).

For the target the total above the new threshold satisfies
$$
           \sum_i(D_i-1000k)_+
               \le ag+\sum_{j=1}^m(a-\nu_j-1000k)_+
               \le ag+aM=o(K).                                     \tag{6}
$$
Here we used $a-z\le200k$, and the sum on the left is over nonanchors. The caps satisfy $m_i\le0.88D_i$ outside $I$ and
$$
                      \sum_i m_i\le1.76K+o(K).                       \tag{7}
$$
These two bounds will suffice in the binary part.

## 3. The source comparison

We show
$$
                   \mathcal J\ge\exp(cT\log(a/T))S                 \tag{8}
$$
for some fixed $c>0$. On the source set two transverse columns to zero, retaining the first two rows everywhere. This is injective by the [binary change of variables](../transverse-weights/Binary.md#2-the-source-after-two-transverse-evaluations). Record the two special second-letter exponents at cost at most $(b+1)^2$. At a complementary weight $v$ in the sign twist of $S_\omega$ on the ordinary coordinate covectors the remaining second powers satisfy
$$
       \sum_i b_i\le B=(1+o(1))K,\qquad
       0\le b_i\le F_i+g,\qquad F_i=e+v_i .                          \tag{9}
$$
Use the tags of [Large, Section 1](../logarithmic-window/Large.md#placing-the-scalar-exponents).

* For $F_i<1000T$ use the exponent $b_i$ itself as a deficient tag. It is below $1001T$, and its cost per label is $4000$ when $b_i\ge T$, zero otherwise.
* For $F_i\ge1000T$ divide $b_i=x_i+c_i r_i$, with $r_i=\lfloor0.8\min(F_i,2k)\rfloor$, $0\le x_i<r_i$. Use the tag $(x_i,c_i)$ with cost $c_i$.

The total cost $W_0$ is at most $0.68a$ eventually. The sites with $F_i\ge1.9k$ cost at most $B/(1.52k-1)$ together. On the remaining nondeficient sites the quotient is at most one, and the number of all remaining sites is $o(a)$. The tag and $v_i$ recover $b_i$. Thus at each histogram the ordinary invariant dimension is bounded by the invariants for the tag stabilizer in the old complementary space, retaining (9) at the reconstructed exponents. The code $2(x_i+\lceil2k\rceil c_i)$ for a nondeficient tag and $2b_i+1$ for a deficient one have total at most $6K$ counting repetitions.

Peel $\lfloor T/4\rfloor$ nondeficient zero-color labels into separate singleton classes, using the largest classes first and leaving them nonempty. At least $0.3a$ such labels are available among at most $\lceil2k\rceil=o(a)$ classes, so $O(1+Tk/a)=o(T)$ classes suffice. Record donor indices and counts, using a fixed order to restore the peeled labels. The stabilizer is refined, which can only increase the dimension. At most $5\sqrt K$ classes are now occupied by the code sum and $T=o(\sqrt K)$.

Apply [the assignment lemma](Clocks.md). Its projections onto good residual chains are jointly injective and commute with coordinate weights and tag stabilizers. The assigned positions are the new scalar exponents. As in [the first-row construction](../transverse-weights/Direct.md#5-putting-the-colors-in-the-top-row), record the catalogue index, the exceptional tags and the peeling data. At each output the logarithmic cost is at most
$$
         (2\delta+o(1))T\log(a/T)+O(T+\log a),\qquad \delta=10^{-3}.
$$
In particular for $j\le\delta T$ exceptional old tags the sorted distinct codes give at most $\binom{6K+j}{j}/j!$ choices, using $K\le a^2$. The peeled exceptions cost $O(T)$ bits and the donor indices are an $o(T)$-subset of a range of size at most $a$. This count is valid even when $T$ is a large sublinear function of $a$.

For each good branch, put the assigned colors into a new top row of length $q$, adding the direction $y_1^*$. In detail let $C_s$ be their cumulative sum, starting with zero at the exceptions, and $\mu_s$ the residual shape on the ordinary labels still present at stage $s$. Then
$$
        C_s\le 1.01\cdot1.1 f_s W_0
                \le 1.01\cdot1.21\gamma_{s-1}\cdot0.68a
                \le0.9\gamma_{s-1}Q
$$
through the last geometric stage. The total cost is at most $1.01\cdot0.68a$, leaving $0.81Q-1.01\cdot0.68a\ge Q/20$. Thus the target residual types $(q-C_s,\mu_s)$ give a detached top strip in every charged batch by the projection bounds in the lemma. On the exceptions the skew space is unchanged. In a batch the top strip contributes a symmetric power, in which we take the monomial orbit of the assigned colors. At a position its stabilizer is precisely the refinement by original tags. Frobenius reciprocity therefore recovers the old invariant dimension with sign twist. At fixed record the positions determine the batches, and the color orbits distinguish input histograms. Deleting the new first row recovers the old chains. All these comparisons respect the individual weight constraints by torus equivariance, with the assigned colors added to old complementary weights.

On the terminal labels the remaining row has room for all symmetric powers through $\lfloor Q/20\rfloor$ by one-coordinate branching and Pieri, as in [the orbit calculation](../carrying-exponents/Orbits.md#4-the-first-row-carries-the-colors). The at least $T/100$ terminal singletons are fixed individually. This gives the additional factor
$$
           \binom{\lfloor Q/20\rfloor+\lceil T/100\rceil}
                        {\lceil T/100\rceil}
              \ge\exp((T/100)\log(a/T)-O(T)).
$$
The effective degree at $y_1$ remains at least $0.26a$. Adjoin each other mark at weight $q$ by one-coordinate branching, giving $D_{y_j}=a$ there.

The deficient set $I$ is determined at fixed output and record. Increase the complementary degree there by $g$ using $\prod_{i\in I}\prod_{j=1}^g E_{i,y_j}$, transferring one unit per pair. These commuting operations are injective on the whole weight range by the two-coordinate strings, since each donor loses only $|I|=o(a)$ and each receiver ends at most at $1000T+4000+g=o(a)$. The common shift respects stabilizers and distinct weights. Each deficient scalar position is at most $b_i\le F_i+g\le D_i$ and below $2T$.

The other positions have the following bounds from the lemma.

* The peeled or exceptional nondeficient positions are below $4T$. The usual placements obey $p_i\le1.02x_i+6T\le0.816\min(F_i,2k)+6T$. These fit (5) since $F_i\ge1000T$ and $T=o(k)$.
* In early batch $j$ numbered by decreasing probability the extra position is $\lceil4k\rceil+j$. The assigned color is at least $10^6(k+j)$, so $D_i\ge10^6(k+j)$. The second term alone in (5) covers that position. This is where the additional cap is used.

Thus (4) and (5) hold. Summing at fixed record and then using joint injectivity over records proves (8), since the terminal gain exceeds the recording and polynomial costs by a fixed positive multiple of $T\log(a/T)$ in logarithm.

## 4. Checking the binary comparison

We use [Large, Sections 2–5](../logarithmic-window/Large.md#2-three-binary-reserves) on this new $\mathcal J$. We give the parameter checks because the bound on every individual scalar power by $1.76k$ is no longer available. We need
$$
                   \mathcal J\le\exp(O((g+1)\log a))T_b .            \tag{10}
$$

Let $J=\{i\in I:D_i<55T\}$, $G=\{i\text{ ordinary}:D_i\ge1.9k\}$, $n=|G|\sim a$. They are determined by the indexing data and $G\cap I=\varnothing$. Fix (3) of Large, $n$ and $\sum m_i$ at polynomial cost. On each orbit of sets work with one representative $J\subset I$. On an orbit of weights the stabilizer preserving the two sets permutes factors with equal caps. The reserves of Large are zero on $J$, $50T$ on $I\setminus J$ and $114T$ outside $I$.

For the [two anchor filters](../transverse-weights/Direct.md#6-giving-both-anchors-a-binary-degree) put
$$
 t=\lfloor T/100\rfloor,\quad
 m'=\lceil(114T-e)_+/t\rceil,\quad R'=m't,\quad
                    d_0=(m-|I|-m')t .
$$
We have $m'=o(a)$ since $q=o(aT)$. Thus the two disjoint subsets of $m'$ ordinary donors outside $I$ exist, and when $m'>0$ each possible donor has $w_i\ge1000T-e\ge R'+t$. The specialization $X_I=0$ inside the complementary map preserves generic injectivity by the same donor calculation. Nothing here depends on the scalar powers. The available degrees after the filter are $D_i-2t$ at ordinary sites outside $I$, $e+R'$ at the anchors, and $D_i$ at $I$ and the other marks. All are at most $a$.

Use $T_1=\lfloor k/40\rfloor$ on $G$. The remaining degrees $b_i^*$ of Large are nonnegative, using $m_i\le0.88D_i$ on ordinary labels outside $I$, $114T+2t\le0.115D_i$ there and $T=o(k)$ on $G$. On $I$, (5) is the old cap. With $r_i'$ denoting the three reserves combined at site $i$, the total slack for the graph satisfies
$$
 u'=2(B-q)-2d_0-\sum m_i-\sum r_i'-nT_1\ge0.18K
$$
eventually, by (7), $T=o(k)$ and $q=o(K)$. Also $\sum_{i\in I} b_i^*=o(K)$ by (4). Thus the squared-bracket construction with no edge internal to $I$ and its nonzero specialization from [Large, Section 3](../logarithmic-window/Large.md#3-filling-the-remaining-degrees) still apply. It uses $3b\le l\le3b+3$ with $l\equiv u'\pmod4$, which is $o(K)$.

For the scalar string estimate, the [variance calculation](../transverse-weights/Direct.md#7-binary-degree-at-the-effective-cap) bounds the variance on a stabilizer factor of size $h'$ and common cap $c_*$ by $c_*h'(h'+2c_*)/12$ on each occurring type. Summing these bounds over the factors gives at most
$$
                   \sum_{h',c_*} c_*h'(h'+2c_*)/12
                        \le (a/4)\sum_i m_i=O(aK)
$$
since both $h'$ and $c_*$ are at most $a$. Each binary string of order $s$ contributes variance $s(s+2)/12$ about the common midpoint. Therefore only $O(1/k)=o(1)$ of the dimension has $s>nT_1/20$. The small strings suffice at a constant loss, fixing $s$ and accounting for its length at polynomial cost.

The three tests of [Large, Sections 4–5](../logarithmic-window/Large.md#4-three-layers-of-tests) now give (10). To detail the hypotheses, the symmetric probes on $G$ have order $s+l\le nT_1/10$. The marker probes on $b'=b-|I|\sim a$ sites handle order at most $b'(g+2)+2d_0\le b'(60T-g-2)/10$, since $g=o(T)$. The final probes have order $4Tb'\le50T(b-|J|)/10$. All three per-site probe degrees tend to infinity and are sublinear in their site counts. The congruences use the even reserves and the same binary degree identity as in Large. The free indices distinguishing the marks have dimension at most $(2b')^{g+2}(d_0+1)^2$. The other tests, strings and choices cost polynomial factors.

Recovery first isolates $J$ by transverse degrees above $a-55T$, then $I$ by reduction modulo $s_i^{4T}$ on $I\setminus J$ on the binary chart. In the last step the order bound needed on the recovered scalar polynomial at those sites is still $2T<4T$. The enlarged caps are entirely outside $I$, whose complement provides the free variables for the marker and anchor probes. Thus the same proof of joint injectivity applies.

Now (3), (8) and (10) contradict $S>T_b$. This proves $B=O(aP)$, and (2) proves (1). $\square$

## 5. Example and scope

Take $a$ odd, $b=a+1$, choose an even integer $B\sim a\sqrt{\log a}$, and let $D_0$ be the least odd integer at least $3\sqrt{\log a}$. Set
$$
              \nu=((a-D_0)^{a-2}),\qquad A=ab-B-|\nu| .
$$
Then $M=0$, $A\sim2a\sqrt{\log a}$ and the shape is a partition eventually. Both $A$ and $B$ exceed the scale $aP$ by divergent factors, while each is $o(a\log a)$. All parts and $b$ are even, so the [real-square construction](../short-row-prefix/Proof.md#3-a-finite-example-and-a-family) makes the source positive. One can also replace the last $t=\lfloor\log\log a\rfloor$ parts by zero and add their total to $A$. Then $P=O(1+t)=o(\sqrt{\log a})$, retaining the comparison eventually.

The estimate still permits failures with $A,B$ comparable to $aP$ or smaller. It does not bound $M$ by a constant and does not provide a numerical onset. The unrestricted ordinary conjecture remains open.
