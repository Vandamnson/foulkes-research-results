# Interpolation when the form degree exceeds the dimension by one

Companion to the [ordinary comparison](Proof.md). This argument uses the [tuple construction](../wide-sites/Frames.md) and the [single-form argument](../fermat-lifts/Fermat.md#3-a-basis-of-covariants-at-a-generic-point). We give the changes of degree, residue and permutation action explicitly. Everything is over $\mathbb C$.

## 1. Statement

Fix $k\ge1$. Write $F=\mathbb C^d$, $Z=\mathbb C^k$, $s=d+1$ and
$$
    R=\operatorname{Sym}(\operatorname{Sym}^s F\otimes Z),\qquad
    G=\mathrm{SL}(F)\times\mathrm{SL}(Z).
$$
A point is a tuple of $k$ forms. The subscript on $R_t$ counts forms. Take a polynomial representation $A$ of the two general linear groups, homogeneous of degrees $(e,m)$, whose core weight entries are at most $D$.

**Proposition.** There are a constant $C_k$ and a polynomial $P_k$ such that for sufficiently large $d$, if
$$
   t\ge C_k(D+m)+P_k(d),\qquad
   M=(st+e)/d\in\mathbb Z,\qquad L=(t+m)/k\in\mathbb Z,              \tag{1}
$$
then evaluation at a generic tuple maps $(R_t\otimes A)^G$ onto $A$.

The dependence of the coefficient of $D+m$ only on $k$ matters. The condition on $M$ also matters after multiplying by forms of degree $d-1$.

## 2. Evaluation on a sum of powers

Use the tuple $u$ acting by
$$
   (u\cdot(g,B))(f\otimes v)=\sum_{i=1}^d f(g_{i*})\,p_i Bv
$$
for matrices $g,B$ in the respective general linear groups. Here $g_{i*}$ denotes a row. Take $p_i=1$ for $k=1$. For $k>1$ take generic rows with first entry one and any $k$ independent. We will use [the ordering polynomial](../wide-sites/Frames.md#2-ordering-projective-points) in the $k>1$ case. It is a linear combination of products of maximal minors of separate row degrees $h_i$ and total degree $h\le H=2k d^{2(k+2)}$. On the $p_i$ in permuted order it is one for the identity permutation and zero otherwise. Set $H=0$ for $k=1$.

Assume the two integrality conditions in (1) and
$$
                   t\ge 100 k^2(D+m+d(H+d+2)).                     \tag{2}
$$
We claim that at $u$ we attain every $v$ supported on core weights $\eta$ satisfying
$$
                             \eta_i\equiv M\pmod{s}                  \tag{3}
$$
provided, for $k=1$, that $v$ also transforms by $\operatorname{sgn}^M$ under permutation matrices. It suffices to express the entries of
$$
              \det(g)^M\det(B)^L\,\rho_A(g^{-1},B^{-1})v             \tag{4}
$$
as degree $t$ polynomials on the displayed tuple orbit. Indeed the formula transforms by the two determinant characters under right translation of the arguments together with the action on values. An equivariant preimage exists by complete reducibility on the finite dimensional restriction image. Its evaluation at the identity is $v$.

Take the least integer $c_0\ge D$ congruent to $M$ modulo $s$. The factor $\det(g)^{c_0}$ makes the inverse core action polynomial by the bound on largest parts. For a weight $\eta$ in $v$ it gives row degrees $c_0-\eta_i$ by left diagonal scaling. Write
$$
        n=(M-c_0)/s,\qquad b_i=(c_0-\eta_i)/s,\qquad N_i=n+b_i .
$$
Then $\sum N_i=t$, $0\le b_i\le n$ and $.9t/d\le n\le N_i\le 1.1t/d$, by $e\le dD$ and (2).

For each row monomial $J(g)$ of degrees $s b_i$, we use the [binary tests on the row indices](../wide-sites/Frames.md#4-forcing-the-row-choices). Here are the position counts. Each of $t$ occurrences of the tuple chooses one row of $g$ at all its $s$ core positions. Use $n$ groups of $d$ occurrences, one per index in each group, and extras at indices $i$ with $b_i\ge j$ in group $j$. A determinant on each group forces a permutation. Across neighbors exchange all indices with a one in a given binary digit and test both lists by determinants. For all digits together this forces identical permutations. In each group test also the list with the extras substituted, and the lists substituting only those extras in each one-set. This forces their individual indices because the full set and every digit subset must be preserved. With $\ell=\lceil\log_2 d\rceil$, the tests use at most $2+5\ell\le s$ positions at each occurrence and at most $n(2+3\ell)\le sn$ determinants. Each takes one position of each index. Fill to $sn$ determinants in index order by taking free positions, since index $i$ has $sN_i$ positions. Fill the remaining $sb_i$ positions with the letters of $J$. At permutation $\pi$ the result is
$$
                  \det(\pi g)^{sn}J(\pi g)
$$
with $N_i$ copies of $p_{\pi(i)}B$ available at each index. All tests are tensors evaluated on repeated copies of the same tuple, hence give polynomials in its coordinates.

For $k=1$ the remaining entries already give $B^t$. The polynomial part $\det(g)^{c_0}\rho_A(g^{-1},1)v$ transforms under left row permutations by $\operatorname{sgn}^{c_0+M}=\operatorname{sgn}^{sn}$. Summing the construction for each of its monomials and dividing by $d!$ therefore gives (4), including when the different weights in $v$ have different row counts.

For $k>1$ use the ordering polynomial first, spending $h_i$ entries per index. Only the identity remains, contributing $\det(B)^{h/k}$ there. For the second group write the inverse action times $\det(B)^m$ as a polynomial of degree $u_1=(k-1)m$. Express its matrix monomials via $u_1$ entries of $p_i B$ by using successive cyclic windows of $k$ independent rows. Each expanded term uses $u_i\le k\lceil u_1/d\rceil$ entries per index. The remaining counts $N_i-h_i-u_i$ are nonnegative and at most $(t-h-u_1)/k$ by (2) for large $d$. Their sum is $t-h-u_1$, a multiple of $k$. Group them in lists of $k$ distinct indices by repeatedly decrementing the $k$ largest counts. This preserves the bound by the number of lists left. Use one determinant per list normalized at the $p_i$. These contribute the power $(t-h-u_1)/k$ of the determinant of $B$, giving the required total power $L-m$ outside the polynomial part. This completes the claim.

## 3. Reaching every weight

For every $i\ne j$ and $a_0=2,3,4$ put $\alpha=(s-a_0)e_i+a_0e_j$. In the matrix of the first form on products of monomials of degrees $2,s-2$ take the first $d$ rows and columns to be the pure powers in matching order. Append row $e_i+e_j$ and column $\alpha-e_i-e_j$ to obtain a minor $Q_\alpha$ of size $d+1$. The first form on the orbit is always a sum of at most $d$ powers, so this minor vanishes there. At $u$ the original block is the identity and the new row and column are zero. Thus
$$
 Q_\alpha(u+z u')=z\,u'(x^\alpha\otimes e_1)+O(z^2),\qquad
 \mathrm{wt}_F Q_\alpha=s{\bf1}+\alpha .
$$
The weight is the sum of the row and column exponents. Permuting the core basis permutes these minors without sign, since both pure lists are permuted.

Use a weight basis of $A$. For $v$ of weight $\eta$, along each directed edge $i\to i+1$ take **one** minor with $a_0=2$ and **$s-1$** minors with $a_0=3,4$. Choose the number of fours on each edge so that
$$
                       \eta+\sum\alpha\equiv M{\bf1}\pmod{s}.
$$
Indeed each switch adds $e_{i+1}-e_i$, we have all residues available, and $dM-e=st$ makes the required difference have zero sum modulo $s$. The path differences generate precisely this group, also for composite $s$. Put
$$
                 h_0=s(d-1),\qquad t_0=(d+1)h_0 .
$$
Multiply $v$ by the product of the minors, and sum its permutation translates with signs $\operatorname{sgn}(\pi)^M$ to obtain $P_v\in R_{t_0}\otimes A$. It satisfies (3) and the permutation condition for every $k$.

Choose one $u'$ with first-form entries one at all these exponents for $a_0=3,4$, and for $a_0=2$ one on the directed path and zero off it. These choices are disjoint for large $d$. Only the identity preserves the directed path. Hence
$$
                           P_v(u+z u')=z^{h_0}v+O(z^{h_0+1}).       \tag{5}
$$
In the span $A'$ of all general linear translates of these $P_v$, every element vanishes to order at least $h_0$ at $u$, since each factor vanishes on the orbit. The degrees are $(e+st_0,m+t_0)$ and the core weight bound is $D+st_0$. Apply Section 2 with $t-t_0,A'$ to prescribe value $P_v$ at $u$. Both determinant exponents are unchanged. For instance (1) suffices with
$$
          C_k=100k^2,\qquad
          P_k(d)=t_0+C_k((s+1)t_0+d(H+d+2)).
$$
Multiplying the polynomial factors gives an invariant in $R_t\otimes A$ with the same leading term (5), since varying the outer coefficients affects only higher orders. The evaluated columns have a nonzero maximal minor along this line. This proves the proposition. $\square$

## 4. Consequences

In a torsion-free graded equivariant $R$-module let $L_0$ be a general linear subrepresentation of bidegree $(e,m)$ with polynomial actions. Assume every irreducible core type there has spread at most $D$, where spread is largest minus smallest part. Under (1),
$$
                 \dim(R_t L_0)^G\ \ge\
                 \frac{\dim L_0}{(e+1)^{d^2}(m+1)^{k^2}} .          \tag{6}
$$
For each irreducible type $A$ in $L_0$, remove its smallest core part by a determinant twist. The core degree changes by a multiple of $d$, the special linear action is unchanged and all core weight entries are now at most $D$. The proposition gives $\dim A$ invariant tensors with coefficient matrix invertible over the fraction field. Apply any intertwiner $A\to L_0$ on their vector factors and multiply. If every resulting invariant vanishes, inversion over the field and torsion-freeness make the intertwiner zero. Thus the multiplicity is at most $\dim A$ times the left side of (6). Summing after multiplication by $\dim A$ gives (6) by matrix Cauchy in the original two degrees. For $k=1$ one may omit the row group and use $m=0$.

Finally, for any fixed upper bound on $k$, choose a common positive $w$ divisible by $d$ and bounded by a polynomial in $d$ such that $iw\ge P_i(d)$ for every $1\le i\le k$. On $i$ forms of degree $s$ there is a nonzero core invariant of row type $(w^i)$. Apply the proposition with trivial $A$ and $t=iw$. The divisibility by $d$ ensures the core congruence.
