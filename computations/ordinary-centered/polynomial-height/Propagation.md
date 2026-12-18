# Moving the count and cap from the target to the diagonal

Start at the saddle $(z,u,v)$ of the target $M_{b,a}$ in [Theorem](Theorem.md), with $b=a^{1+o(1)}$, $1-z\le a^{-\eta}$ and $w=ap\ge c\log a$, $p=-\log u$. Here $c,\eta$ are fixed positive constants. Use (1) of [Axis](Axis.md) for the scales. Choose a fixed
\[
             0<\epsilon<\min(c,\eta,1/10)/20,\qquad
              z_0=1-a^{-\epsilon},\quad z_1=1-a^{-\epsilon/2}.
\]
For large $a$ we have $z_1<z_0<z$. Write $g_*(s)$ for the count derivative of $\log P_a(s,1,u,v)$ at the **original** spatial point.

## 1. A direct comparison

If $g_*(z_0)>a+a^{1-\epsilon/2}$, then
\[
 \big(\log P_a(z,1,u,v)-b\log z\big)
   -\big(\log P_a(z_0,1,u,v)-a\log z_0\big)
       \ge (g_*(z_0)-a)\log(z/z_0)
       \gtrsim a^{1-3\epsilon/2}.
\]
This uses increasing count derivative and $-(b-a)\log z\ge0$. At fixed radii the change from cap $a$ to $b$ has log at most $a^{1-c+o(1)}$. Indeed on each new layer of degree $j$ the sum of moduli is at most $u^j\prod_i(1-v_i/u)^{-1}\le a^{-c+o(1)}$. These geometric sums are subpower by Section 1 of Axis. The positive source upper bound and [Conditional, (1)](Conditional.md) now give $S<T$.

## 2. The spatial equations

Suppose $g_*(z_0)\le a+a^{1-\epsilon/2}$. By conditional geometric domination at $z_0$, the second-row spatial derivative there is at most $g_*(z_0)/(e^p-1)=O(a^2/\log a)$. Its change from $z_0$ to $z$ is at most $a^{2-\epsilon+o(1)}$. Indeed for the pure modes the mixed derivative is bounded by
\[
                  \sum_{i=1}^a i u^i/(1-u^i)^2\le a^{2+o(1)}
\]
and for $H_a$ this follows from [Secondary, Section 1](Secondary.md). Thus $m=o(a^2)$ and $|\mu|+m=o(a^2)$ by the bounds on $k$ and $d$. All labels $M_{n,f}$ with $a\le n,f\le b$ are legal.

For every integer $a\le f\le b$ and $z_1\le s<1$ we claim that the prescribed spatial derivatives $l_1,l_2,\ldots,l_d$ of Axis have a solution $(u',v')$ for the product $P_f(s,1,U,V)$ with
\[
             a|\log(u'/u)|+\max_i|\log(v_i'/v_i)|
                                 \le a^{-\epsilon/2+o(1)}.          \tag{1}
\]
These derivative targets are unchanged because the lower rows and height are fixed. The count will be chosen afterwards.

At the original point the absolute spatial errors have bounds
\[
              a^{2-\epsilon/2+o(1)},\qquad
                        a^{1-\epsilon/2+o(1)}v_i                    \tag{2}
\]
for axis and secondary letters respectively. For changing the count use the mixed derivative bounds as above and $O(a^{1+o(1)}v_i)$ for secondary letters by summing only modes containing them. For the new layers use the bound in Section 1 with one derivative. On each layer the derivative costs an extra $O(b)$ for the axis, and a factor $v_i a^{o(1)}$ for a secondary letter by geometric summation. Even summing over $b$ layers fits (2).

Here are details of the inverse estimate, needed in particular for letters of bounded slope. Use any point in the neighborhood where the left side of (1) is at most $a^{-\epsilon/4}$. The logarithmic spatial Hessian $H$ has lower bound $a^{-o(1)}$ in the units
\[
                        a^{3/2},\quad\sqrt{a v_i}.
\]
Indeed retain just $H_f$ in the notation of Axis and apply the phase lower bound of Secondary, Section 1 with zero count phase. That argument uses only the comparable scales and $s\ge1/2$. The estimates on the secondary moments persist uniformly in this neighborhood. The off-diagonal entries obey
\[
          |H_{Ui}|\le a^{2+o(1)}v_i,\qquad
          |H_{ij}|\le a^{1+o(1)}v_i v_j\qquad(i\ne j)
\]
because the corresponding terms use each indicated secondary letter. For a right side $e$ with bounds (2) and $h=H^{-1}e$, diagonal scaling and Cauchy–Schwarz give
\[
              a|h_U|+\sum_i v_i |h_i|\le a^{-\epsilon/2+o(1)}.
\]
Explicitly the norm of the scaled right side is at most $a^{1/2-\epsilon/2+o(1)}$. The scaled solution has the same upper bound, and $\sum v_i\le a^{o(1)}$. Now in each individual equation divide by $H_{ii}\ge a^{1-o(1)}v_i$. The off-diagonal bounds and the preceding estimate give $|h_i|\le a^{-\epsilon/2+o(1)}$ uniformly, even if $v_i$ is very small.

Interpolate linearly from the original derivatives at the new $s,f$ to the desired ones. By positive definiteness the local solution exists and its velocity satisfies this inverse bound. It cannot exit the specified neighborhood, and extends to the endpoint by compactness for each fixed input. This proves (1). The domain of log convergence is convex and strict convexity gives uniqueness, hence smooth dependence on $s$.

## 3. Reinstating the count

At the original spatial point the pure axis alone gives
\[
               g_*(z_0)-g_*(z_1)\ \gtrsim\
                                  \epsilon\,p^{-1}\log a .
\]
Indeed (3) of Axis gives the difference of the two integrals, equal to $p^{-1}((\epsilon/2)\log a+O(1))$ since $u^a\le a^{-c}$, and the discretization errors are $O(a^\epsilon)$. This saving is $a^{1-o(1)}$ at least. At $z_1$ adding all cap layers changes the count by at most $a^{1-c+o(1)}$. Retuning the spatial variables as in (1) costs at most $a^{1-\epsilon/2+o(1)}$ in count by the mixed derivative bounds of Section 2. Thus for every such $f$ the retuned count at $z_1$ is less than $a$.

As $s\uparrow1$ the empty mode alone makes the count diverge. The derivative with respect to $\log s$ along the spatial solutions is positive by the Schur complement of the joint Hessian on the chart with first letter fixed. That Hessian is positive definite by the empty mode and the modes of a single lower letter. For each $a\le n\le b$ the count therefore reaches $n+\binom{d+1}{2}/f$. Homogeneity gives the correct remaining first-letter slope. This is the saddle of [Axis](Axis.md) for $n,f$, with distance from one at most $a^{-\epsilon/2}$ and $-a\log u'\ge (c/2)\log a$ eventually.

Finally $(u'/u)^{j+1}=1+O(a^{-\epsilon/2+o(1)})$ for $j\le b$, and $C_0(v'),C_+(v')$ also differ from their original values by this relative error. For the latter products the sums of the absolute first log derivatives are at most $a^{o(1)}$ by the secondary moment bounds of Axis. Thus the two estimates of [Conditional, (2)](Conditional.md) hold with the original radii and a uniform power saving, as required for (4) of Theorem.

