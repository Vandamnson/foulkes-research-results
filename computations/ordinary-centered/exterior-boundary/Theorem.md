# Distinct monomials near their minimum total price

Research draft for independent review, 15 December 2026. All characters are in characteristic zero.

## 1. Result

Let $b=a+q$. Fix integers $q\ge1$, $d\ge1$, an odd positive $c$ and partitions $\sigma,\beta$ of bounded size, possibly empty, with $\beta_1\le c$. Let
\[
 \lambda=(\lambda_1,c+\mu_1,\ldots,c+\mu_d,
             c+\sigma_1,\ldots,c+\sigma_j,c^{a-1-d-j-l},
                         c-\beta_l,\ldots,c-\beta_1)\vdash ab .
\]
Here $j=\ell(\sigma)$, $l=\ell(\beta)$, and $\mu$ is a varying partition. Put
\[
               S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
\]

**Theorem for review.** Along any sequence with $a\to\infty$,
\[
              \liminf\mu_d/a>0,\qquad \mu_1=o(a^2),                \tag{1}
\]
one has $S\le T$ eventually. There is no bound on the ratios of successive growing parts. The proof gives no explicit threshold.

Use $R_i=\max(1,\mu_i/a)$, $R=R_1$. The main assertion proved here is for
\[
                              \prod_i R_i\asymp a .                 \tag{2}
\]
At product $o(a)$, distinctness already gives source vanishing. Indeed in the [odd mixed identity](../mixed-center/Mixed.md) dehomogenize the leading positive letter as in [Cap](../odd-cap/Cap.md). A nonzero source needs a selection of $a$ distinct monomials with nonnegative coordinate sums at most $(\mu,\sigma,\beta)$. This follows by picking a weight from a contributing Schur summand before cancellation of signed polynomial factors, using all positive letters below the leading one in one alphabet. At most $|\sigma|+|\beta|$ sites involve the last two lists. At least half of the others must lie in a box with sides $4dR_i$, by the bounds on their sums, which is impossible. At product divided by $a$ tending to infinity, use [the large product estimate](../small-base-rate/Comparison.md) with its $k=1$ and $B\asymp\prod_i R_i$. This last reduction uses the earlier local drafts. Passing to subsequences gives the stated theorem from these three regimes.

In particular, for fixed $q,c,d,\sigma,\beta$ and fixed $\delta>0$ the condition $\mu_d\ge\delta a$ suffices for all sufficiently large $a$ **without** the restriction on $\mu_1$. For a sequence with $\mu_1/a^2$ bounded away from zero apply [the two large rows result](../two-fractions/Theorem.md).

## 2. Two alternatives under (1) and (2)

Set
\[
    \gamma=(c^q,\beta),\quad f=a-c,\quad
    n=b-|\sigma|-|\gamma|=a-(c-1)q-|\sigma|-|\beta| .
\]
In particular $n=a+O(1)$, $R\to\infty$ and $a/R\to\infty$. Apply the distinct-pair condition [Cap, (1)](../odd-cap/Cap.md) with the given $c$ and positive partition $(\mu,\sigma)$. If it is infeasible the finite argument already proves $S\le T$.

Suppose it is feasible. For all large $a$ the greedy horizontal strip has size $f+1$ and uses only the first $d$ rows, since $\mu_1-\sigma_1\ge f+1$ with absent parts zero. At most $|\sigma|+|\gamma|$ of the other $b-1$ sites can use a letter outside the first $d$. Thus for **every** $p_i>0$,
\[
              p\cdot\mu-\Omega_{n-1}(p)\ \ge\ (f+1)\min_i p_i,      \tag{3}
\]
where $\Omega_m$ sums the cheapest $m$ distinct nonnegative lattice vectors including zero. We use this weaker requirement only. When $p_i\asymp1/R_i$ the cost of the $n$th point is bounded, by a box of sides $C R_i$ and (2). Hence the left side with $\Omega_n$ in place of $\Omega_{n-1}$ is bounded below by a positive constant times $a/R$. This lower bound diverges even when $R$ is almost linear.

In the feasible alternative we will prove eventual $T>0$ and $S/T\to0$. The finite alternative can include equal positive multiplicities. In particular the ratio conclusion is not asserted in both alternatives.

## 3. The calculation

Use the variables $X=(X_1,\ldots,X_d)$ on $\mu$. Let
\[
 E_F=\sum_{i=0}^F h_i(X),\qquad
 P_F(z,X)=\prod_{u\in\mathbb N^d,\ |u|\le F}(1+zX^u),\qquad
 D(X)=\prod_i(1-X_i)\prod_{i<j}(1-X_j/X_i).
\]
Here $\mathbb N$ includes zero. On the two sides use $(n_0,F,\eta)=(b,f,\gamma)$ or $(a,f+q,\beta)$. Write $v=|\sigma|+|\eta|$, $n_*=n_0-v$. Keep the letters $Z$ of $\sigma$ separate from $X$, and let $Y$ be the deficit letters.

By the mixed identity and the first-letter specialization, the exact coefficient is the sum over $0\le r\le v$ of
\[
     [z^{n_*+r}X^\mu]\,P_F(z,X)D(X)\,B_{F,\eta,r}(X).               \tag{4}
\]
The Laurent polynomial $B_{F,\eta,r}$ is the $[s_\sigma(Z)s_\eta(Y)]$ coefficient in
\[
 \begin{split}
 \prod_i(1-Z_i)\prod_j(1-Y_j)
 \prod_{i,j}(1-Z_iY_j)\prod_{i,j}(1-X_iY_j)\prod_{i,j}(1-Z_j/X_i)\\
 {}\times\bigwedge^{v-r}
 \left(\bigoplus_{i+j>0} E_{F-i+j}\otimes
                            \operatorname{Sym}^i Z\otimes\operatorname{Sym}^jY\right).
 \end{split}                                                       \tag{5}
\]
Set $E_k=0$ at negative $k$. The index $v-r$ counts sites using any $Z$ or $Y$. In particular at $r=0$ all these sites use one letter each, with the prefactors constant. Exterior Cauchy gives
\[
 B_{F,\eta,0}=s_{\sigma'}[E_{F-1}]\,s_{\eta'}[E_{F+1}].             \tag{6}
\]
Every $B$ is symmetric in $X$. At radii $x_i=e^{-w_i}$ with $0<w_1\le\cdots\le w_d$ put $G=\prod(1-x_i)^{-1}$. At any angles,
\[
                   |B_{F,\eta,r}(X)|\le C G^{v-r}e^{r w_d}.       \tag{7}
\]
Indeed each marked site contributes at most $G$ after fixing its $Z,Y$ powers. There are boundedly many choices of those powers and finite Weyl extractions in $Z,Y$. At most $r$ factors $Z_j/X_i$ can occur, since each uses one of the $r$ degrees left after paying one per marked site.

## 4. Comparison

[The tilt](Tilt.md) at $(n,\mu)$ for the capped product $P_f$ gives parameters $\tau,w$ with $z=e^\tau$, $X_i=e^{-w_i}$. Let $L=\max(1,|\tau|,\max_i R_i w_i)$. After passage to subsequences $L$ is bounded or $\tau\asymp L\to\infty$, with $\tau-w_d\gtrsim L$ in the latter case. We have $w_i\asymp L/R_i$ and $L=O(\sqrt R)$. We allow the averaging of nearby $w_i$ in [Extraction](Extraction.md), writing $\bar w$ and evaluating $G$ there. Then $G\gtrsim R/L\to\infty$. Put $D_\eta=f^\eta/|\eta|!$ where $f^\eta$ counts standard tableaux, $D_\varnothing=1$.

By [the coefficient estimate](Extraction.md), on the target the term $r=0$ has asymptotic
\[
                   (1+o(1))\, K G^{|\sigma|+|\gamma|}D_\sigma D_\gamma,
                                                                    \tag{8}
\]
with $K>0$. We compare every other term with this using the same tilt.

* If $L\le\log^2 a$, the bound for (4) is $O(K e^{-(n_*+r-n)\tau} G^{v-r}e^{r\bar w_d})$. The target terms with $r>0$ are smaller than (8) by $O(1/G)$, since $\tau-\bar w_d$ is bounded below. The source $r=0$ has the analogue of (8) times $e^{-(c-1)q\tau}$ with $\beta$ replacing $\gamma$, since $n_*-n=(c-1)q$. Terms with $r>0$ are again smaller by $O(1/G)$ relative to its own leading term. Thus
\[
                 \frac{T}{S}\sim e^{(c-1)q\tau}G^{cq}
                                            \frac{D_\gamma}{D_\beta}. \tag{9}
\]
* If $L>\log^2 a$, an absolute bound allows a further factor $a^C$ in the preceding upper estimate. Every $r>0$ gains a factor at most $e^{-\kappa L}$, beating this loss. The same is true for the source $r=0$ if $c>1$. For $c=1$ the two leading terms have the same unmarked site count, so the leading estimate still applies to both and (9) holds.

This gives the claimed comparison in the feasible alternative. The estimates use [a local integral on the shell of occupied modes](Phases.md), including the case in which projecting that shell to the count coordinate alone has very small conditional variance. The proof does not require a local limit for such a one-dimensional conditioning.

The result leaves open sequences with intermediate positive differences tending to infinity but $o(a)$, or unbounded deficit weight. It does not give the unrestricted ordinary conjecture.
