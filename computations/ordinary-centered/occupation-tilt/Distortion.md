# An alternative test using the actual monomial weights

Use the notation of the occupation lemma in [Tilt.md](Tilt.md). Let $P^0$ be the classical monomial law at the prescribed means, and write $p_0=\max_\omega P^0_\omega$. The following test is useful when the product estimate loses information about the distribution among the even letters.

**Proposition.** If $b p_0\le1/(256s)$ then (T1) has a unique solution for every $h\in[0,1]$, continuous in $h$. With $D$ the difference between the largest and smallest of the logarithmic displacements of the $n+k$ letter parameters from their values at $h=0$, we have
$$
 D\le 145 b p_0,\qquad
 e^{-.6}\le P_\omega/P^0_\omega\le e^{.6},\qquad
 \max_\omega u_\omega<2 b p_0.
$$
The comparisons in (T2) and (T3) hold with the estimate $\max P_\omega\le A$ replaced by $\max P_\omega\le e^{.6}p_0$.

## Comparing two monomial laws

Let $P^0,P^1$ be two degree-$s$ monomial laws as in the lemma, both normalized to have first even parameter one. Suppose the first law has means as in §1 of the lemma and the second has first even mean at most $1.042$. Suppose the ratio of the two means at each even coordinate and the ratio of the two odds of presence at each odd coordinate belong to $[e^{-\delta},e^\delta]$. Let $\Delta$ be the vector of logarithmic changes of all the letter parameters, with largest entry $U$, smallest entry $L$ and difference $D=U-L$. We prove
$$
                  D\le36\delta\qquad\text{if }D\le.3.
 \tag{1}
$$
For $s=1$ the probabilities of the individual letters change by factors in $[e^{-\delta},e^\delta]$, also for odd letters by the odds bound. The log parameter changes then have range at most $2\delta$. We may suppose $D>0$ and $s\ge2$.

Use straight line interpolation of the logarithmic parameters, with parameter $t$ running from zero to one. For an alphabet $\mathcal B$ made of some of the letters, write $H_p^{\mathcal B}(t)$ for the total weight in degree $p$ and $\chi_p^{\mathcal B}$ for its logarithmic derivative with respect to $t$ whenever defined. Thus $\chi_p^{\mathcal B}$ is the expectation of the displacement paired with the occupation vector at degree $p$. Put $\psi_p^{\mathcal B}=\chi_p^{\mathcal B}-\chi_{p-1}^{\mathcal B}$ for $p\ge1$. This is a convex combination of the remaining displacements. Indeed the individual means are nondecreasing in total degree by the tail and odds formulas of the lemma, and their increments sum to one. Omit the alphabet superscript for the full set. Set
$$
 Z=\int_0^1\psi_s\,dt,\qquad
 F_+=U-Z,\quad F_-=Z-L,\quad
 d_+=U-\Delta_1,\quad d_-=\Delta_1-L .
$$
In particular $F_++F_-=D=d_++d_-$.

For an even coordinate $i$ the ratio of the probabilities of at least $j$ copies under $P^1$ and $P^0$ is
$$
 \exp\left(j\Delta_i-\sum_{l=0}^{j-1}\int_0^1\psi_{s-l}\,dt\right)
        \ \ge\ \exp\big(F_+-j(U-\Delta_i)\big)
 \qquad (1\le j\le s).
$$
Average this inequality with weights proportional to the original tails. The mean of $j$ in this average is at most one plus the original mean at $i$, since $\sum j a_j\le\mu_i+\mu_i^2$ for the tails $a_j$ by log concavity. Jensen's inequality and the prescribed bound on the ratio of means imply
$$
 F_+\le\delta+(1+\mu_i)(U-\Delta_i).
$$
For $i=1$ and also by reversing the roles of the two laws, this gives
$$
 F_\pm\le\delta+2.042 d_\pm .
 \tag{2}
$$
If the corresponding extremum is reached at an even letter, we have the stronger $F_\pm\le\delta$.

We next prove
$$
                    d_\pm F_\pm\le \tfrac{200}{49} D\delta .
 \tag{3}
$$
The even extremum case follows immediately. Suppose an odd letter $j$ has $\Delta_j=U$. Delete that letter to obtain $\mathcal B$, and let $v_p$ be its presence probability at degree $p$ in the full alphabet at time $t$. The logarithm of its odds is $\log y_j+\log H_{s-1}^{\mathcal B}-\log H_s^{\mathcal B}$, so
$$
 \int_0^1 (U-\psi_s^{\mathcal B})\,dt\le\delta .
$$
Conditioning on its presence at degrees $s$ and $s-1$ and subtracting yields
$$
 \psi_s=(1-v_s)\psi_s^{\mathcal B}+v_{s-1}\psi_{s-1}^{\mathcal B}
                    +(v_s-v_{s-1})U.
 \tag{4}
$$

Let $p$ and $q$ be the probabilities of at least one copy of the first even letter in $\mathcal B$ at degrees $s$ and $s-1$, so $q\le p$. We have $p\ge .245$. In fact deleting the odd letter can only increase this probability by log concavity. Its value in the full alphabet starts at least $1/3$ by the original first mean and changes by a factor at most $e^D$ in either direction, since its logarithmic derivative is $\Delta_1-\psi_s$.

Deleting also the first even letter gives $\mathcal C$. For $p<1$, conditioning on the presence of that even letter and removing one copy when present gives
$$
 \psi_s^{\mathcal B}
  =\frac{p-q}{1-q}\Delta_1
   +\frac{q(1-p)}{1-q}\psi_{s-1}^{\mathcal B}
   +(1-p)\psi_s^{\mathcal C}.
 \tag{5}
$$
Indeed $\chi_s^{\mathcal B}=p(\Delta_1+\chi_{s-1}^{\mathcal B})+(1-p)\chi_s^{\mathcal C}$, and the same identity in degree $s-1$ eliminates $\chi_{s-1}^{\mathcal C}$. If $p=1$ simply use $\psi_s^{\mathcal B}=\Delta_1$. The first two coefficients in (5) sum to $p$, hence
$$
 U-\psi_s^{\mathcal B}\ge p\min(d_+,U-\psi_{s-1}^{\mathcal B})
       \ge .245(d_+/D)(U-\psi_{s-1}^{\mathcal B}).
$$
The last expression is still at most $U-\psi_s^{\mathcal B}$ if we replace $\psi_{s-1}^{\mathcal B}$ by $\psi_s$, by (4). Integrating gives (3) for the upper extremum. The lower case follows by reversing the interpolation. The same lower bound on $p$ holds along the reversed path.

Combining (2) and (3) gives
$$
 D^2/2\le F_+^2+F_-^2
 \le \delta D+2.042\cdot \tfrac{400}{49} D\delta .
$$
This proves (1) since twice the final numerical coefficient is less than $36$.

## Applying the comparison to occupations

Put $c=b p_0$. Since $c<1$, existence, uniqueness and continuity in $h$ follow by the convex minimization of §5 in the lemma using the positive masses $b P^0_\omega$. The assumption implies $s\ge2$, as a degree-one law has a first even atom of mass at least $1/2$. Thus $c\le1/512$. The exceptional alphabet with $n=1$ and $s>k$ is excluded as well. In that case $s=k+1$ and the sum of all odd deficits is at most $.02$, so the atom containing every odd letter has mass at least $.98$.

Start at $h=0$ and work while $\max u_\omega\le2c$ and $D\le.6/s$. By the same comparison as (T4), the ratios of even means and of odd odds between $P$ and $P^0$ are bounded in both directions by
$$
 e^\delta=(1+2c)/(1-2c),\qquad\delta\le4.01 c .
$$
The first even mean under $P$ is at most $1.042$. Since $.6/s\le.3$, inequality (1) applies and gives
$$
 D\le36\delta\le145 c<.6/s .
$$
The change in unnormalized log weights has range at most $sD$ by homogeneity, so the normalized probabilities are within factors $e^{\pm sD}$. In particular $\max u_\omega\le(1+2c)b e^{.6}p_0<2c$. The two provisional inequalities are strict initially and remain strict, hence hold along the entire path. $\square$
