# Leading coefficients on determinant rays

We keep the notation of [the ray argument](Proof.md) with $a\ge3$, now dropping
the assumption of positive source multiplicity and allowing both
parities $p\equiv c\bmod2$. Put $K=SU(E)$ and
$A=R^K$. For $H_0$ as in Section 3 define

$$
U_p=\{v\in U:h v=\det(h)^p v\text{ for all }h\in H_0\},
\quad d_p=\dim U_p.
$$

**Claim.** There is a positive rational number $C_a$ depending only
on $a$ such that for $n=b+c$ and $m=\dim W-a^2$,

$$
T_c=d_p C_a n^m+O_{a,\lambda}(n^{m-1}).
$$

Moreover $d_p=0$ forces $T_c=0$ for every such $c$. The sequence
$T_c$ is eventually quasipolynomial. For $a\ge4$, $d_p=\dim U$ for
both parities. For $a=3$, $d_p\ge S_c$, since a vector of weight
$(b^3)$ on which permutations act by sign to the power $p$ lies in
$U_p$. The source $S_c$ is constant on each parity by the determinant
twist.

The setting is classical. For asymptotic dimensions see
[Brion and Dixmier, 1991](https://smf.emath.fr/publications/comportement-asymptotique-des-dimensions-des-covariants).
For a closed generic orbit with stabilizer $H$, the rank of the
covariant module is the dimension of the $H$-fixed subspace by
[Brion, Corollary 1.2](https://www.numdam.org/article/ASENS_1993_4_26_1_1_0.pdf#page=5).
We give a direct evaluation argument keeping track of both parities.
In rank three the [cubic calculation](Cubic.md) gives $C_3=1/12$
and the last exceptional step.

### The possible evaluation spaces

More generally let $V$ denote $U$, $U^*$ or the trivial representation,
and put $t=b,-b,0$, respectively. The scalar $zI$ acts on $V$ by
$z^{at}$. Write $V_p$ for the analogous subspace. An element

$$
Q\in B_n(V):=(R_n\otimes V^*)^K
$$

is a homogeneous polynomial map from $W^*$ to $V^*$. It is
$SL(E)$-equivariant by complexification, so comparison on scalars gives

$$
Q(hx)=\det(h)^{t-n}hQ(x)\qquad (h\in GL(E)).
$$

Every point of the affine slice $F+M$ of Section 2 is fixed by $H_0$.
This follows at once from the corresponding statement for $W$, by
unitary duality. Since determinants on $H_0$ are signs, when
$n\equiv t+p\bmod 2$ the value of $Q$ on that slice lies in
$(V^*)_p$. Thus at every point of the dense union of its translates
the image of evaluation has dimension at most $\dim V_p$.
This bound applies at every point, since the rank condition is closed.
In particular $d_p=0$ implies the asserted vanishing.

### Full rank at the balanced vector

Let $x_f\in W^*$ be $w\mapsto\langle f,w\rangle$ for the balanced
unit vector of Section 3. It is fixed by $H_0$. For every sufficiently
large $n\equiv t+p\bmod 2$, evaluation gives a surjection

$$
 B_n(V)\longrightarrow (V^*)_p,\qquad Q\longmapsto Q(x_f).
$$

Indeed let $v\in V_p$ be a unit vector, and let $kf=\zeta f$ with
$k\in K$. Choose $z^a=\zeta^{-1}$. Then $zk\in H_0$ and
$\det(zk)=\zeta^{-1}$, so $kv=\zeta^{t-p}v$. The translated
neighborhoods in the compact integral of Section 4 now contribute
the same phase $\zeta^{n-t+p}=1$, since $\zeta=\pm1$.
The estimate there is uniform in the unit vector $v$. Indeed
$|\langle v,\exp(X)v\rangle-1|\le C_V\|X\|$ near the identity
uniformly, and the same Gaussian bound controls the integral.
Hence the projection of $\bar v\otimes f^{\otimes n}$ to the
invariants is nonzero for all such $v$ at once. With the induced
Hermitian identifications its pairing with $Q$ is $Q(x_f)(v)$.
No nonzero vector of $V_p$ annihilates all evaluations. The pairing
of $V_p$ with $(V^*)_p$ is perfect since $H_0$ is finite and
$\det^p$ is self-dual on $H_0$. This proves surjectivity.

For $a\ge4$ the same argument works in every degree sufficiently
large, since $\zeta=1$ and $\det|_{H_0}=1$. In particular, applying
it to the trivial representation shows $A_n\ne0$ eventually in
all degrees for $a\ge4$ and all even degrees for $a=3$. In the cubic
case every odd invariant vanishes by the preceding rank bound.

### Comparison with the invariant ring

Suppose $d=d_p>0$. Choose large fixed degrees $n_0,n_1$ each of
parity $b+p$ and take $d$ covariants $Q_i\in B_{n_0}(U)$ and $d$
covariants $P_j\in B_{n_1}(U^*)$ whose values at $x_f$ are dual bases
of $(U^*)_p$ and $U_p$. The pairing matrix $[Q_i(P_j)]$ has nonzero
determinant as a polynomial, since it is the identity at $x_f$.
For $n\equiv b+p\bmod2$ and $n\ge n_0$ there are injections

$$
 A_{n-n_0}^{\,d}\ \longrightarrow\ B_n(U)
       \longrightarrow\ A_{n+n_1}^{\,d}.
$$

The first sends $(r_i)$ to $\sum_i r_i Q_i$, and injectivity follows
by pairing with the $P_j$. The second pairs a covariant with the $P_j$.
On the open set of invertible pairing matrix, the $Q_i$ span every
possible value of the covariants of degree $n$, by the dimension
bound applied to the *combined* evaluation from degrees $n_0$ and $n$.
Indeed both sets of values on the slice lie in the same subspace,
and the equivariance formula carries them into a common translate.
Thus a covariant in the kernel vanishes on a dense open set.

### The common leading coefficient

The ring $A$ is finitely generated and $B(V)=\bigoplus_n B_n(V)$ is
a finite graded $A$-module. To see the first fact, choose finitely
many homogeneous positive-degree invariants generating the ideal
$RA_+$ in the Noetherian ring $R$. Averaging coefficients over $K$
expresses each positive-degree invariant in terms of the chosen
ones with invariant coefficients of smaller degree. For the second
fact choose finitely many homogeneous elements of $B(V)$ generating
its $R$-span inside the finite free $R$-module $R\otimes V^*$, and
again average the coefficients.

By the graded Hilbert series argument, all these dimensions are
eventually polynomial on residue classes modulo some even $L$.
Indeed, viewing the modules over the weighted polynomial ring in
homogeneous generators of $A$ of degrees $e_i$, the multiplication
exact sequence for each variable gives a Hilbert series with
denominator $\prod_i(1-z^{e_i})$. This follows by induction, since
both the kernel and cokernel of multiplication by the last variable
are finite modules over the preceding variables. Taking $L$ divisible
by all $e_i$ gives the claimed residue polynomials with rational
coefficients.

For $h_n=\dim A_n$, Section 2 applied to the trivial representation,
along with the positivity just proved, gives $h_n=\Theta(n^m)$
in the permitted degrees. These are all degrees for $a\ge4$ and
all even degrees for $a=3$. Every permitted residue polynomial has
degree $m$ with positive leading coefficient. For any two permitted
residues, choose a sufficiently large degree congruent to their
difference modulo $L$ and a nonzero invariant of that degree.
Multiplication gives an injection from the first residue to the second
with a fixed shift, hence an inequality on the leading coefficients.
Interchanging the residues proves equality. Call the common leading
coefficient $C_a$.

Consequently $h_n=C_a n^m+O_a(n^{m-1})$ on permitted degrees. Both
$n-n_0$ and $n+n_1$ are even, so the two injections give the claim.

### The cubic factor

For $a=3$ write $\chi=\chi_U$ and let $\omega$ be a primitive cube
root of unity. Then

$$
 d_p=\frac{\dim U+8\chi(1,\omega,\omega^2)
                    +9(-1)^p\chi(1,1,-1)}{18}.
$$

Indeed of the $54$ elements of $H_0$, three are scalar and six
other diagonal matrices have the three distinct cube roots as
eigenvalues. The $18$ matrices over three-cycles have those same
eigenvalues. For the $27$ matrices over transpositions, the fixed
coordinate has some eigenvalue $\gamma\in\mu_3$ and the other
eigenvalues are $\pm\gamma$, since their squares are $\gamma^{-1}$.
The scalar $\gamma$ acts trivially on $U$. Averaging the character
against $\det^p$ gives the formula.

These asymptotics concern fixed rank and fixed initial shape.
They do not give a uniform threshold in the Foulkes parameters.
