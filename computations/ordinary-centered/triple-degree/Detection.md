# A bound for the classes missed at excess $p-2$

Local argument for review. Let S denote [Separating high degrees](../cap-separation/Separation.md) and E denote [The exact loss from leaving two sites free](../next-derivative/Detection.md). We work in characteristic zero. Keep $p\ge11$ and put $r=p-2$, $h=r-1$. Let $Z_{p,e}$ be the quotient of S (4). On $p$ centered sites the ideal $\mathcal D_r$ uses the first $r$ positions only. Every full polarization belongs to it, so the reduction modulo $\mathcal D_r$ is defined on $Z_{p,e}$.

## 1. Upper bound

On excess $e=r$ we bound the character lost by this reduction by the **non-hook part** of
\[
     U_p=h_1 h_r s_{(r-1,2)}
           +(h_2 h_r-h_p)\left(2h_r+s_{(r-2,2)}\right).             \tag{U}
\]
The assertion is an upper bound. Some constituents in this formula can be much larger than the actual loss.

To justify discarding hooks, consider a fixed positive multidegree on $p$ independent positions, of total degree $p+e<2p$. At least one site is singleton. Symmetrize in all singleton sites, and view them as one symmetric group of slots. Put a degree $p$ donor beside the nonsingleton sites, with degrees there one below their prescribed values. Transfer one letter to each of them in turn. A transfer
\[
                  V_b\otimes V_{d-1}\longrightarrow V_{b-1}\otimes V_d
\]
has cokernel either zero or of second part $d$, by Pieri and the two-position strings. Here $d\ge2$. Tensoring with the other factors cannot decrease second part. Thus all transfers are onto on hook types, as is the composition. Polarizing the remaining donor slots at the singleton positions realizes exactly the desired site test. Use symmetric positive representatives from S and average the resulting coefficients over all positions. The whole hook part is therefore in the full ideal, already before taking the quotient. On the centered tuple all symmetric coefficients of degree $e$ are supplied by $P_e$.

## 2. Two derivatives still suffice for injectivity on the lost classes

Represent the lost classes by an equivariant complement to the full ideal within the kernel of the partial test. Take the first derivative of a representative $G$ at a zero free site, compensating at the other free site, to obtain $F$. This preserves membership in $\mathcal D_r$. If the derivative is zero, then $G$ has order at least two at each zero site. Its degree $2p-2$ forces a quadratic at each of $p-1$ independent positions. On $p-1$ letters it must be a multiple of the determinant square by S Section 8.2. Keeping the $r$ ideal positions independent shows first part at least $r$ in the site letters, which excludes the square. Restriction to this alphabet suffices by the span of the independent positions.

The second test is the coefficient $J(G)$ linear in each of the two free positions. If it vanishes, $F$ has order at least two at all its $r+1$ zero positions, with the first free direction treated as an extra coefficient. On $r$ independent sites $F$ has degree $2r+1$, hence one cubic among quadratics. It has order at least two in their sum. We spell out the resulting determinant argument on $r$ letters.

With columns $z_i$ in a square matrix $Z$, write
\[
             F(c_1z_1,\ldots,c_rz_r)
                         =\left(\prod_i c_i^2\right)q_Z(c)
\]
where $q_Z$ is linear in the scales. Substitution $c=\operatorname{adj}(Z)y$ makes the left side divisible by $(\det Z)^2$, since the positions then sum to $(\det Z)y$. No individual $c_i$ is divisible by $\det Z$. Hence $q_Z(Z^{-1}y)$ is polynomial divisible by $\det Z$. It is symmetric and quadratic in each column. Dividing by $\det Z$ gives an alternating multilinear form in the columns, itself a determinant times a function of $y$. Consequently $F$ is a determinant square times a linear form in the sum, with first part at most three. Again membership in $\mathcal D_r$ excludes it. Both injections hold on the whole partial kernel, including full polarizations.

## 3. The constant term of a lift

We first record a fact for $m=r,h$. The test of a donor of degree $m$ at $m$ centered sites, with coefficients of degree $m+1$ **on those sites**, has its kernel inside the sum of two coefficient spaces. The first is the restriction kernel $\Delta_m(m+1)=s_{(m-1,2)}$ by S. The other is the degree-$m+1$ power sum, in which the kernel after coefficient restriction is a single $s_{(m+1,m)}$.

In detail, the first derivative at a zero site uses the restriction to $m-1$ centered sites. Formula S (17) applies since $m+1\le2m-6$ and $1+\lfloor (m+1)/2\rfloor\le m-2$. Only the $q=m+1$ term remains since there are no degree-one coefficients. The power-sum relation is supplied by $[xy]^m y_1$ in the donor and summation position. It vanishes after polarization even on independent sites since every summand includes a zero bracket. The coefficient copy restricts nontrivially, for example on $1,1,-2,0,\ldots,0$ in a single letter. This accounts for the entire restricted kernel.

Lift $F$ to a degree-$r$ donor with symmetric coefficient of degree $r+1$ in the $r$ independent positions, besides the first free direction. Such a lift exists by averaging, since the other position is minus the sum. Choose it linearly and equivariantly. At mean zero the evaluation vanishes, since the other position is zero. The preceding paragraph permits removal of the power-sum relation by an independent-site relation. Thus the obstruction to the coefficient itself having zero constant term has character at most
\[
                                 h_1 h_r s_{(r-1,2)} .
\]
It suffices to bound the remaining subspace, on which this constant term vanishes. The linear term in the mean yields
\[
                J(G)=(1\otimes B_r)A,\qquad
                A\in V_2\otimes V_r\otimes P_r .
\]
This follows as in S Section 3. We may average the two free directions in the lift, since the test is symmetric by a positive representative. No injectivity at coefficient degree $r$ is needed for this averaging.

## 4. The third small argument

Taking a third small direction splits one more donor slot and evaluates $B_h$ after restricting $P_r$ to the $h$ centered positions. The evaluated result is symmetric in the three free slots. By Section 3 the kernel of the last evaluation with coefficients still displayed in $P_r$ is supported on a coefficient subspace $W$ of character
\[
                                2h_r+s_{(r-2,2)} .
\]
Indeed restriction from $r$ to $h$ positions first loses $h_r$ by S Section 2. The remaining two spaces are the degree-$r$ power sum and $\Delta_h(r)=s_{(r-2,2)}$, lifted equivariantly. Choose a complement to $W$.

For any permutation of the three slots the difference of the input tensors belongs to the indicated kernel with three further free tensor factors. The projection to the complement of $W$ thus has symmetry in the three slots before evaluation. Together with symmetry of the original $r$ donor slots this implies full symmetry on all $p$ slots in that projection.

It follows that the remaining lost subspace injects into
\[
                    \big((V_2\otimes V_r)/V_p\big)\otimes W
\]
by projecting $A$ there. If the projection is zero, all of $A$ is fully symmetric in the donor and two free slots. The corresponding global polarization then gives the same test $J$, since its coefficient $P_r$ restricts by the same power sums. The difference is in the partial kernel and has zero two-direction test, so Section 2 proves equality. Its class in $Z_{p,r}$ is zero. This gives the second term of (U).

## 5. One double at the endpoint

We will also need the following variant of S (8):
\[
                    Z_{p,p-2}\ \ge\
                    s_{(p-1,2)}(P_{p-3}-2h_{p-3}).
\]
Take a complement to the elementary and power-sum copies of $V_h$ in $P_h$, where $h=p-3$. The triple test of S Section 5 applies unchanged through the final evaluation of the remaining donor. It kills the full polarization image and is injective on the two-row factor. At the last evaluation the donor and coefficient both have degree $h$. The kernel in E Section 2 lies entirely in the two removed copies, proving the assertion. No claim of full one-double injectivity at this degree is required.

## 6. An actual missed class

Here is a lower bound on the loss, independent of the comparison. For $p\ge5$ use two letters and write $[v,w]=v_1w_2-v_2w_1$. Put
\[
                  G_p=\sum_i\prod_{j\ne i}[v_j,v_i] .
\]
This is a symmetric highest vector of shape $(p-1,p-1)$, positive at every position. It is nonzero even after centering. Take $p-3$ copies of $(1,0)$, two copies of $(0,1)$ and one copy of $(-(p-3),-2)$. Only the last distinguished site contributes, with value $(-2)^{p-3}(p-3)^2$. The full polarization has first part at least $p$ by Pieri, so this gives a nonzero class.

Fix any $r=p-2$ positions. If $i$ is outside them, its summand is already symmetric multilinear in them. If $i$ belongs to the set, the summand is symmetric multilinear in the other $r-1$ positions and of degree $r+1$ in $v_i$. The transfer
\[
                     V_r\otimes V_r\longrightarrow V_{r-1}\otimes V_{r+1}
\]
is onto by the two-position strings. Polarize the remaining donor slots on the other $r-1$ positions. This realizes the summand in the partial ideal, with the two outside positions as coefficients. The class thus disappears in every such partial test. The [binary calculations](partial.txt) agree with a single loss at this weight in the displayed range. They do not classify the kernel.
