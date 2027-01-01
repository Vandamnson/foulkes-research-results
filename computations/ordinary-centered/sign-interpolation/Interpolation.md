# Recovering two alphabets by changes of sign

All spaces are over $\mathbb C$. Let $U_m$ be the permutation module on $m$ labels, $V_m$ its sum-zero subspace and $R_j(m)=\operatorname{Sym}^j V_m^*$. Let $\nu$ have width $q\ge1$ and length $l$. In $S_\nu V_m^*$, put $F_e(m)$ equal to the span of the images of coordinate expressions on at most $e$ labels. Equivalently take tensors of exterior columns of heights $\nu'_j$ with at most $e$ distinct coordinate covectors, then project onto the Cartan summand. Column inclusion and projection preserve label multidegrees before centering.

For integers $D\ge2$ and $N$ set
$$
       H=q+2D-2,\qquad E=N-q,\qquad f=E-H,\qquad J=2H+1 .
$$
Assume $f\ge1$ and $l+H+2\le N$. Define
$$
 X=S_\nu V_{N+1}^*/F_E(N+1),\qquad Z=S_\nu V_N^*/F_f(N).
$$
Restrict $X$ to the subgroup $\mathfrak S_N$ fixing the last label.

**Proposition.** There is an injection of vector spaces
$$
 \bigoplus_{\substack{u,v\ge0\\2u+v\le D-1}}
         \left(R_v(N)\otimes X\right)^{\mathfrak S_N}
   \ \longrightarrow\
         \left(R_J(N)\otimes Z\right)^{\mathfrak S_N}.               \tag{1}
$$
This uses the transverse Schur module in the construction. In particular the left side in (1) can be counted in a single scalar degree.

## 1. A finite interpolation lemma

Let $L:\mathbb C^m\to\mathbb C^d$ be a linear map any $d$ of whose columns are independent. Suppose $m\ge d+s-1$ and $s\ge1$. Every polynomial of total degree at most $s$ on $\mathbb C^d$ is determined by its values at
$$
                 L(\epsilon_1 a_1,\ldots,\epsilon_m a_m),
                \qquad \epsilon_i\in\{1,-1\},\qquad a_i\ne0.         \tag{2}
$$
Indeed take a putative nonzero polynomial vanishing at these points, of top degree $j>0$. For distinct indices $i_1,\ldots,i_j$, average the values multiplied by $\epsilon_{i_1}\cdots\epsilon_{i_j}$. Only the squarefree coefficient on these indices contributes, so the symmetric polarization of its leading form vanishes on these $j$ distinct columns. Fix $j-1$ and vary the last one. The remaining columns span $\mathbb C^d$, giving vanishing with the last argument arbitrary. Continue in this way until all arguments are arbitrary. This contradicts the leading form being nonzero. A nonzero constant cannot vanish on the set, completing the proof.

## 2. The substitution

Set $m=N-1$ and distinguish the $N$th of the first $N$ labels, denoting it by $*$. Use the first $N$ coordinate covectors as a basis of $V_{N+1}^*$ and denote its last member by $w$. Thus we have the raw permutation space
$$
                U_N=U_m\oplus\mathbb C w .
$$
In $V_N^*$ use the first $m$ coordinate covectors as a basis, obtaining the restriction $V_N^*\cong U_m$ under $\mathfrak S_m$. The omitted coordinate on $V_N$ equals minus their sum. In these chosen bases the inputs in (1) have representatives
$$
                 P_{u,v}\in\operatorname{Sym}^v U_m
                               \otimes S_\nu(U_m\oplus\mathbb C w)
$$
invariant under $\mathfrak S_m$. We choose an $\mathfrak S_N$-equivariant section of $X$ consisting of tensors of raw support at least $E+1$ on $U_N$. This is possible because all tensors of support at most $E$ lie in $F_E(N+1)$, and the remaining coordinate multidegrees are permuted by $\mathfrak S_N$.

Write $P_{u,v,r}$ for the part of degree $r$ in the transverse vector $w$, with $0\le r\le q$. Let $y_1,\ldots,y_m$ be the new scalar variables, $e_j$ the transverse basis vectors of $U_m$ and
$$
        t=\sum_j y_j,\qquad s=\sum_j y_j^3,\qquad Y=\sum_j y_j e_j .
$$
Map the direct sum into $\operatorname{Sym}^H U_m\otimes S_\nu U_m$ by
$$
             \sum_{u,v,r}
              s^u\,t^{H-3u-2v-r}
                    P_{u,v,r}\big((y_j^2)_j,\ w\mapsto Y\big).       \tag{3}
$$
The exponent of $t$ is nonnegative since $3u+2v\le2(D-1)$. This is an equivariant substitution for $\mathfrak S_m$.

It is injective before passing to any output quotient. Realize the Schur factor by products of initial minors on $l$ row covectors, writing $X_0$ for the matrix of their restrictions to $U_m$. The extra column gives $l$ independent arguments $z$ in the input realization. After the substitution these arguments are $z=X_0 y$. Fix generic $c_j=y_j^2$ with distinct nonzero values. The $l+2$ linear forms on $y$ consisting of
$$
                 X_0 y,\qquad \sum y_j,\qquad \sum c_j y_j
$$
then give $z,t,s$ on this set of square roots. Any $l+2$ columns of the coefficient matrix are independent for generic $X_0$. Indeed the last two rows have rank two on each such choice, so the other rows can complete them, and there are only finitely many choices. As $m\ge(l+2)+H-1$, Section 1 recovers the polynomial in $z,t,s$ of total degree at most $H$ for these fixed $X_0,c$. Its degree in $z$ determines $r$, the exponent of $s$ gives $u$, and the exponent of $t$ gives $v$. Thus vanishing of (3) forces every original polynomial to vanish for generic $X_0,c$ and all $z$. The initial-minor realization is faithful, proving injectivity.

## 3. Keeping the needed support

Call a label high in a transverse coordinate monomial if its degree there is at least two. We claim that every coefficient of (3) has the following two properties in its raw transverse expansion on $U_m$.

* Each monomial has support at least $E$.
* Each monomial has at least $f$ high labels.

For an input scalar monomial of degree $v$, at most $v$ labels are used in it. The transverse coefficient is invariant under permutations of the remaining labels in $U_m$. Among these remaining labels, at most $q$ can have transverse degree one in a nonzero coordinate term. Indeed in the exterior-column realization, two such labels in the same slot would have a transposition fixing all other slots and reversing that slot. The original transverse support was at least $E+1$, so ignoring $w$ leaves at least $E$ labels, of which at least $E-v-q\ge f$ are high. Substituting for $w$ can only increase those counts.

Now fix an output scalar monomial in (3) and let $A$ be the set of labels in it, with $|A|\le H$. Its transverse coefficient is invariant under permutations of the other $m-|A|$ labels, called anonymous. We show that no nonzero coefficient with the two properties can belong to $F_f(N)$.

Work in exterior columns before projecting to a Schur type, with the distinguished label $*$ represented by minus the sum of all $m$ basis elements. The following argument extends [the raw-support argument](../double-power/Two.md#5-comparison-with-the-high-transverse-quotient) to the labels fixed by the scalar monomial. In the invariant part of $F_f(N)$ we can use orbit sums of expressions of support at most $f$ in the $N$ labels with no anonymous label of degree one. Indeed sum an anonymous singleton over the available anonymous labels. By the sum relation the result is minus the sum over $*$, the labels of $A$ and the already used anonymous labels. Full support cannot increase, and the number of anonymous labels decreases. Iterate and average. The column inclusion of $F_f(N)$ allows this argument, since a Cartan projection preserves support on raw labels.

If $*$ is used, consider the largest positive degree $j$ of $*$ occurring in a presentation of the coefficient, grouping the raw terms of that degree. We have $j\le q$. There are enough fresh anonymous labels to replace its $j$ occurrences by distinct new labels since
$$
                 |A|+(f-1)+q\le H+f-1+q=m .
$$
This gives the component with exactly $j$ anonymous singletons, and the map to that component is injective on the grouped terms. To see this, in each resulting coordinate tensor replace those singletons by $*$ and restore the order in each wedge. Each distinct assignment contributes the same original tensor with the common sign $(-1)^j$. The number of assignments is positive and depends only on the number of anonymous labels already used, which is recovered as well. Lower distinguished degrees cannot contribute. This component has at most $f-1$ high labels and must therefore be zero. Removing the highest degree successively leaves only the expressions without $*$, which have support at most $f<E$. This proves the claim.

Consequently projection to $Z$ is still injective on the invariant input of (3).

## 4. Removing the distinguished label

For each $i$ of the $N$ labels, take a copy of $R_H(N)$ and multiply it by $\ell_i^{H+1}$, where $\ell_i$ is the $i$th coordinate covector on $V_N$. Summing these maps gives an injection
$$
       \operatorname{Ind}_{\mathfrak S_{N-1}}^{\mathfrak S_N}
                \operatorname{Sym}^H U_m\ \longrightarrow\ R_J(N).    \tag{4}
$$
Indeed the copies in the induced module are precisely the summands just described, since the restriction of $V_N^*$ is $U_m$. To check independence of the images, fix one $i$ and reduce a proposed relation modulo $\ell_j^{H+1}$ for all $j\ne i$. Those $N-1$ coordinates are independent. In the truncated polynomial ring on them, multiplication by the $(H+1)$st power of their sum is injective from degree $H$ since
$$
                   2H+(H+1)\le (N-1)H .
$$
Here $H\ge3$ and $N\ge H+3$. This is the usual binary string rule. On one factor with basis $1,x,\ldots,x^H$ take multiplication by $x$ as the raising operator and $x^j\mapsto j(H-j+1)x^{j-1}$ as lowering operator. On the tensor product each irreducible string is symmetric around total degree $(N-1)H/2$, giving the asserted injectivity. No relation of the truncation is present in degree $H$. This proves (4) by varying $i$.

After Section 3 the space embeds into $(\operatorname{Sym}^H U_m\otimes Z)^{\mathfrak S_{N-1}}$. Applying Frobenius reciprocity and (4) now gives (1). $\square$
