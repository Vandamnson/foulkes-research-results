# A lower bound by changing degrees near the cap

Local research draft for review. Use the notation of [Poisson](Poisson.md) and write $K$ for the **ordered** multiplicity of $\lambda$ in $(\operatorname{Sym}^a)^{\otimes b}$, equivalently the weight multiplicity at $(a^b)$ in $\mathbf S_\lambda\mathbb C^b$. Throughout $w/\log b\to\infty$. The mean number of violations on $b$ sites before imposing the caps is denoted by $\Lambda=bp$.

**Proposition.** There are absolute $C_0,C$ such that if
\[
             C_0\sqrt x\le G\le 4\sqrt{x\log b},\qquad \Lambda\ge1,
\]
then, for all sufficiently large $b$,
\[
                            K/D\ \ge\ e^{-C\Lambda}.               \tag{1}
\]
We localize changes among coordinates whose degrees are already near the cap. This is important when $\Lambda$ is a small fraction of $b$.

## 1. Freeing the last site

Put $M=\rho_1$, $u=\lceil(M-a)_+/r\rceil$, $A=a-u$, $g=A-\xi$. We have $u\le C F$, $G\gg F$ and $g/G\to1$. In particular $A\ge0$. Consider the degree vector $(A^r,a+ru)$, of the same total size $ab$. Its ordered multiplicity is at most $K$ by balancing along the two-coordinate strings.

As in [Window, Section 1](Window.md), dehomogenize at the first letter without taking permutation invariants. This works for unequal degrees with each site subject to its own cap. Use the differences with the last site as the $r$ variables for translation-invariant polynomials. The degree in difference variable $i$ equals the degree at site $i$ for $i\le r$. The degree at the last site is at most $M$ on the whole type $\rho$. Indeed after a change of basis it is a single coordinate degree on the Schur module, bounded by its largest part. Since $a+ru\ge M$ that cap is automatic. Thus for the weight vector $X=(X_i)_{i\le r}$ under dimension probability,
\[
                      K/D\ge\Pr(\max_i X_i\le A).                  \tag{2}
\]

## 2. The mass in an interval just below the cap

Let $y=\lfloor x/g\rfloor$, $q=\Pr(X_1>A)$. We have $y\to\infty$, $q=(1+o(1))p$ by (2) of [Marked](Marked.md) with $d=u$, and $rq\ge1/2$. There is an absolute $C_1$ such that
\[
                   \mathbb E(X_1-A)_+\le C_1 y q.                 \tag{3}
\]
For any sufficiently large fixed integer $L$, taking $C_0$ large enough in terms of $L$, the interval
\[
                   [A-(L+1)y,\ A-Ly]                              \tag{4}
\]
has probability at least $c e^{c' L}q$ for absolute positive $c,c'$. The probability of being at least $A-2(L+1)y$ is at most $C_L q$.

Here are precise justifications for the uniform estimates. Use $f_t,p_t$ of [Levels](Levels.md), with $t$ a centered lattice level. In $g/2\le t\le D_0\sqrt{x\log b}$, for a sufficiently large fixed $D_0$, its recurrence gives
\[
      e^{-C t/x}\le f_{t+1}/f_t\le e^{-c t/x},\qquad
                              f_t/2\le p_t\le 2 f_t .              \tag{5}
\]
In fact the two coefficients in the recurrence use factors $\beta_t=1+o(1)$, $t/x=o(1)$, and additive errors can be made smaller than $b^{-M_0}$ with $M_0$ arbitrarily large. The local lower bound of Levels is polynomial there, and $t/x\ge c/b$ by $x=O(b^2)$. This proves (5) with absolute constants. Take $D_0$ so large that the probability past the upper endpoint is at most $b^{-10}$ by [Chain, (2)](../balanced-flags/Chain.md), which also makes its contribution to (3) negligible since $X_i\le b^2$ and $q\ge1/(2r)$.

Summing the first $y$ terms above $g$, and using the geometric upper bound on all later terms, gives $q\asymp y f_g$ and (3). For this, $g+y\le 2g$ and $g y/x$ lies between $1/2$ and one. Taking $g^2\ge 5(L+1)x$ leaves all levels down to $g-2(L+1)y$ inside (5). Each downward step there gains a factor between $e^{c/y}$ and $e^{C/y}$ for $f_t$, after adjusting constants. This proves the two estimates at (4). In particular the constant $C_1$ is chosen before $L$.

## 3. Choosing a group of sites

Let $k=\#\{i:X_i>A\}$ and $E=\sum_i(X_i-A)_+$. For a large fixed constant $B$ independent of $L$, Markov's inequality gives
\[
                       k+E/y\le B r q
\]
with probability at least $9/10$. Let $N_0$ count coordinates at least $A-(L+1)y$ and $N_1$ those strictly greater than $A-Ly$. Each is a sum of negatively correlated indicators by (4) of [Transition](Transition.md), so its variance is at most its expectation. The upper level $A-Ly$ has a tail of at most a fixed fraction of the lower level's tail, uniformly in $L$. Indeed the tail above $A-Ly$ is at most $C y f_{g-Ly}$ by (5) and the interval (4) has mass at least $c y f_{g-Ly}$. Therefore $\mathbb E(N_0-N_1)\ge c\,\mathbb E N_0$ and
$\operatorname{Var}(N_0-N_1)\le4\mathbb E N_0$. By the exponential gain in (4) and $rq\ge1/2$, we can fix $L\ge4$ sufficiently large so that
\[
                    N_0-N_1\ge 10 B r q
\]
with probability at least $9/10$. Now choose $C_0$ sufficiently large for all these bounds. Finally the number of coordinates at least $A-2(L+1)y$ is at most $B_L r q$ with probability at least $9/10$ by Markov, increasing $B_L$. Call weights satisfying these three bounds good. They have total probability at least $7/10$.

If $k=0$ a weight is already capped. Otherwise select all $k$ high coordinates and an additional
\[
                          l=4\lceil k+E/y\rceil
\]
coordinates in (4), by a deterministic rule such as smallest index. This is possible since $l\le 8(k+E/y)$. Write $I$ for the resulting set, $s=|I|$. Its mean $d_I$ satisfies
\[
                   A-(L+1)y\le d_I\le A-y ,
\]
since $E\le l y/4$, $k\le l/4$ and $L\ge4$. The sum of the positive deviations from $d_I$ is at least $E+ky\ge s y/9$. The sum of absolute deviations is at most $C_L s y$ by the construction.

## 4. Balancing on the selected group

Partition the good weights into classes with fixed $I$ and fixed complement vector. The sum on $I$ is then fixed. All entries in the group can be replaced by **any** integers of that sum within $y/20$ of $d_I$, with nondecreasing weight multiplicity. In fact every input majorizes every such output. For the sorted input, its centered partial sums are concave with maximum at least $s y/9$ and both endpoints zero. Their values at $1\le i<s$ are at least $\min(i,s-i)y/9$ by the two chords through the maximum. This dominates the output partial sums. Integer majorization is generated by permutations and one-unit transfers from a larger to a smaller entry, under which weight multiplicities are nondecreasing by the two-coordinate strings. All outputs are nonnegative since $A-2(L+1)y\ge0$. They satisfy the cap and all selected entries are at least $A-2(L+1)y$.

There are at least $(c y)^{s-1}$ such outputs. Choose the first $s-1$ partial sums independently within $y/40$ of the corresponding multiples of $d_I$ and take differences. There are at most $(C_L' y)^{s-1}$ inputs in the class. Indeed their first $s-1$ entries have total absolute deviation at most $C_L s y$ from a nearest integer to $d_I$, increasing the constant if necessary. Count signs and weak compositions by stars and bars. Therefore the total input multiplicity in one class is at most $e^{C_L''s}$ times the total output multiplicity of that class, even by bounding each input by the smallest output multiplicity. Use the empty set with identity replacement when $k=0$.

Every output obtained has at most $B_L r q$ entries at least $A-2(L+1)y$ since no new such position was created. Its possible sets $I$ thus number at most $2^{B_L r q}$. Once $I$ is fixed the complement determines the class. Summing, the good probability is at most $e^{C r q}\Pr(\max_i X_i\le A)$ with an absolute constant since $L$ is fixed. Combining with (2), $rq\asymp\Lambda$ and $\Lambda\ge1$ proves (1).

