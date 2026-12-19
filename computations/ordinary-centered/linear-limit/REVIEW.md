# Internal review of the linear-site obstruction

[Argument](Obstruction.md) · [Reading copy](output/pdf/Linear-limit.pdf) · [Reproduction](README.md#reproduction)

This record is a self-review. The result awaits independent review.

## Points checked in the proof

1. **Actual source contributions.** In the cap difference, group by the entire high multiset containing degree $a+1$. First-letter alternation on the remainder gives honest multiplicities by $d+\mu_1\le ac$. Selecting one occurrence of $a+1$ and a residual symmetric power therefore gives a lower bound. The matching polynomial is symmetric, attains the indicated support, and its highest type survives. Only one $q$ is used per multiset at fixed $d$.

2. **What the target includes.** The [first-letter calculation](../degree-shift/Comparison.md) applies since the cap and site inequalities are both in range. Each selected high multiset forces exactly the minimal remaining degree in the positive brackets. The target count includes every such summand with up to $n+L$ high entries. The final pair step gives precisely $n+2$ of them. The individual maps exist even when the simultaneous dimension inequality fails.

3. **Varying the shape.** The comparison is made for each fixed $d$. Only the proof of existence sums over the finite set of possible $d$. The full binary weights are summed over the first transverse degree after the second transverse degree is fixed at $a$. For the source, $V_i$ cancels the difference of consecutive weights. For the target, dropping the shifted weight and enlarging the set of degrees are both upper bounds. No transfer between different Schur shapes is permitted.

4. **Repeated high degrees.** High sites of equal degree are symmetric, so monotonicity from ordered products alone would not justify the count. Each pair $(v,t)$ is one basis monomial in one symmetric power. The product in (3) takes multisets of these monomials. The coefficient $t$ in the second identity of (6) arises by differentiating the geometric factor and dividing by the full series. There is no extra factor of $r$.

5. **Uniform growth.** The initial $t=0$ term controls all earlier counts by a geometric series. Monotonicity of the binary weights holds separately at each underlying multiset because its total degree is at least $2a$. In (8) the first half of the weighted sum captures at least a quarter of it. Together these estimates give the cost per extra site independently of $a$ when $n/a$ is fixed.

6. **Scope.** The unrestricted target can be much larger than $Y_d$. The example at $a=10^{120}$ certifies the existence of an obstructed $d$ in the earlier sufficient range. Its particular value is not determined. The general conditional bound from the [height-independent paper](../outer-scale/Comparison.md) applies to much smaller sums of squared row lengths than those used to exhibit the obstruction.

## Diagnostics

[Small character computations](characters.txt) compare the restricted dimensions with the actual increments on 108 three-row shapes. Their small cutoffs satisfy the area and residual site conditions for these checks. They do not model the enormous size required for (2) to force a strict shortfall. The program also checks both moment identities at 8,639 indices, 52 growth estimates and two independent multiset enumerations.

[Integer tests](parameters.txt) cover 24,648 choices of the numerical parameters, five values with $n=a^{4/5}$ and five logarithmic cutoffs. They evaluate bounds on the ratios. They do not enumerate the large plethysms.
