# A trace test for the missing rank

This note gives a sufficient test using traces on individual Pieri blocks. Allowing positive scalings of the blocks makes the test exact in the limit. It also gives a way to keep new equations in the target when correcting the canonical map. Throughout, the goal is an equivariant injection in the ordinary Foulkes comparison. The constructions here leave the general inequality open.

We use the notation and identities of [Corners](Corners.md) and the [Pieri rank formula](../pieri-cuts/Pieri.md). The determinant argument below is elementary. The general context is rank-one matrix spaces and convex optimization of sums of exponentials. No priority claim is made.

## 1. Projecting after multiplication

Write $C_j:B_j\to S_j$ for the canonical map. At the current type put $K=\ker C_b[\lambda]$ and $Z=(\operatorname{im} C_b[\lambda])^\perp\subseteq Y$. At a preceding type write $K_\nu=\ker C_{b-1}[\nu]$ and $Z_\nu=(\operatorname{im}C_{b-1}[\nu])^\perp$. The source and target of the correction can be taken to be

$$
 K\xrightarrow{(d_\nu)}\bigoplus_\nu K_\nu
   \xrightarrow{\oplus F_\nu}\bigoplus_\nu S_{b-1}[\nu]
   \xrightarrow{\pi_Z m} Z .                                         \tag{1}
$$

Here $\pi_Z$ is orthogonal projection, and the $F_\nu$ are arbitrary. The first arrow is well-defined by extraction of the last transversal. The last arrow is onto. Its adjoint is $m^*|_Z$, so all target identities of [Corners, (3)](Corners.md) hold by compression to $Z$. All source identities hold on $K$ by compression too.

This order of operations matters. Sending the middle map only into $\bigoplus Z_\nu$ supplies $m(\bigoplus Z_\nu)\subseteq Z$. Its orthogonal complement in $Z$ consists of the new equations perpendicular to all products of earlier equations by a degree-one generator. In (1) they remain available. For example if $0\ne z\in Z$ is perpendicular to the old products then $m^*z$ lies entirely in the preceding canonical images, with norm $\|z\|$. This describes availability on the target side. An actual correction still needs a matching source block.

For $E_J=\bigoplus_{\nu\in J}S_{b-1}[\nu]$ let $\operatorname{pr}_J$ denote the coordinate projection. Put $K_J=X_J\cap K$. The three optimal nullities, for the full map, for (1) and for the correction using only preceding orthogonal complements, satisfy

$$
 \begin{aligned}
 D_{\mathrm{full}}
 &=\max_J(\dim X_J-\dim Y_J)\\
 &\le D_{\mathrm{proj}}=\max_J(\dim K_J-\dim \operatorname{pr}_J m^*Z)\\
 &\le D_{\mathrm{old}}=\max_J\Big(\dim K_J-
                 \dim m\big(\textstyle\bigoplus_{\nu\in J}Z_\nu\big)\Big).
 \end{aligned}                                                        \tag{2}
$$

Equality of the respective maxima with the optimal nullities follows from the rank formula, since every row and column pairing is available in each block. For the first inequality, $m^* C_b X_J$ lies in $E_J$ and has dimension $\dim X_J-\dim K_J$. It is perpendicular to $\operatorname{pr}_J m^*Z$ and both spaces lie in $\operatorname{pr}_J m^*Y$. The latter has dimension $\dim Y_J$ by adjunction. The second inequality follows by restricting the inputs of $\pi_Z m$ to the preceding orthogonal complements. These inequalities hold separately at every $J$.

There can be a strict gain in this linear algebra comparison. Consider one block of dimension three on both sides, with preceding map $\operatorname{diag}(1,1,0)$. Let $X=Y=\mathbb C^2$. Take the first arrow to send the basis to the first and third coordinate vectors, and $m$ to project to the first two coordinates. The current canonical map $\operatorname{diag}(1,0)$ satisfies the required regrouping identity. All products from the old orthogonal complement are zero. Sending the third coordinate to the second corrects the entire one-dimensional kernel using (1). This example concerns the abstract arrows only.

One can always add (1), precomposed with projection onto $K$, to $C_b$. Its image is orthogonal to the original image. Alternatively, in the full family a small generic perturbation of the canonical middle map by the chosen $F_\nu$ extended by zero gains at least the rank of (1). Indeed, in bases adapted to $K$ and $Z$, the leading coefficient of the enlarged minor is the determinant of the invertible canonical block times the corresponding nonzero minor of (1).

## 2. A direct sufficient inequality from the corner calculation

Use either the full map or (1), and denote the two current spaces by $X',Y'$. Use $R_\nu,T_\nu$ compressed to those spaces. Write $r_\nu=\operatorname{tr}R_\nu$ and $\tau_\nu=\operatorname{tr}T_\nu$. Let $D$ denote the corresponding optimal nullity.

The following choices are allowed. Take real lists $c_i,e_i,l_i$ and $s\ge0$. Put $L=b(b-1)\cdots(b-a+1)$ and set $f_\nu=0$ on the extra labels $\mathcal N$. Define

$$
 u_\nu=s f_\nu/L+\sum_i(c_i+e_i A_\nu)w_i(\nu),\qquad
 v_\nu=\sum_i l_i w_i(\nu).
$$

Assume

$$
 s+\sum_i(c_i+e_i\mu_i)q_i=1,\quad
 u_\nu\le0\ \text{on }\mathcal N,\quad
 \sum_i l_i\beta_i=1,\quad v_\nu\ge0\ \text{on }\mathcal P.
$$

With $[x]_+=\max(0,x)$ the bound is

$$
                 D\le\sum_{\nu\in\mathcal P}
                      \big[ [u_\nu]_+ r_\nu-v_\nu\tau_\nu \big]_+.    \tag{3}
$$

In fact raw extraction has squared norm at least $L$ times the input squared norm. At each transfer the difference of squared norms for the operator and its adjoint is the current degree difference times the squared norm of the vector, by the commutator. The degree differences are $b,b-1,\ldots,b-a+1$. Thus (2)–(3) of Corners give $\sum_{\mathcal P}[u_\nu]_+R_\nu\ge I_{X'}$ and $\sum_{\mathcal P} v_\nu T_\nu=I_{Y'}$. On the part of the source supported on $J$, only labels in $J$ contribute to the first inequality. Taking traces there bounds its dimension by $\sum_{J}[u_\nu]_+ r_\nu$. On the target the positive sum restricted to $J$ is at most the identity and has range in the output from $J$. Hence that output has dimension at least $\sum_J v_\nu\tau_\nu$. Subtraction and maximization give (3).

For the full problem both traces in (3) can be computed on the **preceding** multiplicity spaces. They are the squared Hilbert–Schmidt norms of $d_\nu^*$ divided by $f_\nu$, and of $m_\nu$, respectively. In particular $d_\nu^*$ is insertion of the letters of the last factor by the product of the reverse transfers, using Fischer norms. This does not require a basis of $X$ or $Y$.

For example, let $r=\lambda_a\ge a-1$ and $r<b$. One can take

$$
                u_\nu=\frac{A_\nu-ar}{a(b-r)},\qquad v_\nu=1 .
$$

Indeed $\sum A_\nu R_\nu=ab I$ by (1) and (3) of Corners, and the possible extra label has $A_\nu=ar$. In the [calculation](certificate.txt) for $(a,b,\lambda)=(3,5,(9,4,2))$ every term on the right of (3) is zero. This checks the projected norms from the preceding spaces alone. More generally a sum strictly less than one suffices because $D$ is an integer.

## 3. An exact version with a change of metric

Here one only needs the two outer arrows. Write $d'_\nu$ and $m'_\nu$ for their blocks, so the joint first arrow is injective and the last is onto. Set

$$
 G_\nu=(d'_\nu)^*d'_\nu,\quad H_\nu=m'_\nu(m'_\nu)^*,\qquad
 G(z)=\sum_\nu e^{-z_\nu}G_\nu,\quad H(z)=\sum_\nu e^{z_\nu}H_\nu.
$$

These two sums are positive definite on their respective spaces for any real vector $z$. Define

$$
 p_\nu(z)=\operatorname{tr}\big(G(z)^{-1}e^{-z_\nu}G_\nu\big),\qquad
 h_\nu(z)=\operatorname{tr}\big(H(z)^{-1}e^{z_\nu}H_\nu\big).
$$

**Trace formula.** For the full map and for (1) one has

$$
                     D=\inf_z\sum_\nu[p_\nu(z)-h_\nu(z)]_+.           \tag{4}
$$

It suffices to take $z_\nu\ge0$. In particular a single choice with sum below one is equivalent to the existence of an injective map in the chosen family. The determinant of the empty matrix is one and its trace is zero.

To prove the upper bound on $D$, change the metric by conjugating each summand with the inverse square root of its sum. Each resulting list sums to the identity. The two invertible changes preserve every support dimension and every image dimension. The trace argument proving (3) now gives the bound.

For sharpness put $\Phi(z)=\log\det G(z)+\log\det H(z)$. Its gradient is $h-p$. By Cauchy–Binet each determinant is a sum of exponentials with positive coefficients, indexed by choices of a basis from the source rows or the target columns, omitting zero minors. Thus $\Phi$ is convex. For $0\le z_\nu\le t$ put $J_u=\{\nu:z_\nu\ge u\}$.

* A source row basis of **minimum** total $z$-weight can be obtained greedily, taking independent rows in increasing order. It has exactly $\dim X'_{J_u}$ members from $J_u$, since the earlier rows span the row space outside $J_u$. Here $X'_J$ denotes the supported part of the chosen source.
* A target column basis of **maximum** total $z$-weight is obtained in decreasing order. It has exactly $\dim Y'_{J_u}$ members from $J_u$, the rank of those columns.

The weight of each basis is the integral of its corresponding count from $0$ to $t$. Keep just these two terms in the determinant expansions. With $c$ the log of the smallest positive product of coefficients,

$$
            \Phi(z)\ge c+\int_0^t(\dim Y'_{J_u}-\dim X'_{J_u})\,du
                         \ge c-tD .
$$

At a minimizer $z$ on the box, a negative coordinate derivative requires $z_\nu=t$ and a positive one requires $z_\nu=0$. By convexity,

$$
 t\sum_\nu[p_\nu-h_\nu]_+
       =-z\cdot\nabla\Phi(z)\le\Phi(0)-\Phi(z)\le\Phi(0)-c+tD .
$$

Let $t$ tend to infinity. This proves (4) and gives an explicit error bound for the minimum on a box. Equivalently $D=0$ precisely when $\det G(z)\det H(z)$ is bounded away from zero on the nonnegative orthant. For the reverse direction put $z=t\,1_J$ on any deficient cut. The same basis counts give a largest exponential of order $\exp(-t(\dim X'_J-\dim Y'_J))$ in the determinant product.

## 4. Limits of a fixed normalization

In (4) take the full arrows with raw extraction. Since $G_\nu=f_\nu R_\nu$ and $H_\nu=T_\nu$, choosing $e^{z_\nu}=\sqrt{f_\nu}$ places the same multiplier $\sqrt{f_\nu}$ on $R_\nu$ and $T_\nu$ before the metric changes. The tests use the integer part of this square root for rational arithmetic. We have no uniform bound for that choice.

The [test](certificate.py) gives the following upper bounds for $D$, with the last column rounded upward. The first row is the example with 1,024 cuts in the [Pieri note](../pieri-cuts/example.txt).

| $a,b$ | $\lambda$ | Unit scales | Integer square roots |
|---|---|---:|---:|
| $4,5$ | $(12,6,2)$ | $6474030401/6821288250$ | $0.0322$ |
| $5,6$ | $(22,8)$ | $60570200881/43612536240$ | $0.0728$ |

In the second row the unit bound exceeds one. The changed metric certifies injectivity without checking the cuts. The binary comparison itself is already known by Hermite reciprocity.

One might instead hope to erase the extra labels in the source of [Corners, (4)](Corners.md) by scalars on the ordinary labels while keeping the original source metric. This can fail even if the scalars may be negative. For $(a,b,\lambda)=(4,5,(16,4))$ the equations

$$
             \sum_{\mathcal P} c_\nu w_i(\nu)d_\nu^*d_\nu
                           =\beta_i I_X\qquad(1\le i\le a)
$$

have coefficient rank four and augmented rank five. The [transcript](certificate.txt) checks the ranks by exact elimination in Gram coordinates. The metric test with unit scales gives $340781/586300<1$ on this same example. The obstruction is to the specified simultaneous identities in the original metric. It gives no counterexample to ordinary Foulkes.

The unresolved step for this approach is to bound (3) or exhibit scalings in (4) with sum below one uniformly in the shape. The equivalence (4) on its own gives no estimate. The full cut still requires the original dimension comparison, and injectivity within the chosen family may impose additional restrictions.
