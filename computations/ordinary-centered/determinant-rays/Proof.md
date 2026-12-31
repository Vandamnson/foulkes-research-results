# Determinant and first-row shifts do not preserve a discrepancy

Research draft of 31 December 2026, developed with OpenAI Codex.
Independent mathematical review and formal verification are pending.
See also the [leading coefficient](Asymptotic.md) and the
[sharp ternary cubic cutoff](Cubic.md).

Two standard attempts at exact multiplicity stability fail for
different reasons. An even determinant shift fixes the Foulkes
source, but its target has polynomial growth. Keeping only a fixed
tail while both parameters increase makes the multiplicities equal.

## 1. The determinant direction

Fix integers $3\le a\le b$ and a partition $\lambda\vdash ab$
of length at most $a$, padded with zeros. Suppose
$S=[s_\lambda]h_a[h_b]>0$. For nonnegative even $c$, put
$$
 S_c=[s_{\lambda+(c^a)}]h_a[h_{b+c}],\qquad
 T_c=[s_{\lambda+(c^a)}]h_{b+c}[h_a].
$$
Then
$$
 S_c=S,\qquad
 T_c=\Theta_{a,b,\lambda}\big((1+c)^m\big)
 \quad(c\to\infty,\ c\text{ even}),\qquad
 m=\binom{2a-1}{a}-a^2\ge1.                                    \tag{1}
$$
In particular no unbounded subsequence preserves both multiplicities.
For $a\ge4$, the assertion on $T_c$ holds for all integral
$c\to\infty$ without assuming $S>0$.

The source assertion follows from the Cauchy description in
[the weight face argument](../weight-faces/Proof.md). Twisting $\mathbf S_\lambda\mathbb C^a$
by $\det^c$ changes the constant weight from $(b^a)$ to
$((b+c)^a)$ and leaves the permutation action unchanged for
even $c$. For the target write
$$
 E=\mathbb C^a,\quad W=\operatorname{Sym}^a E,\quad
 U=\mathbf S_\lambda E,\quad R=\operatorname{Sym} W,\quad n=b+c.
$$
By homogeneity and restriction from $GL(E)$ to $SU(E)$,
$$
 T_c=\dim\operatorname{Hom}_{SU(E)}(U,R_n)
    =\dim\operatorname{Hom}_{GL(E)}(\det^c U,R_n).                 \tag{2}
$$
Indeed among polynomial irreducibles of degree $an$ the only
possible extension of the special-unitary type of $U$ has highest
weight $\lambda+(c^a)$.

We give the growth comparison first, then a direct proof of eventual
positivity to make the argument independent of any asymptotic
Foulkes theorem. The positivity proof can be omitted when such a
theorem is already available along the ray.

The growth assertion does not imply monotonicity at every even step.
For $a=3,b=4,\lambda=(4,4,4)$, the exact character calculation
in `rays_check.py` gives $T_8=2$ and $T_{10}=1$.

The [earlier invariant count](../reverse-growth/Multipliers.md),
[Fermat slice](../reverse-growth/Balanced.md) and
[product argument](../reverse-growth/Product.md) in this project
treated different growing parameters. Here we keep the rank fixed
and use the full $m$ coordinates transverse to the general linear orbit.
The leading term belongs to the general theory of covariants, discussed
in the [companion note](Asymptotic.md). No claim of priority is intended.

## 2. Polynomial growth once the residue classes are populated

Use $R$ as polynomials on $W^*$. In coordinates $z_i$ of
$E^*$, put $F=\sum_i z_i^a$ and let $M$ be the span of
degree-$a$ monomials with each exponent at most $a-2$. The
remaining monomials $z_i^{a-1}z_j$, including $i=j$, are
distinct for $a\ge3$. They span the tangent to the $GL(E)$
orbit at $F$, by elementary differentiation. Thus $\dim M=m$
and
$$
          GL(E)\times M\longrightarrow W^*,\qquad
          (h,u)\longmapsto h(F+u)                                  \tag{3}
$$
has invertible differential at $(1,0)$. In particular it has dense
image. More explicitly, a map $Q$ on the right of (2) defines
the polynomial covariant $x\mapsto[v\mapsto Q(v)(x)]$ on $W^*$
with values in $(\det^c U)^*$. Its restriction to $F+M$ is
injective on the space of such maps, since equivariance determines
the restriction to every translate. This bounds $T_c$ by
$$
                           (\dim U)\binom{n+m}{m}.                 \tag{4}
$$

For the lower bound, (3) gives an inclusion of rational function
fields $K=\mathbb C(W^*)\subset L=\mathbb C(GL(E)\times M)$.
The extension is algebraic since the dimensions agree. Each of the
$m$ independent coordinates on $M$ is fixed under left
translation of $GL(E)$ in (3). Its monic minimal polynomial over
$K$ therefore has invariant coefficients by uniqueness. The
coordinates are algebraic over $K^{GL(E)}$, which consequently
has transcendence degree at least $m$.

Choose $m$ algebraically independent invariant fractions $F_i/G_i$
in lowest terms. Unique factorization shows that the numerator and
denominator of each transform by the same scalar character. Indeed
cross-multiplication gives divisibility and the linear group action
preserves degree. The character is a determinant power, and scalar
matrices show that numerator and denominator are homogeneous of
the same degree $d_i$, with character $\det^{d_i}$.
To see this directly, a scalar $zI$ acts on $R_k$ by
$z^{ak}$.

Clear denominators simultaneously. The polynomials
$$
           P_0=\prod_iG_i,\qquad P_i=P_0 F_i/G_i
$$
all have the same degree $D$ and character $\det^D$. Squaring
all of them if needed makes $D$ even. Their ratios with $P_0$
remain algebraically independent, so the products
$P_0^{k_0}\cdots P_m^{k_m}$ with $\sum k_i=k$ are linearly
independent. Multiplication by these products from any fixed nonzero
map in (2) at $c_0$ gives independent maps at $c_0+kD$.
One can check independence by evaluating on a vector with nonzero
image and using that $R$ is a domain. Thus
$$
               T_{c_0+kD}\ge\binom{k+m}{m}
                        \qquad\text{whenever }T_{c_0}>0.         \tag{5}
$$
Once each relevant residue class has a positive term, (4) and (5)
give (1). The inequality $m\ge1$ follows at $a=3$ from
$10-9=1$, and the ratio of successive binomial coefficients here
is $2(2a+1)/(a+1)$, larger than $(a+1)^2/a^2$ for $a\ge3$.

## 3. A balanced vector with controlled stabilizer

We now work in $W$ itself, with its unitary inner product, using
a basis $e_i$ of $E$ and the Fermat vector $f_0=\sum_i e_i^a$.
Let $M_0\subset W$ denote the analogous span with exponents at
most $a-2$. The stabilizer of $f_0$ in $GL(E)$ is
$$
                      H=\mu_a^a\rtimes S_a.
$$
In fact the Hessian determinant of the polynomial on $E^*$
is a nonzero scalar times $\prod_i e_i^{a-2}$.
A transformation preserving the form permutes the coordinate
hyperplanes of its Hessian divisor, hence is monomial. Its diagonal
entries must be $a$-th roots of unity.

The subgroup $H_0$ acting trivially on $M_0$ is
$$
 H_0=
 \begin{cases}
 \mu_a I & a\ge4,\\
 \{\operatorname{diag}(\omega_i)\pi\in H:\prod_i\omega_i=1\}
       & a=3.
 \end{cases}                                                       \tag{6}
$$
For $a=3$, $M_0$ is spanned by $e_1e_2e_3$. For $a\ge4$,
it contains the all-ones exponent and its translates by each
difference of two coordinate vectors. Fixing all these monomials
forces the permutation to be the identity and all diagonal entries
to agree. Choose $u\in M_0$ fixed only by $H_0$ within $H$,
by avoiding finitely many proper subspaces.

For small real $r$ we can write
$$
             f_r=\exp(A_r)(f_0+ru)
$$
with $A_r$ a small traceless Hermitian matrix, $A_0=0$, such
that $\langle f_r,B f_r\rangle=0$ for every traceless Hermitian
$B$. Here matrices acting infinitesimally on symmetric powers
denote the differentiated action. At $f_0$ the equations hold
by symmetry or by direct differentiation. Their derivative in the
$A$-direction, tested against $B$, is
$2\operatorname{Re}\langle A f_0,B f_0\rangle$.
This form is positive definite by the tangent monomials in Section 2.
The real implicit function theorem gives a unique local solution,
which commutes with $H_0$ by unitary equivariance.

For all sufficiently small nonzero $r$, the **unitary** stabilizer
of $f_r$ is exactly $H_0$. Indeed any sequence of unitary
stabilizers with $r\to0$ has a convergent subsequence with limit
$h\in H$. Conjugating by $\exp(A_r)$ gives a stabilizer of
$f_0+ru$ still near $h$. The map
$(k,v)\mapsto k(f_0+v)$ on $GL(E)\times M_0$ is locally
one-to-one near $(1,0)$ by the same tangent calculation as (3).
If $k$ near $h$ fixes $f_0+ru$, the two inputs
$(h^{-1}k,ru)$ and $(1,r h^{-1}u)$ have the same image.
Hence $k=h$ and $h\in H_0$. Since $\exp(A_r)$ commutes
with $H_0$, this rules out any additional unitary stabilizers.

Normalize one such $f_r$ to a unit vector $f$. If
$k\in SU(E)$ satisfies $kf=\zeta f$, then for any scalar
$z$ with $z^a=\zeta^{-1}$ one has $zk\in H_0$. Thus these
projective stabilizers form a finite group. By (6),
$\zeta=1$ for $a\ge4$ and $\zeta\in\{1,-1\}$ for $a=3$.

For $a\ge4$ choose any unit vector $v\in U$, since $H_0$
acts trivially by $|\lambda|=ab$. For $a=3$, positivity of
$S$ supplies a unit vector of weight $(b^3)$ fixed by
permutations. It is fixed by $H_0$ by (6). In either case,
for every projective stabilizer as above,
$$
                        kv=z^{-ab}v=\zeta^b v.                   \tag{7}
$$

## 4. Eventual positivity by compact averaging

Use inner products linear in the second variable and Haar probability
on $SU(E)$. The integral
$$
 I_n=\int_{SU(E)}
          \overline{\langle v,kv\rangle}\,
                  \langle f,kf\rangle^n\,dk
$$
is the squared norm of the invariant projection of
$\bar v\otimes f^{\otimes n}$ in
$\bar U\otimes\operatorname{Sym}^n W$. Thus $I_n>0$
implies $T_{n-b}>0$.

Only the finite projective stabilizer can have
$|\langle f,kf\rangle|=1$. For $X\in\mathfrak{su}(E)$
near zero, balancing and skew-adjointness give
$$
        \langle f,\exp(X) f\rangle
                 =1-\tfrac12\|Xf\|^2+O(\|X\|^3).
$$
The quadratic form is positive definite since the unitary stabilizer
is finite. On a small fixed ball the modulus is bounded by
$\exp(-\epsilon\|X\|^2)$ for some $\epsilon>0$.
Writing $X=Y/\sqrt n$ and applying dominated convergence,
the identity neighborhood contributes
$$
 n^{-(a^2-1)/2}\left(J(0)
       \int_{\mathfrak{su}(E)}e^{-\|Y f\|^2/2}\,dY+o(1)\right)
$$
with $J(0)>0$ the Haar density in these coordinates. Left
translation by any projective stabilizer multiplies the integrand
by $\zeta^{n-b}$, which is one by (7) for every relevant $n$.
Choose the translated neighborhoods disjoint. On their complement
the integral decays exponentially by compactness. Consequently
$I_n>0$ for every sufficiently large relevant $n$. This
establishes the positivity needed for (5), and finishes (1).

## 5. A second obstruction when the first row alone grows

The following equality is a special case of
[Bowman and Paget, Corollary 8.3](https://eprints.whiterose.ac.uk/id/eprint/202731/8/1-s2.0-S0021869323004738-main.pdf#page=27).
We recall the short argument for the obstruction to exact propagation.

For a fixed partition $\mu$ of size $d$, set
$\lambda=(ab-d,\mu)$ whenever this is a partition. If
$a,b\ge d$, then
$$
                 [s_\lambda]h_a[h_b]=[s_\lambda]h_b[h_a].
$$
To see this, split off one variable $z$ from a sufficiently large
alphabet, with the remaining alphabet denoted $X$. In
$h_a[h_b](z,X)$, the coefficient at $z^{ab-k}$ is the
degree-$k$ character of
$$
       \operatorname{Sym}^a\left(\bigoplus_{j=0}^b
                              \operatorname{Sym}^j X\right).
$$
For $k\le d$, the cap $b$ and the slot count $a$ impose
no restriction. At most $k$ slots can have positive degree,
and the unit fills the rest. The same expression therefore occurs
with $a,b$ interchanged. Multiplying by
$\prod_{x\in X}(1-x/z)$ and taking $z^{ab-d}s_\mu(X)$
recovers the desired Schur multiplicity by the alternant formula.
This uses only the degrees just identified.

The determinant ray calculation has constants depending on the fixed
shape and rank. It gives no uniform threshold as the rank grows.
The first-row comparison requires a fixed or sufficiently small tail.
Neither argument rules out more general stability transformations.
