# An exceptional set of linear size

All matrices below are Hermitian. Let $B_1,\ldots,B_h$ be positive
semidefinite $L\times L$ matrices summing to $I$. Let $U_i$ be
independent uniform random variables on $(0,1)$.

**Lemma.** Fix $0<\eta<1/10$. With probability at least $1-\eta$
there is a subset $F$ of at most $C_\eta L$ indices such that
$$
     \sum_{i\in F\ \mathrm{or}\ U_i\le f} B_i
                \succeq (1-\eta) f I
                     \qquad(0\le f\le 1).                            \tag{1}
$$
Moreover, if a specified $0<\alpha<1$ is given, we may increase
the bound on $|F|$ by $\lceil\alpha h\rceil$ and require also
$$
                  \sum_{i\in F} B_i\succeq (1-\eta)\alpha I .         \tag{2}
$$
The constant does not depend on $h$, the ranks or the matrices.
The proof uses a deletion process with an inverse matrix bound.

## 1. Deleting matrices

Put $\delta=\eta/10$, $\rho=1-\delta$. Choose a large constant
$M$ depending on $\eta$ and let
$$
                D=\lceil(5+2M)L\rceil,\qquad
                r_0=\lceil A D\rceil+\lceil\alpha h\rceil
$$
for a sufficiently large constant $A$ depending on $\eta$, taking
$\alpha=0$ if (2) is unnecessary. If $h\le r_0$, take all indices.
Otherwise start with all indices present. When $r$ are present write
$S_r$ for their sum and set
$$
       \beta_r=\frac{r-D}{h-D},\quad
       C_r=S_r-\rho\beta_r I,\quad X_r=C_r^{-1},
                    \quad Z_r=\beta_r X_r .
$$
Initially $C_h=\delta I$. The process stops at $r=r_0$, or earlier
if $\operatorname{tr} Z_r>ML$. A step while running uses
$$
    X'=(S_r-\rho\beta_{r-1}I)^{-1},\qquad
    u_i=\operatorname{tr}(X'B_i),\qquad
    q_i=(1-u_i)_+^2
$$
on each remaining matrix. Choose one with probability proportional
to $q_i$ and delete it. We allow an optional pinned index that may
never be chosen, omitting its rate from the sum.

Indeed $X'\preceq X_r$, and
$$
       \sum_{i\ {\rm present}}u_i
          =L+\rho\beta_{r-1}\operatorname{tr}X'
          \le (1+M)L .
$$
Thus even allowing one pin the sum of rates is between $r-D$ and
$r$. Each chosen matrix satisfies
$\|(X')^{1/2}B_i(X')^{1/2}\|\le u_i<1$, so the next $C_{r-1}$
is positive definite.

## 2. Directional second moments

For every fixed unit vector $v$, both $v^*Z_r v$ and its square
are nonnegative supermartingales as $r$ decreases, stopped as above.
This holds with or without a pin.

Put $x=v^*X'v$, $y=v^*(X')^2v$ and $z_i=v^*X'B_iX'v$. Under
deletion of an eligible $i$, the increment $w_i=v^*(X_{r-1}-X')v$
satisfies
$$
                  0\le w_i\le z_i/(1-u_i),
                  \qquad z_i\le u_i x
$$
by the geometric series in $(X')^{1/2}B_i(X')^{1/2}$. Consequently
$$
          q_i(2xw_i+w_i^2)
             \le 2(1-u_i)x z_i+z_i^2\le 2x z_i .
$$
Summing $z_i$ over all present indices gives $x+\rho\beta_{r-1} y$.
Writing $m=r-D$, the conditional second moment obeys
$$
 \begin{aligned}
 \mathbb E[(v^*X_{r-1}v)^2\mid\text{current state}]
    &\le (1+2/m)x^2 +2\rho\beta_{r-1}xy/m\\
    &\le \left(\frac m{m-1}\right)^2
                  (x+\rho y/(h-D))^2\\
    &\le \left(\frac{\beta_r}{\beta_{r-1}}\right)^2(v^*X_r v)^2 .
 \end{aligned}
$$
For the last inequality expand $X_r$ from $X'$ by the positive
geometric series at shift $\rho/(h-D)$. This proves the square
assertion. The first assertion follows by Cauchy–Schwarz.

In particular the probability of stopping because of excessive
trace is at most $1/(M\delta)$ by summing over an orthonormal basis
and evaluating the expectation at stopping. Also
$$
        \mathbb E\sup_r\operatorname{tr}(Z_r B_i)
                    \le 2\operatorname{tr}(B_i)/\delta .              \tag{3}
$$
Indeed the probability of $v^*Z_r v\ge t$ at any point is at most
$\min(1,1/(\delta^2 t^2))$ by the square bound stopped at first
crossing. Integrate in $t$ and sum in an eigenbasis of $B_i$.

## 3. Exponential clocks

Give index $i$ threshold $T_i=-\log U_i$. While present its clock
runs at the current rate $q_i$. Delete it when its integrated rate
first reaches $T_i$. Conditional on the process so far, the unused
thresholds are independent exponentials of mean one by memorylessness.
Thus the deletion sequence follows Section 1. The times are almost
surely finite until stopping because the total rate is positive.
Write $r(t)$ for the number present at time $t$ with the value
after a deletion used at its time.

Choose $A$ sufficiently large that $D/r_0\le\delta$. With probability
at least $1-\eta/5$, throughout the process through its stopping
time $t_0$,
$$
                       \beta_{r(t)}\ge(1-2\delta)e^{-t}.              \tag{4}
$$
Indeed every index with $U_i< e^{-t}$ is still present, since
each rate is at most one. With the claimed probability the number
with $U_i<x$ is at least $(1-\delta)hx$ for every
$x\ge r_0/h$. To see this check the geometric grid starting at
$r_0/h$ with ratio $1+\delta/4$, up to $1$, using threshold
$(1-\delta/2)hx$ on the grid. Chebyshev gives total failure
probability at most $C_\delta/r_0$, so increasing $A$ suffices.
Monotonicity gives the stated estimate between grid points.
For $x<r_0/h$ use $r(t)\ge r_0$. In both cases
$\beta_{r(t)}\ge(1-\delta)r(t)/h$, proving (4).

Put an index in $F_1$ if at some time while still present it has
accumulated a delay of at least $\delta$, that is
$$
                  \int_0^t(1-q_i(s))\,ds\ge\delta .
$$
We claim
$$
       \mathbb E\big[{\bf1}_{\text{(4) holds}}|F_1|\big]\le C_\eta L .
                                                                    \tag{5}
$$
Fix $i$ and run the pinned process, where $i$ is exempt from deletion,
with the same thresholds for all other indices. Compute its
hypothetical $q_i$ as before. Let $\tau$ be the first time through
stopping at which the pinned index reaches delay $\delta$, or
infinity if no such time occurs. In the unpinned process, until
deletion of $i$ the paths agree. Thus membership in $F_1$ on the
event (4) implies $\tau<\infty$, validity of (4) in the pinned
path through $\tau$, and $T_i\ge\tau-\delta$.
The first two conditions are independent of $T_i$.

On such a pinned path
$$
 \delta\le 2\int_0^\tau u_i(s)\,ds
          \le\frac{2e^\tau}{1-2\delta}
                    \sup_r\operatorname{tr}(Z_r B_i),
$$
since $X'\preceq X_r$ and (4) holds up to $\tau$. The conditional
probability of $T_i\ge\tau-\delta$ is $e^{\delta-\tau}$, bounded
by $C_\delta\sup_r\operatorname{tr}(Z_r B_i)$. Taking expectations
in the pinned process using (3), and using $\sum_i\operatorname{tr}B_i=L$, proves (5).

## 4. The simultaneous lower bounds

Choose $M$ and then $A$ so the early stop and clock error have
probabilities at most $\eta/5$ each. By (5) with probability
at least $1-\eta$ we have (4), stop at $r_0$, and have
$|F_1|\le C_\eta L$ after increasing the constant. Put $F=F_1$
together with the $r_0$ surviving indices, which obeys the required
size estimate after another enlargement. Positive definiteness
gives for (2)
$$
             S_{r_0}\succeq \rho\beta_{r_0}I
                         \succeq (1-\eta)\alpha I
$$
by the choice of $r_0$.

For $0<f\le1$ look at time $t=\delta-\log f$ or stopping,
whichever comes first. In the former case each still present index
outside $F_1$ has $T_i\ge t-\delta$, hence $U_i\le f$. In the latter
case all survivors are in $F$. Thus in both cases the left side
of (1) dominates
$$
             \rho(1-2\delta)e^{-\delta}f I\succeq (1-\eta)f I
$$
by (4) and the maintained barrier. This proves the lemma. $\square$
