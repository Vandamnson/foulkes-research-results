# The sum of the largest column degrees in surviving determinant products

Research draft of 29 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification are pending.

## 1. A uniform formula

Let $I$ be a permutation-invariant ideal on countably many columns of $U=\mathbb C^r$. Suppose products of arbitrarily many determinants of these columns survive modulo $I$, meaning they lie outside $I$. There are survivors of each order $k$ by dropping factors. If the column degrees of such a product $G$ have decreasing rearrangement $d_1\ge d_2\ge\cdots$, padded with zeros, put
$$
         H_j(G)=\sum_{i=1}^j d_i,\qquad
         M(k,j)=\max_{\substack{G\text{ surviving}\\ \text{order } k}} H_j(G).
$$

**Theorem 1.** There are integers $B,C\ge1$ and a continuous nondecreasing rational piecewise linear function $\Gamma$ on $[0,\infty)$ with finitely many pieces such that
$$
                    |M(k,j)-k\Gamma(j/k)|\le C
                      \qquad (k\ge1,\ j\ge r).                         \tag{1}
$$
Here rational means that all breakpoints and affine coefficients are rational. Moreover the lower bound in (1) can be realized within that error by a repeating template of the same order with $c\le r$ shared labels in **every determinant** and all other degrees at most $B$. The integer $c$ may depend on $j/k$. A repeating template survives arbitrary repetitions with the indicated labels shared and all other labels separate across copies.

The function is a finite maximum of functions $c+\gamma_c$ computed by linear programs on residual spaces of dimension $r-c$. Different programs may have the same $c$. Each $\gamma_c$ is concave, has value zero at zero and is constant at $r-c$ for arguments at least $r-c$. The value $\Gamma(0)$ records a right limit and can be positive. The estimate is only stated for $j\ge r$.

In particular $M(k,k-1)=k\Gamma(1)+O(1)$. We use $k-1$ positions in the [adjacent transfer problem](../clipped-profiles/Proof.md#2-choice-within-the-maximizing-profiles). Sections 5 and 6 give further restrictions on individual products, including a criterion for a bounded number of large degrees in an entire region near this optimum.

## 2. A finite family of quotient tests

Take the multihomogeneous part of $I$, which leaves the surviving products unchanged. Use the [bounded changes proof](../bounded-changes/Proof.md#8-from-one-derivative-to-a-repeating-template). It gives a fixed integer $n$ and finitely many tests with the following features.

1. Each test has fixed center values $y_1,\ldots,y_s$, $s\le n$, and a proper homogeneous single-column ideal $J$. Write $W_d=J_d^\perp\subseteq\operatorname{Sym}^d U$ for the annihilator in degree $d$, and $W_0=\mathbb C$. The spaces are closed under contractions.
2. For this test a product evaluates by using the actual vectors at the named centers and independent tensor arguments in $W_d$ at the remaining labels of degree $d$. The tensor evaluation extends the polynomial on powers by multilinearity. A nonzero evaluation certifies survival and repetition.
3. Every survivor of order $k>n$ has a product with nonzero evaluation at one of these tests obtained by changing at most $n$ individual determinant entries. A relabeling of the columns and its inverse are understood. Thus the score on **any** set of labels changes by at most $n$.

For point 2 use $I_K\subseteq Z$ in the [ordinary intersection theorem](../bounded-changes/Proof.md#2-exact-tests-in-ordinary-rings). For point 3 use the actual test witnessing the surviving derivative in that proof. We can work with complex tensor spaces for purposes of these evaluations. Embed the field generated over $\mathbb Q$ by the coordinates of the centers and finitely many generators of $J$ into $\mathbb C$.

Vanishing identically on a given tuple of spaces for a bracket product is a linear algebra test over that field, since the products have integer coefficients. The embedding preserves all such tests. It need not respect arbitrary complex coefficients of $I$, and we draw conclusions about survival only by this equivalence. Discard tests with $W_1+\langle y_1,\ldots,y_s\rangle\ne U$. Every $W_d$ lies in $\operatorname{Sym}^d W_1$ by contraction, so those tests cannot detect a positive-order product.

## 3. Removing the directions that can be shared

For each remaining test define
$$
  X=\{v\in U:v^d\in W_d\text{ for every }d\ge1\}=V(J),\qquad
  L=\langle X\rangle,\qquad C_0=L+\langle y_1,\ldots,y_s\rangle,
  \qquad q=\dim L,\quad c=\dim C_0 .
$$
A value in $X$ may also be used at a shared label. In each product of copies, use a single ordinary argument of its full combined degree and the corresponding pure power. Nonzero evaluation still certifies survival.

Choose a basis of $C_0$ consisting of a basis of $L$ from $X$ completed by center values. Use a complement $V$ to $C_0$ in $U$. Let $\overline W_e$ be the projection of $W_e$ to $\operatorname{Sym}^e V$. The projected spaces are contraction closed, with $\overline W_1=V$.

There is a common $B\ge1$ for all the tests with the following stronger property. In any basis adapted to $L$, every supported monomial on $W_d$ has at most $B$ letters outside $L$, in every degree $d$. Indeed the ideal of the subspace $L$ is contained in the radical of $J$ by the Nullstellensatz. A power of it is contained in $J$ by finite generation. Monomials with at least that many outside coordinates are annihilating functionals on $W_d$. In particular $\overline W_e=0$ for $e>B$.

### 3.1. Passing to the residual space

Take a nonzero evaluation at this test at order $k$. Mark any collection of ordinary labels. Define their score here as the sum of their degrees **plus all the center degrees**. Write each ordinary argument of degree $d$ as a sum of terms
$$
                u_1^{a_1}\cdots u_c^{a_c} P,\qquad
           P\in\overline W_e,\qquad e=d-\sum_{i=1}^c a_i\le B,
$$
where the $u_i$ are the chosen basis of $C_0$. To see the condition on $P$, contract by the indicated powers of the corresponding dual coordinates and project onto $V$. This gives precisely that coefficient up to a nonzero scalar.

Expand by the assignment of the $C_0$ letters to determinant entries, using the symmetric polarization at each ordinary position. Expand the centers in the same basis. Retain a term with nonzero evaluation, leaving the $P$ arguments as tensors on $V$. Each determinant in this term must contain each $u_i$ exactly once. Indeed repeated basis vectors give zero, and fewer than $c$ such letters leave too many from $V$. Removing these letters gives a nonzero evaluation of a product of order $k$ in $V$ with the surviving degrees $e$. Each tensor input is polarized on just its remaining occurrences. At degree zero it is a scalar. If $\dim V=0$, use empty determinants of value one.

In this term the score equals
$$
         ck+\sum_{\text{marked ordinary labels}}e_i
                     -U_0.        \tag{2}
$$
Here $U_0$ counts the $C_0$ letters on unmarked ordinary labels. In particular each ordinary label has at most $B$ letters not supplied by $C_0$ in this expansion.

Conversely any such nonzero residual evaluation can be lifted, preserving order and residual degrees. Insert the chosen $c$ basis labels of $C_0$ in every determinant, and lift each residual argument to a preimage in $W_e$. Its extra $C_0$ components give zero because all $c$ basis vectors are already present. The lifted evaluation is nonzero. Different residual products can use this construction together, sharing the $c$ inserted labels and taking the rest disjoint.

## 4. The linear programs and the bounded error

For a given test write $v=\dim V=r-c$. Use the [finite basis tests for one point](../degree-spectrum/Proof.md#3-testing-a-single-point-in-all-bases) in dimension $v$ on the bounded list $\overline W_1,\ldots,\overline W_B$, with no centers. They use ordinary frequencies $x_e$ and for each of finitely many bases nonnegative variables $t_{e,\alpha}$ on the supported monomials $\alpha$ of degree $e$ in that basis. Require in each basis separately
$$
        \sum_\alpha t_{e,\alpha}=x_e,\qquad
        \sum_{e,\alpha}\alpha_i t_{e,\alpha}=1 \quad(1\le i\le v).
$$
The same $x_e$ occur in every basis. With only finitely many degrees, finiteness of the support patterns is immediate. By the cited argument every rational feasible frequency list is realized up to a common multiple by a nonzero residual evaluation. Conversely every such evaluation gives a feasible list.

Adjoin variables $0\le m_e\le x_e$ for the marked frequencies. For $t\in[0,r]$ maximize
$$
               \sum_{e=1}^B e m_e
              \qquad\text{subject also to}\qquad \sum_e m_e\le t.
$$
Call the optimum $\gamma_c(t)$, keeping its dependence on the particular test understood. When $v=0$ use zero throughout. There is always a feasible point because $\overline W_1=V$. The feasible set including the parameter $t$ is a compact rational polytope by $\sum e x_e=v$.

Projection onto the parameter and objective gives a rational polygon, allowing a segment or point. Its upper boundary is concave, piecewise linear and nondecreasing. It starts at zero and is constant at $v$ from $t=v$ onwards by marking every slot. Extend constantly beyond $r$. Set
$$
                    \Gamma(t)=\max_{\rm tests}\{c+\gamma_c(t)\}.        \tag{3}
$$
This function has all the stated properties. It is $B$-Lipschitz by removing marking mass from any optimum.

For the upper bound in (1), pass from a survivor to the product of Section 2 while tracking its original top $j$ positions. The loss is at most $n$. Count all test centers, and mark the remaining tracked positions. Formula (2) and the linear program give
$$
                     H_j(G)\le k(c+\gamma_c(j/k))+n .                  \tag{4}
$$
Take $n$ larger in the error term if needed for the finitely many small orders.

For the lower bound it suffices to consider $j\le rk$ by replacing larger $j$ by $rk$. Choose a test attaining (3) at $t=j/k$, and two vertices of its upper boundary bracketing $t$. Write their parameters as $t_1,t_2$, so $t=\alpha_1t_1+\alpha_2 t_2$ with nonnegative $\alpha_i$ summing to one. At each vertex fix a rational optimum and a residual evaluation of order $b_i\ge1$ realizing it, clearing also the denominators of the marking frequencies. This is possible by taking copies. For an endpoint one can use just that vertex. For dimension zero use order one and no residual inputs.

Take $\lfloor\alpha_i k/b_i\rfloor$ copies at each vertex. Pad to order $k$ by fewer than $b_1+b_2$ residual determinants of independent singletons, left unmarked. Lift the combination as in Section 3.1. Its marked residual mass is at least $k\gamma_c(t)-r(b_1+b_2)$ and the number marked is at most $kt=j$.

To include all $c$ inserted labels, unmark at most $c$ of the residual labels, at further cost at most $Bc$. We have $j\ge r\ge c$. The largest $j$ degrees have at least this total. Only finitely many vertex evaluations are used, so the error is uniform. This proves Theorem 1. $\square$

## 5. Near maxima and a bound on excess degree

Fix $t>0$. Call a test optimal at $t$ if it achieves (3). Write $c_*$ for the largest $c$ among such tests.

**Proposition 2.** There are $\eta>0$ and $k_0$ such that every survivor of order $k\ge k_0$ satisfying
$$
                    H_{\lfloor tk\rfloor}(G)\ge k(\Gamma(t)-\eta)      \tag{5}
$$
can use only optimal tests in the bounded-change construction. With the constants of Sections 2–3 and $q,c$ for any such witnessing test, its sorted degrees satisfy
$$
       \sum_i (d_i-B)_+ \le ck+n,\qquad
       \sum_{i>n}(d_i-B)_+\le qk+n .                                  \tag{6}
$$
Consequently if $c_*$ columns have degrees at least $k-E$, then every other degree is bounded above by
$$
                         B+n+c_*(B+E).                                  \tag{7}
$$
This includes $c_*=0$.

**Proof.** In (4) replace the argument by $t$ using monotonicity. Choose $\eta$ strictly smaller than every positive gap to a nonoptimal test. For large enough orders the error $n$ in (4) then rules out each such test. For the changed product take a nonzero fully expanded term in the adapted basis. Every determinant has $c$ letters in $C_0$ and $q$ in $L$. Each center value lies in $C_0$ and each ordinary input has at most $B$ letters outside $L$. Thus the total excess over $B$ uses at most $ck$ letters, and off the at most $n$ test centers it uses at most $qk$.

The second sum in (6) is the minimum of the excess off a set of $n$ labels. On any fixed set the positive excess changes by at most one per entry change, proving both inequalities. Subtracting the excess contributed by the $c_*$ specified columns gives (7). $\square$

For orders with $H_{\lfloor tk\rfloor}(G)\ge k\Gamma(t)-E$, formula (2) also gives $U_0\le E+n$ on the tracked positions in every contributing residual expansion. Indeed (4) would still hold on subtracting $U_0$ from the upper bound. Thus only boundedly many shared-direction letters can occur on unmarked ordinary inputs when the additive error stays bounded.

## 6. When high degrees can occur on many labels

Put $q_*=\max q$ over tests optimal at $t$. For an integer $T$ let $N_T$ count the degrees at least $T$.

**Theorem 3.** The following are equivalent.

1. $q_*=0$.
2. There are $\eta>0$ and $T$ such that $N_T$ stays bounded over every product satisfying (5).

If $q_*>0$, then for every $\eta>0$ and every fixed $T\ge1$ there are repeating products of every sufficiently large order satisfying (5) and $N_T\ge\delta k$, for some $\delta>0$ depending on $t,\eta,T$ and the tests.

**Proof.** When $q_*=0$, (6) gives $N_{B+1}\le2n$ at large orders in (5). Conversely choose an optimal test with $q>0$. At parameter $t$ use the lower-bound construction of Theorem 1 with this test. If $t>r$ use the constant part. Taking floors in the budget changes the construction by a bounded number of marked labels. The inserted basis includes at least one vector from $X$ on a shared label of degree $k$.

Split $T$ occurrences at a time of this label into $\lfloor\delta' k\rfloor$ new labels, retaining the remaining occurrences on the original label, where $0<\delta'<\min(1/(2T),\eta/(2B))$.

The same tensor evaluation works since all these labels can use pure powers of that vector. In repetitions use the new labels independently. Retaining them all in the top budget costs at most $B\lfloor\delta' k\rfloor$ in residual degrees. Indeed one discards at most one bounded residual degree per extra label, and by decreasing $\delta'$ if necessary to be less than $t/2$ the budget can accommodate the shared and new labels together. This proves the assertion with $\delta=\delta'/2$. $\square$

There is a version measuring exactly how much degree may escape to many large labels. For a sequence of orders $k\to\infty$ and thresholds $T_k\to\infty$ with $T_k=o(k)$, take sequences of survivors with $H_{\lfloor tk\rfloor}(G_k)/k\to\Gamma(t)$. Then
$$
             \sup_{(G_k)}\limsup_{k\to\infty}
                     \frac{T_k N_{T_k}(G_k)}{k}=q_* .                  \tag{8}
$$
The upper bound follows from $(N_{T_k}-n)(T_k-B)\le q_* k+n$ for $T_k>B$. For equality take an optimal test with $q=q_*$ and split **all** its $q$ inserted labels from $X$ into groups of $T_k$ occurrences and one possible remainder per label. The budget cost is at most $Bq(\lfloor k/T_k\rfloor+1)=o(k)$ and there are at least $q\lfloor k/T_k\rfloor$ full groups. The same evaluations give repetition in every order. Thus $q_*$ is intrinsic even when the family of tests is chosen differently.

## 7. Exact normalization of a maximizing product

Here is a separate argument without approximation. Continue to use $d_i$ for sorted column degrees, and say a label is permanent if it occurs in every determinant.

**Theorem 4.** There is $L_0\ge1$, depending only on $I,r$, with the following properties.

* If a fixed set $A$ of $1\le s\le r$ labels occurs together in at least $L_0$ determinants of a survivor, any chosen determinant can be made to contain $A$ by replacing $s$ of its entries by $A$, in some choice of positions preserving survival. This operation can be repeated on as many determinants as desired.
* At any order $k\ge L_0$ and any $j\ge r$, the maximum $M(k,j)$ is attained by a product in which every degree is either $k$ or less than $L_0$. More generally from **any** survivor we can reach such a product without decreasing $H_j$, by replacements in individual determinants.

**Proof.** In $R/I$ let $J_A$ be the ideal of all $s$-row minors on $A$, with the convention $1\le s\le r$. Let $T_A$ be its power torsion, the elements killed by some power of $J_A$. As in the [equivariant Rees argument](../surviving-profiles/Proof.md#2-redirecting-occurrences-of-a-column) there is $L_0$ with
$$
                            T_A\cap J_A^{L_0}=0 .
$$
Indeed under permutations fixing $A$, the torsion ideal is finitely generated up to permutations, hence killed by a fixed power of $J_A$. The Rees algebra adds finitely many fixed generator variables. Its ideal of intersections $(T_A\cap J_A^d)v^d$ has generators in bounded degrees up to permutations, forcing eventual vanishing. Only $r$ choices of $s$ occur and all label sets of the same size are equivalent.

Write the chosen determinant as $[D]$ on columns $w_1,\ldots,w_r$ and let $\Delta_R(A)$ denote the minor on rows $R$ of the columns of $A$, with $|R|=s$.

The compound form of Cramer's rule is
$$
          \Delta_R(A)[D]=
             \sum_{\substack{S\subseteq[1,r]\\ |S|=s}}
                  \Delta_R(D_S)\,[D(S\leftarrow A)].                  \tag{9}
$$
Here the ordered columns of $A$ are inserted at the increasing positions in $S$. Indeed expand the minor of $A=D(D^{-1}A)$ by Cauchy–Binet when $D$ is a matrix of independent variables. Each minor on $S$ of $D^{-1}A$ is the corresponding replacement determinant divided by $[D]$. The polynomial identity specializes to coincident labels as well.

The given product belongs to $J_A^{L_0}$ by expansion of its determinants containing $A$. If all replacements in (9) killed the product, multiplying (9) by the remaining factors would show that it belongs to $T_A$ as well. This contradicts survival. In a surviving replacement every label of $A$ already present must have been among the replaced entries, since otherwise it would occur twice. In particular the number of determinants containing $A$ never decreases. This proves the first assertion.

For the second, begin with the permanent labels, if any. While a nonpermanent degree is at least $L_0$, take a largest such label and adjoin it to the permanent set. The enlarged set occurs together at least $L_0$ times. Apply the first assertion to every determinant missing this label. Each change adds exactly one occurrence of this label at the expense of one position outside the enlarged set. A top set of $j$ labels can include the enlarged set, since $j\ge r$, so its sum cannot decrease. The number of permanent labels strictly increases and never exceeds $r$. This proves the second assertion. $\square$

### 7.1. Moving degrees without losing capped counts

At order $k$ let $K_i$ be nonnegative integer caps on $N_i$ for $i\le R_0$, and put $A_0=\sum_{i=1}^{R_0} iK_i$. Suppose a label $b$ of degree at least $L_0$ belongs to a chosen set of $j$ highest degrees. For any $d_b\le d\le k-A_0$ there is a survivor with $b$ raised to $d$ in which neither $H_j$ nor any $\min(N_i,K_i)$ decreases.

Indeed protect $i$ occurrences in each of $\min(N_i,K_i)$ labels reaching $i$, for each threshold separately. At most $A_0$ determinants contain any protected occurrence. Choose $d-d_b$ unprotected determinants missing $b$ and apply Theorem 4 with the single label $b$. This works also for a collection of labels already in a top set with degrees at least $L_0$, provided we can choose disjoint families of determinants to modify, avoiding the old occurrences of all these labels. In particular it works if their total desired degree plus $A_0$ is at most $k$. All required lower bounds persist at every step.

### 7.2. The value at zero

The largest number of permanent labels possible in survivors at arbitrarily large orders equals the integer $\Gamma(0)=\max c$ of (3). In one direction, a test with maximal $c$ supplies that many permanent labels at every order by inserting them into residual determinants on independent singletons. In the other direction use (6) with the test of Section 2 without requiring near optimality. The excess of $p$ permanent labels for $k>B$ is $p(k-B)$, bounded above by $ck+n$. Thus $p\le\max c$ at arbitrarily large orders. By dropping determinants, the same integer bounds the size of any fixed set occurring together arbitrarily many times.

The exact transformation of Section 7 need not preserve every individual degree. The endpoint construction of Section 4 gives repetition at bounded additive error, and the transfer argument in the ordinary Foulkes problem still requires additional information. The unrestricted conjecture remains open.

## 8. A nonconcave example

Use rank three. For one type of single-column quotient allow just pure powers of $x$, together with $y,z$ and constants. For the other allow pure powers of each coordinate through degree three and constants. In each case kill every other monomial separately on every column. Take the intersection of the two resulting ideals.

For each of the two types a product surviving modulo that ideal has a nonzero coefficient using only allowed monomials. This partitions each of the three coordinate totals $k$ into column degrees with the indicated bounds. Conversely every such choice of three partitions is attained. Give each part a separate label. Assign each coordinate's $k$ occurrences to the $k$ determinants according to its partition, using one occurrence per determinant. The indicated monomial has coefficient of absolute value one because each label has just one assigned coordinate. Thus the two functions of the top budget are $\min(3,1+t)$ and $\min(3,3t)$, respectively. The first uses one permanent $x$ label and singleton fillers. The second packs each coordinate into threes with at most one remainder. Survival for the intersection takes their maximum, with a slope increase from one to three at $t=1/2$. In particular a single concave profile would lose information about the possible optima.
