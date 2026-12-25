# Prescribing values on a tuple of forms

Companion to the [ordinary comparison](Proof.md). This proposed interpolation argument extends the [single-form calculation](../fermat-lifts/Fermat.md#2-prescribing-values-at-a-sum-of-powers). We work over $\mathbb C$.

## 1. Statement

Fix $k\ge2$. Write $F=\mathbb C^d$, $U=\mathbb C^k$ and
$$
 R=\operatorname{Sym}(\operatorname{Sym}^d F\otimes U),
 \qquad G=\mathrm{SL}(F)\times\mathrm{SL}(U).
$$
A point for $R$ is a tuple of $k$ forms. The grading $R_t$ counts the total number of forms. Let $Z$ be a polynomial representation of the two general linear groups of bidegree $(d\rho,m)$, where $\rho,m$ are nonnegative integers. Suppose every entry of every $F$ weight of $Z$ is at most $D$.

**Proposition 1.** There are a constant $C_k$ and a polynomial $P_k$ such that, for all sufficiently large $d$ depending only on $k$, if
$$
              t\ge C_k(D+m)+P_k(d),\qquad k\mid t+m,                \tag{F1}
$$
then evaluation at a generic point maps
$$
                        (R_t\otimes Z)^G\longrightarrow Z
$$
onto. The open set may depend on $Z,t$. The coefficient of $D+m$ is independent of $d$.

We first prove a restricted statement at a special tuple. At this tuple an assignment of rows in a determinant calculation can be forced to take a specified order by using the $U$ coordinates. We then perturb the tuple to lift the remaining weights.

## 2. Ordering projective points

Use row vectors $p_1,\ldots,p_d$ of length $k$ with first entry one. Choose them generically, in particular with every $k$ independent. There is a polynomial $L(q_1,\ldots,q_d)$ in rows of length $k$, of total degree $h\le H_k(d)$ for a polynomial $H_k$, with these properties.

* It has a separate degree $h_i$ in each row, and is a linear combination of products of $h/k$ maximal minors.
* It is one at the ordered $p_i$, and zero at every other permutation of these rows.

To see this, on each $(k+2)$-subset choose an ordering $(I,a,b,c,e)$ where $I$ has length $k-2$. Write brackets for determinants in the indicated order and use
$$
             \frac{[Iab][Ice]}{[Iac][Ibe]} .
$$
As a rational function of generic rows this depends on each of the $k+2$ projective points. Indeed in the polynomial ring on unrestricted rows each of the four distinct maximal minors is irreducible. For any given row a factor involving that row in the numerator cannot cancel, even over the field of the other rows, by primitivity of the nonconstant minors in that row. The ratio has degree zero under scaling each row, so dependence persists on the affine chart. Ratios on different underlying subsets therefore differ generically, also for arbitrary orders. All these are finite simultaneous open requirements.

For each chosen ordered subset and each ordered list of distinct indices with different underlying subset, subtract the value of the ratio at that list of $p$'s from the ratio on the chosen subset of variable rows, clearing the displayed denominator. Multiply all such differences and divide by their nonzero product at the ordered $p_i$. The two terms of each factor have the same separate degrees. A nonidentity permutation moves some $(k+2)$-subset for $d\ge k+3$, so the product works. We can take
$$
                          H_k(d)=2k d^{2(k+2)}.                    \tag{F2}
$$

## 3. The special tuple and its compatible weights

With the basis $x_i$ of $F$, take the tuple $u^0$ with
$$
 u^0(f\otimes y)=\sum_i f(e_i)\,p_i y,\qquad
 (u^0\cdot(g,A))(f\otimes y)=\sum_i f(g_{i*})\,p_i A y .
$$
Here $f$ is a homogeneous polynomial in the basis letters of $F$, $e_i$ is the $i$th coordinate row, $g_{i*}$ is row $i$ of $g$ and $y$ is a column in $U$. We use right translation on points, so evaluating a translated polynomial at $u^0$ evaluates the original at $u^0\cdot(g,A)$.

Set
$$
                 M=t+\rho,\qquad l=(t+m)/k .
$$
With $l$ integral and
$$
        t\ge 100k^2\big(D+m+d(H_k(d)+d+1)\big),                     \tag{F3}
$$
every $F$ weight vector $v\in Z$ of weight $\eta$ satisfying
$$
                              \eta_i\equiv M\pmod d                \tag{F4}
$$
is attained by evaluation of an invariant at $u^0$. It is enough to prove this for tensor products of irreducibles, and pure tensors in the weight space, by linearity.

Write $\rho_Z$ for the action. It suffices to express the coordinates of
$$
                  \det(g)^M\det(A)^l\,\rho_Z(g^{-1},A^{-1})v       \tag{F5}
$$
as degree $t$ polynomials at $u^0\cdot(g,A)$. Indeed the image of restriction to this orbit is a finite dimensional module. With right translation of arguments and action on values, (F5) has the indicated pair of determinant characters. Complete reducibility gives a preimage of that type. Evaluation at the identity yields $v$.

Choose the least $s\ge D$ congruent to $M$ modulo $d$, taking $D$ integral by rounding down if necessary. The factor $\det(g)^s$ makes the inverse action on the first irreducible polynomial since its largest part is at most $D$. A coordinate of that polynomial has degree $s-\eta_i$ in row $i$ by left diagonal scaling. Put
$$
     b_i=(s-\eta_i)/d,\qquad n=(M-s)/d,\qquad N_i=n+b_i .
$$
All are integers, $0\le b_i\le n$, and $\sum N_i=t$. In fact $\rho\le D$ and (F3) gives
$$
                  .9t/d\le n\le N_i\le 1.1t/d .                    \tag{F6}
$$
For each row monomial $B(g)$ of degrees $d b_i$ we will realize $\det(g)^{dn} B(g)$ together with the needed polynomial in $A$.

## 4. Forcing the row choices

Use $t$ vertices for occurrences of the tuple. Each has $d$ positions for $F$ and one for $U$. Expanding at $u^0\cdot(g,A)$ chooses one row index per vertex. A determinant tensor on one $F$ position from each of $d$ vertices gives the determinant of their chosen rows in the specified order. It forces a permutation. The following construction is included to give the position budget.

Use $n$ groups of $d$ vertices with indices $1,\ldots,d$. Impose one ordered determinant per group. For successive groups exchange the indices in the one-set of a binary digit between them and impose one determinant on each of the two resulting lists, ordered by index. Do this separately for each of the $\ell=\lceil\log_2 d\rceil$ digits of distinct codes. The relative permutation must preserve every one-set, forcing equality. In group $j$ give each index in $I_j=\{i:b_i\ge j\}$ an extra vertex. Use one determinant replacing the vertices in $I_j$ by the extras, and one replacing those in each one-set intersected with $I_j$. The first forces the correct set of rows on the extras, and the others force each individual row.

Each vertex uses at most $2+5\ell\le d$ positions for large $d$. There are at most $n(2+3\ell)\le dn$ determinants. Every one uses one position of each index. Add further determinants in index order up to $dn$ using arbitrary free positions, possible since index $i$ has $dN_i\ge dn$ positions. Fill its remaining $d b_i$ positions with the prescribed coordinate letters of $B$. Every surviving assignment is one permutation $\pi$ repeated throughout. Its contribution before the $U$ positions are filled is
$$
                     \det(\pi g)^{dn} B(\pi g)
$$
where row $i$ of $\pi g$ means row $\pi(i)$ of $g$. It has $N_i$ available copies of $p_{\pi(i)} A$ at index $i$. These determinant tensors and the tensors below are simply evaluated on ordered occurrences of the same tuple. This gives homogeneous polynomials even when a tensor was specified without first symmetrizing its inputs.

## 5. Using the remaining positions

Each coordinate of the second inverse action times $\det(A)^m$ is polynomial of degree $u=km-m$, since the largest part is at most $m$. Thus we need each monomial of degree $u$ in the entries of $A$ times $\det(A)^{l-m}$.

First allocate $h_i$ positions at index $i$ to $L$ of Section 2. This removes every permutation but the identity and contributes $\det(A)^{h/k}$ on it. Next write each of the $u$ matrix entries as a linear combination of entries of $p_i A$ for a block of $k$ consecutive indices, with cyclic wrap. Use successive starting indices cyclically. Each expanded term uses $u_i\le k\lceil u/d\rceil$ copies at index $i$. Complete **each term separately** with determinants on distinct indices. Indeed for $d\ge 4k$, (F3) and (F6) give
$$
             0\le N_i-h_i-u_i\le 1.1t/d\le (t-h-u)/k .
$$
The sum of these remaining counts is $t-h-u$, divisible by $k$. They can be grouped in lists of $k$ distinct indices. If there are $q$ lists left, decrement the $k$ largest positive counts, including all counts equal to $q$. This preserves the bound for $q-1$. Normalize each determinant by its nonzero value on the corresponding $p$'s. On the surviving assignment they contribute $\det(A)^{(t-h-u)/k}$, completing the desired exponent since $(t-u)/k=l-m$. This proves (F5) and the special evaluation claim.

## 6. Removing the weight condition

The first form at $u^0$ is the Fermat form. For each directed edge $i\to i+1$ and $j=2,3$ put $\alpha=(d-j)e_i+j e_{i+1}$. Use the matrix whose entries, for monomial exponents $\beta,\gamma$ of degrees $2,d-2$, are the evaluations of the first form on $x^{\beta+\gamma}$. Take the minor $Q_\alpha$ with first $d$ rows and columns the pure powers in matching order. Append the row $e_i+e_{i+1}$ and the column $\alpha-e_i-e_{i+1}$.

Every such minor vanishes on the entire orbit since every linear combination of the forms there is a sum of at most $d$ powers. The original block at $u^0$ is the identity and the border is zero. For a common perturbation $u'$ giving value one on all the specified monomials in the first form,
$$
 Q_\alpha(u^0+z u')=z+O(z^2),\qquad
                 \mathrm{wt}_F Q_\alpha=d{\bf1}+\alpha .
$$
The weight follows by adding the row and column exponents.

For each basis weight vector $v$ of $Z$ of weight $\eta$, multiply by $d-1$ such minors per edge of the path. Use $j=2$ or $3$ to arrange
$$
                     \eta+\sum\alpha\equiv M{\bf1}\pmod d .
$$
Each switch adds $e_{i+1}-e_i$. Their coefficients can take all residues, and they generate the vectors with zero coordinate sum modulo $d$. The required difference has that sum because the total weight of $Z$ is $d\rho$. Write $P_v$ for the resulting polynomial times $v$, $h_0=(d-1)^2$ and $t_0=(d+1)h_0$. Thus
$$
                     P_v(u^0+z u')=z^{h_0}v+O(z^{h_0+1}).
$$

Let $Z'$ be the module spanned by all translates of all $P_v$ inside $R_{t_0}\otimes Z$. Its bidegree is $(d(\rho+t_0),m+t_0)$, with $F$ weight bound $D+d t_0$. All its elements vanish to order at least $h_0$ at $u^0$, by the orbit vanishing. Apply Sections 3–5 with $t-t_0,Z'$ to prescribe the value $P_v$ at $u^0$. Both determinant exponents are unchanged and (F4) holds by construction. For instance (F1) suffices with
$$
 C_k=100k^2,\qquad P_k(d)=t_0+C_k\big((d+1)t_0+d(H_k(d)+d+1)\big).
$$
Multiplying the two polynomial factors gives an invariant with leading term $z^{h_0}v$ along the same perturbation. Indeed the variation of the outer coefficient contributes only from order $h_0+1$ on. The evaluated columns have a nonzero maximal minor as a polynomial in $z$. This proves Proposition 1. $\square$

## 7. A consequence for modules

Suppose $\mathcal H$ is a $G$-equivariant graded module over $R$, torsion-free over $R$, with polynomial general linear actions in the components in question. Let $L\subset\mathcal H$ be a finite dimensional submodule for the two general linear groups of bidegree $(d\rho,m)$. Suppose each occurring $F$ type has spread (largest minus smallest part) at most $D$. Then under (F1),
$$
       \dim (R_t L)^G\ \ge\
       \frac{\dim L}{(d\rho+1)^{d^2}(m+1)^{k^2}} .                  \tag{F7}
$$

For an irreducible type $Z$ occurring in $L$, subtract its smallest $F$ part from every part, which leaves the special linear representation unchanged. All weight entries are now bounded by $D$, and the degree is still divisible by $d$. Proposition 1 supplies $\dim Z$ invariant tensors whose coefficient matrix is invertible over the fraction field. For an intertwining map $Z\to L$, apply it to the vector factors of these tensors and multiply into the module. If all resulting invariants vanish, invert the matrix over the field. Torsion-freeness forces the map to be zero. This bounds the multiplicity of $Z$ by $\dim Z$ times the invariant dimension. The sum of squared dimensions of all possible types is at most the denominator of (F7), by matrix Cauchy in both degrees, or by bounding the number of monomials in each matrix. This proves the estimate. One may tensor the module with a fixed polynomial representation on which $R$ does not act, with the action of $R$ on the first factor only.

We also use the following consequence with no module. For each $2\le j\le k$ the polynomials on $j$ forms contain a nonzero core invariant of row type $\det^w$ for every $jw\ge P_j(d)$, by Proposition 1 with the trivial representation. For $j=1$ all $w\ge4d^4$ work by [the single-form generic lemma](../fermat-lifts/Fermat.md#3-a-basis-of-covariants-at-a-generic-point).
