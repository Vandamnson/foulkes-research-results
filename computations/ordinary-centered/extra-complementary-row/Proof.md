# The extra row in the ordinary Foulkes comparison

Research draft, 1 January 2027. Work in characteristic zero. This argument uses earlier project drafts. Independent mathematical review and formal verification are pending.

Let $b\ge a\ge4$ and $\lambda=(A,B,\nu)\vdash ab$. Write
$$
 \begin{aligned}
   S_b&=[s_\lambda]h_a[h_b],& T_b&=[s_\lambda]h_b[h_a],\\
   q&=\lambda_3=\nu_1,& E&=a-1-q,\qquad K=B-a-1 .
 \end{aligned}
$$
Missing parts are zero. We call $S_b>T_b$ a failure.

## 1. Statements

**Proposed theorem.** For every fixed $\epsilon>0$ and all sufficiently large $a$, uniformly in the gap and the height, if $K>0$ then
$$
              \boxed{\quad E\ge(160+\epsilon)\,(K^2/a)^{1/3}
                                   \quad\Longrightarrow\quad S_b\le T_b .\quad}       \tag{1}
$$
In particular $E\ge c\sqrt K$ suffices for every **positive** constant $c$ for sufficiently large $a$ depending on $c$. For instance, if $K$ is asymptotic to $a$, (1) uses a deficit of order $a^{1/3}$. The [previous estimate](../short-row-prefix/Proof.md) uses order $\sqrt a$ there. The constants in this note are sufficient. We make no optimality claim.

**Finite theorem.** Let $b>a$, $K\ge1$, $\ell(\lambda)\le a$ and set
$$
 \begin{aligned}
   T&=\lfloor E/10\rfloor,\qquad &m_0&=\lfloor\sqrt T/4\rfloor,\qquad
   J=1+\#\{1\le i\le a-2:\nu_i\le a/2\},\\
   D&=8\lceil K/T^2\rceil,& R&=3T+\lceil K/T\rceil .
 \end{aligned}
$$
Require $T\ge1024$ before using these definitions, and pad $\nu$ by zeros. With natural logarithms, assume
$$
          \boxed{\qquad a\ge 512D R,\qquad
                           32 J^2\log(2a)\le m_0 .\qquad}           \tag{2}
$$
Then $S_b\le T_b$. In fact if $K\ge a/4$, the target at order $a+1$ with restored first row already dominates the unrestricted centered space on $a$ sites.

The asymptotic application of (2) has no explicit onset. The finite proof uses the covering criterion, the centered restriction and exterior support arguments, and the marked-site lifting theorem linked below. It does not use a bound for the rank of the canonical map.

**Why an extra row helps.** We measure the loss of restriction at cap $a-1$, one unit below the desired cap. At the last step from $a-1$ to $a$, complementing the transverse partition adds a row of length $q$ to the relevant module. The new row supplies room to regroup the scalar exponents so that they fit under the cap. We use minors to distinguish the resulting permutations. Merely counting unrestricted scalar powers at the final step would miss the cap constraint.

### A family satisfying the finite test

Let $v\ge128$ be even, $u=v^8$, and take
$$
 \begin{gathered}
    a=u^3+1,\qquad b=a+1,\qquad K=u^3,\qquad B=b+K,\\
    E=200u,\qquad q=u^3-E,\qquad
    \lambda=(ab-B-(a-v-2)q,\ B,\ q^{\,a-v-2}).
 \end{gathered}
$$
This is a partition of height $a-v$. Its first row is at least $B$, by direct substitution. All parts and $b$ are even. The [real square argument](../short-row-prefix/Proof.md#3-a-finite-example-and-a-family) shows that the source is positive. Here $E/\sqrt K=200/v^4\to0$, with a growing number of missing rows.

In (2), $T=20u$, $J=v+1$ and
$$
    D\le u/50+8\le u/48,\qquad R\le 60u+u^2/20+1\le u^2/19 .
$$
Thus $512DR<a$. Also $m_0\ge v^4$, and
$$
    32J^2\log(2a)\le 33v^2(2+24\log v)\le v^4
$$
at $v=128$ and thereafter by monotonicity of $(2+24\log v)/v^2$.

### Deriving (1)

The diagonal has equality and Pieri excludes more than $a$ rows in a failure. On a sequence of failures as in (1) with $a\to\infty$, use the [polynomial-gap corollary](../corner-response/Proof.md#1-statements). We have $q\le a$, and for every fixed $\epsilon>0$ at most $a^{o(1)}$ of the first $a$ parts are at most $(1-\epsilon)a$. Hence $q\sim a$, $E=o(a)$ and $J=a^{o(1)}$.

Since $q\le a$, the number of boxes below row one to the right of column $a$ equals $K+1$. By [the covering criterion](../all-height-excess/Cover.md), a failure requires
$$
                     2(K+1)\ge1+\ell(\nu)\ge a-J .                  \tag{3}
$$
Thus $K\ge a/4$ eventually, and (1) gives $E\gtrsim a^{1/3}$. In particular the logarithmic condition in (2) holds eventually. For $x=K/T^2$,
$$
          DR\le8(1+x)(4+x)T=8(4T+5K/T+K^2/T^3).
$$
We have $T\sim E/10=o(a)$ and $K=O(\sqrt{aT^3})$, hence $K/T=o(a)$. Thus
$$
       \limsup \frac{512DR}{a}
            \le 4096\left(\frac{10}{160+\epsilon}\right)^3<1.
$$
This contradicts the finite theorem. For the assertion at $E\ge c\sqrt K$, any failure sequence would have $E=o(a)$ as before and so $K=o(a^2)$. Therefore $(K^2/a)^{1/3}=o(\sqrt K)$ and (1) applies.

## 2. Restriction one unit below the target cap

Assume the finite hypotheses. Equation (3) and $J\le m_0\le a/4$ give the conclusion at $K<a/4$, so take $K\ge a/4$. We use
$$
  10T\le E\le11T,\qquad T\le a/(3\cdot512D),\qquad
        a/4\le K\le aT/(512D),\qquad \ell(\nu)\ge a-J-1 .
                                                                    \tag{4}
$$
For $N=a-1$, put $n=a+1$. Let $\mathcal U_j$ be the symmetric centered highest polynomials on $j$ sites in lower type $(B,\nu)$, and $\mathcal F_{j,d}$ the subspace with each site of degree at most $d$. See [Cover, Section 1](../all-height-excess/Cover.md#1-two-vanishing-conditions). Then
$$
             S_b\le\dim\mathcal U_a,\qquad
             T_b\ge\dim\mathcal F_{n,a}.
$$
The second bound uses homogenization and multiplication by the pure first-letter generator when increasing the number of sites. Both labels for $n$ sites at caps $a-1,a$ are legal, since
$$
  n(a-1)-2B-|\nu|
       \ge a(E+1)-2E-2K-5\ge n
$$
by (4). We show $\dim\mathcal F_{n,a}\ge\dim\mathcal U_a$.

Let $\mathcal D$ be the dual cokernel of centered restriction $\mathcal F_{n,a-1}\to\mathcal U_a$ by adjoining a zero. Use $U_j$ for the permutation representation, $V_j$ for its sum-zero space, $P_d(j)=\operatorname{Sym}^d U_j$, $W_j=S_\nu V_j$. Write $\langle X,Y\rangle_j$ for the invariant dimension of $X\otimes Y$. Set
$$
                M=K+1,\qquad F=\lfloor E/2\rfloor,\qquad d_*=M-F .
$$
We will prove
$$
         \dim\mathcal D
          \le (M+1)\langle U_N\otimes P_{d_*}(N),W_N\rangle_N .      \tag{5}
$$

This uses [the paired row tests](../missing-site/Row.md), abbreviated
Row, at one smaller cap. We explain the change to the power test,
which no longer needs estimates on simultaneous powers. In particular
we do not assume the numerical hypotheses of the proposition in Row.

Use $V=V_n$ with centered covectors $\ell_i=e_i-\mathbf1/n$ and
$H_z=\ker\ell_z$. We identify vectors and covectors by the
permutation metric. Put
$$
                 P=a-q=E+1,\qquad p=B-q=P+M .
$$
[The cap expansion](../double-power/Cap.md) applies with the
coefficient extractions of degree at least $a$ at a marked site
$z$, hence scalar divisibility by $\ell_z^P$. Concretely every dual
defect is a sum $G=\sum_z G_z$ of an equivariant family satisfying
the determinant exchanges at each $z$. There are $p$ singleton
columns and $q$ other columns. Every raw coordinate of the sum misses
at least one of the $n$ labels, by restriction. The scalar expansion
of $G_z$ in the singleton positions uses $\ell_z^{p-t}$ times a
residual coefficient of degree $t$ on $H_z$ for $0\le t\le M$.
At the largest such $t$ the coefficient has $\ell_z$ in every other
column by exchange. After these are removed it lies in
$\operatorname{Sym}^t H_z^*\otimes S_\nu H_z^*$.

For $1\le t\le M$ write $u=M-t$ and take
$$
    d_0=\begin{cases} E-u,&u<F-1,\\ 1,&u\ge F-1,\end{cases}
    \qquad s=t-d_0 .
$$
Thus $1\le d_0\le t$ and $s\le M-F=d_*$.
Take the same high generators as [Row, §1](../missing-site/Row.md#1-column-alternation-with-restricted-lower-entries):
column-alternate the row tensors
$$
       \ell_z^{P+q+u}\ell_i^{d_0}\psi\otimes\Psi,\qquad
       i\ne z,\quad \psi\in\operatorname{Sym}^s V,\quad
       \Psi\in S_\nu(V\cap(e_z-e_i)^\perp),
$$
then average. At $t=0$ take $\ell_z^B\otimes\Psi$ with arbitrary
$\Psi\in S_\nu V$ and likewise alternate and average.
Their span $\mathcal H$ need not have the missing-label property.
The leading coefficients span the subspace with scalar part in
the ideal of $d_0$-th powers of centered coordinates on $H_z$,
and at $t=0$ the entire leading space. Indeed at equality of
the single-site exponent in the singleton positions all $q$
other columns must use $\ell_z$, and the indicated orthogonal
complement maps isomorphically to $V/\langle\ell_z\rangle$.
This is exactly the alternating calculation of Row.

We show $\mathcal D\subseteq\mathcal H$. Work with a representative
marked family of maximal residual degree $t$, whose sum differs
from a missing-label tensor by an element of $\mathcal H$.
If $t=0$ or $d_0=1$ all leading coefficients can be removed.
Otherwise $u\le F-2$. Put
$$
                d=E-u,\qquad L=P+u-d=1+2u,\qquad Q=n-L=a-2u .
$$
Evaluate the nonsingleton columns on coordinate wedges whose union
has size at least $Q$. Fill $L$ singleton slots with centered
coordinate vectors so that all $n$ labels are used, repeating if
necessary. The missing-label tensor then vanishes. Equivalently
differentiate the diagonal scalar polynomial $L$ times in those
directions, leaving total degree $t+d$.

The term at each $z$ of the marked family retains a factor $\ell_z^d$.
The high generator error in the singleton slots before differentiation
has either degree at least $P+E$ on a pair or at least $P+F-1$
on a single label, since at most $q$ prescribed entries can leave
the first group of singleton positions. Thus after differentiation
every such term has either degree at least $2d$ on a pair, or
strictly more than $d$ on a single label. It may be assigned to
a factor $\ell_j^d$ so the remaining factor vanishes on $H_j$
modulo the other $d$-th powers. This follows by taking any exponent
above $d$, or in a tie keeping the other $d$-th power.

We therefore have a relation $\sum_j\ell_j^d T_j=0$.
By [the binary string calculation](../simultaneous-powers/Defect.md#2-near-a-second-site),
each $T_z$ restricts to zero on $H_z$ modulo the other $d$-th powers.
Indeed the other $\ell_j$ freely generate before taking that quotient
and multiplication by their sum to power $d$ there is injective
from degree $t$ since $2t+d\le(n-1)(d-1)$. This holds here by
$5T\le d\le11T$, $t\le K+1$ and (4). In the marked term only differentiating
the pure power $L$ times can survive the restriction after division
by $\ell_z^d$. Its multiplier is nonzero since the centered coordinates
have nonzero pairings with one another. Thus every indicated leading
evaluation vanishes modulo the ideal.

For clarity, on the $a$ labels other than $z$ this gives vanishing
on tuples of differences of union size at least $Q$, by contracting
each nonsingleton wedge against $\ell_z$ on these labels.
Set $r=Q-q=E+1-2u$. One has $1\le r$, $r+q\le a$ and
$r<\ell(\nu)$ by (4). The [dual exterior support lemma](../simultaneous-powers/Support.md)
now gives support at most $r-1$ on the quotient. This is zero because
the first transverse column by itself needs $\ell(\nu)$ labels.
Consequently the whole leading scalar coefficient is in the ideal
of $d_0$-th powers and can be removed by the generators. In making
this subtraction we retain each term with its own mark, so the
condition on the sum modulo $\mathcal H$ is preserved. Descending
on $t$ proves the inclusion.

For $G\in\mathcal D\subseteq\mathcal H$, its inner products with
the generators determine it. [Row, §§3–4](../missing-site/Row.md#3-the-paired-row-tests)
give at most $\langle U_N\otimes P_s(N),W_N\rangle_N$ independent
tests for each $t>0$ and $\langle\mathbf1,W_N\rangle_N$ at zero.
To recall why, evaluate the prescribed first-row entries on
$\ell_z,\ell_i$ after first-row symmetrization at positive $t$.
A remaining coordinate misses some outside label $j$. Expanding
in $e_k-e_z$ for $k\ne z$ expresses the residual tensor as a sum
of tensors on the centered spaces omitting $j$. Projecting the
lower rows orthogonally away from $e_z-e_i$ preserves each such
space. Under the stabilizer of $z,i,j$, the remaining scalar space
before symmetric power is $U_N$ restricted to $\mathfrak S_{N-1}$
and the transverse space is the restriction of $V_N$. Frobenius
reciprocity gives the bound. At zero, prescribe all singleton
slots on $\ell_z$ first, use the same omission, then contract the
remaining columns with $\ell_z$, leaving $V_N$ on the unmarked
and unomitted sites. Multiplication by the invariant linear form
lets us replace $s\le d_*$ by $d_*$. This proves (5).

## 3. Paying for the defect at cap $a$

The [marked-site theorem](../marked-restriction/Proof.md#1-the-restriction-theorem)
for the last step of the *inner* cap on the $n=a+1$ sites gives
$$
 \dim\mathcal F_{n,a}-\dim\mathcal F_{n,a-1}
                \ \ge\ \langle R_{K+1}^{\le E}(a),W_a\rangle_a ,
$$
where $R_j^{\le E}$ consists of scalar polynomials of degree $j$
killed by simultaneous translation, of degree at most $E$ per site.
Indeed the scalar degree on the remaining sites is $B-a=K+1$.
The individual transverse degrees and the shear degree are at most
$q$ by horizontal Pieri, so the total cap there is at most
$E+q=a-1$. In particular the pairwise matching condition is vacuous.
The first-row gap needed for lifting holds by Section 2.

In [the scalar orbit comparison](Orbits.md) we show that
$$
   \langle R_{K+1}^{\le E}(a),W_a\rangle_a
     \ge (K+2)\langle U_N\otimes P_{d_*}(N),W_N\rangle_N .            \tag{6}
$$
Here the one additional site in the pairing introduces a long row after complementing. The [flag interpolation lemma](Flags.md) uses that row to pay for the grouping of scalar exponents.

Combining (5) and (6) proves
$$
          \dim\mathcal F_{n,a}
        \ge\dim\mathcal F_{n,a-1}+\dim\mathcal D
        \ge\dim\mathcal U_a .
$$
This proves the finite theorem. $\square$

For the unrestricted question the hypothesis on the third row is substantial. The method leaves open, for instance, sequences with $a-1-\lambda_3$ bounded while the second-row excess grows. No formal verification or proof of the full conjecture is claimed.
