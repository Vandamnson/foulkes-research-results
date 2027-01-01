# A height bound from the short columns

Work over the complex numbers. This is a proposed argument awaiting independent review.

**Theorem.** Let $b>a\ge2$, $\lambda=(A,B,\nu)$ a partition of $ab$, $B=a+k$ with $k\ge2$, $q=\nu_1$, and $H=1+\ell(\nu)$. Suppose
$$
                    B+q\le2a,\qquad H\ge k+1.                    \tag{1}
$$
Then $[s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]$. In fact when $\ell(\lambda)\le a$ the centered restriction onto the unrestricted source is surjective.

In terms of $x=k-1$, (1) uses $\ell(\nu)\ge x+1$. The comparison for small $k$ is already treated in earlier work. This variable-$k$ criterion holds at every positive gap.

## 1. Centering and the two tests

Assume $\ell(\lambda)\le a$, since otherwise the source vanishes by horizontal Pieri. Let $\rho=(B,\nu)$, $n=b$, $\Omega=\{1,\ldots,n\}$, and put
$$
 V=\{z\in\mathbb C^n:\textstyle\sum_i z_i=0\},
 \quad v_i=e_i-\mathbf1/n,\qquad \ell_i(z)=z_i,\qquad H_i=\ker\ell_i .
$$
Use the [centered restriction and its tests](../second-width/main.tex), recalled here. Translation-invariant highest polynomials of type $\rho$ symmetric in $j$ vector arguments form a space $U_j$. Imposing individual degrees at most $d$ in those arguments gives dimension $[s_{(jd-|\rho|,\rho)}]h_j[h_d]$ for dominant padding, by homogenization with a new initial letter. Restricting centered configurations by adjoining zeros gives a surjection $U_n\to U_a$. Indeed, extend a function on centered arguments by first subtracting their mean. Symmetric polynomials are linear combinations of products of sums of positive-degree single-site monomials and constants, by separating repeated indices. The sums extend compatibly on centered arguments. Equivariance and semisimplicity allow restriction to any highest type. Surjectivity on the subspace of degree at most $a$ at each of the $n$ sites thus suffices.

Suppose this last surjectivity fails. Pull a nonzero functional on the cokernel back to $U_n$, and evaluate it on averaged products of initial minors. These products span by the Cauchy decomposition and averaging. The column heights of $\rho$ consist of $q$ nonsingleton columns of heights $c_1=H\ge\cdots\ge c_q\ge2$ and
$$
                       p=B-q\ge 2k
$$
singleton columns, called short. We have a nonzero functional $G$ with $p$ symmetric arguments in $V$ and one argument in each $\bigwedge^{c_j}V$. Write $v_D=\bigwedge_{i\in D}v_i$ and $\Delta_D=\bigwedge_{i\in D\setminus\{t\}}(e_i-e_t)$ for $t\in D$, choosing orders up to sign. In a slot of height $c$ the sets have size $c$ and $c+1$ respectively.

* On coordinate wedges $v_D$, the functional vanishes if the union has size greater than $a$, since a zero site then occurs after restriction in every permutation.
* On difference wedges $\Delta_D$, it vanishes if every label is absent from at least $k$ sets. Each affine determinant is of degree at most one at any site. Thus the product has cap $B-k=a$.

Either test may be forced by a subset of the slots, leaving others arbitrary by multilinearity. In particular this holds for the degree test on the short slots alone. For the short input $v$ and a nonsingleton input $D=y_1\wedge\cdots\wedge y_c$, the determinant exchange gives
$$
 G(\ldots,v,D,\ldots)
   =\sum_{i=1}^c G(\ldots,y_i,D[i\leftarrow v],\ldots).            \tag{2}
$$
This follows by Cramer's rule on the first $c$ letters and extension by polynomiality.

## 2. Testing the short slots together

Let $r=p-k$. On the short slots alone, $G$ belongs to
$$
            \sum_{z\in\Omega}\ell_z^{\,r+1}\operatorname{Sym}^{k-1}V^*,
                                                                    \tag{3}
$$
with coefficients in the dual of the nonsingleton tensor product. To see this, identify $\operatorname{Sym}^p V$ with scalar translation-invariant polynomials of degree $p$ in $n$ sites $t_i$, by sending $v\in V$ to $\sum_i v_i^{\rm coord} t_i$. Those of individual degree at most $r$ are spanned by products of $p$ differences with every site used at most $r$ times. Indeed, homogenize at each site to degree $r$ in two letters. Annihilation by $\sum_i\partial_{t_i}$ is precisely the highest equation for these letters. By Cauchy the highest space is spanned by products of first-row entries and two-row determinants, then projected to the required multidegrees. Each nonzero product has $p$ determinants, and dehomogenization gives the stated spanning set. All these products vanish against $G$ by the second test.

The subspace of the individual bounds is the common kernel on $\operatorname{Sym}^p V$ of the contractions $\ell_z^{r+1}$, since these are exactly the derivatives $\partial_{t_z}^{r+1}$. Taking its annihilator gives (3).

For each $z$ choose the projection $V\to H_z$ along $v_z$. Expanding (3) using these projections writes the diagonal short form as a sum of terms
$$
                \ell_z^{p-j}R_{z,j},\qquad 0\le j\le k-1,          \tag{4}
$$
where $R_{z,j}$ uses the projected argument to degree $j$. Fix a largest $t$ with some $R_{z,t}\ne0$, and one such $z$. For $t\ge1$ choose $t$ edges $e_i-e_j$ avoiding $z$ in its polarized arguments and retaining a nonzero functional on the nonsingletons. These edges span $H_z$. Choose $t+1$ distinct labels outside $z$ avoiding the intersection of the endpoint pairs of the $t$ edges. This is possible since the intersection has at most two points, $n-1\ge a\ge H+1\ge k+2$, and $t\le k-1$. Use the corresponding $t+1$ star edges $e_z-e_i$ as additional short inputs.

On these $2t+1$ fixed inputs every term of (4) indexed by $z'\ne z$ vanishes. At least $t$ star edges avoid $z'$, and if only $t$ avoid it, one of the original edges avoids it as well. Since $j\le t$, some pure factor $\ell_{z'}$ must vanish. The $t$ original edges kill all lower terms at $z$ and must occupy precisely $R_{z,t}$ in the surviving one. Thus the remaining functional is a nonzero multiple of
$$
                   \ell_z^m R,\qquad m=p-2t-1\ge1,                \tag{5}
$$
where $R$ is the nonzero nonsingleton functional selected above. If $t=0$, use two distinct star edges, giving (5) with $m=p-2\ge2$.

Substitute (5) in the exchange identity (2), using one remaining short slot. This says $\ell_z\wedge R=0$ in each nonsingleton column. Equivalently $R$ factors through contraction by $\ell_z$ in every column. The coordinate test, using the $m$ free short slots to cover as many additional labels as needed, gives
$$
         R((v_{D_j})_j)\ne0
              \quad\Longrightarrow\quad
                \left|\bigcup_jD_j\right|\le a-m\le q+k-1 .        \tag{6}
$$
Indeed every $\ell_z(v_i)$ is nonzero and the fixed slots can be arbitrary for this test. For $t\ge1$ the bound is $a-m=q-k+2t+1\le q+k-1$, and for $t=0$ it is $q-k+2$.

## 3. The lower bound on the union

The contracted functional is defined on the tensor product of $\bigwedge^{c_j-1}H_z$. Put $O=\Omega\setminus\{z\}$. In each slot the contraction of $v_{D_j}$ for $D_j\subseteq O$ is a nonzero scalar multiple of $\Delta_{D_j}$, by subtracting one column from the others. Those wedges span because the differences on $O$ span $H_z$. Choose such a tuple retaining nonzero value and with maximum union size $u$. By (6),
$$
                       u\le q+k-1\le a-1<|O|.
$$
Every set has at least one private label, meaning a label occurring in no other set. Indeed, if a set has none, expand its wedge of differences as a signed sum of wedges replacing each one of its labels by an unused point of $O$. This identity follows by expanding relative to the new base point. Every replacement increases the union, contradicting maximality and nonvanishing.

Consequently the first set of size $H$ and a private label of each of the other $q-1$ sets give $u\ge H+q-1\ge k+q$. This contradicts (6) and proves the theorem. $\square$
