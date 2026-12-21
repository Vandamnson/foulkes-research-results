# Internal review of Logarithmically many missing rows in the Foulkes comparison

20 December 2026. This is a self-review of the [draft](Adaptive.md). Independent mathematical review and formal verification are pending. The checks support the algebra, estimates and examples. The universal statements rely on the proof.

## Dependencies

* The [earlier recursion](../nested-receivers/Nested.md) supplies the column reduction, the estimates for ordinary extraction, the initial divided equations and the two starting identities. Its numerical recurrence is replaced. The [earlier review](../nested-receivers/REVIEW.md) gives the status of the underlying calculations.
* The local proof keeps the global lower bound $a\ge16L^3(4L+1)$ and the global diagonal dominance scale $16L^2$. The power $c_p=p(p+1)$ is the maximum in the earlier list argument before increasing it to $L(L+1)$. The raw tests and projections use the same section in both drafts.
* The bound for a loss at the first prefix includes up to $p$ extra boxes from the current receiver. The final extraction includes up to $p^2$ extra boxes from the marked alphabet. The theorem permits $p<L$, which is why the finite version uses the maximum of all the root costs.

## Points checked

**Cost and degree.** At size $p$ the first $c_p$ powers belong to the existing outside factor. The other $c_p$ in (4) comes from the initial list. In a return to size $j$ the additional cost is $c_p+c_j+N'=c_p+D_j$. The first term clears the old evaluations for the forced assignments. Only $j$ projected positions require the second group of denominators, so $c_j$ suffices on the returned points. At the end of the round $c_p$ is paid once more. This gives exactly (4). All costs refer to powers per point.

**Ceilings.** The free counts are $\lceil u_i\rceil$ even at intermediate stages. The increment can exceed the real step by less than one. Reducing $2p$ to $2j$ in the reserve pays for this. For $p=1$, $(u+1)/(H+1)\le\max(1,u/H)$, giving the needed ceiling since $u>0$. A zero increment leaves (12) valid, and running its round is allowed.

**Analytic bound.** In the proof of (7), replacing the first shorter step by the full step in the denominator raises the ratio bound. The tangent inequality is used only at positive arguments. The loose extension to an infinite sum takes place after exponentiation. The factor $j$ in the induction hypothesis cancels the $1/j$ in (7). Since $R-1=F$, the remaining sum is exactly $8(p-1)(R^p-R)$. The uniform estimate has the slack needed to pay the additive terms. The rational choice $5/4$ throughout the finite examples is justified directly by (4). No claim of optimality is needed.

**Scope and multiplicities.** The examples use even powers of determinants and brackets, nonnegative padding in every slot and a nonzero average on real inputs. Cancelling the common factor takes place in the polynomial ring before evaluating the residual polynomials. This avoids a need for the determinants to be nonzero at the binary evaluation points. The comparison with the previous sufficient test covers all cuts and all allowed deficit parameters for the two examples in Sections 6 and 7, with $L\ge8$ in Section 6. Other sufficient criteria may overlap. The column and prefix conditions leave the ordinary conjecture open.

## Reproducible checks

* [Schedules](schedule.py) and [output](schedule.txt) compute (4) with exact rational steps, caching by group size and ratio. The table includes every root size up to ten at four initial ratios.
* [Degrees](degrees.py) and [output](degrees.txt) independently build the stages in reverse order, then compare their cost to the cached calculation. The 80 starting points include fractional reserves and unequal outside powers. The traversal checks 22,676 stages, 22,596 returns, 98,952 projection degrees, 15,660 rounds and 31,330 interval steps. In 3,539 rounds the ceiling does not increase. In 9,713 rounds the integer increment is greater than the real one.
* [Estimates](entropy.py) and [output](entropy.txt) make 25,944 geometric comparisons at 94 ratios. For 264 instances of (7) they bound the actual sums for the analytic choice of steps, including the shorter first step. The child ratios are rounded upwards to a multiple of $1/512$ and the increasing function $F$ is bounded by rational bisection using exact integer powers. There are also 114 checks of the separate finite rule.
* [Area margins](margins.py) and [output](margins.txt) verify the reduction to two prefixes on 4,410 parameter choices, including the changed distance condition near $2a$. The value of $R(1+1/L)$ there is bounded using rational powers.
* [Examples](examples.py) and [output](examples.txt) check the explicit family for $2\le L\le1000$. They test all 99,999 possible cuts for the preceding four-row-deficit test in the worked example. Its column condition at $l=g+4$ already fails on 87,508 cuts. All 12,491 other cuts fail even the relaxed second prefix test. The proofs for smaller and larger deficit parameters use the missing rows and the previous degree condition respectively.

See the [reproduction instructions](README.md#reproduction).
