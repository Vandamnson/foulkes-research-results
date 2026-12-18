# Comparison along the two paths

Keep the failure sequence of [Reduction](Reduction.md). Start at the target saddle of $Q_a$ with $1-z\le a^{-\eta}$ and notation $(z,1,u,v)$, $w=-a\log u$ from [Pole](Pole.md). Here $p\le a^{1-2\epsilon}$, $b=a^{1+o(1)}$ and $\eta,\epsilon$ are fixed positive numbers.

## 1. Pressure comparison

Suppose $w=o(\log a)$. By the pure mean estimate (3) of [Axis](../polynomial-height/Axis.md) and $g=b+C/a$,
\[
    b/a\ \ge\ w^{-1}\log\!\left(\frac{1-z e^{-w}}{1-z}\right)-o(1)
                           \longrightarrow\infty .
\]
Indeed $1-u^a\ge a^{-o(1)}$ and $1-z\le a^{-\eta}$. The pressure argument of [the height proof, Section 2](../polynomial-height/Theorem.md) on the retained letters gives a pure log saving $\ge (b-a)a^{-o(1)}$ up to errors $a^{o(1)}$, using the source interval minimizer $z_S$. In detail the quantitative inequality (4) of [Interval](../quadratic-scale/Interval.md) applies to the retained list, the target Riemann error for the unit entry is bounded by $-\log(1-z)=O(\log a)$, and the source minimizer has inverse distance from one subpower by the length-ratio bound there. Apply (1) of Pole and (6) of [Homogeneous](Homogeneous.md). The extra cost is at most $O(p)+(b-a)p a^{-1+o(1)}\le a^{1-2\epsilon+o(1)}$. Thus $S<T$.

## 2. A comparison at an interior count radius

It remains to exclude any subsequence with $w\ge c\log a$ for fixed $c>0$. Put
\[
   0<\xi<\min(\eta,c,\epsilon)/20,\qquad
        z_0=1-a^{-\xi},\quad z_1=1-a^{-\xi/2}.
\]
Write $g_*(s)$ for the count derivative of $\log Q_a(s,1,u,v)$ at the original spatial point. If $g_*(z_0)>a+a^{1-\xi/2}$, the convexity of the log in the count gives
\[
   (\log Q_a(z)-b\log z)-(\log Q_a(z_0)-a\log z_0)
       \ \ge\ (g_*(z_0)-a)\log(z/z_0)
       \gtrsim a^{1-3\xi/2}.
\]
At $z_0$ changing the pure product from cap $a$ to $b$ costs $a^{1-c+o(1)}$ in log by the layer bound of [the prior propagation proof](../polynomial-height/Propagation.md). For $K_{\nu,f}$ it costs $a^{1-2\epsilon+o(1)}$ by [Stability, (2)](Stability.md). The latter applies since the mass at $z_0$ is still $a^{1+o(1)}$. The source is at most $z_0^{-a}u^{-m}v^{-\beta}Q_b(z_0,1,u,v)$ by branching. With (1) of Pole this gives $S<T$.

## 3. Uniform retuning

Suppose $g_*(z_0)\le a+a^{1-\xi/2}$. The pure axis spatial derivative of $\log P_a$ at $z_0$ is at most $g_*(z_0)/(e^{w/a}-1)$ by conditional geometric domination. The suffix contributes at most $pa$. The change of the full axis spatial derivative from $z_0$ to $z$ is at most $a^{2-\xi+o(1)}$, by Section 2 of the prior propagation proof for the pure part and (4) of [Sites](Sites.md) for $\log K_{\nu,a}$. Hence $m=o(a^2)$, and since $|\beta|+p\le a^{1+o(1)}$, all $M_{n,f}$ for $a\le n,f\le b$ are legal.

Fix any $a\le f\le b$ and $z_1\le s<1$. We claim that the spatial equations for $\log Q_f(s,1,u',v')$ at prescribed slopes $m+d-1,\ell$ from Pole have a solution with
\[
           a|\log(u'/u)|+\max_i|\log(v_i'/v_i)|
                            \le a^{-\xi/2+o(1)}.                    \tag{1}
\]
For the pure product the spatial errors at $(u,v)$ are at most $a^{2-\xi/2+o(1)}$ and $a^{1-\xi/2+o(1)}v_i$ by the mixed derivatives and layer bounds of [Propagation, Section 2](../polynomial-height/Propagation.md), comparing the pure slopes at the two settings. For the suffix, bound the slopes separately at both settings by $p a^{1+o(1)}$ and $p v_i a^{o(1)}$ using Sites. They fit the same errors. Indeed throughout the larger neighborhood where the left side of (1) is at most $a^{-\xi/4}$, the mass is $a^{1+o(1)}$ by summing the axis and bounding the retained secondary geometric product. The secondary means remain at most $a^{o(1)}$ and the axis scale remains $a^{1+o(1)}$.

The spatial Hessian lower bound of the cited proof in units $a^{3/2},\sqrt{a v_i}$ still holds since the additional log Hessian is positive semidefinite. The off-diagonal bounds for the suffix are
\[
       |\partial_U\partial_i\log K_{\nu,f}|\le p a^{1+o(1)}v_i,
       \qquad
       |\partial_i\partial_j\log K_{\nu,f}|
                 \le p a^{o(1)}v_i v_j\qquad (i\ne j)
\]
in log variables by (4) of Sites, with $U$ denoting the axis. Thus the full off-diagonal bounds are $a^{2+o(1)}v_i$ and $a^{1+o(1)}v_i v_j$. The inverse argument of that proof applies. Explicitly, for the velocity $h$ of a solution as slopes are interpolated linearly, the scaled right-hand norm is at most $a^{1/2-\xi/2+o(1)}$. This gives $a|h_U|+\sum_i v_i|h_i|\le a^{-\xi/2+o(1)}$. Substitution in each individual equation, using the diagonal lower bound $a^{1-o(1)}v_i$, gives $\max_i |h_i|\le a^{-\xi/2+o(1)}$. Continuation now gives (1) uniformly.

At the original spatial point $g_*(z_0)-g_*(z_1)\gtrsim \xi(a/w)\log a$ by the pure binary modes alone as in [Propagation, Section 3](../polynomial-height/Propagation.md), since each other count mean is nondecreasing. This saving is at least $a^{1-o(1)}$. At $z_1$ changing the degree and retuning as in (1) costs at most $a^{1-c+o(1)}+a^{1-\xi/2+o(1)}$ in pure count by that same proof. The suffix count lies in $[0,p]$ for both settings. Consequently the retuned count is below $a$ at $z_1$. It tends to infinity as $s$ approaches one by the empty mode and increases strictly by the joint Schur complement. For every $n$ in the interval it therefore reaches $n+C/f$. Homogeneity of $Q_f$ gives the remaining first slope exactly, using its weight $-p$. This is the saddle of Homogeneous, with $1-z'\le a^{-\xi/2}$ and $-a\log u'\ge(c/2)\log a$ eventually.

## 4. Comparing relative increments

The constants $C_0(v'),C_+(v')$ differ from $C_0(v),C_+(v)$ by a relative $O(a^{-\xi/2+o(1)})$ by the log derivative sums in [Axis, Section 1](../polynomial-height/Axis.md) and (1) here. So do $(u')^{j+1}$ and $u^{j+1}$ uniformly for $a\le j<b$. Apply [Pole, (2)](Pole.md) at every retuned point. The estimates are uniform by taking any sequence of exceptional indices. For some fixed $\gamma>0$ we have
\[
 \begin{aligned}
   M_{j+1,a}/M_{j,a}-1 &=u^{j+1}C_+(v)(1+O(a^{-\gamma})),\\
   M_{a,j+1}/M_{a,j}-1 &=u^{j+1}C_0(v)(1+O(a^{-\gamma})).
 \end{aligned}
\]
In these two applications the full positive factor $K_{\nu,f}$ has canceled within each relative increment. The lower bound (1) of Pole ensures all denominators are positive. Since
\[
            C_+(v)/C_0(v)\ge (1-v_1^2)^{-1}\ge 1+v_1^2,
                         \qquad v_1\ge a^{-o(1)},
\]
every site ratio is strictly larger than the corresponding degree ratio eventually. Multiplying from the common diagonal gives $T>S$. This excludes the last subsequence of (1) in Reduction.

