# A determinant, a finite cohomology row and the minimal occupied count

Work over the complex numbers with [the occupied notation](../mean-two/GeneralRow.md).
For $\nu$ of length $m$, put
$$
       |\nu|=2m+2,\quad q=\nu_1\ge5,\quad
       N=\sum_i(\nu_i-2)_+,\quad
       s=m+2,\quad \rho=\nu-(1^m),\quad k=\ell(\rho)=s-N.
$$
Thus $|\rho|=s$, the number of ones of $\nu$ is $N-2$ and $q\le s+1$.
Use binary letters $U=\mathbb C^2$, $U_i=\operatorname{Sym}^i U$,
$G(i,j)=\operatorname{Sym}^j U_i$, $[i]=U_{i-1}$, and zero at negative
Gaussian or irreducible indices. Let $a=s+x$, $b=s+y$, $0\le x<y$.
Write $P_{s,c}$ for the image retaining only occupied terms in the
binary shear kernel of transverse type $\nu$ on $s$ symmetric sites of
degree $c$.

**Proposition.** If $m\ge24$, $N\ge10$, then
$$
                       G(a,y)P_{s,a}\succeq G(b,x)P_{s,b}.           \tag{1}
$$
We use the [Koszul comparison](Omega.md), the
[rank estimate](../rank-compensation/Proof.md) and the finite
coefficient check in [first_scalar.py](first_scalar.py).
The narrowest case here has $q=s+1$ and a generator one degree
beyond the usual range.

## 1. The determinant and the shear calculation

At $c\ge s$, the occupied image at $s=m+2$ is the entire shear kernel.

Use [the exact correction](../third-width-transfer/Proof.md#5-the-exact-formula).
Only the final cut $t=m$ with $h_2=0$ survives the necessary
conditions. In detail for $t<m$ the centered shape after deleting the
first row would have length $m+1$, at least $h\ge N-2$ ones and size
at most $2m+q$, as in [the strip argument](../mean-two/EqualMean.md#3-shifting-two-rows-at-higher-site-counts).
With $C_*=N-q+2$, its excess over two after the first two rows is at
most $C_*$ and its size minus $2(m+1)+h$ is at most $2-C_*$.
Hence [the strip estimate](../mean-two/Strip.md)
would give $h\le3+C_*+2(2-C_*)\le7$, impossible.
The first cut cannot be positive since $c\ge s>q-2$.
Although the correction proof uses $q\le s-1$, this exclusion and the
uncapped identity for $\rho$ require only $c>q-2$ here.
In its exterior evaluation sequence a start $M\ge2$ has twist
$Mc-2-J\ge c-2$ at $J\le c$. In particular $s-M\le m$ makes every
correction at this site count zero. All smaller site counts have zero
kernel by length, proving the assertion.

Removing one determinant as in [the equality case §2](../mean-two/EqualMean.md#2-a-free-decomposition-at-the-minimal-site-count)
gives the transverse $\rho$ shear kernel on $s$ **alternating** sites
of degree $c-1$. Take $k$ transverse letters from here on and use this
alternating kernel at all $c\ge1$.

We exclude all positive shuffles in the alternating sections.
If the first cut is zero and the second $t\ge1$, the weight outside
the first letter has size $s+h_2-t\le s+q-3$. The size after its own
first two entries is at most $s-\rho_1=k-1+C_*$, since we may discard
$\rho_1-1$ and $h_2$. A monomial in the exterior power uses $s$
distinct monomials in the remaining $k+1$ letters after setting the
first letter equal to one. Suppose these include $1-e$ constants,
$k+1-l$ linear terms and $d$ terms of degree at least three.
The size lower bound gives
$$
  2s-k-3+2e+l+d\le s+q-3,\qquad
                        2e+l+d\le 2-C_* .
$$
Of the $N-2+e+l-d$ quadratic terms, at most three use only the first
two remaining letters. The linear terms use at least $k-1-l$ letters
past those two, so the quadratic count is at most $3+C_*+l$.
This implies $N\le5+C_*+d-e\le7$, impossible.

If the first cut is positive, the first entry is $q-3$ and
$$
                  s(c-1)\le s+2(q-3)-2\le 3s-6 .
$$
The exterior power vanishes at $c=1,2$ since $k+2<s$. At $c=3$
we need $s\le2q-8$, whereas no letter in distinct quadratics can
occur more than $k+3\le s-q+5\le q-3$ times.
Thus equality holds everywhere. Both cuts equal one and the two
selected entries are also $q-3$. Each of the first three letters
occurs maximally, forcing every quadratic meeting one of them.
There are $3k+3$ such quadratics, more than $s=2k+4$.

## 2. One extra row

On the product of $s$ binary lines take the alternating-site complex
of [the same proof](../mean-two/EqualMean.md#2-a-free-decomposition-at-the-minimal-site-count).
At shear degree $u$ the polynomial degrees $d_i\ge0$ on the transverse
sites sum to $s-u$ and the line twists are $c-1-d_i$.
For $c\ge1$, at most $c$ sites can have $d_i=0$ by exterior symmetry on
the zero-degree factors $U_{c-1}$. A first line-cohomology site
requires $d_i\ge c+1$, already forcing the full cost $s$.
Thus the sole possibility has $u=0$, one degree $c+1$, precisely
$c$ zero sites and $j=s-c-1$ singletons. This gives
$$
 C_c=\operatorname{Hom}_{\mathrm{GL}(X)}
  \left(\mathbf S_\rho X,\,
      \operatorname{Sym}^{c+1}X\otimes
      \bigwedge^{s-c-1}(U_{c-2}\otimes X)\right),                          \tag{2}
$$
with $X$ the transverse alphabet and $C_c=0$ for $c\ge s$.
At $c=1$ the singleton line is zero. At $c=2$ the horizontal strip
of length three must leave a column of height $s-3$, impossible
since $k\le s-10$. The other sheaf row at $c\ge1$ consists of
sections, with cohomology only at zero by §1. Thus (2) survives
in degree one with no other positive cohomology. It is killed by
all multilinear binary forms, since the line of twist $-2$ becomes
a line of twist $-1$ and there is no lower filtration piece in degree
one.

At $c\le0$ only heights at least $s$ can occur. At $c=0$
the only term uses $d_i=1$ everywhere. The line cohomology sign
and site alternation cancel, giving $\operatorname{Sym}^s X$ in height
$s$. Its $\rho$-multiplicity is $\epsilon=\mathbf1_{\rho=(s)}$.

Apply the [base-point-free Koszul argument](../mean-two/GeneralRow.md#5-why-the-relations-separate)
for $U_s$. On page two every degree-one row entry in column $-i$,
$i\ge2$, maps injectively to the bottom row at column $2-i$ since
no height $\ge s$ can hit it. These maps exhaust the bottom row
in all negative columns, leaving genuine generators at column zero.
All such remaining generators occur in degrees $2$ through $s$,
apart from exactly $\epsilon$ trivial generators in degree $s+1$.
Indeed at that degree the only high term is at column $-(s+1)$,
height $s$, coming from twist zero with determinant exterior factor.
Its only possible intermediate target on page $s$ is the height-one
entry at $-1$ of twist $s$, which vanishes. Thus it reaches the
remaining bottom generators isomorphically on page $s+1$.
There are no high terms at larger degrees.

Write $F_t$ for the remaining genuine generators in degree $s-t$,
$0\le t\le s-2$. For $c\ge s$ the Euler formula over
$\operatorname{Sym}U_s$ gives
$$
 \begin{aligned}
 P_{s,c}={}&\sum_{t=0}^{s-2} F_t G(s,c-s+t)+\epsilon G(s,c-s-1)\\
   &+\sum_{j=3}^{s-1} C_j
             \left(U_sG(s,c-j-1)-G(s,c-j)\right).                         \tag{3}
 \end{aligned}
$$
In fact the $C_j$ part is the second Koszul syzygy of the residue
field, shifted by $j$, since (2) is annihilated by the generators.
At $c>j$ its displayed character follows by exactness.
In particular $C_{s-1}=\epsilon$.

## 3. The shifted syzygies through shift three

Write $D=x+y$ and
$$
             D_t=G(a,y)G(s,x+t)-G(b,x)G(s,y+t).
$$
Each term in the second line of (3) with $3\le j\le s-2$ compares
separately. For $j\ge5$ this is [the Koszul comparison](Omega.md) at
$v=1,\ h=s-j$. Here is the extension to $j=3,4$ at $s\ge7$.

As there it suffices to consider $x\ge1$ and $D$ odd.
Put $D=2H-1$ and $E_i^D=\bigwedge^i U_{D-1}$. Then
$$
                  [D+1](E_l^D-E_{l-1}^D)\succeq0
                             \qquad (1\le l<H).                            \tag{4}
$$
At $l=1$ use Clebsch–Gordan. For $D\le257$ use
[the adjacent decomposition §§2–3.1](../adjacent-twists/Proof.md#31-a-finite-list-of-small-pieces),
where $U_D$ has odd index so none of the $Q_i$ or $T$ can have a loss.
For $D\ge259$ and $2\le l\le7$ use
[the same proof §4](../adjacent-twists/Proof.md#4-all-xge129).
Indeed $l=2$ gives at worst $Q_{D-1}$, $l=3,4$ at worst $Q_2$,
and $5\le l\le7$ is genuine.
For $l\ge8$ at $D\ge259$ use
[Lemma 3 and (6) of the long-string proof](../long-strings/Proof.md#1-the-comparison-for-long-strings).
An output $v$ with $v+1<H$ compares the weights at
$2H-v-1$ and $2H+v+1$, both within its central interval.
This proves (4).

Now the terminal term in [the Koszul proof (3)](Omega.md#1-a-finite-identity)
at $v=1$ already works without its Gaussian, and its index $i=1$
uses only $s-2\ge5$ and $s-1\ge5$ in (6) there.
In the earlier terms (2) at $i\ge2$ the first Gaussian has index at
least five except when $j=3$, $i=h-2$ and $l=1$. Then the second
Gaussian there is $[D+1]$. The exterior difference $T_i$ is genuine
or a sum of successive differences in (4), proving the extension.

## 4. The late generator

When $\epsilon=1$ we will use the following reserve, proved in §5,
$$
                            F_1\succeq 2U_0+U_2 .                           \tag{5}
$$
Together with the terms at $j=s-1$ and the late generator in (3)
this gives the comparison
$$
                         (U_0+U_2)D_1+D_{-1}\succeq0 .
$$
Indeed with the hooks of
[the sign criterion §2](../hook-classification/Proof.md#2-the-criterion-at-every-gap)
we have
$$
      -D_{-1}=C(a,b,s),\qquad
      D_1=C(a,b,s)+C(a,b,s-1).
$$
For the latter use
$[a][b]-[x+1][y+1]=[s-1][s+D+1]$
after canceling factorials. The comparison becomes
$[3]C(a,b,s)+[2]^2 C(a,b,s-1)\succeq0$ by Theorem 2 there.
The term $U_sD_0$ vanishes, so we may keep $U_s$ among the
free generators of twist zero.

## 5. Two small multiplicities at a hook

Assume $\rho=(s)$. In (3) we have
$C_{s-2}=U_{s-4}$ by (2). Put
$H_l=\bigoplus_{j\ge l}U_j$ graded by $j$,
$\mathcal D=1-U_1 t+t^2$ where $t$ records degree, and
$$
           A_i=\big(\mathcal D\operatorname{Sym}^s H_i\big)_{s(i+1)}
                      \qquad(i=0,1).
$$
Continue (3) to $c=-1,-2$ by the bracket convention in the Gaussian
products. By [the hook continuation](../mean-two/GeneralRow.md#61-the-hook-at-the-lower-endpoint),
after canceling $(-1)^s$ the two values are $A_0,A_1$. Indeed at
large $c$ the kernel has its alternating Euler expression by §1.
The continuation is a polynomial identity in $z^c,z^{-c}$, since
each side uses only finitely many transverse degrees.

Let $W_t$ be the total virtual coefficients in (3). Then
$A_0=W_0+U_s$ and $A_1=W_1+U_sW_0+G(s,2)$, so
$$
     A_1-U_s A_0=W_1-\bigwedge^2 U_s=
                     F_1+U_sU_{s-4}-1-\bigwedge^2 U_s.                      \tag{6}
$$
It suffices to find a multiplicity at least one at both $U_0,U_2$ on
the left, since $U_sU_{s-4}$ starts at $U_4$.

The character $A_0$ is the degree-$s$ free symmetric algebra on the
$U_d$, $d\ge2$, by splitting off the mean in the stable range.
A profile is a partition $\pi$ of $s$ into such degrees $d_i$.
It contributes one scalar and as many $U_2$ as distinct parts
to $U_s A_0$. Indeed the profile in $A_0$ has top index $s$ once,
and weight $s-2$ counts exactly the distinct degrees.
The character $A_1$ is the degree-$2s$ positive-site quotient on
$s$ sites by the two coordinate sums with multipliers positive at
every site, by [the minimum-degree formula](../minimum-sites/Decomposition.md#1-statement)
and the factorial pairing.

For $s\ge29$ keep all profiles with at least two parts of size at
least four. For these we have the
[polarized-product injection](../sparse-increments/Blocks.md#2-evaluation-after-removing-one-power-per-site).
In fact set $b_i=2$ or $3$ according as $d_i$ is even or odd, and
$u=s-\sum b_i$. Then $u\ge\max d_i-1$ and $u\ge d_i$ for each
even part, as required there. On profiles with precisely three
distinct parts $d_1>d_2>d_3\ge4$, replace that injection by an
injection on the larger space
$$
                       U_{s-3}\otimes\prod_{i=1}^3 U_{d_i+1}.                \tag{7}
$$
Here we require the entire profile to consist of those three parts.

For (7) polarize the first factor into singletons and symmetrize all
sites with the indicated three extra positions. Take a nonzero input
of maximal profile length in a proposed relation. Use the block tests
of [the cited argument §§2–3](../sparse-increments/Blocks.md#3-testing-the-last-odd-degree),
on blocks of sizes $b_i$ requesting excess $d_i$ on each. There must
be one extra position per block, so the profile is isolated.
The ordinary tests apply unchanged on an unmodified profile.
For (7) take identical directions on each block with scales
$(1,-1)$ or $(1,1,-2)$ respectively. The sums of the $d_i$th
powers of those scales are nonzero. After dividing by one scale per
site as in that test, the coefficient acts by $b_i-1$ transfers from
the first factor to the corresponding position of degree $d_i+1$.
The final donor degree $u$ satisfies $u\ge d_1+1$ since both smaller
parts give $d_i-b_i\ge2$. Perform the transfers to the largest part
first. For the last transfer into that part the donor still has degree
at least $u+3$ since the two smaller parts still need a transfer each.
The receiving degree is at most $d_1+2$. At the smaller parts the
receiving degree before any transfer is at most $d_2+2\le d_1+1$,
and the donor has degree at least $u+1$. Thus the two-slot strings
give injectivity at every step. This proves the joint injection including (7).

The last three factors of (7) have highest index $s+3$.
At indices $s-1,s-3,s-5$ their multiplicities are respectively
$3,4,5$ by elementary weight subtraction, since each degree is at
least five. Hence (7) supplies four scalars and twelve $U_2$, gains
of three and nine. Every omitted profile costs one scalar and at
most three $U_2$.

Write $p_{23}(n)=\#\{(a,b)\ge0:2a+3b=n\}$ and
$p_3(n)=\sum_{j=0}^n p_{23}(j)$. The number of enhanced profiles is
$p_3(s-15)$ by removing $(6,5,4)$, and the number omitted is
$p_{23}(s)+p_3(s-4)$. The difference
$$
                       3p_3(s-15)-p_{23}(s)-p_3(s-4)
$$
starts at $2,5,10,13,20,23$ at $s=29,\ldots,34$ and increases by
$2s-30$ on shifting $s$ by six. This follows from
$p_{23}(n+6)=p_{23}(n)+1$, $p_3(n+6)=p_3(n)+n+6$.
Thus both multiplicities in (6) suffice. For $26\le s\le28$ the
[coefficient calculation](first_scalar.py) gives the same conclusion.
It forms $A_1$ by adjoining each positive binary monomial in turn
with unlimited multiplicity through the required degrees, multiplying
by $(1-X)(1-Y)$, then subtracting successive weights at
$(s,s),(s+1,s-1),(s+2,s-2)$. The corresponding coefficients in
$U_s A_0$ use the profile counts above. This proves (5).

## 6. The size of the cohomology row

Let $d_\tau(n)=s_\tau(1^n)$ and $R_*=d_\rho(m)$. We claim
$$
                    \sum_{c\ge3}\dim C_c
                   \le \frac{21}{10\binom{m+2}3}\,R_* .                      \tag{8}
$$

By exterior Cauchy and Pieri,
$$
  \dim C_c=\sum_{\substack{\mu\prec\rho\\|\mu|=j=m+1-c}}
                    d_{\mu'}(c-1),
$$
where $\prec$ denotes interlacing and prime denotes transposition.
Write $l=\ell(\mu)$, $n=j-l$. By the hook-content formula,
$$
 \frac{d_{\mu'}(c-1)}{d_\mu(m-1)}
       \le\prod_{a=1}^n\frac{c+a-3}{c+2a-2} .                             \tag{9}
$$
Indeed the ratio at the column $(1^j)$ is one by $c-1=m-j$.
Cancel the first $l$ cells. Compare the remaining cells of $\mu$
in row order with the remaining column cells. For cell number $a$
its row is at most $\min(a,l)$ and column at least two.
Thus its denominator content factor in the ratio did not decrease,
and its numerator factor changes by at most
$(c+\min(a,l)-3)/(c+l+a-2)$, maximized at $l=a$.
Terms with vanishing numerator dimension may be omitted.

Since $N\le n+c+1$, multiplying (9) by
$\binom N3/\binom c3$ gives at most $21/10$. Indeed replace $N$
by $n+c+1$ in this bound. The ratio on increasing $n$ by one is
$$
                \frac{(c+n+2)(c+n-2)}{(c+n-1)(c+2n)}\le1
                                \qquad(n\ge1).
$$
At $n=0,1$ the bounds are $(c+1)/(c-2)$ and
$(c+1)(c+2)/(c(c-1))$, sufficient for $c\ge5$.
At $c=3,4$ we have $n\ge3$ by $N\ge10$, and the bounds at
$n=3$ are $2,7/4$.

Let $Z$ be a fixed coordinate of a uniformly random weight with
multiplicity in $\mathbf S_\rho\mathbb C^m$. Branching to the other
$m-1$ coordinates identifies the terms $d_\mu(m-1)/R_*$ with the
probability weights at $Z=c+1$. The left side of (8) divided by $R_*$
is therefore at most
$$
                \frac{21}{10\binom N3}
                       \mathbb E\binom{\max(Z-1,0)}3 .
$$
By highest-weight multiplication the Schur module embeds in
$\bigwedge^k\mathbb C^m\otimes\mathbf S_{\rho-(1^k)}\mathbb C^m$.
Take the normalized orthogonal projector to this copy in a unitary
metric. Measuring the two coordinate weights jointly gives the
required distribution for their sum $Z$, and the second marginal
has the usual weight distribution by Schur's lemma applied to the
partial trace. The first coordinate contributes at most one.
The second factor embeds in $(\mathbb C^m)^{\otimes N}$.
For each triple of tensor positions, the probability of finding
the given letter at all three is at most $1/\binom{m+2}3$.
Indeed their reduced operator is positive of trace one, commutes with
$\mathrm U(m)$ and acts by a scalar on the multiplicity-one
$\operatorname{Sym}^3\mathbb C^m$. Summing over the triples proves (8).

## 7. Moments and conclusion

Apply the comparison to the genuine free terms remaining after
§§3–4, retaining the zero-twist term $U_s$ at the hook. We only
have to check the scalar at $x=1,y=2$ by the
[positive twists](../odd-exterior/Proof.md#1-the-comparison),
[first twist](../occupied-splitting/Proof.md#5-the-first-positive-twist)
and [adjacent comparison](../adjacent-twists/Proof.md#1-the-result).

Use the moments of [the equality case §1](../mean-two/EqualMean.md#1-setup),
denoting them by $R,T,J$ on this remaining list, and $R_*,T_*,J_*$
on the entire virtual list in (3). Thus a copy of $U_i$ in twist $t$
contributes
$$
         (i+1)\,\big(1,t,i(i+2)+3st^2\big).
$$
It suffices that $12s^2(T-2R)\ge J$. The parity
$i\equiv s(t+1)\bmod2$ holds on the list by the homogeneous degrees.

The alternating cycle calculation in
[the equality case §2.1](../mean-two/EqualMean.md#21-its-moments)
applies with $|\rho|=s=m+2$ in place of $m$ and hence mean
$\mathbb E Z=s/m$. It uses only the large-$c$ identity and the first
two derivatives of the Gaussian expansion, valid also for twist $-1$.
Thus $R_*=d_\rho(m)$ as above, and
$$
  T_*/R_*=(s-1)\Pr(Z\text{ odd})-s/m,\qquad
  J_*\le 3s\big((s-1)T_*+(s+2)(s/m)R_*\big).
$$
Indeed the second cost is
$\mathbb E Z^2\le 3s/m$ by the
[trace formula (5)](../rank-compensation/Proof.md#3-bounding-the-second-moment)
with content sum at most $s(s-1)/2$. The absolute marked transposition
cost is at most $\mathbb E Z=s/m$, and the remaining terms are
nonpositive as in that calculation.

When $U',V'$ count zero and unit coordinates, $2U'+V'\ge m-2$.
Transferring one unit to each possible zero receiver as in that same
proof gives $s\mathbb E U'\le 2m\mathbb E V'$. The initial charge is
the donor value, and the sum of possible donor charges per output
unit receiver is at most $(s-1)+(m-1)=2m$. Hence
$$
      T_*/R_*\ge (m+1)\frac{(m-2)(m+2)}{m(5m+2)}-\frac{s}{m}.
$$
Subtracting the terms already compared in §§3–4 gives
$$
 R\le R_*,\qquad J\le J_*,\qquad
 \frac T{R_*}\ge\frac{T_*}{R_*}
                  -s^2\frac{21}{10\binom s3}-\frac3{m^2}.
$$
Indeed for a copy of $U_i$ in $C_j$, $h=s-j\ge2$, its virtual
contribution per dimension to $R_*,T_*$ is $s,s(h-1)-1$.
Its last moment per dimension is
$$
 s\,i(i+2)+(s+1)s(s+2)+3s\big((s+1)(h-1)^2-h^2\big)\ge0
$$
by additivity of normalized second moments under tensor product.
Use (8). The hook comparison removes the late generator and
$U_0+U_2$ at twist one from the net list, of combined first moment
three. Here $R_*=\binom{2m+1}{m+2}\ge m^2$.

Consequently it suffices that
$$
 \frac34\left((m+1)\frac{(m-2)(m+2)}{m(5m+2)}-\frac{s}{m}\right)
      \ge 2+\frac{s+2}{4m}+\frac{21s^2}{10\binom s3}+\frac3{m^2}.
$$
At $m=24$ the margin is $3677/488000$. The left side increases
and the right side decreases thereafter. This proves (1). $\square$

## Reproduction

Run with assertions enabled in Python 3.10 or later. The only new
finite computation in this proof checks (6) in three degrees.

~~~sh
python3 -B first_scalar.py | diff -u first_scalar.txt -
~~~
