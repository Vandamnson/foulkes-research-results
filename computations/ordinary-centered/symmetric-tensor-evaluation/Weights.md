# Relative estimates for highest weights

This appendix gives a trace estimate, followed by an application of the [evaluation theorem](Proof.md) at several ranks. In a polynomial representation with many scales among its row lengths, a single absolute error bound can exceed the size of the smaller rows. We obtain relative bounds using the two Gram matrices of a complex Gaussian matrix.

## 1. A comparison on each row

Take a polynomial representation of $\mathrm{GL}_n$ with an inner product invariant under the unitary group. Use $E_{ij}$ for the derived matrix units, moving one unit from $j$ to $i$. Let $L$ be a nonzero subspace of weight $w$. Write $\mathbb E_L$ for normalized trace of the orthogonal compression to $L$. Define
$$
 \mathcal A_m=\sum_{i<j}
       \frac{\mathbb E_L(E_{ij}^*E_{ij})}
                             {(w_i+m)(w_j+m)} .
$$
For every $0<\delta\le1/5$, $m\ge n$, the normalized trace on $L$ of projection to the sum of all types $\sigma$ violating
$$
  \boxed{\qquad |\sigma_i-w_i^\downarrow|
              \le\frac{2\delta}{1-\delta}(w_i^\downarrow+m)
                         \quad\text{for every }i\qquad}             \tag{1}
$$
is at most
$$
               \delta^{-2}\left(2\mathcal A_m+
                          \frac{2n^2}m+\frac{2n^3}{m^2}\right).     \tag{2}
$$
Here $w^\downarrow$ is the decreasing rearrangement. In particular with $m\ge100n^2/\delta^2$ and $\mathcal A_m\le\delta^2/16$, the good projection has rank at least $3\dim L/4$. On rows of size at least $m$ the error in (1) is then at most $5\delta w_i^\downarrow$. The estimate can be applied simultaneously on several commuting row groups, summing the bad bounds.

### Gaussian identities

Use a matrix $Z=(z_{ia})$ of $n^2$ independent standard complex Gaussians, normalized by $\mathbb E|z_{ia}|^2=1$. On holomorphic polynomials, monomials are orthogonal with squared norms given by the products of their exponent factorials. This follows by integration in polar coordinates. Multiplication by $z_{ia}$ is adjoint to $\partial_{ia}$. For a holomorphic polynomial $f$ of norm one use the probability measure $|f|^2$ times Gaussian measure, denoting expectation by $\mathbb E_f$.

Let $R=ZZ^*$, and write $E_{ij}=\sum_a z_{ia}\partial_{ja}$. If $f$ has row degrees $w$, then
$$
 \begin{aligned}
   \mathbb E_f R_{ii}&=w_i+n,&
   \operatorname{Var}_f R_{ii}&=w_i+n,\\
   \mathbb E_f|R_{ij}|^2&=\|E_{ij}f\|^2+w_i+n&& (i\ne j).
 \end{aligned}                                                       \tag{3}
$$
Indeed for holomorphic $u_a$ and a fixed $j$, commuting derivatives past coordinates gives
$$
   \left\|\sum_a\overline{z_{ja}}u_a\right\|^2
       =\left\|\sum_a\partial_{ja}u_a\right\|^2+\sum_a\|u_a\|^2 .
$$
Substitute $u_a=z_{ia}f$. The holomorphic projection on the left is $(E_{ij}+n\mathbf1_{i=j})f$, giving also the diagonal mean. The same identities hold for columns and the column Gram matrix $C=Z^{\mathsf t}\overline Z$.

### Using the same singular values

Decompose the representation orthogonally into irreducible copies. Take an orthonormal basis of $L$, choose one of its vectors uniformly, and then choose one of its nonzero components in the decomposition with probability the squared norm of that component. Normalize the component. The resulting type $\sigma$ has the distribution of the normalized compressed traces of the type projections. The component still has weight $w$, and the expectation of $\|E_{ij}f\|^2$ over this choice of component equals $\mathbb E_L(E_{ij}^*E_{ij})$, since the decomposition is reducing.

By matrix Cauchy, realize the chosen copy isometrically on the polynomials on $Z$ which are highest on the columns of type $\sigma$. One can rescale the equivariant identification to an isometry by irreducibility. Thus the resulting $f$ has column degrees $\sigma$ and every upper column matrix unit kills it. Sample $Z$ with the preceding measure for that $f$.

Write $W=\operatorname{diag}w,\ \Sigma=\operatorname{diag}\sigma$. The sum of the expectations of the squared Frobenius norms of
$$
     (W+mI)^{-1/2}(R-W)(W+mI)^{-1/2},
      \qquad
     (\Sigma+mI)^{-1/2}(C-\Sigma)(\Sigma+mI)^{-1/2}
$$
is at most $2\mathcal A_m+2n^2/m+2n^3/m^2$. To see this, sum (3) over $i<j$ and double for the off-diagonal terms. Each contribution from $w_i+n$, or its column counterpart, costs at most $1/m$ since $m\ge n$. Each diagonal also contributes squared bias $n^2/(w_i+m)^2$ or its column counterpart. The column root terms vanish.

With probability at least one minus (2), both operator norms are at most $\delta$. On this event $R+mI$ lies between $(1-\delta)(W+mI)$ and $(1+\delta)(W+mI)$ in the positive semidefinite order, and likewise for $C+mI$ and $\Sigma+mI$. Now $R$ and $C$ have the same ordered eigenvalues, the squared singular values of $Z$. Eigenvalue monotonicity gives (1) by comparing the two bounds. Any type violating (1) necessarily misses this event, proving (2). The compression of an orthogonal projector has norm at most one, so its trace gives a lower bound on its rank. $\square$

## 2. An estimate from separated repetitions

Consider the symmetric or exterior power of $\operatorname{Sym}^r\mathbb C^n$, and take $L$ spanned by monomial orbit vectors of weight $w$. Label an atom by its exponent tuple $x$ of total degree $r$, and let $m_x$ be its multiplicity in an orbit. Suppose
$$
                 m_x\le (w_i+m)/K\quad
     \text{when }x_i>0\text{ and }x\text{ is not a pure power}
                                                                    \tag{4}
$$
on every chosen orbit, with $r\ge2$. Then
$$
                           \mathcal A_m
              \le n^2(r+1)^2(2/K+1/m).                             \tag{5}
$$
Indeed the squared norm contribution at $x$ with $x_j>0$ and $y=x+e_i-e_j$ is at most $m_x(m_y+1)(x_i+1)x_j$ on a unit orbit sum, as in [the signed list calculation](../sparse-changes/Proof.md#3-a-sufficient-family-of-exponent-lists). The two atoms cannot both be pure. When $y$ is not pure use $m_y\le(w_i+m)/K$ and $\sum_{x_j>0}m_x\le w_j$. When $y$ is pure use $m_x\le(w_j+m)/K$ and $\sum m_y\le w_i$ since $x\mapsto y$ is injective. The extra one in $m_y+1$ contributes at most $(r+1)^2w_j$ in the sum. This proves (5).

This argument also permits two alphabets of monomials when estimating matrix units in one of them. For that use it suffices that on each adjacent pair the same bound for $m_y$ or for $m_x$ holds, with the specified coordinates and degrees replaced by the relevant degree bound. The other alphabet must be included in the atom when testing equality.

## 3. Correcting distinct scales in succession

For $n\ge2$, $r\ge17$ put $R_0=100(n+r)$. Let $\lambda,\sigma$ be partitions of length at most $n$ and sizes $br,b_0r$. Split the row indices into consecutive blocks with right endpoints $0=h_0<h_1<\cdots<h_z=n$. Choose integers $q_1>\cdots>q_z>q_{z+1}=0$, with
$$
   q_z\ge R_0^{24},\qquad q_j-q_{j+1}\ge q_j/(10n).
$$
Suppose
$$
 \begin{aligned}
       |\lambda_i-\sigma_i-q_j|&\le q_j/R_0^{22}
                                     &&(h_{j-1}<i\le h_j),\\
   \lambda_{h_j}-\lambda_{h_j+1}&\ge 4q_j &&(j<z).
 \end{aligned}                                                       \tag{6}
$$
Then
$$
                       m_r(\lambda)\ge
          (1+|\lambda|)^{-n\binom n2}m_r(\sigma).                    \tag{7}
$$

Start from $\sigma$ and proceed through $j=z,z-1,\ldots,1$. After step $j$, use the target parts from position $h_{j-1}+1$ down. At earlier positions take $\sigma_i+q_j$, with an additional $v_j\in[0,r-1]$ on the first part making the total divisible by $r$. At the last step there are no such earlier positions and we take $v_1=0$. At the initial stage set $v_{z+1}=0$. These are partitions, since at a cut $h=h_{j-1}$ we have $\sigma_h\ge\lambda_h-2q_{j-1}\ge\lambda_{h+1}$.

The parts changed in step $j$ lie among the first $h_j$. Each increase there is within $q_j/R_0^{22}+r\le2q_j/R_0^{22}$ of $q_j-q_{j+1}$. Let $J$ be the smallest increase. The total increment $rd$ has
$$
                 d\ge q_j/(20nr),\qquad
                   \ell=rd-h_j J\le4n q_j/R_0^{22}.
$$
These bounds imply (2) of the [evaluation theorem](Proof.md#1-evaluation-and-a-multiplicity-inequality) with $h_j$ letters, since
$$
   (R_0^{16}+n)(1+\ell)\le10n q_j/R_0^6\le d .
$$
Thus (3) there applies on each prefix of length at least two. At length one use the one-letter multiplication described there. Multiplying the resulting inequalities gives (7). $\square$
