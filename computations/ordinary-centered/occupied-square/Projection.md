# Projection with an extra linear factor

Companion to [the square inequality](Proof.md). This calculation uses tests for invariance under adding one row to the others.

## 1. The projection with one more letter

Let $b\ge12$ be even and $n=b-1$. Take $M$ ordinary letters, one more letter indexed by $0$, and a general product $D$ of $n$ linear forms in the ordinary letters. Use the row variables $A,Z_1,\ldots,Z_p$ in these letters. Let $F(Z)$ be a highest polynomial of type $\gamma\vdash g$ in the $p=\ell(\gamma)$ rows, using only ordinary letters. We take $1\le g\le n$.

**Projection lemma.** The map
$$
       F\longmapsto \operatorname{pr}_{(b,\gamma)}
                             \big(A_0 D(A)F(Z)\big)                 \tag{1}
$$
is injective in the following ranges.

* $b/2\le M\le n$ and $p\ge1$.
* $M=b/2-1$, $2\le p\le M-1$ and $g\ge b-2$.

As in [the main argument](Proof.md#2-two-subspaces), use the factorial monomial pairing. In the stated degrees and on inputs highest for the $Z$ rows we can test the projection by pairing with **all** polynomials invariant under the shears $Z_i\mapsto Z_i+c_i A$. Indeed the shear invariant subspace at fixed $A$ degree and total $Z$ degree is stable under the group on the $Z$ rows. Its orthogonal projection commutes with this row group by unitarity and complexification. It sends a $Z$-highest vector to a $Z$-highest vector, now highest for the full row group. This proves the test criterion.

Choose a $p$-subset $I$ of the ordinary positions. Multiply any shear invariant test on the ordinary positions of degrees $(n,g-p)$ by the determinant on the rows $A,Z$ and columns $0,I$. In the pairing with (1) only its term $A_0\det Z_I$ contributes. Thus vanishing of (1) makes
$$
                       D(A)\,F_I(Z),\qquad
                     F_I=\det(\partial_{Z_I})F                     \tag{2}
$$
orthogonal to all these smaller tests. Each $F_I$ is highest of type $\gamma-(1^p)$, since the differential operator transforms by the inverse determinant on the rows.

If all $F_I$ vanish then $F=0$. Indeed the products of initial-row minors of shape $\gamma$ span the highest space by matrix Cauchy, or by taking the column-group span of the principal highest product. Each uses a full height $p$ minor. More precisely, on a fixed column weight $h$, one can restrict to $I$ containing **any one prescribed position $i$ with $h_i>0$**. If a full minor omits $i$, expand the column $Z_i$ in the basis of that minor and clear its determinant. This replaces the full minor by minors containing $i$ and substitutes a basis column for $Z_i$ in another factor. This polynomial identity holds also on singular matrices. Pairing with the resulting products proves the assertion.

For $p=1$ and $M\ge b/2$ the [odd product theorem](../split-quadratic/Projection.md) applied at $n\ge11$ gives injectivity on each derivative of degree $g-1<n$. This proves that case. Below we assume $p\ge2$.

## 2. Tests on positions

Specialize $D=A^d$ for a positive exponent vector of sum $n$. Different input column weights $h$ give different output weights $d+h$, so we can fix $h$. In (2) write $v=h-\mathbf 1_I$ for the $Z$ degrees, omitting a derivative if an entry would be negative. Put
$$
               q=n-|v|=n-g+p\ge p .
$$
We seek polynomials invariant under the shears whose coefficients at $A^d$ span the $Z$ polynomials of degrees $v$, or a specified subspace. Because the pairing at fixed $d$ only contributes the common factor $d!$, this suffices to test $F_I$.

Write $[i,j]_a=A_i Z_{aj}-A_j Z_{ai}$. First consider an ordered construction with some unused earlier $A$ factors, say $R$ of them. Starting with $R=0$, a position with $v_i\le R$ can be processed by matching its $v_i$ chosen $Z$ entries with that many earlier factors, replacing each product by the corresponding bracket. This gives every monomial on this position and leaves
$$
                         R\ \longleftarrow\ R-v_i+d_i .
$$
In particular a position with $v_i=0$ can start a construction. While using individual steps, or pairs made only of two-row brackets, we have $q=R+\sum_{\rm remaining}(d_i-v_i)$.

We also use blocks of positions. Factors left unused in a block are ordinary $A$ factors, available individually for later brackets. Any term from a later block that puts $Z$ in an earlier one strictly decreases the sum of the block numbers of the $Z$ entries. No cross-block choice can increase this sum. Thus at weight $v$ every such earlier occurrence is forced to be $A$. Only the terms with the prescribed degrees **inside** each block need to be computed. This also permits tall determinants with an earlier factor as their $A$ entry. In expanding tests with earlier factors one may first specify the desired product terms and then replace individual unused factors by brackets. At the required weight the coefficient is unchanged except for the appended $Z$ monomial.

Here are the tests used below.

1. **Two positions starting from zero.** Suppose $v_i=1$, $v_l=e\in\{1,2\}$, $d_i\ge e$, $d_l\ge1$. Take $[i,l]_1^{1+e}$ with the unused powers of $A_i,A_l$. The required coefficient is a nonzero multiple of $Z_{1i} Z_{1l}^e$. Varying the row form in the brackets tests the fully symmetric part on the two positions. If the other positions can all be tested, vanishing implies that the polynomial is zero upon setting $Z_i=Z_l$, writing $Z_i$ for an entire column. Indeed the adjoint of this diagonal substitution sends powers of a linear form to nonzero multiples of the products just tested.

2. **A pair with an earlier supply.** Take $d_i=2$, $d_j=3$, $1\le v_i=c\le2$, $v_j=e\ge3$ and $R=c+e-3$. This block tests every polynomial on the pair. The row types by Pieri are $(c+e-t,t)$ for $0\le t\le c$, each once. At $t=0$ use $[i,j]_1^{2+c}$, forcing exactly $c$ copies of $Z_{1i}$ and two of $Z_{1j}$. Pair the remaining $e-2$ occurrences at $j$ with earlier factors, possible since $R\ge e-2$. At $t\ge1$ use $t$ determinants on rows $A,Z_1,Z_2$ and columns consisting of an earlier position and $i,j$. This gives $t$ copies of the $Z$ minor on $i,j$ in the required coefficient. Process the remaining $c-t$ first-row entries at $i$ and then $e-t$ at $j$ individually. Indeed $R-t\ge c-t$ and $R-c+2=e-1\ge e-t$. These coefficients are highest vectors of the indicated types. Row substitutions give the entire pair space.

3. **Two degrees equal to two.** Take $d_i=2$, $d_j=3$, $v_i=v_j=2$, $R=1$. The tests detect types $(4)$ and $(3,1)$. Use $[i,j]_1^4$ for the first, and one tall determinant using the earlier factor times $[i,j]_1^2$ for the second. The relevant binomial coefficients, with signs, are $6$ and $-2$. The two tests leave respectively two and three unused factors. We need only two. Only type $(2,2)$ can escape. This type at the given bidegree is fixed by $\mathrm{SL}_2$ mixing the two columns, since it is spanned by products of two $Z$ minors on these columns.

In all these tests we supply the remaining powers of $A$ as ordinary factors. Within a pair the binomial coefficient comes from taking the prescribed number of copies of each of the two terms of a bracket. Thus permutations of identical slots add with the same sign.

## 3. The two dimensions

**At $M\ge b/2$.** Use $d_i=1,2$ summing to $n$. If some $v_i=0$, start there. With $R\ge1$ there is always a next step until all positions have been processed. Otherwise, with $k\ge1$ positions left,
$$
                    q\le R+k(1-R)\le1,
$$
contrary to $q\ge2$. The supply remains at least one after every individual step.

If all $v_i>0$, there are at least $2M-|v|\ge p+1$ ones. Some one has $d_i=2$, since the sum of the $d_i-v_i$ is positive. Pair this one with each other one by Test 1. This leaves at least one unused factor, so all other positions can be processed. The polynomial $F_I$ must be alternating under each such transposition by bilinearity and vanishing on the diagonal. These transpositions generate the symmetric group on the ones. There is no nonzero alternating multilinear form in more than $p$ columns of length $p$. This proves $F_I=0$.

**At $M=b/2-1$.** Now $M\ge5$, $n=2M+1$ and $d=(3,2,\ldots,2)$ with triple position $j$. We first dispose of derivatives having some $v_i=0$. Start at a zero, giving $R\ge2$. For $q\ge3$ the individual steps always finish, since failure would give
$$
                      q\le R+k(1-R)+1\le2 .
$$
For $q=2$ we have $p=2$ and $g=n$. Failure is possible only with the triple position alone remaining. The following argument covers all but the pure weight $v=(n-2)\varepsilon_j$.

If $v_j\le2$, take $j$ as soon as the supply is at least two, then finish on the doubles. If $v_j\ge3$ and some other entry is at least three, process all doubles of degree at most two first. The resulting supply is
$$
               R=v_j-1+\sum_{i\ne j,\ v_i\ge3}(v_i-2)\ \ge\ v_j .
$$
Process $j$, then the remaining doubles. Otherwise choose any positive double $i$ and process all doubles except $i$ first. There is a zero among them. Now $R=v_i+v_j-3$ and Test 2 finishes. The pure weight can occur only when the derivative type is $(n-2)$, hence $\gamma=(n-1,1)$. Section 4 below treats this entire label.

It remains to select the derivatives to test. If $h$ has a zero, every nonzero derivative still has a zero. If $h$ has a one, use the derivatives through that position as in Section 1. We are left with $h$ all twos, or all twos with a single three. In the second case use the derivatives through the three. Thus $v$ consists of ones and twos, with respectively $p$ or $p-1$ ones.

If at least two ones occur, fix one of them, say $i$. Test 1 with every other position $l$ leaves at least two unused factors for $v_l=1$, and at least one for $v_l=2$. In the latter case there is another one to process, giving at least two unused factors thereafter. All remaining positions can be processed. It follows that $F_I$ vanishes whenever $Z_i=Z_l$, for every $l\ne i$. For general choices of the other $M-1\ge p$ columns these span $\mathbb C^p$. By linearity in $Z_i$, we obtain $F_I=0$.

Finally suppose $p=2$ and $i$ is the sole one. Test 1 with $l\ne i$ leaves two factors if the triple position belongs to the pair. If it does not, there is just one factor. For each remaining double $k$ use Test 3 on $k,j$. The supply then suffices for the rest. Thus on setting $Z_i=Z_l$ the resulting polynomial must be fixed by $\mathrm{SL}_2$ on each such pair $k,j$. These groups generate $\mathrm{SL}_{M-2}$ on the remaining columns, by elementary matrices and commutators. Since $M-2>2$, no invariant of positive degree in these columns exists on a two-row matrix. For instance matrix Cauchy would require a nonempty rectangle with $M-2$ rows. Therefore this diagonal substitution again gives zero. Linearity proves $F_I=0$ as before.

## 4. The exceptional row derivative

For the label $(n-1,1)$ at $M=b/2-1$ we need injectivity on single-row derivatives of degree $n-2$. At $D=A^d$ all such weights with a zero except the pure weight at $j$ were tested above. For completeness the weights with no zero are also detected. They have at least one one, and we can use the following direct binary argument.

With $v$ positive, $|v|=2M-1$. If $v_j\ge3$ there are at least two ones among the doubles. Start with their Test 1, leaving two factors. The argument for $q=2$ above now works on the remaining positions, keeping a positive double for Test 2 if needed. There is such a double since $M\ge5$. If $v_j\le2$, pair a one with $j$, or if $j$ is the only one, pair it with a double of degree two. Such a double exists in this latter case by the sum. This gives at least two factors, enough to finish on the doubles by $q=2$. For a single row the fully symmetric test on a pair detects its whole weight space.

The pure weight at $j$ is killed since its product has $n+1$ copies of $j$ and the target has width $n$. For a double position $i$ replace $A_j^3$ by $A_j^3+\tau A_i^3$, still a product of three linear forms over $\mathbb C$. On the pure input the resulting linear term has first-row degrees $0,5$ at $j,i$ and degree two at each remaining position. Its second row consists of $n-2$ copies of $j$. Its projection is nonzero by pairing each second-row occurrence with an outside first-row factor. The only old input at this output weight has second-row degrees $n-5,3$ at $j,i$ and zero elsewhere.

To separate these two projections, use two brackets between $i$ and another double $k$, then $n-4$ brackets between $j$ and the remaining outside occurrences. In the latter brackets use each outside position with its residual **total** degree. Those degrees sum to $n-4$ since the outside total was $n$. Supply two unused first-row factors at $j$. The two initial brackets kill the new term and use two second-row entries at $i$ on the old term. In the other brackets exactly one more second-row entry must occur at $i$, all others at $j$, with a nonzero binomial coefficient. Hence the linear term projects outside the old image. Adjoining it to a basis of the old image gives a nonzero leading minor for the deformed map. This proves injectivity for general products and finishes the projection lemma. $\square$
