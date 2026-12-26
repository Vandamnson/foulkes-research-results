# A fixed interval starting at the rectangle for consecutive powers

Research draft of 25 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. The proposed proof and its project inputs await independent mathematical review and formal verification.

## 1. Comparison at both parities

Let $b=a+1$. Let $\lambda\vdash ab$ have at most $a$ parts, padded by zeros. Set
$$
                    S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$

**Theorem 1 (even width) and Theorem 2 (odd width).** For every fixed $r,K\ge0$ there exist $\eta>0$ and $a_0$ depending on $r,K$ such that
$$
           \boxed{\quad a\ge a_0,\qquad
           \sum_{i\le a-r}\big((b-\lambda_i)_++(\lambda_i-b-K)_+\big)
                                 \le\eta a\quad\Longrightarrow\quad S\le T .\quad}     \tag{1}
$$
The constants are nonexplicit. Partitions with more than $a$ rows have zero source. The comparison concerns ordinary multiplicities.

The [fixed-gap result](../fixed-window/Proof.md#1-statement) gives the same interval starting at $b$ for every fixed gap at least two. At gap one its interval starts at $b+1$. This removes the remaining offset at gap one. At even $b$ we use a cubic pair for the missing translations. At odd $b$ we use a [tuple of quadrics](Linear.md#2-an-explicit-tuple-of-quadrics) and [a joint system](Joint.md#2-solving-two-translations-together). Combining the two parities takes the smaller allowance and the larger onset. The unrestricted ordinary conjecture remains open.

## 2. Reduction to a linear form and higher forms

Here and through Section 4 take **$b$ even**. The odd case is [proved separately](Odd.md). Suppose there are failures with $a\to\infty$ and cost $o(a)$, as would follow by negating (1). As in [the choice of interval](../fixed-window/Proof.md#2-choosing-the-interval) move bottom rows of length $a+o(a)$ into the counted rows and take limits. We can assume $t\ge2$ bottom rows remain, with lengths $\delta$, total $\Delta$, and $\delta_1/a$ tending to a number below one. If the first excess column has limiting length one after division by $a$, the deficit at $b+1$ is $o(a)$ and the cited comparison applies with upper endpoint at least $b+K$. Thus the remaining positive column limits are all strictly less than one.

Use the notation of [the parity inequalities](../fixed-window/Proof.md#3-the-parity-inequalities) with
$$
       p=b,\quad m=0,\quad s=1,\quad f=t+1,\qquad
                 J-E+\Delta=tb,\qquad b+J-E+\Delta=fb .
$$
Here $J,E$ are the sizes of the positive excess and deficit lists $\alpha,\beta$ at $b$ through row $a-t$. Split $\alpha'=(\gamma,\sigma)$ with $\gamma/a\to\tau$ the $k$ positive limits and $H=|\sigma|$. We have $E+H=o(a)$. Use row spaces $U,V$ and deficit space $W$ of the lengths of $\gamma,\sigma,\beta$. In the source and target take $(v,n)=(t,0),(f,1)$ respectively, with core $F_v=\mathbb C^v$. The site spaces are
$$
       \operatorname{Sym}^{n+i-j}F_v\otimes
              \bigwedge^i(U\oplus V)\otimes\operatorname{Sym}^j W ,
              \qquad \text{parity }i\bmod2.                                   \tag{2}
$$
Use nonnegative degrees and the same equations as there, with core label $\mu_v=(b-\delta_v,\ldots,b-\delta_1)$ after padding $\delta$ by zeros. The length and degree conditions for the mixed model hold with these shifts also at $m=0$.

Positivity of the source gives for every odd subset $A$ of the $k$ positions
$$
               \sum_{i\in A}(1-\tau_i)+\sum_{i\notin A}\tau_i\ge1 .           \tag{3}
$$
Indeed apart from $o(a)$ sites the row subsets have even size and use just $U$. All initial odd sites are exterior of bounded total dimension. If $k=0$, the source has core degree $J-E=o(a)$, impossible since every entry of $\mu_t$ has positive limiting ratio to $a$. If $k=1$, (3) fails. At $k=2$ equality holds. At any equality one can choose the initial segment of the same size by monotonicity. Write $j$ for its size.

* With all inequalities strict, $k\ge3$. Use the full polynomial algebra on the even initial sectors of (2).
* At $j=1$, write $U=\langle y\rangle\oplus Z$, $l=k-1$, $\gamma=(h,\zeta)$. As in [the two-family reduction](../fixed-window/Edges.md#3-even-width-and-one-shift), $J-2h=o(a)$ forces all but $o(a)$ sites onto the empties and the pairs $yZ$. Their counts divided by $a$ tend to $1-\tau_1$ and $\tau_1$. Use the polynomial algebra on just these two matrices. Matrix Cauchy gives $1\le l\le \binom{t+1}2$.
* At $j=3$ use [the three deficit columns](Three.md) at width $b+3$.
* For $j\ge5$ the absolute cost at $b+j$ is $a+o(a)$ by [the shift identity](../fixed-window/Proof.md#4-all-equality-cases). The deficit at $b+j-1$ is at least $a-t-\gamma_1$, linear in $a$. At $j\ge t$ omit $j$ bottom rows and apply [the two-sided result](../odd-dual/Proof.md#1-statement). At $j<t$ apply [the padding comparison](../moment-padding/Proof.md#1-result), Theorem 2.

For the first two cases write
$$
 \begin{aligned}
       P_i&=\binom{f+i}{i+1},& P_{0i}&=\binom{t+i-1}i,&
       \nabla_i&=P_i-P_{0i}\qquad(i\ge0).
 \end{aligned}
$$
These are the target and source core dimensions on sites with $i$ rows and no deficit, and their difference.

## 3. Exact labels

Before any free upper bound, use the source with core label $\mu_t$ and the actual initial row labels. The initial polynomial factors retained above use $a+o(a)$ sites. All other factors together have count and total degree $o(a)$ because of $E+H=o(a)$, fixed $k$, bounded exterior counts and, at $j=1$, the nonnegative slack on the other even initial sites. Thus [containment and the moment correspondence](../fixed-window/Even.md#1-the-interior) give the limiting core and row moments on the retained source representation. In the two-matrix case the row moment used is $\lim\zeta/a$. The desired target core moment adds one unit entry. By [the geometry and symmetry estimates](Geometry.md) these target moments are regular and the required finite-order avoidance holds.

Use [the free coordinates](Slice.md) for residual counts attaining the respective maximum dimension $N$ below. The resulting leading module contains a homogeneous subrepresentation of degree $o(a)$ with $N$ vectors independent over the polynomial field. In the interior choose the order on the initial exterior singles so the current initial degree $x$ has parity $|\gamma|$. The scalar kernel has core scalar one and row scalar of square one. In the two-matrix case the scalar kernel is trivial. The difference of the $y,Z$ degrees is $h-|\zeta|$ as in [the original degree calculation](../fixed-window/Edges.md#3-even-width-and-one-shift), including $l=1$ where we retain two-row highest vectors. Thus completing $\zeta$ also completes $h$. In all cases the core degree at count $n'$ and initial degree $x$ is $n'+x+H-E$. Completing the labels forces exactly $b$ sites.

Apply [the interpolation estimate](../odd-support/Interpolation.md#1-a-statement-for-modules) after multiplying by all products of degree $\lfloor\epsilon a\rfloor$ in each retained sector separately, with $\epsilon>0$ sufficiently small. For two groups of dimensions $f,d$ we use exponent loss $f^2+d^2-2$. Indeed at fixed scalar degrees $u,v$ the final Cauchy count of that proof is bounded by
$$
                 \binom{u+f^2-1}{f^2-1}\binom{v+d^2-1}{d^2-1},
$$
the dimension of the tensor product of the two fixed-degree matrix polynomial spaces. This works also at $d=1$. Regularity, rational rounding and the closed-orbit argument are as in the cited proof, with norm determined by the trace equation in each case. In particular, in the two-matrix case subtract three times the $Z$ trace from the core trace to obtain the empty degree.

## 4. Counting the two sides

**Interior.** Write
$$
              R=\sum_{i\ {\rm even}}P_i\binom ki,\qquad
              R_0=\sum_{i\ {\rm even}}P_{0i}\binom ki ,
$$
summing over $0\le i\le k$. As in [the even interior argument](../fixed-window/Even.md#1-the-interior), use the largest free residual dimension $N$ at fixed count, total initial degree and later highest types, excluding all pure initial sites. The initial exterior part gives boundedly many choices and a monomial in the $R_0$ commuting sites fixes the remaining count and degree. Using the core type directly before forgetting constraints therefore gives
$$
              S\le C N a^{R_0},\qquad
              T\ge c N a^{R-1-\lfloor k/2\rfloor-f^2-k^2+2}.
$$
For $f,k\ge3$,
$$
          f-1+\left(\binom{f+2}3-\binom f2\right)\binom k2
                       > f^2+k^2+\lfloor k/2\rfloor-1 .
$$
Check $f=k=3$ first and take differences in either parameter. The left side counts just the empty and pair gains in $R-R_0$.

**Two matrices.** Record the empty and selected pair counts $n_p,n_q$. On the free residual use the later types, the remaining $y,Z$ degrees and the count of pure initial exterior singles, keeping the two-row highest type at $l=1$ as in [the two-matrix source bound](../fixed-window/Edges.md#3-even-width-and-one-shift). Take the largest such dimension $N$. There are $o(a^2)$ choices of counts since each of $n_p,n_q$ is confined to an interval of length $o(a)$ and the exterior count is bounded. At given counts the old empty power has dimension one and the selected pairs give at most $C a^{lP_{02}-1}$ monomials. Hence
$$
                S=o(N a^{1+lP_{02}}),\qquad T\ge c N a^{f+lP_2-f^2-l^2}.    \tag{4}
$$
Here the two sector counts each cost one power on the target. For $1\le l\le P_{02}$ we have
$$
                f-1+l(\nabla_2-l)-f^2\ge0
$$
except at $(f,l)=(3,1)$. Indeed $\nabla_2\ge2P_{02}$ and the expression is increasing up to $P_{02}$. At $f=4,l=1$ it is zero, when the little-oh in (4) matters.

At $(f,l)=(3,1)$ the source core has dimension two. The selected pair power is $\operatorname{Sym}^{n_q}(\operatorname{Sym}^2\mathbb C^2)$ times the row determinant character. Its core decomposition is multiplicity free, by the principal minors of a symmetric matrix or the two-variable character. For each irreducible core type $\rho$ in the residual the number of these summands that can contribute to $\mu_t$ is at most $\dim\mathbb S_\rho\mathbb C^2$, each with multiplicity at most one. Indeed in the two-variable tensor rule the second part of the output is the sum of the two second parts plus an integer between zero and $\rho_1-\rho_2$, and the total degree is fixed. Thus at fixed counts the contribution is at most $N$. We obtain $S=o(N a^2)$ while (4) gives $T\ge c N a^3$. All cases exclude failures, proving (1) for even $b$. $\square$

## 5. Consequence for fixed gaps and a positive example

Combining the two parity arguments above with [the earlier fixed-gap comparison](../fixed-window/Proof.md#1-statement) gives the following statement.

**Corollary 3.** Fix any integers $g\ge1$ and $r,K\ge0$. Set $b=a+g$. Then (1) holds for all sufficiently large $a$ with some $\eta>0$ depending on $g,r,K$. In particular the comparison holds eventually whenever the sum in (1) is $o(a)$.

This concerns a fixed number of columns and a fixed number of omitted rows. There is no uniformity in either parameter or in $g$. The corollary permits degrees outside the interval on either side with small total cost. It does not apply to all partitions of $ab$.

For example, for integers $v\ge1$ put $b=24v$, $a=b-1$, $w=2\lfloor\sqrt v\rfloor$ and
$$
       \lambda=\big(b+4+w,\ (b+4)^{9v-1},\
                  b^{15v-6},\ b-w,\ (20v)^3,\ 0\big).
$$
The excess and deficit relative to $b$ both equal $36v+w$. The cost for $r=K=4$ is $2w$. The deficit at $b+1$ through the same row is at least $15v-5$, and counting one more bottom row at $b$ adds $4v$. Every part and $b$ are even, so $S\ge1$ by the [product of squared flag minors](../fixed-window/Proof.md#5-positive-source-and-a-growing-outlier). This also works with $w=0$.

Here $f=5$ and the four column limits are $3/8$. The least distance in (3) is $7/4$. Thus [the interior estimates](#4-counting-the-two-sides) apply. With $R=5+6\cdot35+126=341$ and $R_0=1+6\cdot10+35=96$ they give
$$
                           T/S\ge c\,a^{203}
$$
for some $c>0$ and all sufficiently large $v$. No numerical onset follows.
