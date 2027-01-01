# High powers by testing the first row

We bound the cokernel of centered restriction by testing the first row. Only two marked sites are needed even when many large scalar powers can occur simultaneously.

Use the adjacent notation
$$
 \lambda=(A,B,\nu),\quad q=\nu_1,\quad n=a+1,\quad N=n-2,\quad
 K=B-n,\quad E=N-q,\quad P=n-q=E+2,\quad p=B-q=P+K .
$$
Work over the complex numbers, with $q\ge1$, $\ell(\nu)\le N-1$. Let $V_m$ be the sum-zero space on $m$ labels and $U_m$ the permutation space. Write $P_s(m)=\operatorname{Sym}^s U_m$, $R_s(m)=\operatorname{Sym}^s V_m^*$, $J_d(s,m)$ for the degree-$s$ ideal of $d$th powers of centered site coordinates, and $\langle-,-\rangle_m$ for the invariant dimension pairing. Use the transverse support quotients $A_e(m)$ of $S_\nu V_m^*$ as in [Powers](../simultaneous-powers/Powers.md).

Choose integers $r,F$ satisfying
$$
 \begin{gathered}
     3\le r,\qquad 2r\le F,\qquad C=F+r-2\le \min(E,K),\qquad
                2K+r\le(N+1)(r-1),\\
 e+\lfloor K/\max(r,e)\rfloor\le E+1 \qquad (1\le e\le C).
 \end{gathered}                                                       \tag{1}
$$
For instance $E\ge K/4$, $K\ge 2^{18}$ allow $r=9$, $F=\lfloor K/5\rfloor$, by convexity of $x+K/x$ on $[9,C]$. Put
$$
 C_e=\bigoplus_{t=0}^K
 \begin{cases}
    R_t(N+1),& K-t+e<r,\\
    J_{K-t+e+1}(t,N+1),& K-t+e\ge r.
 \end{cases}
$$

**Proposition.** The codimension $c$ of the image of the degree-$a$ capped space on $n$ sites in the unrestricted centered space on $a$ sites satisfies
$$
 c\ \le\ \sum_{e=1}^C\langle C_e,A_e(N+1)\rangle_{N+1}
           +(K+1)\langle U_N\otimes P_{K-F}(N), S_\nu V_N^*\rangle_N .       \tag{2}
$$

## 1. Column alternation with restricted lower entries

Write $\Omega$ for the $n$ sites, $V=V_n^*$, and $\ell_i=e_i-\mathbf1/n\in V$ for the centered site coordinates, identifying with vectors by the permutation metric. Use the standard positive definite Hermitian forms on tensors in these coordinates.

By [Cap](../double-power/Cap.md), the dual defect embeds into the space $\mathcal D$ of sums $G=\sum_z G_z$ of equivariant marked families on the columns of shape $(B,\nu)$. Each $G_z$ has the determinant exchanges and is divisible by $\ell_z^P$ in the $p$ singleton or scalar slots. The sum $G$ has the covering property. It vanishes on any coordinate input using every site among **all** slots, including the singleton slots. Equivalently the raw tensor, via the inclusion of $V$ in $\mathbb C^\Omega$, has no component of full site support. We use a separate tensor position for each box, with column alternation and symmetry in the singleton positions.

Filter by the largest residual scalar degree $t$ in the expansion of each $G_z$ in powers of $\ell_z$ as in the marked family construction. Put $u=K-t$. The coefficient of $\ell_z^{P+u}$, called the leading coefficient at this step, has $\ell_z$ in every nonsingleton column. After those entries are removed its type is
$$
                  R_t(N+1)\otimes S_\nu H_z^*,\qquad
                  H_z^*=V/\mathbb C\ell_z .
$$
Here $R_t(N+1)=\operatorname{Sym}^t H_z^*$. The same leading statement holds for families without the covering condition on their sum, by the individual exchanges.

For $1\le t\le K$ set
$$
 d_0=\begin{cases} C-u,&u<F-1,\\1,&u\ge F-1,\end{cases}\qquad s=t-d_0,\qquad
 L_{zi}=V\cap(e_z-e_i)^\perp\quad(i\ne z).
$$
Thus $0\le s\le K-F$. The restriction $L_{zi}\longrightarrow H_z^*$ is an isomorphism since $\ell_z$ pairs to one with $e_z-e_i$. In the row realization take the tensors
$$
  \ell_z^{P+q+u}\ell_i^{d_0}\psi\ \otimes\ \Psi
       \quad\text{in}\quad
       \operatorname{Sym}^B V\otimes S_\nu V,\qquad
  \psi\in\operatorname{Sym}^s V,\quad \Psi\in S_\nu L_{zi}.                \tag{3}
$$
Use the row-symmetric embedding for $\Psi$. Apply column alternation to the full tensor. This gives the column realization of the Schur module of shape $(B,\nu)$ by the Young symmetrizer, hence the required exchanges. We use the usual image of column alternation after row symmetrization, without any idempotent normalization. The column alternation on the lower rows alone embeds the row realization of $S_\nu$ into its column realization, up to a nonzero scalar. These facts equally follow by taking the adjoint of row symmetrization on the column realization.

At least $P+u$ of the indicated $\ell_z$ entries must be in the singleton slots since there are only $q$ other first-row boxes. At equality all $q$ other boxes contain $\ell_z$. The leading transverse coefficient is therefore
$$
        (\ell_i\bmod\ell_z)^{d_0}\,(\psi\bmod\ell_z)
                  \otimes(\Psi\bmod\ell_z)
$$
up to a fixed nonzero factor. Indeed all placements of the indicated $\ell_z$ entries contributing at equality have the same coefficient, and the lower column alternations followed by wedging with $\ell_z$ are injective on the lower quotient. Consequently these marked generators span all leading coefficients with scalar component in $J_{d_0}(t,N+1)$. This holds equivariantly by averaging over the permutations, with $z$ kept as the mark. For $t=0$ include instead $\ell_z^B\otimes\Psi$ with $\Psi\in S_\nu V$, obtaining the whole degree-zero leading space.

Write $\mathcal H$ for the space spanned by the site averages of these column tensors, including $t=0$. No covering property is imposed on the generators. Their scalar factors have one of the two properties
$$
 \begin{array}{ll}
   \ell_z^\alpha\ell_i^\beta\operatorname{Sym}^{p-\alpha-\beta}V,
            \quad\alpha+\beta\ge P+C,\quad z\ne i,
                  & u<F-1,\\[2pt]
   \ell_z^\alpha\operatorname{Sym}^{p-\alpha}V,
            \quad\alpha\ge P+F-1, & u\ge F-1.
 \end{array}                                                        \tag{4}
$$
Membership means membership in the sum over allowed exponents. Indeed at most $q$ of the displayed first-row entries of (3) can be used outside the singleton slots. This includes $t=0$ in the second case.

## 2. The quotient by the high generators

Bound first $\dim((\mathcal D+\mathcal H)/\mathcal H)$. Work with marked families satisfying the exchanges and scalar divisibility, requiring only that their sum differ from a covering tensor by an element of $\mathcal H$. This condition is preserved under subtracting any of the marked generators above.

If $u\ge F-1$ all leading coefficients are already generated since either $t=0$ or $d_0=1$ and $t\ge1$. Otherwise $u\le F-2$, so $r\le d_0=C-u\le t$. Use tests
$$
          r\le d\le d_0,\qquad e=d-u,\qquad
          Q=q+\max(1,e),\qquad L=P-e .
$$
For any tuple of nonsingleton coordinate wedges of union at least $Q$, complete the cover by $L$ singleton inputs on coordinate vectors. This is possible since $n-Q\le L\le p-t$. One can repeat labels if $e<1$. As in [Powers, Section 2](../simultaneous-powers/Powers.md), after differentiating in these $L$ directions a covering tensor gives zero. Every marked term with primary site $j$ is still divisible by $\ell_j^d$, since $p-t-L=d$. After taking out this factor, restriction to $H_j=\ker\ell_j$ gives its leading evaluation times a nonzero scalar.

Our possible error in $\mathcal H$ of the second type in (4) retains at least $P+F-1-L=d+F-1-u>d$ factors on a single site. For the first type it has residual degree on some pair at least
$$
                       P+C-L=C+d-u=d_0+d\ge 2d .
$$
Each error term can thus be assigned to a factor $\ell_j^d$ with quotient restricting to zero modulo $J_d$ on $H_j$. If one exponent exceeds $d$ the quotient retains a factor $\ell_j$, while if both equal $d$ the other $d$th power remains.

Subtract the assigned terms to obtain an actual relation $\sum_j\ell_j^d T_j=0$. It follows by the binary string argument of [Defect, Section 2](../simultaneous-powers/Defect.md) that the leading evaluations modulo $J_d$ vanish on every such tuple, exactly as in the covering case. The numerical condition $2t+d\le(N+1)(d-1)$ holds by (1). The transverse support bound modulo $J_d$ is consequently $F_{\max(1,e)-1}$ by the [dual exterior support lemma](../simultaneous-powers/Support.md), since $Q\le q+C\le N$. In particular the coefficient is zero modulo $J_d$ if $e\le1$.

Put $d_*=\max(r,u+1)$. If $d_0\le u+1$ the test at $d_0$ just proved that the leading coefficient is generated, since it lies in $J_{d_0}$. Otherwise $d_*\le d_0$ and we use the preceding support bound at $d_*$ for the preliminary scalar quotient modulo $J_{d_*}$.

For $d_*\le d<d_0$ the residual scalar degree on a pair is strictly greater than $2d$ for the first type of error, while the second type has a single exponent above $d$. The entire error therefore vanishes modulo all $(d+1)$st powers. The preceding test at $d+1$ gives the preliminary support $F_e$ on the scalar quotient $J_d/J_{d+1}$. For $m$ simultaneous $d$th powers one has $m+e\le E+1$ by (1), and the string bound is as above. All the equations modulo powers $d$ and $d+1$ in [Powers, Sections 3–5](../simultaneous-powers/Powers.md) are unchanged. Thus in the dimension bound on this scalar quotient we may use $F_{e-1}$.

For clarity, filter the image modulo $\mathcal H$ by existence of a representative with largest residual degree at most $t$. At the $t$th step, a leading coefficient in $J_{d_0}$ can be removed by subtracting a family from Section 1, leaving a representative of lower degree. The dimension increment is therefore bounded by the space of leading coefficients modulo $J_{d_0}$. Filtering this space by scalar powers gives exactly the preliminary quotient and the successive quotients just treated. At $t=0$ the entire family is generated. No linear independence of generators is required.

At support $j\ge1$ the preliminary quotient contributes only if $u+j<r$. The successive quotients that can contribute have $u+j+1\le d<d_0$. Their scalar costs telescope and, together with the preliminary cost, are bounded by the $t$th summand of $C_j$. No support above $C$ occurs. This proves
$$
          \dim((\mathcal D+\mathcal H)/\mathcal H)
                  \le \sum_{j=1}^{C}\langle C_j,A_j(N+1)\rangle_{N+1}.       \tag{5}
$$

## 3. The paired row tests

It remains to bound $\dim(\mathcal D\cap\mathcal H)$. A tensor $G$ in this intersection is determined by its inner products with all the generators of $\mathcal H$, by positive definiteness. We now use the full covering condition on $G$.

For $t>0$ fix $z,i$. Since $G$ is invariant and already column alternating, its inner products with the averaged generators are obtained, up to a nonzero constant, by pairing the original tensor with (3). Indeed both averaging and column alternation are self-adjoint. Equivalently symmetrize the first row of $G$, evaluate $P+q+u$ entries on $\ell_z$ and $d_0$ entries on $\ell_i$, and retain all the symmetric residual entries of this row. In the lower rows project onto $S_\nu L_{zi}$ in its row realization. It suffices to bound the dimension of this output for one fixed ordered pair at each $t$, by equivariance.

Put $O=\Omega\setminus\{z,i\}$. Before projecting the lower rows, the residual tensor lies in
$$
             \operatorname{Sym}^s V\otimes V^{\otimes|\nu|} .
$$
Its raw coordinates all miss at least one label in $O$. Indeed evaluation of a centered tensor on $\ell_z,\ell_i$ equals evaluation on $e_z,e_i$ in the ambient permutation space, and both labels occur among the prescribed entries. If the remaining tensor used every outside label, the original coordinate would use all $n$ labels. This holds under first-row symmetrization since permuting tensor positions preserves full support.

A centered tensor with this missing-label property is in the sum over $j\in O$ of the corresponding tensor spaces on $W_j=V_{\Omega\setminus\{j\}}^*\subset V$. To see this, expand it in the basis $e_k-e_z$ for $k\ne z$. The coefficients are precisely its raw coordinates on strings avoiding $z$, so each contributing basis tensor misses one $j\in O$ even after expansion. The same conclusion holds after symmetrizing the residual first row.

Now $e_z-e_i\in W_j$. The orthogonal projection $V\to L_{zi}$ therefore maps $W_j$ onto $W_j\cap L_{zi}$. Projection onto the row realization of $S_\nu$ preserves every tensor subspace on a smaller letter space. Indeed its orthogonal projector is a combination of permutations of tensor positions, or one can use the unitary action and scalar dilations on the orthogonal complement. Thus the output belongs to the sum over $j\in O$ of
$$
                \operatorname{Sym}^s W_j
                           \otimes S_\nu(W_j\cap L_{zi}).                     \tag{6}
$$
The tensor is invariant under permutations of $O$. Taking invariants is exact, so the dimension is bounded by the invariant dimension for one summand under the stabilizer of $j$, isomorphic to $\mathfrak S_{N-1}$. Under this stabilizer
$$
 W_j\simeq U_{N-1}\oplus\mathbf1\simeq U_N|_{\mathfrak S_{N-1}},
 \qquad W_j\cap L_{zi}\simeq U_{N-1}\simeq V_N^*|_{\mathfrak S_{N-1}} .
$$
Here the two fixed coordinates of $W_j$ are $z,i$, and their difference is the direction removed in the lower rows. By Frobenius reciprocity the bound at this $t$ equals
$$
                  \langle U_N\otimes P_s(N),S_\nu V_N^*\rangle_N
            \ \le\ \langle U_N\otimes P_{K-F}(N),S_\nu V_N^*\rangle_N.      \tag{7}
$$
The inclusion for $s\le K-F$ uses multiplication by a power of the invariant linear form.

## 4. The all-equal row

For $t=0$ the same pairing with $\ell_z^B\otimes\Psi$ prescribes the entire first row. First prescribe just the $p$ singleton positions on $\ell_z$. Since $p\ge1$, the residual tensor of nonsingleton columns misses a label among the $n-1$ sites other than $z$. By the basis argument above it is a sum of tensors on $W_j$ for $j\ne z$. We may alternate the columns of each summand before proceeding, since the residual tensor itself is column alternating.

The first position of each remaining column is then contracted with $\ell_z$. In a column on $W_j$ this leaves an exterior tensor on $W_j\cap\ell_z^\perp=V_{\Omega\setminus\{z,j\}}^*$ by alternation. Projecting onto the lower rows of type $\nu$ thus gives a sum of copies of $S_\nu V_N^*$ on the remaining sites. Invariance under permutations fixing $z$ gives a bound of $\langle\mathbf1,S_\nu V_N^*\rangle_N$, which also fits (7).

Summing the $K+1$ tests bounds $\dim(\mathcal D\cap\mathcal H)$ by the second term in (2). Together with (5) this proves the proposition. $\square$
