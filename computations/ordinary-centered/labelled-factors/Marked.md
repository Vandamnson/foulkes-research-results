# An extra transfer from a prescribed donor

Work over $\mathbb C$. Let $b\ge m\ge2$ and keep the $m$ donor slots labelled. On $(\operatorname{Sym}^b V)^{\otimes m}$ write
$$
     D_w=\prod_{i=1}^m (w\cdot\partial_{v_i}),\qquad
     B_z=(w\cdot\partial_{v_z})^{\,b-m+1}\,D_w
                  \qquad(1\le z\le m).
$$
The receiver $w$ takes one letter from every donor and another $b-m+1$ from the distinguished donor $z$. Its final degree is $b+1$.

**Theorem.** For $\lambda\vdash mb$ with $\lambda_2\le b$, $B_z$ is injective on the entire $\lambda$ component unless $\lambda=(b^m)$. It kills that rectangular component.

At $b=m$ this gives the injectivity used in [the labelled theorem, §4](Proof.md), even with an arbitrary distribution of the deficits below the first row. At general $b$ the elementary transfer argument permits taking $b$ letters into the new slot. We cross that limit in the stated range.

## 1. Removing the first row

There are no input labels of length greater than $m$ by horizontal Pieri. Take a letter highest vector of label $\lambda$. It uses at most the first $m$ letters, so use $m$ coordinates, padding if needed. Write $v_i=(x_i,Y_i)$ with $x_i$ the first coordinate. Then
$$
            f(v_1,\ldots,v_m)=
                    \bigg(\prod_i x_i^b\bigg)G(Y_1/x_1,\ldots,Y_m/x_m),
$$
where $G$ is invariant under simultaneous translations and highest of type $\mu=(\lambda_2,\ldots,\lambda_m)$ on the remaining letters. Indeed the raises into the first letter become translation derivatives at $x_i=1$. The formula follows by homogeneity. This is the labelled version of the [centering calculation](../one-over/Proof.md#a-centering-and-complementing-the-tail).

Set $w$ equal to the first coordinate vector. A monomial of $G$ of site multidegree $d$ survives the differentiation defining $B_z$ precisely when
$$
                 d_i\le b-1\text{ for every }i,\qquad d_z\le m-2.           \tag{1}
$$
Distinct surviving monomials remain distinct. It will suffice to show that every nonzero $G$ under consideration has such a term. For the rectangle there can be no output of letter type $(b^m)$, since the output has a factor $\operatorname{Sym}^{b+1} V$.

Let $H$ be the sum-zero hyperplane in $E=\mathbb C^m$ with standard basis $e_1,\ldots,e_m$. Translation invariance means the site generators can be taken in $H$. By the matrix Cauchy decomposition, the highest space of type $\mu$ identifies with $\mathbf S_\mu H$ inside $\mathbf S_\mu E$. Its degrees in the original independent sites are the diagonal weights of the ambient space. No individual site dilation is required to preserve $H$.

Write $h_j=\mu'_j$ for $1\le j\le b$, padding with zeros since $\mu_1\le b$. Use the natural column embedding
$$
 \mathbf S_\mu E\ \longrightarrow\ \bigotimes_{j=1}^b\bigwedge^{h_j} E.
$$
The tensor product of the highest initial wedges generates the copy of $\mathbf S_\mu$, compatibly with inclusions of vector spaces and with diagonal weights. Thus the tensor representing $G$ belongs to $\bigotimes_j\bigwedge^{h_j} H$. Its degree $d$ coordinates are indexed by subsets $K_j$ of size $h_j$ such that $i$ occurs in $d_i$ of the subsets.

## 2. Spanning with prescribed omissions

Use the standard Euclidean form and complexify. Define $p_i=e_i-\mathbf 1/m$, the orthogonal projections of $e_i$ to $H$. A coordinate test at $K_j$ restricts on $\bigwedge^{h_j}H$ to pairing with the wedge of the $p_i$ for $i\in K_j$, in increasing order. We will show that the tests satisfying (1) span the dual of the **whole** product of exterior powers on $H$.

Put $I_j=[m]\setminus K_j$. The $b$ sets $I_j$ are nonempty because $h_j\le m-1$. At least one has size at least two, since otherwise the label is rectangular. We need
$$
     \bigcup_{j=1}^b I_j=[m], \qquad
     \#\{j:z\in I_j\}\ge b-m+2 .                                       \tag{2}
$$
Without the two conditions, the products of projected wedges span since the $p_i$ span $H$.

Here is the exchange used to enforce (2). If $i\notin I_j$, the factor indexed by $K_j$ contains $p_i$. Replace it by $-\sum_{\ell\ne i} p_\ell$. Terms with a repeated wedge entry vanish. In the remaining terms $I_j$ is replaced by
$$
                      (I_j\setminus\{\ell\})\cup\{i\}
                               \qquad(\ell\in I_j).
$$
The signs from reordering do not affect the spanning argument.

Call a label private if it belongs to just one of the sets $I_j$. If some label is absent, at most $m-1<b$ labels occur, so at least one position has no private label. Insert the absent label there by the exchange. In each summand the number of labels present increases. Repeat to achieve the first condition of (2).

Now suppose $z$ still occurs fewer than $b-m+2$ times. At least $m-1$ positions omit $z$. Some such position has no private label. Indeed, otherwise all $m-1$ labels other than $z$ would be private, in distinct positions. Those positions would all be singletons and every other position could only contain $z$, contradicting the existence of a nonsingleton. Insert $z$ at a position omitting it with no private label. Each term retains full coverage and increases the count of $z$. Iterating proves the spanning assertion.

Thus every nonzero $G$ has a nonzero projection at a multidegree satisfying (1), proving the theorem.

## 3. Scope

For $\lambda_2=b+t>b$ we would need $b+t$ positions. Now a polynomial input forces the coordinates with a label occurring fewer than $t$ times among the complements to be zero. Detection requires at least $t+1$ occurrences of every label and $t+b-m+2$ of $z$. The exchange above need not improve these counts in every term. We make no assertion here for that range. The theorem concerns one extraction into a receiver of degree $b+1$. It does not construct the desired map into $S^b(S^m V)$.
