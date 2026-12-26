# Transferring five columns with additional rows and columns

Research draft of 26 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification of the argument and its project inputs are pending. Work in characteristic zero.

## 1. Results

Take $1\le a\le b$ and $\lambda\vdash ab$. Write
$$
                     S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Pad through row $a$ with zeros when needed. Longer partitions have $S=0$ by Pieri.

**Theorem 1.** Fix nonnegative integers $r,K$. There exist $\eta>0$ and $a_0$, depending only on $r,K$, such that
$$
   \boxed{\quad a\ge a_0,\qquad
         \sum_{i\le a-r}\operatorname{dist}(\lambda_i,[b-2,b+K])\le\eta a
                    \quad\Longrightarrow\quad S\le T .\quad}
$$
The constants are nonexplicit. There is no further restriction on the gap, parity or the last $r$ rows. The unrestricted conjecture remains open here.

The following effective transfer is the new input. Put $p=b-2$ and use just the first $a-1$ rows for
$$
     E=\sum_{i<a}(p-\lambda_i)_+,\quad
     H=\sum_{i<a}(\lambda_i-p-5)_+,\quad
     D=E+H,\quad g_1=\#\{i<a:\lambda_i>p\}.
$$

**Theorem 2.** Suppose $b=a+1$ is even and $\delta=\lambda_a\le2$. There is a linear injection between the ordinary multiplicity spaces in the signed model, from the source to the target, whenever
$$
                \boxed{\qquad a\ge42+10D,\qquad a-g_1\ge13+D .\qquad}     \tag{1}
$$
The upper excess can include arbitrarily long rows and the lower deficit arbitrarily many rows within these budgets.

**Deduction of Theorem 1.** If it fails, take failures with $a\to\infty$ and cost $o(a)$. By the [five-column reduction](../alternating-pair/Proof.md#1-the-reduction), pass to even $b=a+1$, $\delta\le2$ and cost $o(a)$ through row $a-1$. Along a convergent subsequence $g_1/a\to\tau_1<1$ and the sixth column above $p$ has $o(a)$ rows. Since $K$ is fixed this gives $D=o(a)$, including the excess above $b+K$. Both conditions of (1) now hold. Theorem 2 excludes these failures. $\square$

The [earlier transfer](../five-transfer/Proof.md) has smaller thresholds for $D=0$. The work here lets the number of row and deficit letters grow and controls all possible sizes of the added site after contraction. The [separation lemma](Test.md) is used after embedding in ordered tensor powers.

## 2. Combining the alphabets

For Theorem 2 let $\alpha$ and $\beta$ be the positive excesses and deficits among the counted rows from $p=a-1$, sorted in decreasing order. Set
$$
       \Gamma=\alpha',\qquad q=\max(5,\ell(\Gamma)),\qquad
       \kappa=(p-\delta,\beta).
$$
Thus $\Gamma_1=g_1$, $\sum_{j>5}\Gamma_j=H$, $|\beta|=E$ and $|\Gamma|=3a-1-\delta+E$. Use $U=\mathbb C^q$, $Z=\langle X,W_1,\ldots,W_{\ell(\beta)}\rangle$ and $F=\mathbb C Y\oplus Z$ in the indicated orders, with $Y$ first. Use all the row positions in one space $U$ and all the old deficit letters in one space $Z$.

Take the free supercommutative algebras on the following generators of parity $i\bmod 2$, omitting negative degrees.
$$
          \operatorname{Sym}^{i-2}Z\otimes\bigwedge^i U
          \quad\text{and}\quad
          \operatorname{Sym}^{i-1}F\otimes\bigwedge^i U,\qquad i\le q .
$$
Use $a$ and $b$ sites respectively. A site is one generator in a product, and its size is $i$. Impose row highest label $\Gamma$ on both sides and core highest labels $\kappa$ and $(p,\kappa)$. For every core letter $C$ and row index $j$ take the common kernel of the odd derivations
$$
                        B_j^C=\partial_C\otimes\iota_j
$$
specified on each site, with $\iota_j$ the exterior contraction in position $j$.

These spaces have dimensions $S,T$ by the [signed model](../sliding-window/Proof.md#3-the-model-and-the-tight-inequalities). In detail the length conditions are $1+\ell(\alpha)+\ell(\beta)\le a$ and $2+\ell(\alpha)+\ell(\beta)\le b$, since $\delta<p$ and the target has one further zero row. At the even width $p$ transposing the excess gives the sign $(-1)^{ij}$ for exchanging sizes $i,j$, and removing a row letter gives the odd product rule by crossing the preceding row letters. The [multilinear explanation](../linear-sites/Proof.md#2-the-transposed-model) has an extra sign for odd width which is absent here. The row additions and the replacements of later deficit letters by earlier ones are already included in the full highest conditions. Enlarging the transposed alphabet to at least five positions preserves the indicated multiplicity.

## 3. The map with all row contractions

Multiply the core at every old site by $Y$ using an algebra homomorphism $\Phi$. With a nonzero volume vector $\Omega\in\bigwedge^q U$, send $f$ to
$$
           \Pi_{(p,\kappa)} B_1^Y\cdots B_q^Y
                 \big((Y^{q-1}\otimes\Omega)\,\Phi(f)\big) .              \tag{2}
$$
Here $\Pi$ is the orthogonal projection on the core isotypic component. The resulting weight is already the highest weight of that type. Indeed the $Y$ degree is $a+q-1-q=p$ and the old core weight stays $\kappa$. The determinant of the added site cancels the inverse determinant on the product of contractions. The old contractions commute through the insertion of $Y$ and annihilate the added site. Anticommutation imposes all the equations before projection, and the joint kernel is invariant under changes of the full core. This proves that the map has the stated target.

Consider a term of the expansion before projection. Each old site can be hit at most once. If $h$ old sites are hit, then the added site is hit $q-h$ times, leaving it of size $h$ with core $Y^{h-1}$. Terms with $h=0$ vanish. Extract outputs with **four singletons**, where a singleton is a site of size one. The added site cannot itself be a singleton, since $h=1$ would give at most two singletons in all. Thus four old size-two sites must have been hit, and $h\ge4$.

* For $h=4$ the other old sites are untouched. We call the surviving added site the marked cubic, since its core is $Y^3$.
* For $h\ge5$ the surviving added site has pure $Y$ core, and among the other nonsingleton sites exactly $h-4$ have lost their $Y$. These terms are covered by item 2 of the [separation lemma](Test.md#1-statement).

Extraction by all the site sizes commutes with the core projection, even though it need not preserve the kernel equations by itself.

## 4. A nonzero marked coefficient

Split the old row positions into the first five and the rest. A site using any later row letter or any $W$ letter will be called exceptional here. There are at most $D$ exceptional sites by the weights. Among the other sites the only exterior ones are triples and size-five sites, with at most ten and one such factors respectively. Call the commuting size-two and size-four counts among the nonexceptional sites $L_0,M_0$.

Take any nonzero source highest vector $f$. Decompose it by the full list of site sizes, a grading invariant under both groups. Choose a nonzero component. Within it choose nonzero multidegree data separating exceptional from nonexceptional generators and the counts by size. These projections still commute with the row group on the first five positions, so this piece is highest there of weight $(\Gamma_1,\ldots,\Gamma_5)$.

The nonexceptional commuting pair factor has constituents $(d,d,l,l,0)$ with $d+l=L_0$, $d\ge l\ge0$. After the $M_0$ nonexceptional commuting four-vectors the first part is $d+M_0$ by the [dual Pieri calculation](../alternating-pair/Proof.md#5-comparison). All other factors have polynomial row action on these five positions. Containment therefore gives
$$
               l\ge L_0+M_0-g_1\ge a-D-11-g_1\ge2 .                       \tag{3}
$$
This holds on each used low isotypic summand, since projection to it commutes with the total row action on the five positions.

Keep the added size-four factor separate for now, including its row coordinate, and extract the $h=4$ output. If $J$ is the four-subset on this factor, the contractions in the complement of $J$ act on the added site and the four indexed by $J$ act on old size-two factors. Prescribe the four singleton positions $I$. The differential on the size-two variables is the minor with rows $J$ and columns $I$ in the skew matrix of partial derivatives, up to a sign and a nonzero factor $(q-1)!/3!$. Indeed the interior multiplications on the added site leave the signed wedge on $J$, and the product on the old sites gives a minor by alternation of the singleton variables. Equivalently split each derivation into its actions on the two factors in the graded tensor product before multiplying.

Take $I,J$ entirely in the first five. These derivatives touch only the nonexceptional pair variables. By the [skew derivative calculation](../five-transfer/Proof.md#4-extracting-the-skew-derivatives), the minors are signed products of two principal four-position Pfaffian derivatives and have no common kernel on the summands in (3). Indeed the products of the corresponding Pfaffians generate an invariant ideal containing each such summand, by its highest polynomial. Factorial pairings then give the assertion.

No other multidegree piece can cancel this test. For the fixed $I,J$ the derivatives remove four nonexceptional pairs and change no other old count. The distinguished factor has not been multiplied into the old factors yet. Thus for the chosen full site sizes the tensor of marked coefficients is nonzero. These coefficients still have old core highest type $\kappa$ when all insertions of $Y$ are stripped off, because taking the four derivatives on the old pair variables, which have constant core, commutes with $\mathrm{GL}(Z)$.

## 5. Enough positions and the projection

For the chosen full site sizes let $n_2,n_4$ be the old counts in those sizes, including exceptional sites. Let $z$ count the other old sites and $B$ sum $i-2$ over those others. We have
$$
   z\le11+D,\qquad B\le13+3D+H,\qquad
   n_2+n_4+z=a,\qquad 2n_4+B=a-1-\delta+E .
$$
Indeed the nonexceptional triples and top site contribute at most $10+3$ to $B$. Each exceptional site of size $i$ with $v$ later row letters has $i\le5+v$, so contributes at most $3+v$.

In the notation of [the test](Test.md) the old positions left after producing the singletons number $a-4=p-3$, with $L=n_2-4$ and $M=n_4$. The hypotheses hold since
$$
 \begin{aligned}
    2(L-E-B)&=a-7+\delta-3E-B-2z
                 \ \ge\ a-42-6H-8E ,\\
    2(M-4E-5)&=a-11-\delta-7E-B
                 \ \ge\ a-26-4H-10E .
 \end{aligned}                                                           \tag{4}
$$
Both are nonnegative by (1).

Embed the symmetric powers into tensor powers by averaging and exterior powers by signed averaging in each size. The output with the chosen counts consists of the four singletons, the old remaining sites and one more size-four site, where at this point we allow all values of $h$ producing those counts. In the part with $h=4$ the core words are exactly the cubic placements of the test. Choose the last size-four position as $j_*$. The term with the marked cubic there is a nonzero multiple of the tensor in Section 4. This follows because the old size-four factors are already symmetric among themselves and size four is even. The permutations of each other size give its usual tensor embedding, which is injective.

Take a row functional that leaves a nonzero old highest tensor for this placement after stripping $Y$. Apply the corresponding [highest test](Test.md#1-statement) to the core factors. It pairs nontrivially with this placement and kills all other placements of the marked cubic. It kills the entire part with $h\ge5$ even when different old site counts gave the same output counts. By Section 3 there are no further contributions. The test factors through the core projection in (2), so that projection is nonzero. We have proved injectivity for every $f\ne0$ and hence Theorem 2. $\square$

## 6. An effective family with both tails

For $v\ge1$ let $b=200v$, $a=b-1$ and take
$$
            \lambda=\big(b+4v,\ (b+2)^{150v-2},\ b,\
                           (b-2)^{50v-3},\ b-2-4v,\ 0\big).
$$
The $a-1$ counted rows have excess minus deficit $3a-1$ from $b-2$, so the total size is $ab$. All parts are even, giving $S>0$ by the [squared flag minors](../sliding-window/Proof.md#5-positive-source-at-the-lower-endpoint). Here
$$
               H=4v-3,\qquad E=4v,\qquad g_1=150v .
$$
Both (1) inequalities hold from $v=1$. Thus $T\ge S\ge1$ for all members. In particular both the number of row positions in the transposed model and the degree borne by the later deficit alphabet can grow linearly.
