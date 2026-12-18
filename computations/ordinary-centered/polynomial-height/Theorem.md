# A proposed polynomial height bound for ordinary Foulkes

Local research draft, 16 December 2026. The result is conditional on the correctness of the preceding local drafts and requires independent review. All representations are in characteristic zero.

**Theorem for review.** There exist constants $\kappa>0$ and $a_0$ such that
\[
 \boxed{\quad b\ge a\ge a_0,\quad\lambda\vdash ab,\quad
             \ell(\lambda)\le a^\kappa
            \quad\Longrightarrow\quad
            [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].\quad}       \tag{1}
\]
The exponent and onset are non-effective. This does not settle the unrestricted ordinary conjecture. For instance no conclusion about all labels of height comparable to $a$ follows from (1). There is no claim about the rank of a prescribed map.

## 1. Reduction

Write $m=\lambda_2$, $k=\lambda_3$, $\nu=(\lambda_3,\lambda_4,\ldots)$, $\mu=(m,\nu)$ and $d=\ell(\mu)$. Put
\[
 M_{n,f}=[s_{(nf-|\mu|,\mu)}]h_n[h_f]
\]
whenever this is a partition. Thus $S=M_{a,b}$ and $T=M_{b,a}$.

If (1) fails, testing $\kappa=1/j$ and $a_0=j$ gives a sequence of failures $S>T$ with $a\to\infty$, $b>a$ and $d+1=a^{o(1)}$. By [the preceding scale reduction](../quadratic-scale/Theorem.md), we have
\[
              b=a^{1+o(1)},\quad m=a^{2+o(1)},\quad k=a^{1+o(1)} .
                                                                    \tag{2}
\]
In addition the target count radius $z$ at the homogeneous saddle satisfies $1-z\le a^{-\eta}$ for some fixed $\eta>0$. We may decrease it to have $\eta\le1/10$. Use the notation of [the count estimates](Axis.md), with first letter set to one, second letter of radius $u=e^{-w/a}$ and remaining radii $v$. In particular
\[
        w=a^{o(1)},\quad v_1\ge a^{-o(1)},\qquad
              \prod_i(1-v_i)^{-1}=a^{o(1)}.                          \tag{3}
\]
In equalities a subpower factor is two-sided. Take further subsequences as necessary.

## 2. When $w=o(\log a)$

This case needs only a lower bound at the target. The pure count integral in [Axis, Section 2](Axis.md) implies
\[
 R=b/a\ \ge\ \frac1w\log\frac{1-z e^{-w}}{1-z}-o(1)
              \longrightarrow\infty ,
\]
since $1-e^{-w}\ge a^{-o(1)}$ and $1-z\le a^{-\eta}$. Apply [the interval argument](../quadratic-scale/Interval.md) with the entries $v^\gamma$. Its quantitative inequality (4) depends only on the list, $w$ and $R$, so
\[
             a(U(1,R)-U(R,1))\ge (b-a)a^{-o(1)} .
\]
At the target real radius the pressure integral still approximates the log product with error $a^{o(1)}$. Indeed for the unit entry use the monotone Riemann error $-\log(1-z)=O(\log a)$ because $z/(1-z)\le b+\binom{d+1}{2}/a$. For the other entries use Section 1 of that interval proof since $1-v_1\ge a^{-o(1)}$. The lower estimate in [the conditional coefficient lemma](Conditional.md) gives
\[
            \log T\ge -m\log u-\nu\cdot\log v +aU(1,R)-a^{o(1)} .
\]
For the source, the minimizing count radius in $U(R,1)$ is at most $1/K$ by the optimizer inequality in the interval proof. Its inverse distance from one is subpower since $K-1\ge e^{-2w}$ when $R\ge2$. The source upper bound there applies. This gives $S<T$, a contradiction.

## 3. When $w\ge c\log a$ for a fixed $c>0$

Use [the change of count and cap](Propagation.md). Either the source is already strictly smaller, or $|\mu|+m=o(a^2)$ and all $M_{n,f}$ with $a\le n,f\le b$ have admissible saddles for the [increment formulas](Conditional.md). Write
\[
      C_+=\prod_{\gamma\ne0}(1-v^\gamma)^{-1},\qquad
      C_0=\prod_i(1-v_i)^{-1}.
\]
The propagation estimate permits using **the original radii** in those formulas throughout both paths. For some fixed $\epsilon>0$, uniformly in $a\le j<b$,
\[
 \frac{M_{j+1,a}-M_{j,a}}{M_{j,a}}
      =u^{j+1} C_+(1+O(a^{-\epsilon})),\qquad
 \frac{M_{a,j+1}-M_{a,j}}{M_{a,j}}
      =u^{j+1} C_0(1+O(a^{-\epsilon})).                              \tag{4}
\]
Both denominators are positive. Since
$C_+/C_0\ge(1-v_1^2)^{-1}\ge1+v_1^2$ and $v_1^2\ge a^{-o(1)}$, the first relative increment strictly exceeds the second. Multiply the ratios after adding one, starting from the common $M_{a,a}$. This contradicts $S>T$ and proves (1).

The distinction between the two products in (4) follows the fixed-dimension calculation in [Xuyang Peng, Section 7.3](https://hexagonmath.org/pdf/2612.01518v1#page=19). The proof here estimates the increments one at a time, retaining a power saving in the relative error even when the count is arbitrarily near the pole. It uses the empty mode and the other pure binary modes as an exactly counted subsystem.

