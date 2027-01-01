# Allowing a fixed power of the site count in the number of exceptional rows

This appendix supplies the exponents in [Density](Density.md) and [Mixed](Mixed.md).
No effective lower bound on $a$ is asserted.

**Proposition.** Both proposed comparisons hold unchanged under
$$
                n\le a^{10^{-12}}
$$
in place of $n=a^{o(1)}$. Here $n=h+g$ for Density and
$n=p+h+g$ for Mixed. In particular the latter, which includes
the former, gives for all sufficiently large $a$
$$
                           T\ge \exp(a^{.99999})\,S .
$$

## 1. Parameters and patterns

We check the proofs along arbitrary sequences with $S>0$. The zero case needs no estimate. Put
$$
     B=100(1+n+\log a),\quad \gamma=.0001,\quad R=a^\gamma,
                    \qquad \delta=a^{-\gamma/2}.
$$
Then eventually
$$
     r\le 2n,\quad b\le2a,\quad |\alpha|_{\rm Mixed}\le2na,\quad
        B\le a^{2\cdot10^{-12}},\quad B^{100}\le a^{10^{-8}} .
                                                                    \tag{1}
$$
The first three use the same area identities as before. In both
proofs $n\to\infty$ since bounded $n$ gives only finitely
many possibilities in the bounded degrees used by at least half
the source sites. This last argument is unchanged even if some
source atoms have unbounded degree.

In Density and in Mixed §3 with $L\le a^{.2}$, it suffices to use $d\ge 20$ eventually. Otherwise the at least $a-a^{.2}$ distinct ground atoms of
degree $d$ would number at most $(n+20)^{20}<a/2$.
This suffices for every removal and relocation in the tags.

In these two cases the number of source patterns using large
letters only and of ground degree is at least
$a-a^{.2}-na^{.9}\ge a/2$. Each construction with $Y_1$-exponent seven loses at most $n^7$
preimages. For each position in the cofactor blocks of Mixed §3
the removal of ten units and possible further transfer have at
most $B^{12}$ preimages. A radius-five ball of patterns has
at most $B^6$ elements by listing unit steps. Thus even after
requiring pairwise separation we have at least $a/(2 B^{18})$
choices on the scale of a greedy packing, exceeding the number
$(n+1)a^{.2}+na^{.1}$ needed. The bound also applies with a
different requested derivative axis at every step, since every
individual candidate set before packing has size at least
$a/(2 B^{12})$.

In Mixed §4 the two strip lengths obey $l,l'\le B^2 a^{.02}$,
so the strips fit and $D_0>3R$. At most
$na^{.9}+l+l'+2na/R+(n+20)^{20}=o(a)$ sites are unusable
for the large-letter tags there. Indeed $|x|<10$ implies
both degrees below ten. The same $n^7$ bound supplies all
tags. Over the two proofs we can always use
$$
          |b_0-a|\le B,\qquad t\le B^2 a^{.2},\qquad
          |D|\le B^3 a^{.2} R
$$
in the analytic estimate of Mixed §2. In Mixed §§4–6 replace
both $.2$'s in the last two estimates by $.1$.
In Density and Mixed §3 remove the factor $R$, since
$r\le2n$ and the tags have one-site total degree at most
$r+2$.

## 2. Constructing the probabilities

The logarithm of the pattern count, for patterns with positive
source marginal or patterns in the target calculations, is at
most $B^3$. Indeed each exponent is at most $3na+3R$.
For a change of total mass $Z$ on such a universe, entropy
changes by at most $O((1+Z)B^3)$ by the modulus used in the
two proofs. This estimate is reserved for the power-saving terms.

In Density §3 and its use in Mixed §3 the total discarded mass
is at most $B a^{.2}$. The total discarded letter weight is
at most $B^2a^{.2}$, since $d\le2n$ and the sum of positive
changes in the mixed use is at most $a^{.2}$.
Thus the scaling and discrepancy bounds may be taken as
$$
    |\xi-1|\le B^3a^{-.8},\qquad
    \sum_i|\Delta_i|\le B^6a^{.2},\qquad
         \max_i\frac{\Delta_i^-}{m_i}\le B^6a^{-.7}
$$
with zero ratios read as zero. The last estimate uses
$m_i\ge a^{.9}/2$ on large letters and only scaling for
negative discrepancies elsewhere. The forward transfer in the
chosen direction removes at least $1/(400n)$ of each center.
The errors from the other proportional transfers are $O(n^{-12})$
per center. All scaling and discrepancy errors in the entropy
bound cost $O(B^{10}a^{.2})$. The remaining proportional terms
cost $O(1+a n^{-11})$ as in Density, using the ground universe
of logarithmic size $O(n)$, regardless of the degrees of
discarded source atoms. These costs are $o(a/n^3)$.

For the larger case of Mixed §§4–6, the parameters in (7) and
the thinning estimate can be bounded by
$$
 \begin{gathered}
        a-N\le B^3 a/R,\qquad |\xi-1|\le B^4/R,\\
   \max_P u_P\le1+B^6\delta,\qquad
    |1-c_*|+|1-c_*\xi|\le B^6\delta .
 \end{gathered}
$$
Here $ph\le n^2$, so $(1-\delta)^{-ph}\le1+4n^2\delta$
eventually. The exact paired-thinning inequality (8) is uniform
in the degrees. The discarded and scaled entropy losses through
(15) in Mixed are at most $O(B^{10}a\delta)$, using
$\sum h_2(z)\le O(aB^3)$.

For the convolution, the ratio of the incidence strips to an
active part is at most $B^2a^{-.08}$, and the ratio of a tag
weight to the large part supporting it is at most
$B^3R a^{-.8}$. Both are $o(\delta)$. Since
$\xi(1-\delta)\le1-\delta/2$, inequality (10) there still
holds. We can take
$$
    C_*\ge\delta a^{.2}/8,\qquad
   \left|\sum A_j-C_*\right|\le B^5 R a^{.1}
$$
in Mixed (11), by the displayed bounds for $t,D,l'$.
In particular the error divided by $C_*$ is at most
$a^{-.09}$ eventually. The number of added pairs per site
is at most $1+4n<R-1$. For Mixed (12) we may take
$$
       \sum|\Delta_j|\le B^6 a\delta,\qquad
           \max\frac{\Delta_j^-}{M_j'}\le B^6\delta.
$$
Indeed $\sum A_j^-\le2\delta d n a$, and on coordinates
with $A_j>0$ the possible negative error divided by
$M_j'$ is at most $3R a^{-.09}$. The same bound holds
on the new letters from their capacities, or use their exact
individual error bound $B^5R a^{.1}$ divided by $N'$.
Thus the perturbations of center and neighboring probabilities
are bounded by $O(B^7\delta)=o(1/n)$ per unit center mass,
apart from the explicit proportional transfers. They fit inside
the margins in Mixed §6. The additional entropy losses cost
$O(B^{10}a\delta)$ for the power-saving terms and
$O(1+a n^{-12})$ by Mixed (16) for the other proportional
moves. All are $o(a/n^3)$ by (1).

## 3. Dimension costs in the integral

Use the common bounds in Mixed §2 for either calculation.
In the application of Density, take $U$ absent. In the small
case of Mixed treat $U$ as entirely small as specified there.
Then
$$
     \sum\lambda_i^*\le6an,\qquad
       \sum u_P\ge a/2,\qquad \sum u_PP_i\le3\lambda_i^*
$$
on active letters. Throughout Mixed (3) we can take
the denominator polynomial to be $B^{20}$. Indeed the center
covariance bound follows from the $1/(400n)$ or $1/(100n)$
forward move and the negligible errors just verified. The
forward mass in any direction is at least the center mass
times $n^{-14}$ times the relevant use fraction or row mean
with any positive error added. In Mixed divide incidence
counts by at most $3R$ for the conversion from degree,
and in both proofs the total fractions use divisors at most
$2a$. The bounds on $D$, together with
$w_P\ge p_P/2$ off the centers, give the stated denominator.

Here is an explicit check of the loss in the commutator argument.
Both matrix units and paired creation operators have norm at
most $10R$. Squaring their coefficient bounds costs at most
$200R^2$ times the sum of the two squared displacements.
Weight each by $u_P\lambda_i^*/a$ and sum over centers.
The first displacement costs at most $6nB^{20}Q$ since
$\lambda_i^*\le6an$. The neighbor costs at most $RB^{20}Q$
by injectivity for a fixed direction. The center-only choice at
$i=1$ in $V$ is also covered. Accounting for the normalization
$\sum u_P/a\ge1/2$ and at most $2n^2$ ordered pairs gives
a bound $B^{26} R^3 Q$ on the combined squared coefficient
errors with row weights.

If $|H_{11}|\le1/2$ an active $V$-part other than the first
of size at least $a/(3n)$ gives a lower bound $a/(12n)$
on these errors. The maximum possible phase distance squared
is at most $24an$. Otherwise the column-one off-diagonal
bound controls both its row and its column with weight
$\nu_1\ge a/2$. In particular $1-|H_{11}|^2$ is bounded
by $8B^{26}R^3Q/a$. Dividing by $|H_{11}|$, replacing its
modulus by one and using $\sum\lambda_i^*\le6an$ bounds the
distance squared from $(z^{-1}I,zI)$ on active columns
by $B^{32}R^3Q$, with $z=H_{11}/|H_{11}|$.
Weighted telescoping over at most $10R$ letters with
$\sum u_PP_i\le3\lambda_i^*$, followed by
$\sum u_P q_P^2\le B^{20}Q$, gives
$a|z^r-1|^2\le B^{35}R^4 Q$.
Thus $B^{40}R^4Q$ suffices in Mixed (5), including the
replacement by the nearest $r$-th root of unity.

Outside the region of squared distance at most $a^{.01}$
the absolute bound in the integral is consequently
$$
              \exp(-a^{.01}/(2B^{40}R^4))\le\exp(-a^{.009}).
$$
Inside, $s\le a^{-.045}$ and the individual large columns
still have error at most $a^{-.445}$. The estimates
$$
     O((Ra^{-.445})^5)=O(a^{-2}),\qquad
      O(R\sqrt n a^{-.445})=o(a^{-.4})
$$
suffice for all tag blocks, since $t\le B^2 a^{.2}$.
The phase errors from the weighted logarithm expansion
and the exceptional letters together are at most
$$
               O(R^2 a^{-.045+.01} + B^3R a^{.2-.445})=o(1).
$$
The small-block dimension factors and ball-volume costs combined
are $\exp(O(n^2\log a))\le\exp(a^{.001})$, negligible relative
to the preceding tail. In the ball of radius $a^{-2}$
the full logarithm estimate still gives $o(1)$, since
$\sum\lambda_i^*\le6an$.

Lastly the information lower-tail argument can use a common
cutoff $\exp(-B^5)$, with the number of entries at most
$\exp(B^3)$. Its sum of second moments is then $O(a B^{10})$
by the argument of Density §4. The two exponents in the
exponential estimate at $s=a^{-.25}$ are
$-a^{.55}$ and $O(a^{.5}B^{10})$, so the discarded mass
is at most $\exp(-a^{.5})$ eventually. This verifies (4)
of Mixed, with loss $2a^{.8}$ in the logarithm, also in
the one-alphabet case. Both entropy gains before the small
perturbations are at least a constant times $a/n$. After losses of $o(a/n^3)$ and $2a^{.8}$ this still gives a gain bounded below by an absolute positive constant times $a/n$. This proves both claimed comparisons and the displayed numerical simplification. $\square$
