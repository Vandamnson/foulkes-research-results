# Projections along a chain of groups

This lemma supplies the joint injectivity used in [the orbit comparison](Orbits.md). We work over $\mathbb C$. Throughout this appendix $F$ denotes a set of indices. It is unrelated to the degree cutoff in the main paper.

Let $a,T,K,L,Q,d$ be positive integers with
$$
 a\to\infty,\quad Q\asymp a,\quad T=o(a),\quad a\lesssim K=O(aT),
 \quad L^2(1+\log a)=o(T),\quad 4T\le\sqrt K,\quad 4T\le d=O(T).
 \tag{1}
$$
Fix $\delta=10^{-3}$, $\epsilon=1/10$ and set
$$
 \alpha=\frac{\delta T}{100\sqrt K},\qquad t=d-2T .
$$
Use geometric levels $f_1,\ldots,f_J=1-\epsilon$ of ratio $1+\epsilon$
with $f_1\in(\alpha/(1+\epsilon),\alpha]$, and put $f_0=0$, $f_{J+1}=1$.
Thus $J=O(\log a)$. Set $\gamma_s=\max(\alpha,f_s)$ for $0\le s\le J$.

Let $I\subseteq\{0,\ldots,K\}$ have at most $2\sqrt K$ members, at least
$\lfloor T/4\rfloor$ of them below $T$. Write $Z=\bigoplus_{i\in I}Z_i$.
Suppose $Q\le q$, $\omega_1\le q$, and at most $L$ rows of $\omega$ are
longer than $q-Q$. Give every $i\ge d$ in $I$ a nonnegative integer weight
$w_i$, of sum $W\le K^2$. All other weights are zero.

Our aim is to set aside a small group $F\subseteq I$, then treat the
other summands in batches. Availability of a growing horizontal strip
at each step, even for an initial very small batch, is the point of
the argument.

## 1. The possible assignments

The first group $F$ can be any set of size at most $\delta T$.
Its members are treated separately. All choices below are made for
the whole set $\{0,\ldots,K\}\setminus F$, including unused indices.
The possible assignments after fixing $F$ will come from a list
of size polynomial in $K$. Call
$$
          B=[T,d)\setminus F,\qquad n_B=|B|,\qquad n_B-t\ge(1-\delta)T .
$$
Here and below intervals of indices have integer endpoints and contain
only integers. We assign each index outside $F$ a batch and a position
as follows.

* Below $T$ use position $i$ itself. Independently for each such
  index assign it to batches $1,\ldots,J$ with cumulative probabilities
  $f_s$, leaving it in a terminal group with probability $\epsilon$.
* For $B$, also use position $i$ itself. Order $B$ uniformly at random.
  Its first $J$ batches have respective sizes
  $\lceil n_B(f_s-f_{s-1})\rceil$, with the rest in batch $J+1$.
  This is possible as $J=O(\log a)=o(T)$. The final size is
  at least $\epsilon n_B-J\ge\lceil\epsilon t\rceil$.
* For $i\ge d$ write $i=d+t g+v$ with $0\le v<t$. For each $g$
  choose independently a uniform permutation $\pi_g$ of
  $\{0,\ldots,t-1\}$ and an independent uniform $u_g\in[0,1)$.
  Give this index batch $s$ when
  $$
                f_{s-1}\le(\pi_g(v)+u_g)/t<f_s .
  $$
  In a block $g$ and batch $s$, use the positions of batch $s$ in
  $B$ in order of the random permutation of $B$, assigning the
  indices in order of $\pi_g(v)$. Include even the absent indices
  in that assignment, including those in $F$ or beyond $K$ in the last
  block, then ignore them. At most $\lceil t(f_s-f_{s-1})\rceil$ positions
  are required. Thus all these assignments exist. In particular
  the pair consisting of the position and the color $1+g$ recovers
  $i$. For $i<d$ outside $F$ the color is zero.

For $s\le J$, the indicators of belonging to the first $s$ batches
have mean $f_s$ except on $B$, where their mean $u_s$ is at least $f_s$.
They are independent between distinct blocks in this description.
Within $B$ or a single block of size $t$ the distinct indicators have
nonpositive covariance, of absolute value at most their common mean
divided by the block size minus one. Indeed the number chosen in
each such block is either fixed or is one of the two integers bracketing
its mean. Its variance is no larger than the binomial variance with the
same mean, since among integer laws with fixed mean the adjacent
integers minimize variance. Exchangeability now gives both bounds.

## 2. The chain assertion

Given one of these assignments, let $U_s$ be the sum of the $Z_i$
remaining after discarding $F$ and the first $s$ batches, for
$0\le s\le J$. For $s=0$ only $F$ has been discarded. The isotypic
projections to types $\mu_s$ for these nested general linear groups
commute. For instance each larger group's isotypic projector commutes
with the action of the smaller group.

**Lemma.** Consider only assignments satisfying
$$
  \begin{gathered}
     \#\{\text{terminal indices in }I\}\ge T/100,\\
     \sum_{\substack{i\notin F\\\text{batch}\le s}} w_i
                          \le (1+\epsilon) f_s W\qquad(1\le s\le J+1).
  \end{gathered}                                                       \tag{2}
$$
Over all allowed $F$ and all these assignments the projections
of $S_\omega Z$ to the simultaneous types
$$
                 (\mu_s)_1\le q-(1-\epsilon)\gamma_s Q\quad(0\le s\le J)       \tag{3}
$$
are jointly injective. This holds also on the subspace for any
fixed character of a product of permutation groups acting on the
individual $Z_i$.

**Simultaneous bounds for the weights.** The expected terminal count
in $I$ for each fixed $F$ is at least $\epsilon(\lfloor T/4\rfloor-\delta T)$,
and its variance is at most $T$. Thus the first condition of (2) fails
with probability $o(1)$.

Before reducing the distribution, for each block $g$ the grid points
$(\pi_g(v)+u_g)/t$ have a law invariant under any common translation
modulo 1. This uses the uniform permutation and phase. The same
translation on all blocks preserves the joint law. For any fixed
configuration of those points, the mass measure $\mu$ with weights
$w_i$ on indices outside $F$ has total at most $W$. If $W=0$ there
is nothing to prove. Otherwise the set of starting points $x$
satisfying
$$
          \mu([x,x+y))\le(1+\epsilon)Wy\qquad(0\le y\le1)
$$
has measure at least $\epsilon/(1+\epsilon)$ on the unit circle.

Indeed lift periodically, normalize by $W$, and let
$H(x)=\mu([0,x))/W-(1+\epsilon)x$, with the evident continuation to
negative $x$. Then $H(x+1)=H(x)-b_0$ with $b_0\ge\epsilon$. The running
future supremum $G(x)=\sup_{y\ge x} H(y)$ decreases by $b_0$ over each
unit interval. Off the finitely many point masses it is constant where
$H$ falls below the future maximum, and otherwise has slope
$-(1+\epsilon)$. It is continuous at the point masses because all
jumps of $H$ are upward. Thus $G=H$ on a set of measure at least
$b_0/(1+\epsilon)$. At such starts away from the mass points the
desired inequalities hold. Averaging over translations proves that
the probability of satisfying all upper cost bounds is at least
$\epsilon/(1+\epsilon)$.
In particular the probability of (2) is at least $1/11-o(1)$.

**Short lists of assignments.** The lemma holds using just the following
fixed lists, which will keep the cost of recording the choices polynomial.
For each $F$ replace the full random law by an empirical distribution
on at most $K^{30}$ complete assignments. We can preserve all first
and second moments in Section 1 to additive error at most $K^{-10}$
and also preserve to the same accuracy the probability of simultaneous
bounds (2) for every possible set $I$ and for every nonnegative integer vector $(w_i)$
of sum at most $K^2$. Indeed independent sampling and the elementary
bounded-variable concentration inequality give error probability at
most $2\exp(-2K^{10})$ for each requirement. The number of requirements
is at most $2^{K+1}(K^2+1)^{K+1}$ plus polynomially many, so the union bound
suffices. A direct proof of this concentration estimate for indicators
uses $\log\mathbb E\exp(t(X-\mathbb E X))\le t^2/8$, by integrating
the variance under exponential tilting twice. Each tilted variance
is at most $1/4$.
Each list may depend on the parameters and $F$, and is fixed independently
of $I$, the $Z_i$, and the weights. We prove joint injectivity for
these lists below.

## 3. Passing to the high part of the diagram

Set $\zeta_j=\min(\omega_j,q-Q)$ and $\chi=\omega-\zeta$. Use the
Cartan inclusion $S_\omega Z\subset S_\chi Z\otimes S_\zeta Z$.
On each $U_s$ every type in the second factor has first row at most
$q-Q$. Thus for (3) it suffices to obtain a nonzero joint projection
in the first factor with first rows at most $(1-(1-\epsilon)\gamma_s)Q$.
Indeed for each $s$ the image of that good first-factor projection
lies in the good space for the diagonal action by the
Littlewood--Richardson rule. The intersection of the former good
spaces lies in the intersection of the latter. If the original
vector has nonzero projection to the smaller intersection, it has
nonzero projection to the larger one. We use the invariant unitary
inner products throughout. The diagonal projectors preserve the
Cartan summand.

Put $n=|\chi|\le LQ$. Realize $S_\chi Z$ as the auxiliary highest
space of type $\chi$ in $\operatorname{Sym}^n(A\otimes Z)$ where
$A=\mathbb C^L$. Embed in $(A\otimes Z)^{\otimes n}$. For a
nonzero vector under consideration choose a nonzero component for
one ordered assignment of its $n$ slots to classes $i$, using the
$Z$ factors. Normalize this component to a unit vector $v$. It has
total type $\chi$ on the $A$ slots. The second Cartan factor is
a spectator at this step. Let $n_i$ be the number of slots assigned
to $i$. These counts have no prescribed relation to $\dim Z_i$.

For any direct sum $U$ of the classes, the auxiliary general linear
action on precisely the $A$ slots paired with $U$ has the same
isotypic projectors on the symmetric power as the action of
$\mathrm{GL}(U)$. Indeed split $Z=U\oplus U^\perp$ and apply Cauchy's
decomposition to $\operatorname{Sym}^j(A\otimes U)$ in each degree.
On the full tensor power the auxiliary action is defined by acting
on $A\otimes U$ and fixing $A\otimes U^\perp$ at every slot.
It commutes with projection to any ordered assignment of the $Z$
slots to classes. This proves that a nonzero joint projection of
$v$ to good auxiliary types at the nested slot sets suffices.
No claim that a fixed ordered assignment itself respects
$\mathrm{GL}(U)$ is being made.

## 4. Sampling slots and bounding the Casimir

Choose $F$ at random by independently including each $i\in I$ with
probability
$$
     p_i=\min(1,\alpha+10^6(J+1)L n_i/Q).
$$
Its expected size is at most $\delta T/50+10^6(J+1)L^2$.
Consequently $\Pr(|F|>\delta T)<1/20$ eventually. For each admissible
$F$ sample one assignment from the full distribution of Section 1.
For an inadmissible $F$ use independent dummy uniforms for assignment
to the first $s$ batches with cumulative probabilities $f_s$.
Those outcomes will be discarded.

Fix $s$ from $0$ through $J$, and write $f=f_s$, $\gamma=\gamma_s$.
Temporarily mark the classes removed through stage $s$, including $F$.
Among the marked members of $B$ outside $F$ independently thin the
batch marks by probability $f/u_s$ of keeping them when $s>0$ and
$F$ is admissible. This only reduces the set. At $s=0$ mark only $F$.
Now for every class, conditional on $F$ it is marked if in $F$,
and otherwise has marking probability $f$. Let $Y_i$ be the resulting
indicator, with unconditional mean
$$
                     p_i'=p_i+(1-p_i)f\ge\gamma .
$$
For $i\ne j$ the covariance is the expectation of the conditional
covariance, since the individual initial selections into $F$ were
independent. The only nonzero conditional covariances arise within
$B$ or a common block $g$ in Section 1. They are bounded in absolute
value by $f/(n_B-1)$ and $f/(t-1)$ respectively after thinning, and
are zero if either member is in $F$.

For every $i$ with $Y_i=1$, put its individual slots independently
in $D$ with probability $\gamma/p_i'$. Use none of the other slots.
This subset of removed slots is used only to test stage $s$ and
need not be nested in the corresponding subsets for other tests.
Write $R$ for the complementary slots. Let $E_{uv}(J')$ act by the
sum of matrix units on the $A$ factors at slots $J'$. Set
$$
  \mathcal E_s=\sum_{u,v'=1}^{L}
       \|(E_{uv'}(R)-(1-\gamma)E_{uv'}(\mathrm{all}))v\|^2 .
$$
The Casimir $\sum_{u,v'}E_{uv'}(J')^* E_{uv'}(J')$ on type $\tau$
has eigenvalue $c_\tau=\sum_i\tau_i(\tau_i+L+1-2i)$, as follows by
commuting raising operators to the right on a highest vector.
In particular its value on one slot is $L$ and on $n_i$ slots it is
at most $M_i=(n_i+L)n_i$.

The independent slot variances after conditioning on the $Y_i$ cost
at most $\gamma Ln$ in expectation. For the conditional mean, the
diagonal terms in the variance cost at most
$\gamma^2\sum_{p_i<1} M_i/p_i'$. For the off-diagonal terms
condition on $F$. In a block of size $b$ the bound on covariances
costs at most
$$
   \frac{\gamma^2 f}{b-1}
        \sum_{i\ne j}\frac{\sqrt{M_i M_j}}{p_i'p_j'}
       \ \le\ \gamma^2 f\sum_i M_i/(p_i')^2
       \ \le\ \gamma^2\sum_i M_i/p_i' .
$$
Here one sums only over members outside $F$ within this block,
by Cauchy--Schwarz on the matrix-unit vectors and $2xy\le x^2+y^2$.
Classes with $p_i=1$ never occur. Thus
$$
   \mathbb E\mathcal E_s
        \le 3\gamma L^2Q+\frac{2\gamma^2 Q^2}{10^6(J+1)} .          \tag{4}
$$

For fixed $D$ decompose the slots in $R,D$ into auxiliary types
$\sigma,\rho$ within total type $\chi$. On this branch the operator
of the squared discrepancy acts by
$$
                 \gamma c_\sigma+(1-\gamma)c_\rho
                                   -\gamma(1-\gamma)c_\chi .
$$
The three Casimirs commute and the formula follows by expansion.
It is at least $\|\sigma-(1-\gamma)\chi\|^2$. Indeed
$\chi-\sigma$ is a weight of $S_\rho A$ since a highest vector of
type $\chi$ in $S_\sigma A\otimes S_\rho A$ has nonzero projection
to the top line of the first factor. A term of maximal first-factor
weight must be killed there by all raising operators. This gives
$\|\rho\|^2\ge\|\chi-\sigma\|^2$ by dominance. The linear terms of
the Casimirs have nonnegative total contribution since the decreasing
weight $(L+1-2i)_i$ pairs nonnegatively with each partition, and
$\chi$ is dominated by $\sigma+\rho$.

Every branch with $\sigma_1>(1-(1-\epsilon)\gamma)Q$ therefore costs at least
$\epsilon^2\gamma^2Q^2$. The slots remaining in the actual stage are a subset
of $R$. By tensor branching their type is a subdiagram of $\sigma$,
and the two isotypic projections commute. The squared norm of the
actual bad projection at stage $s$ is consequently at most
$\mathcal E_s/(\epsilon^2\gamma^2 Q^2)$.

Now pass to the short lists using **the same** conditional thinning
probabilities. The change in $\mathbb E\mathcal E_s$ is
$O(K^{-10}Ln^2)$ because this squared norm expands using only one-
and two-slot moments. Conditional on a fixed $F$, these use only
the first and second moments of the batch indicators, with thinning
factors bounded by one. Each inner product between two vectors of
single-slot matrix units has absolute value at most $L$. For $n=0$
the discrepancy is identically zero. Since $n\le LQ$, $L\le\sqrt T$
and $Q=O(K)$, these errors are negligible even after summing the
normalized bounds over all stages.

Consequently the sum of the expected squared norms of the actual
bad projections is at most
$$
   \frac{3(J+1)L^2}{\epsilon^2\alpha Q}+\frac{2}{10^6\epsilon^2}+o(1)
                          =0.0002+o(1)
$$
by (1) and $\alpha Q/T\asymp a/\sqrt K\to\infty$. The actual nested
slot projections commute. Outside the joint good space the squared
norm is at most the sum of those on the bad spaces. The probability
of an admissible $F$ and an assignment satisfying (2) exceeds $1/20$
eventually. If every such outcome had zero good projection, the
expected sum of the bad squared norms would be at least $1/20$.
This contradiction proves the lemma. $\square$
