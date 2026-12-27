# Internal review

This is a self-check of the [argument](Proof.md). The [cubic certificate](../fixed-order/Proof.md#6-a-finite-certificate-for-order-three) is used to pass from order at least three to order at least five in the finite odd range. The [uniform norm proof](../growing-order/Proof.md) is used for growing orders and adapted to the first derivative. Independent review is pending.

## The exceptional component

The old first-order equation is legitimate without assuming order three. The term with receiver equal to an old site vanishes by the first part of (3), and the other terms give the derivative test. In the earlier norm bound the reason for requiring $r\ge3$ was that the part linear in the first moment needed another factor. At $r=1,p\ge2$ this follows from the positive auxiliary degree. Also the inverse of the scalar derivative now costs $1/2$. Keeping the factor $2q!/(q+2)!$ bounded by one yields the revised constant of 30. The two smaller auxiliary degrees are evaluated separately.

The component at $t=p=0$ is genuinely in the first-order kernel. In the proof its realization by $z_1q_d^a$ matters for two reasons. Restriction to a hyperplane leaves one common determinant factor for every receiver. The contraction in $z,q$ vanishes as well. Neither fact alone proves the claim.

## The output through degree two

The signs can be seen using mean and difference coordinates before substitution. For the pair of old sites the derivative is one quarter of a mean second derivative minus a difference second derivative. For the swapped term the old pair is reversed and the first old slot is differentiated. Thus the mean derivative on the linear term has coefficient $-1/2$ and the difference derivative on the cubic term has positive sign. Moving the distinguished site across $i$ entries contributes the same sign as in $L_i$.

The use of the pair eigenvalue at order two needs the entire order-one part zero with other sites fixed. The cofactor expansion gives (6) also when the marked argument $z$ lies outside $U$. This permits the cancellation for every pair of arguments before restricting the difference direction to $U$. In (7) the factor $1/4$ is inherited from the old-slot second derivative. The factor $1/2$ in $\alpha_3$ comes from the receiver.

## The projection and the highest vector

After restriction, projection to the two residual types is made on polynomial outputs before dividing by a determinant. The moment calculation on the remaining types is valid on a dense set and extends polynomially. The degree-five moment products remain independent after imposing the linear centering relations. The two possible isolated letters of the mixed product have equal nonzero coefficients. The middle input type occurs once, and the off-diagonal matrix is invertible on its sum-zero plane.

For the final calculation a shear in the last coordinate acts with inverse transpose on the signed minors. The sign in the raising equation is therefore negative. The contraction identity uses degree $a$ in these minors and the last-coordinate weight of $P_d$ is $\mu_d-1$. The remaining components have positive degree even after taking one derivative in the first $m$ coordinates. Hence their skew derivatives cannot be nonzero constants. Vanishing at $q=e_d$ extends to the full open chart by simultaneous shears and then by homogeneity.

The numerical checks test local expansions on arbitrary inputs. They do not assume those inputs satisfy the two kernel equations. No conclusion about the full rank of the ordinary map is drawn from those checks.
