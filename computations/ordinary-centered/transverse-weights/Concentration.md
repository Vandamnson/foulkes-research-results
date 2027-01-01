# Capacity at one coordinate of a Schur module

Write $U_j=\mathbb C^j$ for the permutation space and $V_j$ for
its sum-zero subspace. Take either $Z=U_j$ or $Z=V_j$, write
$n=\dim Z$, and suppose $a\to\infty$, $n\sim a$. Let
$\ell(\nu)\le n$, $q=\nu_1\le a$, $p=|\nu|$, $W=S_\nu Z$, and set
$$
  M_n=\frac1a\min_z\sum_{i=1}^n|\nu_i-z|,
      \qquad D=a-\frac pn\ge\frac a n M_n.
$$
Use the basis vector at a site for $U_j$, or its orthogonal projection
to $V_j$ in the centered case. By degree at that site we mean degree in
the corresponding line with respect to its orthogonal splitting. This is
also the maximal raw coordinate degree there, because the perpendicular
summand has zero entry at the site and the line projects nontrivially
onto the coordinate.

**Lemma.** If $M_n\ge10^5\log a$, let $W^+$ be the subspace of
degree strictly below $a-7D/8$ at every site. Then for every
$\mathfrak S_j$-module $Y$, eventually
$$
    \dim(Y\otimes W^+)^{\mathfrak S_j}
            \ge \frac{\dim Y\cdot\dim W}{2 j!}.                       \tag{1}
$$
At rank $n$ we use either all the independent coordinates or
the $j=n+1$ centered coordinates. No commutativity of the line
projections in the centered case is assumed.

## 1. A one-coordinate estimate

For a diagram $\delta$ of length at most $n$ and width at most
$a$, write $H$ for the random first coordinate of a weight
of $S_\delta\mathbb C^n$, counting its multiplicity. Its mean is
$\mu=|\delta|/n$. For $0\le t\le1/12$ we have
$$
       \mathbb E e^{-tH}\le \exp(-t(1-3t)\mu).                       \tag{2}
$$

Here are details. Let $P=(P_1,\ldots,P_n)$ be uniform on the
unit simplex, $\rho=(n-1,\ldots,0)$, and put
$\Phi(b)=\mathbb E \exp(-t\sum_i b_i P_i)$. Then
$$
 \frac{s_\delta(e^{-t},1^{n-1})}{s_\delta(1^n)}
                 =\frac{\Phi(\rho+\delta)}{\Phi(\rho)}.
$$
For $t>0$ and distinct $b_i$, expand the exponential and use
the simplex moments
$\mathbb E\prod_i P_i^{k_i}=(n-1)!\prod_i k_i!/(n-1+\sum k_i)!$,
obtained by successive integration. This gives
$$
   \Phi(b)= (n-1)!(-t)^{1-n}
            \sum_i\frac{e^{-tb_i}}{\prod_{j\ne i}(b_i-b_j)}.
$$
Indeed the divided differences of the powers $x^l$ vanish
through degree $n-2$ and give the complete homogeneous functions
$h_{l-n+1}(b)$ thereafter by partial fractions. Equivalently,
sum their generating series to get
$z^{n-1}/\prod_i(1-zb_i)$.
In the Weyl alternant for the displayed Schur ratio, taking the last
$n-1$ variables to one gives rows of successive falling factorials.
Expansion along the first row, divided by the Vandermonde in $b$,
gives precisely the same sum, first for $b=\rho+\delta$, then for
$b=\rho$. The normalizing dimension is the quotient of the two
Vandermondes. This proves the identity, with continuity at zero.

For $b=\rho+s\delta$, $0\le s\le1$, let $\mathbb E_b$ denote
expectation tilted by the exponential in $\Phi(b)$. Conditional
on the other coordinates, integrate the derivative of
$P_i P_j\exp(-t(b_iP_i+b_jP_j))$ as $P_i$ varies with $P_i+P_j$
fixed. The endpoint terms vanish, giving
$$
     \mathbb E_b(P_i-P_j)=-t(b_i-b_j)\mathbb E_b P_iP_j .
$$
As the range of $b$ is at most $3n$, summing in $j$ gives
$n\mathbb E_b P_i\ge1-3nt\mathbb E_b P_i$.
In particular $\mathbb E_b P_i\ge(1-3t)/n$.
Integrate $\partial_s\log\Phi(\rho+s\delta)
=-t\sum_i\delta_i\mathbb E_b P_i$ to obtain (2).
Taking $t=1/48$ and applying Markov's inequality yields
$$
                  \Pr(H\le7\mu/8)\le e^{-\mu/768}.                    \tag{3}
$$

## 2. A trace estimate at two successive ranks

For $W=S_\nu Z$, if $M_n\ge1000\log a$, then for every module $Y$
we have uniformly
$$
       \dim(Y\otimes W)^{\mathfrak S_j}=
                  (1+o(1))\dim Y\cdot\dim W/j!.                     \tag{4}
$$
Here are the parameter changes in the [permutation trace bound](../carrying-exponents/Variation.md#1-the-trace-of-a-permutation).
If $u$ letters move under $\pi$, the trace on $Z$ is $n-u$ in either
case. We have $\sum_{i<h}(\nu_i-\nu_h)\ge naM_n/2$ and the width is
at most $a$. The displayed estimate for $G(1)$ in that proof gives
$$
 \frac{|\operatorname{tr}_W\pi|}{\dim W}
     \le\exp\left(-\frac{3aM_n u}{16(n+8a)}\right)
     \le\exp(-M_n u/60)
$$
eventually. Summing over at most $j^u$ permutations of each
support size proves (4), using $|\operatorname{tr}_Y\pi|\le\dim Y$.

Fix one site $i$ and let $B_i$ be the sum of the line weight spaces
of weight $r$ with $a-r\le7D/8$. By complementing in width $a$,
$a-r$ is a weight in $\delta=(a-\nu_n,\ldots,a-\nu_1)$, whose
mean coordinate is $D$. Thus $\dim B_i\le e^{-D/768}\dim W$ by (3).
Under permutations of the other $j-1$ sites, the orthogonal complement
of the line is $U_{j-1}$ or $V_{j-1}$ respectively. Its dimension
is $n-1$. Ordinary one-line branching splits $B_i$ into Schur
modules on this complement with shapes $\sigma$ interlacing $\nu$.
Each has
$$
 \min_z\sum_{h=1}^{n-1}|\sigma_h-z|\ge aM_n-2a .
$$
Indeed one may take $z\in[0,a]$. Dropping the last part costs at most
$a$ and $\sum_{h<n}(\nu_h-\sigma_h)\le q\le a$.
Under the hypotheses of (1), (4) applies uniformly to all such
summands.

Projection to $Y\otimes B_i$ on $(Y\otimes W)^{\mathfrak S_j}$
has image in $(Y\otimes B_i)^{\mathfrak S_{j-1}}$.
Its kernel there is $(Y\otimes W^+)^{\mathfrak S_j}$ by
permutation symmetry. The fractional loss is therefore at most
$(1+o(1))j e^{-D/768}=o(1)$ by (4), since $D\ge aM_n/n$.
This proves (1). $\square$
