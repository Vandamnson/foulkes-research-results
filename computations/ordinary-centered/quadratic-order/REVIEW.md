# Internal review

This note records a self-check of the [draft](Proof.md). The [exact operator](../fixed-order/Proof.md#4-an-explicit-limit-of-the-equations) and the [formal moment calculation](../growing-order/Proof.md#2-coefficients-as-independent-variables) are used with their own dimension requirements. The fourth-power estimate from the latter draft is not an input. For order one the only remaining case after the new estimate is the single first moment. The hyperplane argument in Sections 3 to 5 of [How the cubic equation excludes a first derivative](../first-and-third/Proof.md) uses just that residual type, the kernel equations and $a\ge7$.

## What changes in the weights

Each undifferentiated first moment is a separate factor throughout extraction. If $k$ derivatives act on them the output has at least $z-k$ first moments. This is an inequality because other terms might produce more. In the observation with two differentiated first moments the divisor $\binom{z'+2}{2}$ controls the number of ordered choices even in this situation. In the observation with one deficient moment the recovery of the donor divides by its remaining vector degree $h$ and then by the number of higher moments $B'-1$. A deficient moment with no vector letter is discarded. Such a term cannot be needed for recovery since a single move from a higher moment leaves at least one vector letter.

The input with no first moments has a factor $r$ in its weight. At least one loss among the $r$ scalar letters is then needed for differentiation when $t=0$. Designating that factor first pays for the potentially large ratio $L/r$. The $t>0$ observations use a separate, simpler norm.

## Counting identifications

The labels of all moves and all extra scalar or auxiliary terms selected with a variable $u$ are distinct and avoid the receiver. All other higher moments are summed independently with the receiver excluded. Only the first group can reduce the receiver imbalance. When the receiver is the pure pair in $C_1$, its letters cannot include $w_i$, and some moved donor must supply a vector letter to the deficient moment. Therefore exactly $2-k$ moves occur. For a fixed moving set, the upper bound in (15) can be applied to each identification pattern regardless of which donor is eventually deficient. Summing over donors only enlarges this bound. Each remaining higher moment outside the moving set supplies a separate factor in the formal expression because identification with the pure pair is impossible.

If the receiver stays empty, a separate scalar label could only combine with another such label or the receiver. Both possibilities are excluded by the observation or the empty-block condition. The only contributions are therefore the one- and two-derivative terms of Section 4.3. They use the factor $d$, which would be incorrect for a receiver that acquires letters by identification.

## Checks and scope

The weighted matrix test constructs an explicit left inverse on observed rows. It first recovers the parts with at least one first moment, subtracts their calculated leading images, and recovers the remaining part. For each of the finite spaces all weighted column sums are checked on both sides, so the bounds there hold for arbitrary linear combinations. The finite examples use one auxiliary coordinate at positive auxiliary degree. The proof allows more, since the estimates count individual occurrences and are independent of the number of coordinates. The uniform argument relies on the proof of (7) and (8).

The rational check of the tail uses $x\le1/8191$. Adding the four error estimates gives $244x$, and the recovery estimate gives $7320/8191<1$. This constant leaves room for improvement. The estimates stop far below the maximal possible order $a-1$.
