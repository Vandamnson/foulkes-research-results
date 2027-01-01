# Selecting concentrated donor sites by differentiation

Use [the source hypotheses](../sparse-excess-channel/Proof.md#1-statement) (1) and (2), with no occupation cap. Allow an existing ordered set. Use factorial inner products, signed degree $d=c-b$,
and $\varepsilon=(-1)^c$.

Take integers $1\le k\le a^{.17}$, $L\ge a^{.39}$,
$a^{.54}\le kL\le a^{.61}$, and $T\ge L a^{.03}$, where $T$ in this supplement denotes an occupation threshold.
Suppose on each unit vector of a source subspace $F_0$
the squared norm in monomials having $\ge k$ sites with
$y$-exponents at least $T$ is at least $a^{-101}$.
For instance take $k=\lfloor a^{.17}\rfloor$,
$L\sim a^{.40}$, $T=a^{.437}$.

Then for large $a$, there exist $.001k\le q\le k$
and an exactly harmonic, full row highest space of dimension
at least $\exp(-a^{.51})\dim F_0$ of signed degree
$d+L$ on $q$ ordered donors and $d$ elsewhere, still
of character $\varepsilon$ outside the original ordered sites and these donors.
Its row types are $(\omega,\nu')$ with
$$
 \nu'\subseteq\nu,\qquad |\nu|-|\nu'|=qL,\qquad
 \nu'_{<j}=\nu_{<j},\qquad \nu'_j\le\nu_j-(1-a^{-.005})qL.
$$
The difference $\nu_{>j}/\nu'_{>j}$ is a horizontal strip.

## Weighted family

Set $T'=\lfloor Ta^{-.005}\rfloor$,
$T''=\lfloor Ta^{-.01}\rfloor$, and
$$
   U_D=\prod_{p\in D}
        \frac{\partial_{y_p}^L}{\sqrt{L!\binom{T'}L}},\qquad
   Q(f)=\sum_{D\subseteq [a],\,|D|\le k}\|U_D f\|^2.
$$
Here $y_p$ is the selected letter at site $p$.
On monomials of $y$-exponents $t_p$ the positive square
of $U_D$ has eigenvalue $\prod_{p\in D}(\binom{t_p}L/\binom{T'}L)$.
Thus $Q(f)\ge a^{.004 kL}\|f\|^2$ on $F_0$, since on a
qualifying monomial some choice of $D$ contributes at least
$a^{.005 kL}$.  Sets of size below $.001k$ together cost
at most $a^{.002 kL}\|f\|^2$, by $t_p\le a^{1+o(1)}$
and the $a^{O(k)}$ choices.

The derivatives commute with all contraction and highest
equations except
$$
 E_{y,W_l}U_D f
   =-\sum_{p\in D}\frac{L\partial_{y_p}^{L-1}\partial_{W_{l,p}}}
                  {\sqrt{L!\binom{T'}L}}U_{D\setminus\{p\}} f .
$$
For $t_p\ge T''$, the derivative of order $L-1$ has
norm ratio to order $L$ equal to
$1/\sqrt{t_p-L+1}\le 2/\sqrt{T''}$.
For $t_p<T''$, the squared $y$-derivative coefficient
including the multiplier is
$$
           L\binom{t_p}{L-1}/\binom{T'}L\le a^{-.004 L}.
$$
Here we compare to $U_{D\setminus\{p\}}f$, also in our
family.  This includes the boundary $t_p=L-1$.
Both comparisons are diagonal since each derivative monomial
has distinct surviving images.
Sum squares by Cauchy–Schwarz over $p\in D$.
The first range costs $4kL^2|\nu|Q(f)/T''$ by the
total $W$-degree bound, and the second costs at most
$ka|\nu|a^{-.004L}Q(f)$.  Hence
$$
             \sum_{D,l}\|E_{y,W_l}U_D f\|^2
                         \le a^{.981}kL Q(f),                     \tag{1}
$$
since $T''\ge La^{.02}/2$.

## Full highest spaces

For $.001k\le q=|D|\le k$, the image at $D$
has $y$-weight $w=\nu_j-qL$ and highest $W$-type
$\sigma=\nu_{>j}$.  Project to the full $y,W$ types
$\gamma$. This preserves harmonicity, deficit highest
conditions, and joint equations raising $y,W$ into
earlier excess rows, since these are stable under the
compact group on $y,W$. It preserves $W$-highest
conditions, all weights and remaining permutation symmetries.

By [the row crossing estimate](../harmonic-restoration/Cross.md#3-finding-good-site-types), the sum at $D$
in (1) has eigenvalue at least
$$
        (\gamma_1-w)(w-\sigma_1+1)\ge(\gamma_1-w)a^{.997}/2.
$$
When $W$ is empty the difference is zero. By interlacing
$\gamma_1\ge w$, $\gamma_{>1}\subseteq\sigma$ and
$\sigma/\gamma_{>1}$ is horizontal.
Keep $\gamma_1-w\le a^{-.005}qL$. By (1) the discarded
fraction of $Q(f)$ is $o(1)$, including the small
donor sets, proving joint injectivity.

Each $\gamma$ has just one line with the prescribed
$y$-weight and $W$-highest type by branching.
Replace it by the full highest line preserving multiplicity
and all the stable conditions. The resulting excess type
is $(\nu_{<j},\gamma)$ as claimed. Taking a largest
space among the donor sets and types costs at most
$a^{O(k)}$ times the number of partitions of $\le|\nu|$
cells. The logarithm of the latter is
$O(\sqrt{|\nu|+1}\log(|\nu|+2))$ by recording parts on
the two sides of $\sqrt{|\nu|+1}$. This proves the claim.
