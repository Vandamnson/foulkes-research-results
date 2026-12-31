# Removing a short row and freeing a site

We prove the coefficient comparisons for [the main argument](Proof.md), §4. Work over $\mathbb C$ in sufficiently many letters. We use $s_\lambda$ for a Schur character, $h_d$ for a symmetric power, $c_{\rho,\nu}^{\gamma}$ for a Littlewood–Richardson coefficient, and $X\preceq Y$ for coefficientwise inequality in the Schur basis. We use the same notation for a representation and its character. Let $\langle\ ,\,\rangle$ be the Hall inner product.

## 1. A row deletion and two determinant multiplications

Keep the notation of [Lifting, §2](Lifting.md) at $t=s$, $c=C$. Fix $\ell,u,e$ there, let $k=\ell-P$ and assume $k\ge1$. Thus for each relevant label $\eta$ we have a partition
$$
         \gamma=(\eta_1-1,\ldots,\eta_\ell-1,e,\eta_{\ell+1},\ldots),
            \qquad \eta=\widehat\gamma+(1^\ell),
$$
where $\widehat\gamma$ deletes row $\ell+1$ of $\gamma$. Assume also $P\ge e$, as in the main proof. Put
$$
       D=F_*^\ell V_{s-1}\otimes F^u V_C,\qquad G=F_*^k V_{s-1}.
$$

The partition $\widehat\gamma$ interlaces $\gamma$, so $\gamma/\widehat\gamma$ is a horizontal strip of size $e$. By Pieri,
$$
       [D]_\gamma\le [h_e^\perp D]_{\widehat\gamma}.                \tag{1}
$$
Indeed $h_e^\perp$ is adjoint to multiplication by $h_e$. Compute it on the entire product $D$ by adjoining one ordinary letter $z$ and taking the coefficient of $z^e$. At a site of original degree $d$ there is a loss $j$ giving $z^j V_{d-j}$. In each of the two groups we obtain one term per multiset of losses, with unchanged power convention at each loss and no binomial factor, by the direct sum rule.

At most $e$ sites of degree $s-1$ have positive loss. Polarize these and enough unaffected sites to reach exactly $P$ labelled ones, leaving $G$ intact. List their losses $a_i$ in a fixed order, padding by zeros. At the cap sites let $b_j$ count the occurrences of loss $j$, and polarize every site with positive loss there. Thus $h_e^\perp D$ is bounded above by a sum of $G X_1$ with
$$
 \begin{gathered}
 X_1=\left(\bigotimes_{i=1}^P V_{s-1-a_i}\right)
               F^{b_0}V_C\left(\bigotimes_{j=1}^e V_{C-j}^{\otimes b_j}\right),\\
     \sum b_j=u,\qquad \sum a_i+\sum j b_j=e .
 \end{gathered}
$$
All degrees are nonnegative. By polarization each original summand embeds in its corresponding enlarged term. Its loss data are recovered from $a_i,b_j$ and $\ell$. For fixed data we use
$$
        [G X_1]_{\widehat\gamma}
           =\sum_{\rho,\nu}[G]_\rho\,
                  c_{\rho,\nu}^{\widehat\gamma}
                                    [X_1]_\nu .                    \tag{2}
$$
Let $X_2$ increase the first $P$ degrees of $X_1$ by one each. We have
$$
            [X_1]_\nu\le [X_2]_{\nu+(1^P)},\qquad
       c_{\rho,\nu}^{\widehat\gamma}
                   \le c_{\rho+(1^k),\,\nu+(1^P)}^{\eta}.            \tag{3}
$$

For the first shift, use the matrix realization with one column per site and row highest vectors. Multiply by the minor on the first $P$ rows and the $P$ labelled columns. Multiplication is injective in the polynomial ring, has the required weight change and commutes with the residual cap symmetry. For the second, realize the Littlewood–Richardson coefficient by matrix Cauchy with two column blocks. Take highest vectors of type $\widehat\gamma$ on the rows and of types $\rho,\nu$ on the two blocks, in sufficiently large dimensions. Multiply by the minor on the first $\ell$ rows and the first $k$ and $P$ columns of the two respective blocks. This is highest for all three actions and implements the stated shifts.

Since both shifts are injective on labels, (1)–(3) give
$$
         [D]_\gamma\le
             \sum_{(a_i),(b_j)}\sum_\rho
                  [G]_\rho [s_{\rho+(1^k)} X_2]_\eta .               \tag{4}
$$
At fixed $\ell,e$ there is at most one $\gamma$ per $\eta$. Multiplying (4) by $[s_\eta Z W_\alpha]_\theta$ and summing over $\eta$ thus permits us to replace the last bracket by $[s_{\rho+(1^k)} X_2 Z W_\alpha]_\theta$ without having to record $\eta$. We have $P$ small labelled degrees $s-a_i$ in $[1,s]$. The core type $\xi=\rho+(1^k)$ is a partition of $sk$ of length $k$. All subsequent operations can be performed for each fixed loss allocation, independently of $\rho$.

## 2. Removing one labelled factor

Suppose $b$ is the site count and $\ell(\theta)<b$. We have a core of $k$ sites with fixed type $\xi$ of length at most $k$, a distinguished site $V_z$ of degree $z\le s$, and $b-k-1$ other sites forming a product $Y$. These other sites have prescribed degrees and may have symmetric or alternating groups at equal degrees. Distinguish site indices temporarily.

For a nonnegative list $m=(m_i)$ on the other sites let $Y(m)$ increase those degrees by $m_i$, keeping sites with $m_i>0$ separate and preserving every remaining subgroup. Then
$$
      [s_\xi V_z Y]_\theta
        \le \sum_{r+\sum_i m_i=z}
             \ \sum_{\substack{\tau/\xi\ {\rm horizontal}\ r\\\ell(\tau)\le k}}
                         [s_\tau Y(m)]_\theta .                     \tag{5}
$$
The right-hand sum uses labelled recipients, including if they were in a group.

Use a polynomial ring on a matrix of $\ell(\theta)$ rows and $b$ columns. Take row highest vectors at $\theta$. The first $k$ columns have column group $\operatorname{GL}(U)$, $U=\mathbb C^k$. Extract the $\mathbf S_\xi U$ multiplicity space, the prescribed degrees on the other columns, and the required permutation characters. By matrix Cauchy the result has dimension the left side of (5).

Replace the distinguished column by a linear combination of all other columns with indeterminate coefficients. This substitution is injective on the polynomial ring in question. Indeed the $b-1$ other columns span the row space on a dense open set, so the distinguished column can take every value there. This uses the strict length bound. Row actions commute with the substitution. Give the coefficients of the $k$ core columns the dual action of $\operatorname{GL}(U)$, so that the substitution also commutes with the core action.

Expand in the coefficients of the other external sites and keep the $k$ core coefficients together. At degree $r$ in the latter the target has a factor $\operatorname{Sym}^r U^*$. Each external exponent $m_i$ increases the corresponding degree, and the component retains all original permutation characters on sites of increment zero. The dimension cost at core type $\tau$ is
$$
 \dim\operatorname{Hom}_{\operatorname{GL}(U)}
     (\mathbf S_\xi U,\mathbf S_\tau U\otimes\operatorname{Sym}^r U^*)
    =\dim\operatorname{Hom}_{\operatorname{GL}(U)}
     (\mathbf S_\xi U\otimes\operatorname{Sym}^r U,\mathbf S_\tau U).
$$
Pieri gives (5), with joint injectivity over the different coefficients of the substitution.

## 3. Changing the length of a horizontal strip

Let $\ell(\xi)\le k$, $0\le r\le d$ and $w'\ge d+\xi_k$. We have
$$
 \sum_{\substack{\tau/\xi\ {\rm horizontal}\ r\\\ell(\tau)\le k}}
           s_\tau h_{w'}
       \ \preceq\
   \sum_{\substack{\pi/\xi\ {\rm horizontal}\ d\\\ell(\pi)\le k}}
                       s_\pi h_{w'-(d-r)} .                         \tag{6}
$$
To prove this, fix a label $\psi$ occurring on the left. In particular $\ell(\psi)\le k+1$. For a chain of two horizontal strips from $\xi$ to $\psi$ the possible intermediate partitions $\nu$ with $\ell(\nu)\le k$ are just the independent choices
$$
      l_i=\max(\xi_i,\psi_{i+1})\le\nu_i\le
                     u_i=\min(\xi_{i-1},\psi_i)\qquad(1\le i\le k),
               \quad \xi_0=+\infty .
$$
Indeed these are the interlacing inequalities, and $\nu_i\ge\psi_{i+1}\ge\nu_{i+1}$. Thus the two multiplicities at $\psi$ are the coefficients at $r,d$ respectively of
$$
                \prod_{i=1}^k\left(\sum_{j=l_i-\xi_i}^{u_i-\xi_i}x^j\right).
$$
The coefficient sequence is symmetric and unimodal on its support $[L,U]$. To see this, decompose a symmetric unimodal sequence into nonnegative sums of interval indicators with the same midpoint by successive differences. The convolution of two interval indicators has increasing, constant, then decreasing parts, symmetric about the sum of their midpoints. Induction proves the assertion for the product.

Pairing each maximum with the minimum involving the same two entries gives
$$
 \begin{aligned}
   L+U&=\sum_{i=1}^k(l_i+u_i-2\xi_i)
      =|\psi|-|\xi|-\min(\xi_k,\psi_{k+1})\\
      &=r+w'-\min(\xi_k,\psi_{k+1})\ge r+d .
 \end{aligned}
$$
As $r\le d$, the coefficient at $d$ is at least that at $r$, proving (6). In the application $\xi_k\le s$ by $|\xi|=sk$, while $r\le s\le d$ and $w'\ge d+s$ eventually.

The uniform donor condition can be sharp. For $s,k,d\ge1$, take $\xi=(s^k)$, $r=0$, $w'=d+s-1$, $\psi=(s+d-1,s^k)$. The left coefficient is one. On the right the intermediate partition of length at most $k$ would have to be $(s+d,s^{k-1})$, which is not contained in $\psi$.

Apply (5) to the first small factor of $X_2$ in (4). For each redistribution, use (6) with the donor, which was separated from any group. All other factors are spectators. Finally weight by $[G]_\rho$ and sum over $\rho$, using $\xi=\rho+(1^k)$. At each $\pi$ the sum of the core multiplicities is bounded by $[J_{k+1,s,C-1}]_\pi$ by [Lifting (5)](Lifting.md). The donor has degree $w'-(d-r)$ independent of $\rho,\tau,\pi$. Hence the complete core may be replaced by $J_{k+1,s,C-1}$ with only the recorded losses and redistributions. This is the passage to (5) in [the main argument](Proof.md).
