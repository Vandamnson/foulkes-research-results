# Carrying scalar exponents in the ordinary Foulkes comparison

Research draft, 1 January 2027. Work in characteristic zero. The proof uses earlier project drafts. Independent mathematical review and formal verification are pending.

Let $b\ge a\ge4$, $\lambda=(A,B,\nu)\vdash ab$, and write
$$
 \begin{aligned}
 S_b&=[s_\lambda]h_a[h_b],& T_b&=[s_\lambda]h_b[h_a],\\
 q&=\lambda_3=\nu_1,& E&=a-1-q,\qquad K=B-a-1 .
 \end{aligned}
$$
Use zeros for absent parts. A failure means $S_b>T_b$.

## 1. Statements

**Proposed theorem.** There are absolute constants $C,a_0$ such that for $a\ge a_0$, uniformly in height and gap, and $B>a$,
$$
 \boxed{\qquad
         E\ge\max\{C(\log a)^3,\ 2(B-a)/a\}
                  \quad\Longrightarrow\quad S_b\le T_b .
       \qquad}                                                       \tag{1}
$$
The logarithm is natural. Neither constant is evaluated. The second term is the precise midpoint for the binary strings used below. The comparison also holds with $E+1$ in place of $E$ **in that second test** if $q$ is even and $2B+|\nu|\le a^2-1$.

The following separate alternative has no growth condition on $E$. For $\ell(\lambda)\le a$ pad $\nu$ to length $a-2$ and put
$$
       M=\frac{1}{a}\min_{z\in\mathbb R}\sum_{i=1}^{a-2}|\nu_i-z| .
$$
One may replace $E\ge C(\log a)^3$ by $M\ge C\log a$, increasing $C,a_0$ if needed, with the same midpoint test and even variant.

For example, if $K$ is comparable to $a$, the [extra-row estimate](../extra-complementary-row/Proof.md) requires a deficit of order $a^{1/3}$. Here order $(\log a)^3$ suffices, and if the lower rows vary enough the midpoint alone suffices. The argument is about multiplicities. It gives no injectivity claim for the canonical Foulkes–Howe map.

### A family at equality

Let $a$ grow through odd integers, $b=a+1$, and take $E\equiv2\pmod4$ with $E=o(a)$ and $E/(\log a)^3\to\infty$. Put
$$
          q=a-1-E,\qquad B=a+aE/2,\qquad
          \lambda=(B+2q,B,q^{a-2}).
$$
This is a partition of $ab$, with all $a$ rows present, $M=0$ and $2(B-a)=aE$. Since $b$ and every part are even, the [real square argument](../short-row-prefix/Proof.md#3-a-finite-example-and-a-family) gives $S_b>0$. In this family $E/(K^2/a)^{1/3}\to0$.

## 2. Reduction to a scalar estimate

Suppose there are failures with $a\to\infty$ and $B>a$ satisfying
the midpoint test. Put $e=E$, except that when the midpoint test
requires the even variant use $e=E+1$. Thus
$$
      2(K+1)\le ae,\qquad q\le a-1.
$$
Pieri and diagonal equality give $\ell(\lambda)\le a$, $b>a$.
By the [polynomial-gap corollary](../corner-response/Proof.md#1-statements),
for every fixed $\eta>0$ at most $a^{o(1)}$ rows through row $a$
are shorter than or equal to $(1-\eta)a$ (use a smaller positive
$\eta$ in that estimate if necessary). In particular $q\sim a$,
$e=o(a)$, and $\ell(\nu)\sim a$. By the [covering criterion](../all-height-excess/Cover.md),
since the boxes below row one to the right of column $a$ all lie
in row two, a failure requires $2(K+1)\ge1+\ell(\nu)$. Hence
$K\ge a/4$ eventually.

Put $n=a+1$, $N=a-1$. Write $\mathcal U_j$ for symmetric
centered highest polynomials on $j$ sites in lower type $(B,\nu)$,
and $\mathcal F_{j,d}$ for those of degree at most $d$ at each
site. By [homogenization](../all-height-excess/Cover.md#1-two-vanishing-conditions)
and multiplication by the pure first-letter generator as the number of
sites increases,
$$
 S_b\le\dim\mathcal U_a,\qquad T_b\ge\dim\mathcal F_{n,a}.
$$
For $e=E$ the smaller cap has first-row margin
$$
 n(a-1)-2B-|\nu|
   \ge a(E+1)-2E-2K-5\ge a-2E-3>0
$$
eventually. In the even extension the left side is nonnegative
directly by hypothesis. Thus both restored labels at $n$ sites
are legal, and at cap $a$ the margin is at least $n$.

Let $U_j$ be the permutation representation, $V_j$ its sum-zero
space, $P_d(j)=\operatorname{Sym}^d U_j$, $W_j=S_\nu V_j$.
Write $\langle X,Y\rangle_j=\dim(X\otimes Y)^{\mathfrak S_j}$.
As in [Center](Center.md), $R_u^{\le e}(a)$ is the degree-$u$
space of scalar polynomials invariant under simultaneous translation
and with degree at most $e$ at each site. Consider
$$
       Z(D)=\langle U_N\otimes P_D(N),W_N\rangle_N,\qquad
       Y(e)=\langle R_{K+1}^{\le e}(a),W_a\rangle_a .
$$

### The loss at cap $a-1$

Let $\mathcal D$ be the dual cokernel of centered restriction
$\mathcal F_{n,a-1}\to\mathcal U_a$ by adjoining a zero. We use
$$
                    \dim\mathcal D\le(K+2)Z(D).                       \tag{2}
$$
**One can always take $D=K$.** In [the extra-row proof, Section 2](../extra-complementary-row/Proof.md#2-restriction-one-unit-below-the-target-cap)
put $M'=K+1$ for the maximal residual degree and use $d_0=1$
at every positive residual degree $t$. In detail the singleton
divisibility exponent is $a-q=E+1$, so the residual degree is at
most $B-q-(a-q)=M'$. At $t>0$, [the alternated row generators](../missing-site/Row.md#1-column-alternation-with-restricted-lower-entries)
span every leading coefficient because the ideal of first powers of
the centered coordinates on the remaining labels contains the entire
positive-degree space. The degree-zero generator already spans
there. Descending on $t$ gives containment in the span of these
generators without a binary or exterior test. The paired row tests
in the linked proof then give at most $Z(t-1)\le Z(K)$ independent
functionals per positive $t$, and at most $\dim W_N^{\mathfrak S_N}
\le Z(K)$ at zero. These estimates use the missing-label condition
on the sum. The inequalities use the invariant linear form in the
permutation representation. There are $K+2$ degrees in all.

**A smaller $D$ at low density.** When $E\to\infty$ and
$K<aE/500$, we also use $D=K+1-\lfloor E/2\rfloor$.
This is the same [extra-row proof, bound (5)](../extra-complementary-row/Proof.md#2-restriction-one-unit-below-the-target-cap).
For clarity we check the conditions of the argument even though
the numerical hypotheses of its finite theorem can fail. We have
$M'>E$ eventually, since $K\ge a/4$ and $E=o(a)$.
At $u=M'-t<\lfloor E/2\rfloor-1$ the power $d_0=E-u$
is at most $t$ and at least $E/2$, so
$$
           2t+d_0\le 2(K+1)+d_0\le a(d_0-1).
$$
The exterior support parameter $E+1-2u$ is positive, is less
than $\ell(\nu)\sim a$, and gives $a-2u\le a$ on adding $q$.
These are the binary and exterior inequalities in the descending
step. All other positive degrees use $d_0=1$, and $t-d_0\le D$
in both ranges. The leading coefficient and paired tests are as above.

### The gain at cap $a$

The [marked-site theorem](../marked-restriction/Proof.md#1-the-restriction-theorem),
applied with $n$ sites and cap $a$, gives
$$
        \dim\mathcal F_{n,a}-\dim\mathcal F_{n,a-1}\ge Y(e).          \tag{3}
$$
Indeed the scalar degree on the $a$ unmarked sites is $B-a=K+1$.
The transverse degree at any site and the degree under a transverse
shear are at most $q$ by horizontal Pieri. Thus the total cap there
is at most $q+e$. For $e=E$ this is $a-1$, so the boundary
condition is vacuous. For $e=E+1$ the terms at degree $a$ at one
site necessarily have transverse degree exactly $q$ there. In
the matching test of that theorem, setting the marked transverse
vector to $v$ and shifting the others by $s_i v/2$ leaves
only degree $q$ in $v$. Indeed all positive contributions
from shifts have degree above $q$ and vanish, since the common
vector can occur in at most one box per column. This applies with
the scalar factors retained. Hence the boundary polynomial is even
when $q$ is even, as required.

By (2) and (3) it suffices to show
$$
                    Y(e)\ge (K+2)Z(D).                              \tag{4}
$$
Indeed $\dim\mathcal F_{n,a-1}+\dim\mathcal D\ge\dim\mathcal U_a$.
In particular this approach compares to the full unrestricted
centered space on $a$ sites.

## 3. Proof of the scalar comparison

If $M\ge C_0\log a$ for a sufficiently large absolute $C_0$,
[the variation estimate](Variation.md) gives (4) with $D=K$,
using $e$ in place of its scalar cap $E$. This proves the
second assertion by contradiction. We may now suppose $M<C_0\log a$.

For (1), if the asserted constants did not exist we could choose
failures satisfying the midpoint test with $a\to\infty$ and
$E/(\log a)^3\to\infty$. Put $Q=\lfloor19a/20\rfloor$ and
$L=\max(1,\#\{i\le a-2:\nu_i\le Q\})$. A median of these $a-2$
rows is asymptotic to $a$ by the reduction in Section 2. Thus
$$
          L=O(1+M)=O(\log a),\qquad L^2(1+\log a)=o(e).
$$
Use the [orbit comparison](Orbits.md) with $e$ as its scalar
parameter $E$. The complementing width $q$ is kept unchanged.
The proof there uses $q\ge Q$ and the bound on $L$. It works
also for $e=E+1$, in which case $K\ge ae/500$ eventually
since we invoke the even extension only when $2(K+1)>aE$.

More explicitly, write
$$
 \kappa=\frac{K}{ae},\qquad
 T=\lfloor e/10^5\rfloor,\qquad
 c=\lceil 3K/(2a)\rceil+26T .
$$
Take $D=K+1-\lfloor E/2\rfloor$ if $\kappa<1/500$, and $D=K$
otherwise. The proposition in Orbits gives for every fixed $P>0$
$$
     \sum_{j=0}^{K-2}\langle P_j^{\le c}(a),W_a\rangle_a
                                \ge K^P Z(D)                          \tag{5}
$$
eventually. In brief, the extra first row in the complementary
diagram records which old exponents have been combined at the
same new exponent. The [chain lemma](Stages.md) handles ties at
the top by restricting to groups of labels successively. Each step
makes room for the next part of the row.

We finish by keeping the per-site cap during centering.

* If $\kappa<1/500$, homogenize at cap $c$. The binary strings
  express $P_j^{\le c}(a)$ as a direct sum of the primitive
  spaces $R_u^{\le c}(a)$ for $0\le u\le\min(j,ac-j)$,
  with the sum empty if $j>ac$. For each such $u$ use the
  [invariant difference multiplier](../extra-complementary-row/Orbits.md#5-centering-without-exceeding-the-cap)
  of degree $K+1-u\ge3$. The result injects into
  $R_{K+1}^{\le e}(a)$ since $c+4(K+1)/a+5\le e$
  eventually. There are at most $(K+1)^2$ separate comparisons.
* If $\kappa\ge1/500$, then $K/a\to\infty$ and $K=o(a^2)$.
  Take $e_0=\lceil2(K+1)/a\rceil\le e$ and $m=e_0-\lfloor e_0/8\rfloor$.
  We have $c\le1.63K/a+1\le m$ eventually, as $m\ge1.75K/a$.
  The [binary covariant estimate](Center.md#4-choice-of-the-cap)
  bounds the entire left side of (5) by
  $2(am+1)^2(a(e_0-m)+1)Y(e)$, including at the midpoint.

Both losses are polynomial in $K$, so (5) implies (4). This
contradicts the assumed failures and proves the proposed theorem.
$\square$

The threshold on $E$ or the variation, and the midpoint constraint,
remain genuine restrictions of this argument. In particular the
unrestricted ordinary conjecture is open here.
