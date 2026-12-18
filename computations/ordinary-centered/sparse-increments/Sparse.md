# Sparse increments in the ordinary comparison

Research note, 18 December 2026. Characteristic zero. The arguments await independent review. The unrestricted conjecture is open in this work.

## 1. Finite estimates

For $\lambda=(ab-|\mu|,\mu)$, $b\ge a\ge3$, write $m=\mu_1$, $R=\ell(\mu)>0$ and
\[
 M_{j,c}=[s_{(jc-|\mu|,\mu)}]h_j[h_c],\qquad
 K_n=M_{n,a}-M_{n-1,a},\quad C_n=M_{a,n}-M_{a,n-1}.
\]
We assume $a<n\le b$ and $|\mu|+m\le a^2$, so the required first rows are legal. The ordinary difference is $\sum_{n=a+1}^b(K_n-C_n)$. Define
\[
  P_l=h_l\left[\sum_{i\ge2}h_i\right],\quad
  P_l(c)=h_l\left[\sum_{i=2}^c h_i\right],\quad
  Q_l(a)=h_l\left[\sum_{i=3}^{a} h_i\right].
\]
Use only the degree needed for a coefficient. A positive site of degree one will be called a singleton. The $l$ positions counted by $Q_l(a)$ have degree at least three.

Set $c=\lceil m/(a-1)\rceil$, $N=n-cR$. For $0\le j\le L$ require that $N\ge R+j$ and that at least one of the following tests hold.
\[
 \binom{N}{j}> R\binom{N}{j-1},
 \qquad
 (1+t)^N(1-t)^R>\sum_{i<j}\binom{N}{i}t^i
              \quad\text{for some }0<t<1.                       \tag{1}
\]
Here $\binom N{-1}=0$. For example the second test holds at $t=1/2$ if $R\le N/8$, $j\le N/16$. Indeed the right side is at most $8^{N/16}(1+1/16)^N$, whereas the left is at least $(3/2)^N 2^{-N/8}$.

**Sparse increment theorem.** Under (1),
\[
 \boxed{\qquad K_n\ \ge\
 [s_\mu]\sum_{l=0}^L h_{n-l}Q_l(a)
 \ \ge\ [s_\mu]\sum_{l=0}^L h_n P_l(\min(a-1,n-l)).\qquad}       \tag{2}
\]
In particular the second estimate counts the full increment cost on these profiles. More precisely
\[
                         C_n\le [s_\mu]\sum_{l=0}^{a-1}h_n P_l .   \tag{3}
\]
The excess of the middle expression of (2) over its last expression is a further gain. Section 5 gives an independent gain using one degree-two site.

The cap on the variables of each site is kept in (2). The estimates make no assumption about injectivity of the canonical map.

## 2. An operator on a generic configuration

Let $u_1,\ldots,u_N$ be generic vectors of dimension $R$ and $z_1,\ldots,z_N$ scalar indeterminates. For each $S\subseteq[1,N]$ of size $j$ as in (1), there is an operator
\[
 D=\sum_{|A|=j}d_A\prod_{i\in A}\partial_{z_i},\qquad
 d_S\ne0,\qquad
 [D,\sum_i (u_i)_h z_i]=0\quad(1\le h\le R).                     \tag{4}
\]
This means commutation with multiplication by the indicated form. Every summand uses each site at most once.

To prove this consider
\[
 \mathcal A=\mathbb C[z_1,\ldots,z_N]/
       \left(z_i^2,\ \sum_i(u_i)_h z_i\right)_{i,h}.
\]
Its dual in degree $j$ consists exactly of operators as in (4) without the condition on $S$. In the squarefree differential polynomial the commutator conditions are precisely the vanishings on multiples of the linear forms. Counting these multiples in the quotient by squares proves nonvanishing under the first test.

For the second test, first quotient by the linear forms, leaving $N-R$ variables. Each successive quadratic relation changes the Hilbert series at a real $0<t<1$ by a factor at least $1-t^2$ by the multiplication exact sequence. Consequently
\[
       \operatorname{Hilb}_{\mathcal A}(t)
       \ge(1-t)^{R-N}(1-t^2)^N=(1+t)^N(1-t)^R.
\]
If degree $j$ vanished then all higher degrees would vanish as well, and the squarefree monomials would give the opposite upper bound in (1). Some squarefree coefficient is therefore nonzero. Over the rational function field in the entries of $u$, permutations of the site indices carry any such subset to $S$. Clearing denominators and excluding a proper closed set proves (4) for generic configurations.

## 3. Detecting the quotient with caps

Let $V$ have $R$ letters. Use the polynomial algebra on $n$ labeled vector arguments $v_i$ with positive degree at every site, truncated above degree $a$ at every site. Take the quotient by all sums
\[
                \sum_{h=1}^R \Big(\sum_i(v_i)_h\Big)G_h,          \tag{5}
\]
where all $G_h$ themselves have positive degrees at every site. Errors supported above degree $a$ at any site may be discarded. Take site permutation invariants. The multiplicity of $\mu$ in this quotient is $K_n$. Section 6 recalls the proof. The restriction to positive multipliers in (5) matters.

We show that the sum of all the $\mu$-isotypic spaces on the left of the middle coefficient of (2) injects into this quotient. Suppose $F$ is a nonzero vector there which vanishes in the quotient. In the space of these site-symmetric polynomials choose the largest number $j$ of sites of degree at least three occurring in $F$. Fix a support $S$ of these sites and their degrees $b_i\ge3$ giving a nonzero component. There are no sites of degree two. The remaining sites have degree one.

Reserve $cR$ of the singleton positions as a set $T$ disjoint from $S$, in groups $T_h$ of size $c$. Substitute, using independent indeterminates $y_h$,
\[
 v_i=z_i\operatorname{diag}(y)u_i\quad (i\notin T),
       \qquad v_i=z_i e_h\quad (i\in T_h).                         \tag{6}
\]
The selected component can be assumed to survive this substitution after applying a simultaneous invertible letter change to $F$ if needed. In fact the singleton factors are symmetric multilinear. The products of $c$ copies of every member of a variable basis span the whole irreducible $\operatorname{Sym}^{cR}V$ in the evaluation variables. Evaluations on the other positions are arbitrary. Thus some basis works, and the simultaneous change preserves the kernel and the isotypic space. Every $y_h$ exponent on the left of (6) is at most $m$, since every weight of type $\mu$ has this bound in each component. At the reserve positions nonzero terms use only the indicated basis letters, so omitting their $y$ factors can only reduce those degrees.

After substitution divide by $\prod_i z_i$. This division is also available on the multipliers in (5). We obtain a polynomial $f$ lying in the ideal generated by
\[
 z_i^a\quad(1\le i\le n),\qquad
                 \sum_{i\in T_h}z_i+y_h\sum_{i\notin T}(u_i)_h z_i
                 \quad(1\le h\le R).                             \tag{7}
\]
The terms of $f$ have support of size at most $j$, with every positive exponent at least two. Although the selected component is independent of $z_T$ after division, other terms of $f$ may involve $z_T$. Use (4) on the positions outside $T$. Every term involving $z_T$ is killed, since it involves fewer than $j$ positions outside $T$. The commutation implies that $Df$ belongs to the ideal (7) with $z_i^a$ replaced by $z_i^{a-1}$ outside $T$, since at most one derivative falls on each such power. Set all variables outside $T\cup S$ equal to zero. Only the terms with support exactly $S$ survive, differentiated once at each site in $S$ with coefficient $d_S$. In particular the resulting polynomial $g$ is nonzero. The monomials distinguished by different degrees on $S$ are still distinct.

Here is the precise elimination of $T$. In $\mathbb C[z_i:i\in T_h]/(z_i^a)$ the subspace generated by powers of $w_h=\sum_{i\in T_h}z_i$ is a direct summand as a $\mathbb C[w_h]$-module. The powers from zero to $c(a-1)$ are nonzero and the next is zero. The unit starts a longest Jordan chain. For example, choose a functional $\varphi$ on degree $b'=c(a-1)$ taking $w_h^{b'}$ to one. On homogeneous degree $s$ the map $U\mapsto\varphi(w_h^{b'-s}U)w_h^s$ is a projection commuting with $w_h$. Tensor these projections and apply them to the ideal relation. This leaves $g$ unchanged. Eliminating $w_h=-y_h\sum_{i\in S}(u_i)_h z_i$ shows
\[
              g\in (z_i^{a-1}:i\in S)+(y_h^{c(a-1)+1}:1\le h\le R).
\]
But $g$ has individual $z_i$ degrees at most $a-2$, and individual $y_h$ degrees at most $m\le c(a-1)$. This is impossible. It proves the first inequality of (2), including injectivity on combinations of different profiles.

## 4. Transfer at the level of profiles

Consider a term with $l$ sites of respective degrees $d_i$ from $2$ to $\min(a-1,n-l)$ and a separate vector variable of degree $n$. Apply the transfer from the latter into site $i$ once for each $i$. Before each application the donor has degree at least $n-l+1>d_i$. The operator is injective by the two-slot $\mathfrak{sl}_2$ string decomposition. The transfers commute and the product respects permutations within equal-degree groups. All new degrees $d_i+1$ are at least three. Realize the remaining symmetric power of degree $n-l$ by polarization on $n-l$ singleton sites. Site symmetrization is injective on the resulting profile since the singleton sector is separate and different original degrees remain distinct. This proves the second inequality of (2).

To prove (3), dehomogenize in the initial letter. Raising into that letter gives translation invariance of symmetric site polynomials, and the inner degree bound is a cap at each site. The coefficient of degree $n$ at the last site in the space of cap $n$ has kernel the preceding capped space. This follows by symmetry. The coefficient is a translation invariant of the remaining $a-1$ sites, with a separate symmetric power of degree $n$. Restrict to their centered locus. Symmetric polynomials there are spanned by orbit sums on distinct occupied sites of degrees at least two. Indeed, if a site has degree one, sum its letter over the unused positions. This equals minus the sum over the other occupied positions. Absorb that letter at one of them and induct on the number of occupied positions. Semisimplicity gives (3).

## 5. An extra term with one double site

Let $0\le L_2\le L$. If $N\ge 2R+1+L_2$ and (1) also holds through $L_2$ with $N$ replaced by $N-R-1$, one can add
\[
                 [s_\mu]\sum_{l=0}^{L_2} s_{(n-l-1,2)}Q_l(a)           \tag{8}
\]
to the middle expression of (2), assuming $n-L_2\ge3$. Use one double site and $p=n-l-1$ singletons in the indicated Pieri component of $h_p h_2$.

Here are details of the joint independence. Take a relation and choose the maximal number $j$ of nonsingletons, counting doubles. For a profile with $j$ sites all of degree at least three use the test in Section 3. A profile with a double leaves support at most $j-1$ after differentiating in $j$ places, so cannot affect any coefficient of full support $j$. Thus the first kind is absent at this maximum.

For the second kind fix $S$ of size $j-1$ with specified degrees at least three, and choose a further set $U$ of $R+1$ sites disjoint from $S$ and $T$. Use the operator (4) on the complement of $U\cup T$ with $d_S\ne0$. Multiply by $\sum_{i\in U}\alpha_i\partial_{z_i}$ where the nonzero relation $\sum_{i\in U}\alpha_i u_i=0$ is unique up to scale. The same commutation and elimination argument applies. Now the surviving terms of support $S$ require the double to be in $U$. All other differentiated positions must be precisely $S$. Terms meeting $T$ are again killed by differentiation at $j$ distinct positions outside $T$. At $j=L+1$ the first kind is absent from the start. The second kind always needs order at most $L_2$ in (4).

It remains to see that this last test detects the full indicated Pieri component. Set $y_h=1$ for the evaluation. Before fixing the basis at the reserve positions, the test on the $p+1$ low-degree slots is
\[
                       \sum_{i\in U}\alpha_i B(u_i,u_i;u_{\ne i}).
\]
Here $B$ is quadratic in the double position and symmetric multilinear in the other $p$ slots. We may let all low-degree vectors be arbitrary. Indeed the $T$ arguments among the singles are symmetric, and powers of a varying basis as in Section 3 span their full symmetric space. A simultaneous invertible letter change carries the relation on $U$ to the corresponding relation with the same coefficients. The other variables are free. The kernel on $B$ for all evaluations is therefore an invariant subspace. To exclude the component $(p,2)$ from the kernel use the highest polynomial with diagonal value
\[
                     B(v,v;u,\ldots,u)=(v_1 u_2-v_2 u_1)^2 u_1^{p-2}.
\]
Take vectors of first entry one. If $t_i$ denotes the second entry, the polarization evaluated at the $i$th double site is the average of $(t_i-t_b)(t_i-t_c)$ over distinct other positions $b,c$. As a polynomial in $t_i$ with the sums over all $p+1$ positions held fixed, its quadratic coefficient is $1+2/p+2/(p(p-1))$. The constant and linear parts disappear on summing against the relation. Take $U$ on the moment curve $(1,t,\ldots,t^{R-1})$ with the quadratic coordinate omitted and replaced by $t^R$ when $R\ge3$. For $R=2$ use $(1,t)$. The resulting columns span and their relation is nonzero against the vector of squares by the Vandermonde determinant. These special evaluations test a polynomial identity, since one may use the signed maximal minors for the relation coefficients. Nonvanishing therefore persists on a nonempty open set where the other generic choices are valid. For $R=1$ the representation is zero. This proves detection. Taking coefficients in the other sites proves the claim on every copy, hence (8).

## 6. The capped quotient

We include the lifting argument used in the preceding [scalar paper, Appendix A](../scalar-channel/Scalar.md) and [distributed shear paper, Appendix B](../distributed-shear/Comparison.md). It is the degree-one translation-cohomology argument of [Xuyang Peng, Lemma 2.2](https://hexagonmath.org/pdf/2612.01518v1#page=5).

Let $x_0$ be a new initial letter, $\mathcal P=\operatorname{Sym}(\operatorname{Sym}^a(\mathbb C x_0\oplus V))$ and $z=[x_0^a]$ its initial generator. At outer degree $n$ in $\mathcal P/(z)$ the site degrees after dehomogenizing are $1,\ldots,a$. The raising operators $E_{0h}$ act by simultaneous differentiation, dropping constants at a site. In the labeled monomial norm with squared norm $\prod_i\alpha_i!$ for multi-indices $\alpha_i$ in the $V$ letters, their adjoints are the multiplications in (5) with overflow discarded. Averaging is exact, so the orthogonal complement to these images inside the symmetric subspace is the joint kernel. The inner product is unitary for the letter group, so this computes the isotypic multiplicities of the quotient.

The joint kernel in the quotient lifts from $\mathcal P$ at type $\mu$. For this last assertion use instead the unitary metric from all the letters including $x_0$, and work in $\mathcal P_{n-1}$ tensored with exterior forms on $V$. Write $\epsilon_i$ for exterior multiplication and $\iota_i$ for its adjoint. The differential $\partial=\sum_i E_{0i}\epsilon_i$ is equivariant in $V$. On one-cochains its Laplacian is
\[
           \sum_i E_{i0}E_{0i}+ E_{00}
                        -\sum_{i,j} E_{ji}\epsilon_i\iota_j.
\]
This follows by commuting raising and lowering operators. Including the exterior degree, the middle term is $(n-1)a-|\mu|+1$. By the quadratic Casimir on the tensor product, the last sum before its minus sign acts by $\mu_i-i$ when a single box is added to polynomial type $\rho$ in row $i$ to make $\mu$. Indeed this is half the difference between the eigenvalue at $\mu$ and the sum of those at $\rho$ and $(1)$, for $c_R(\xi)=\sum_i\xi_i(\xi_i+R+1-2i)$. The bound is $m-1$, so the Laplacian is positive under the stated area condition.

Lift a quotient cocycle equivariantly. Its differential is $z$ times a closed one-cochain. Positivity gives a primitive, so subtract $z$ times that primitive to obtain a cocycle in $\mathcal P_n$. The kernel on cocycles is $z$ times the cocycles of outer degree $n-1$. These two multiplicities are $M_{n,a}$ and $M_{n-1,a}$ by the highest weight condition, proving the assertion about $K_n$.

## 7. Scope

The estimate (2) treats bounded support and degrees at most $\min(a-1,n-l)$ on the cost side. Its proof does not assert that the transferred subspace is the entire middle expression. The upper bound (3) includes large support and large degrees. Further estimates are required to absorb them.
