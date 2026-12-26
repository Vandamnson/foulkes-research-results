# Any fixed lower offset with upper edge three

Research draft of 26 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification of this argument and its project inputs are pending. Work in characteristic zero.

## 1. Results

For $1\le a\le b$ and $\lambda\vdash ab$ put
$$
                  S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Pad with zeros through row $a$. More than $a$ positive parts gives $S=0$ by Pieri.

**Theorem 1.** Fix nonnegative integers $L,r$. There are $\eta>0$ and $a_0$, depending only on $L,r$, such that
$$
       \boxed{\quad a\ge a_0,\qquad
           \sum_{i\le a-r}\operatorname{dist}(\lambda_i,[b-L,b+3])
                         \le\eta a\quad\Longrightarrow\quad S\le T .\quad}
$$
The constants are nonexplicit. This extends the [upper edge two](../upper-two/Proof.md) to three for all fixed lower offsets. The [transfer with tails](../tail-transfer/Proof.md) gives arbitrary fixed upper offsets at lower edge $b-2$. The unrestricted comparison remains open here.

Here is the effective result used in the proof. For $m\ge2$ put
$$
    p=b-m,\quad k=m+3,\quad c=\binom k2,\quad
    n=\binom k3,\quad N=n-1-3m,\quad u=N+1,\quad
    t=9u+m+4,\quad L_*=2u+n(t-1)+1 .
$$
Count through row $a-1$ and set
$$
       E=\sum_{i<a}(p-\lambda_i)_+,\quad H=\sum_{i<a}(\lambda_i-b-3)_+,
       \quad D=E+H,\qquad g_1=\#\{i<a:\lambda_i>p\}.
$$

**Theorem 2.** Suppose $b=a+1$ is even, $\delta=\lambda_a\le2$ and
$$
              a\ge m+14+3c+10D+2L_*,
       \qquad a-g_1\ge D+c+2+2N .                                         \tag{1}
$$
There is an injection between the ordinary source and target highest multiplicity spaces in the signed model. In particular $S\le T$.

The estimates are conservative. They permit a moving $m$ with polynomial cost in $m$ in both inequalities. In particular, along even consecutive powers with $\delta\le2$, $m=o(a^{1/6})$, $D=o(a)$ and $\liminf (a-g_1)/a>0$, the injection applies eventually because $L_*=O(m^6)$. For $m=2$ use the [smaller effective bounds](../tail-transfer/Proof.md#1-results) when desired.

**Deduction of Theorem 1.** Negating it gives failures with $a\to\infty$ and displayed cost $o(a)$. The [two-short-row reduction](../two-short/Proof.md#1-result) gives even $b=a+1$, $\delta\le2$ and sublinear cost through row $a-1$. If $L\le1$ the [singleton result](../singleton/Proof.md) applies. Otherwise start at $p=b-L$. Pass to limits of the fractions of counted positions above each of the finitely many reference lengths up to $b-1$. As long as the fraction above $p$ tends to one, raising $p$ by one increases the deficit by $o(a)$. If we reach $b-1$ use the singleton result. Otherwise $p=b-m$ with $m\ge2$ fixed, $D=o(a)$ and $g_1/a$ tending to a number strictly below one. Theorem 2 applies. $\square$

## 2. Shifting the site sizes

For Theorem 2 let $\alpha,\beta$ be the sorted positive excesses and deficits from $p$ among the first $a-1$ rows, and let $\Gamma=\alpha'$. Use
$$
       q=\max(k,\ell(\Gamma)),\quad U=\mathbb C^q,\quad
       Z=\langle X,W_1,\ldots,W_{\ell(\beta)}\rangle,\quad
       F=\mathbb C Y\oplus Z,\qquad \kappa=(p-\delta,\beta) .
$$
Order $Y$ first. Then $\Gamma_1=g_1$, $\sum_{j>k}\Gamma_j=H$, $|\beta|=E$ and $|\Gamma|=am+p-\delta+E$.

Use the [signed model](../sliding-window/Proof.md#3-the-model-and-the-tight-inequalities) on $a,b$ sites. At size $i$ the source and target generators are
$$
   \operatorname{Sym}^{i-m} Z\otimes\bigwedge^i U,\qquad
   \operatorname{Sym}^{i-m+1} F\otimes\bigwedge^i U,\qquad
                         \text{parity }i-m\bmod 2 .
$$
Negative degrees are omitted. Indeed $p$ has the parity of $m$ since $b$ is even. The original length tests hold since $1+\ell(\alpha)+\ell(\beta)\le a$ and the target has one more site and one more deficit row. Take highest labels $\Gamma$ on the row space and $\kappa,(p,\kappa)$ on the cores. As in the [combined alphabet argument](../tail-transfer/Proof.md#2-combining-the-alphabets), impose all contractions $B_j^C$ with one-site action $\partial_C\otimes\iota_j$ for each core letter $C$ and row position $j$.

The map again multiplies by $Y$ at each old site via $\Phi$, adds one generator on a volume $\Omega\in\bigwedge^q U$, applies the product of the new odd contractions and projects on the core isotypic component,
$$
       f\longmapsto
       \Pi_{(p,\kappa)} B_1^Y\cdots B_q^Y
              \big((Y^{q-m+1}\otimes\Omega)\,\Phi(f)\big).                \tag{2}
$$
Its $Y$ count is $a+q-m+1-q=p$. The old contractions pass through $\Phi$ and kill the added generator. All contractions anticommute and their joint kernel is invariant under the full core group. The volume cancels the row determinant of the contraction product. Thus this gives the required highest labels and count.

Extract outputs with $m+2$ sites of size $m-1$. These are exterior generators with constant core. If $h$ old sites are hit then each is hit once and the added site finishes at size $h$, with core $Y^{h-m+1}$. If $h=m-1$, even including that site we could have at most $m$ sites of size $m-1$. Thus $h\ge m+2$, and all $m+2$ extracted sites come from old size $m$.

The case $h=m+2$ leaves the added site of size $m+2$ with pure cube $Y^3$. Keep that factor distinguished for the moment. If $h>m+2$, then among the remaining sites other than the added one exactly $h-m-2$ have lost their $Y$. This is precisely item 2 of the [separation test](../tail-transfer/Test.md#1-statement) after replacing every size $i$ by $i-m+2$.

## 3. A nonzero derivative

Choose any nonzero component of a source highest vector by full site sizes. A site using a row position beyond $k$ or a $W$ letter is exceptional. There are at most $D$ such factors by weight. Separate these counts and the sizes, choosing a nonzero piece. This preserves highest weight for the first $k$ row positions.

Among nonexceptional sites the two commuting sizes are $m,m+2$, with counts $L_0,M_0$. The exterior sizes $m+1,m+3$ have at most $c,1$ factors respectively. In the low commuting factor take an irreducible type $\xi$ used by the piece. The high factor is $\operatorname{Sym}^{M_0}(\bigwedge^{k-1}\mathbb C^k)$, a dual symmetric power with determinant twist. By dual Pieri the first part in their tensor product is at least $\xi_2+M_0$. Indeed tensor first with the dual symmetric power, which removes a horizontal strip with interlacing (allowing a negative last part), and then add $M_0$ to every part. This follows from ordinary Pieri by adjunction after a determinant twist.

The other factors are polynomial for this row group, so containment gives $g_1\ge\xi_2+M_0$. Projection to a used low isotypic component commutes with the total action on these $k$ positions. Consequently every such component satisfies
$$
       L_0-\xi_m\ge L_0-\xi_2\ge L_0+M_0-g_1
               \ge a-D-c-1-g_1>2N ,
$$
using $m\ge2$. Also $2M_0\le p-\delta+E$ by total core degree. Hence
$$
           2L_0\ge 2(a-D-c-1)-(p-\delta+E)
               \ge a+m-3-2c-2H-3E\ge 2L_* .
$$
By the [minors lemma](Minors.md) some order-$(m+2)$ minor of contraction by the alternating form of partial derivatives acts nontrivially on this piece. The lemma also applies with all remaining factors as coefficient spaces.

To see these operators directly in (2), keep the size-$(m+2)$ factor separate at $h=m+2$. Prescribe its row coordinate $J$, an $(m+2)$-subset. The contractions in the complement of $J$ must act on the added volume. The remaining contractions must hit old size-$m$ sites. Prescribe the extracted exterior factors by an ordered list $\mathcal I$ of $m+2$ different $(m-1)$-subsets. With $x_S$ the variables for the old size-$m$ sites, this coefficient on the remaining old sites, after stripping their inserted $Y$ letters, is
$$
             \pm\frac{(q-m+1)!}{3!}\det C(\partial_x)_{J,\mathcal I}\,f .
$$
Here one takes the indicated component by full old sizes. Indeed split each odd contraction into its two actions before multiplying the added factor into the old product. On old size-$m$ variables, which commute, the one-hit operator with index $i$ is the sum of exterior output variables indexed by $I$ times $C(\partial_x)_{i,I}$. A hit site cannot be hit again. Alternating the output variables gives the determinant, and the contractions on the added site give the displayed factorial and the wedge on $J$. The overall sign depends on the chosen orders.

Use $J,\mathcal I$ within the first $k$ positions. The derivatives then remove only nonexceptional low factors. They leave every other count unchanged, so the chosen nonzero piece cannot cancel with other counts. Thus the distinguished tensor is nonzero on the full old size component. Its old core highest type after stripping the insertions is $\kappa$, since the derivatives touch only factors of core degree zero. This last assertion uses the full size component before separating the exceptional data.

## 4. The core projection

In this full component write $n_m,M$ for the old counts of sizes $m,m+2$, including exceptional sites, and set $L=n_m-(m+2)$. Let $z$ count all other old sites and $B$ sum $i-m$ on them. Then
$$
 \begin{aligned}
     n_m+M+z&=a,\qquad 2M+B=p-\delta+E,\\
          z&\le c+1+D,\qquad B\le c+3+3D+H .
 \end{aligned}
$$
The nonexceptional exterior sites contribute at most $c+3$ to $B$. A site with $v$ later row positions contributes at most $3+v$, and the total of $v$ is $H$. These estimates imply
$$
 \begin{aligned}
    2(L-E-B)&=a-m-5+\delta-3E-B-2z
                    \ge a-m-10-3c-6H-8E,\\
    2(M-4E-5)&=a-m-9-\delta-7E-B
                    \ge a-m-14-c-4H-10E .
 \end{aligned}
$$
Both are nonnegative by (1). There are $a-(m+2)=p-3$ remaining old positions. After the shift of sizes in Section 2 these are exactly the parameters of the [separation lemma](../tail-transfer/Test.md#1-statement).

Fix the output counts, including the $m+2$ extracted exterior factors, and embed each size into ordered tensor powers by averaging with the required sign. Consider first $h=m+2$. The output counts then determine the full input counts, and the added position can be any of the size-$(m+2)$ positions. Those positions commute. For a fixed placement at the last such position, the tensor is a nonzero multiple of the distinguished tensor of Section 3 in the ordered embedding. Indeed one is averaging over placements of the added factor, with the old factors already symmetric in that size. Each other size uses its own injective tensor embedding.

Choose a row functional leaving a nonzero old highest tensor for that placement after removing the insertions. Apply the corresponding core test of the separation lemma. The pairing with that placement is nonzero, and that with the other placements vanishes. All terms with $h>m+2$ vanish against this test by item 2 there, including contributions from different input counts. These are all possibilities by Section 2. The extraction and embeddings commute with the core action, and the test is highest of the required type. Thus the projection in (2) is nonzero on every nonzero $f$, proving Theorem 2. $\square$

## 5. A family with growing width

Take any even $m\ge4$ and $w\ge m+14+3c+2L_*+2N$. Put
$$
     b=(8m+14)w+4,\qquad a=b-1,\qquad
     \lambda=((b+4)^w,(b+2)^{a-1-9w},(b-m)^{8w},0).
$$
There are $a$ rows after padding. The total is $(b-2)(b+2)+2w-8w(m+2)=ab$. We have $E=0$, $H=w$, $a-g_1=8w+1$, so (1) holds. All parts are even, hence the [squared flag minor construction](../sliding-window/Proof.md#5-positive-source-at-the-lower-endpoint) gives $T\ge S>0$ with Theorem 2. Taking $m$ unbounded and $w$ equal to its displayed threshold allows the width to increase and the cost above $b+3$ to tend to infinity.
