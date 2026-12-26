# Fixed intervals at consecutive powers with short bottom rows

Research draft of 25 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification of this argument and its project inputs are pending. Work in characteristic zero.

## 1. Result

Let $b=a+1$ and $\lambda\vdash ab$, with at most $a$ rows, padding by zeros. Write
$$
      S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
      u=\begin{cases}2& b\text{ odd},\\4& b\text{ even}.\end{cases}
$$
Longer partitions have $S=0$.

**Theorem 1.** Fix integers $r,L,K\ge0$ and a real $0<\rho<1$. There exist $\eta>0$ and $a_0$ depending only on these parameters such that $S\le T$ if
$$
 \boxed{\quad a\ge a_0,\qquad \lambda_{a-u+1}\le(1-\rho)a,\qquad
             \sum_{i\le a-r}\operatorname{dist}(\lambda_i,[b-L,b+K])\le\eta a .\quad}
$$
The constants are nonexplicit. The [two-sided interval](../two-sided-window/Proof.md) for $b\ge a+2$ needs no short-row condition. At consecutive powers the [interval starting at $b$](../adjacent-window/Proof.md) also needs none. The unrestricted conjecture remains open.

Consequently a sequence of failures with $b>a$, $a\to\infty$ and cost $o(a)$ at any fixed $r,L,K$ must eventually have $b=a+1$. On the odd $b$ subsequence the penultimate part divided by $a$ tends to one. On the even $b$ subsequence the fourth part from the end divided by $a$ tends to one. In both cases $\lambda_a\le2$ by [disjoint transfer](../disjoint-transfer/Surplus.md), and the limits follow since each of these parts is bounded above by $b+o(a)$ by the cost and the ordering. A [three-row family](Barrier.md) exhibits a genuine failure of the regularity input just outside the theorem. [Theorem 2](Invariants.md) treats that family by taking row invariants first.

## 2. The reduction

As in [the fixed-gap reduction](../two-sided-window/Proof.md#2-reduction-to-a-fixed-gap), take failures with $a\to\infty$ and cost $o(a)$, pass to limits and move bottom rows of limiting ratio one into the counted rows. Fix the parity of $b$. By the short-row hypothesis the remaining number $t$ satisfies $r\ge t\ge u$, since $r<u$ already contradicts the cost bound. Their lengths $\delta$ satisfy $\delta_t=\lambda_a\le2$ and $\delta_1/a\to\bar\delta_1<1$. Put $\Delta=|\delta|$.

Raise the reference $b-L$ through columns with only $o(a)$ counted positions missing. Reaching $b$ gives the earlier result at once. Otherwise
$$
                 p=b-l=a-d,\qquad 1\le l\le L,\quad d=l-1,\quad f=t+1 .
$$
Fix these offsets. Use the [signed model and notation](../sliding-window/Proof.md#3-the-model-and-the-tight-inequalities). Thus the counted excess above $p$ has size $J$ and conjugate $(\gamma,\sigma)$ where $\gamma/a\to\tau$ has $k$ strictly positive entries all below one. The remaining excess $H=|\sigma|$ and deficit size $E$ are $o(a)$. In particular
$$
         -la+J-E+\Delta=tp,\qquad -db+J-E+\Delta=fp,\qquad
                  \sum_i\tau_i=l+t-|\bar\delta|>l+1 .                    \tag{1}
$$
The strict inequality uses $t\ge2$ and $\bar\delta_t=0$. With positive source, almost all sites are commuting subsets of parity $p$ and size at least $l$, as in the cited reduction. Hence $k\ge l+2=d+3$ and every opposite-parity subset has distance at least one from $\tau$. Distance here is the sum of coordinate distances from its incidence vector.

At equality use [the shifted matrices](Tight.md), including the new case of an arbitrary number of quadratic rows. This excludes equality. For the rest of the argument all distances are strictly greater than one.

## 3. The two parities

Take the [determinant twist and site equation](../two-sided-window/Proof.md#3-recording-the-site-count) with $D=d+1$, $c=fD-d$. Use the same set $\mathcal I$ of commuting sizes from $d$ to $k$ of parity $p$, and the same dimensions
$$
 P_i=\dim\operatorname{Sym}^{i-d}\mathbb C^f,\quad
 P_{0i}=\dim\operatorname{Sym}^{i-d-1}\mathbb C^{f-1},\qquad
               R-R_0=\sum_{i\in\mathcal I}\binom ki(P_i-P_{0i})
$$
with negative degrees absent. Put $h=d+2$ at odd $b$, $h=d+3$ at even $b$. In both cases $\min\mathcal I=h-2$.

* At odd $b$, $f\ge3$. Supported sizes are at least $h$, since $h-2=d$ has no old entries. At $k=d+3$ all supported sizes would be $k-1$, making the distance to the full set one. Thus $2\le h\le k-2$.
* At even $b$, $f\ge5$. The size $m=h-2=d+1$ has old degree zero. Higher sizes have positive mass by (1). In addition to $2\le h\le k-2$, the two possibilities $h=k$ and $h=k-1$ occur in the analysis. We call these the upper endpoints.

The kernel is still the scalar group $(zw)^2=1$, $z^c(zw)^h=1$. Indeed the core in size $h$ has positive symmetric degree, and either $h$ or $h-2$ is strictly between zero and $k$. The two consecutive allowed sizes suffice. If $e,x$ denote the twisted core and initial row degrees at $n$ sites, then
$$
       e-x=cn+H-E,\qquad
       |\gamma|-x\equiv h(b-n)\pmod2                                     \tag{2}
$$
where the congruence is the condition for the prescribed kernel character. The desired label is $(\mu_f+(Db)^f,\gamma)$ with $\mu_f$ the reverse $p$-complement of the zero-padded bottom list. The exact degrees force $n=b$.

The [moment argument](Geometry.md) gives regularity at the desired limiting pair and avoidance of extra finite symmetries. The [equation argument](Lift.md) provides independent lifts, using both linear and cubic coefficients at the upper endpoints.

## 4. The gain

Let $N$ maximize the free residual dimension on removing the pure initial sites, at given later types, count and initial degree. As in [the earlier comparison](../two-sided-window/Proof.md#4-comparison-in-the-strict-case), use the core label directly and count monomials on the old commuting sites, with boundedly many choices on the exterior sites. For the target take products of small positive linear degree in each sector and apply [regular moment interpolation](../odd-support/Interpolation.md#1-a-statement-for-modules) with (2). This yields
$$
             S\le C N a^{R_0},\qquad
             T\ge c' N a^{R-|\mathcal I|-f^2-k^2},\qquad c'>0 .
$$

For an intermediate $h$ the gain from size $h$ alone is at least
$$
                      \binom k2(f^2-f+2)/2 .
$$
Indeed the quadratic and cubic differences are $(f^2-f+2)/2$ and $f(f^2+5)/6$ respectively. This bound exceeds $f^2+k^2+k$ for $f\ge3,k\ge4$ except $(3,4)$, by checking the initial values and forward differences. At $(3,4)$ the quadratic contribution is $24$ and the degree-four contribution is $15-4=11$, sufficient. We have $|\mathcal I|\le k$.

At the upper endpoints the difference is exactly
$$
               (f-1)\binom{k}{h-2}+\frac{f(f^2+5)}6\binom kh .
$$
Here $k\ge4$ as shown in [the endpoint argument](Geometry.md#3-the-upper-endpoints). At $h=k$ or at $h=k-1$ with $k\ge5$, the first term is at least $4\binom k2>k^2+2$. The second is at least $f^2$ for $f\ge5$. At $k=4,h=3$ the second alone is at least $4f^2>f^2+18$. Since there are just two sizes this proves strict gain in every case. The estimates contradict failure and prove the theorem. $\square$

## 5. A positive family at the full exterior power

Let $v\ge2$, $b=24v$, $a=b-1$, and
$$
           \lambda=\big((b+2)^{21v-3}, (b-2)^{3v-2},
                                 20v+2,20v,20v,0\big).
$$
Counts and area are exact, and all parts are even, giving $S\ge1$ by [squared flag minors](../sliding-window/Proof.md#5-positive-source-at-the-lower-endpoint). Take $r=4,L=K=2,\rho=1/12$. The interval cost is zero and the fourth row from the end satisfies the required bound. With lower endpoint $b$ the counted deficit would be $6v-4$.

Here $p=b-2$, $d=1$, $f=5$, $h=k=4$, with all four proportions $7/8$. The smallest distance is $5/4$ at sets of size three. The proof of the strict case therefore applies directly. We have $R_0=6+10=16$, $R=30+35=65$. Subtracting $2+25+16$ from the difference gives
$$
                           T/S\ge c_* a^6
$$
eventually, with $c_*>0$. This uses the combined linear and cubic construction at the smallest even-$b$ core dimension in the theorem.
