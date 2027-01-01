# A first-cohomology row with nonzero multiplication

Work over the complex numbers in the [occupied notation](../mean-two/GeneralRow.md)
and use $U$ for the binary space, $U_j=\operatorname{Sym}^j U$.
Write $[j]=U_{j-1}$ and $G(n,p)=\operatorname{Sym}^p U_n$.
Suppose
$$
 s=m+2\ge50,\quad \ell(\nu)=m,\quad |\nu|=2m+3,\quad
 \rho=\nu-(1^m),\quad k=\ell(\rho),\quad
 q=\nu_1\ge5,\quad N=\sum_i(\nu_i-2)_+\ge15,\quad k\ge5 .
$$
Then $|\rho|=s+1$, $k=s+1-N$ and $q\le s+3-k\le s-2$.
Put $a=s+x$, $b=s+y$, $0\le x<y$.

**Proposition.** Assume that $P_{s,c}=K_{s,c}$ at $c\ge s$.
Then
$$
                       G(a,y)P_{s,a}\succeq G(b,x)P_{s,b}.                  \tag{1}
$$

As in [the equality case §2](../mean-two/EqualMean.md#2-a-free-decomposition-at-the-minimal-site-count),
removing a determinant identifies $P_{s,c}$ for $c\ge s$ with the
transverse $\rho$ shear kernel on $s$ alternating sites of degree $c-1$.
We use the alternating construction also at smaller $c$, with $k$
transverse letters $X$. We will need the way its first cohomology
behaves under multiplication by multilinear binary forms.

## 1. No positive shuffles on alternating sections

Set $C_*=N-q+2$. If the first cut in the
[shuffle formula](../neighboring-tails/Proof.md#31-shuffles-at-a-fixed-inner-degree)
is zero but the final cut $t$ is positive, the length outside
the leading coordinate, measured in boxes, is at most
$|\rho|+q-3=s+q-2$. The size after the first two remaining entries
is at most $|\rho|-\rho_1=k-1+C_*$ since we may discard $\rho_1-1$
and the inserted entry. Among $s$ distinct monomials after setting
the leading coordinate equal to one, write $1-e$ for the constant
count, $k+1-l$ for the number of linear terms and $d$ for the number
of terms of degree at least three. Thus
$$
        2s-k-3+2e+l+d\le s+q-2,\qquad 2e+l+d\le4-C_*.
$$
Among the $N-3+e+l-d$ quadratics, at most three use just the first
two remaining letters. The linear terms already consume at least
$k-1-l$ letters outside those two, so
$N-3+e+l-d\le3+C_*+l$ and $N\le10$, impossible.

At positive first cut $i$, the first entry is $q-3$, and
$$
                   s(c-1)\le s+1+2(q-3)-2=s+2q-7<3s .
$$
At $c=1,2$ the exterior space is zero by $k+2<s$. At $c=3$, a
single coordinate in a set of distinct quadratics occurs at most
$k+3$ times. Hence
$$
                s+7\le2q,\qquad q-3\le k+3=s+4-N,
$$
giving $2q\le s+9$ and $C_*\le2$. Both inserted entries must be
at least $q-5$ by their summed lower bound $2s-(s+1)+i+t\ge s+1$.
If $t\ge2$ the last inserted entry is at most
$\rho_2\le1+C_*\le3$, impossible. Thus $i=t=1$ and each of the
first three entries is at least $q-5$. The sum of their deficits
from $k+3$ is at most eight, since $k+3-(q-3)\le2$ and the two
inserted entries have combined deficit from $q-3$ at most two.
Among the $3k+3$ quadratics on $k+2$ letters meeting at least one
of those three letters at most eight can be omitted. But
$s\ge3k-5$ and $k\ge q-6\ge(s-5)/2$ force $s\le25$, impossible.

## 2. The row of line cohomology

Use the alternating complex of
[the two-box calculation](../two-above-mean/TwoFirst.md#2-one-extra-row) on the
product of $s$ binary lines. At shear cochain degree $u$ the
transverse degrees $d_i\ge0$ sum to $s+1-u$ and the line twists
are $c-1-d_i$. The shear differential replaces a transverse letter
by a binary letter and wedges with its shear dual. At negative
$c$ all nonzero terms have sheaf degree $s$. At zero they also
require $d_i\ge1$ at every site, leaving either one double or
one shear dual in addition to the singletons. The site sign and
the line cohomology sign cancel on those singletons. The resulting
transverse types have length at most two, so the entire twist is absent.

At $c\ge1$ at most $c$ of the $d_i$ vanish since their line
sections are $U_{c-1}$ and must alternate. At $c=1$ no singletons
are possible, so even the minimum total degree exceeds the budget.
For $c\ge2$ two or more sites with first line cohomology would
require total transverse degree at least $s-c+2c>s+1$.

At one such site the degree is at least $c+1$. Put $j=s-c-1$.
The complete list for this line cohomology row is
$$
\begin{array}{c|c|c|c|c}
   u &\text{exceptional degree}&\text{zeros}&
                    \text{singletons}&\text{other doubles}\\ \hline
   1 & c+1 & c   & j   & 0\\
   0 & c+2 & c   & j   & 0\\
   0 & c+1 & c-1 & j+1 & 0\\
   0 & c+1 & c   & j-1 & 1 .
\end{array}
$$
The exceptional degree cannot exceed $\rho_1=q-1$, hence
$c\le q-2$. At $c=2$ the regular double has zero line cohomology,
and the singletons are alternating in $X$ itself, impossible
since $j=s-3>k$. We take $c\ge3$ below.

**Surjectivity.** The differential from the last two terms alone
onto the degree-one term is surjective.

To see this, omit the common $\operatorname{Sym}^{c+1}X$ and take
the transverse $\rho$ multiplicity only after the calculation.
Let $r=c-1$, $Y=U_{r-1}$ and $B=Y\otimes X$. The $c$ zero sites
supply a trivial factor $\bigwedge^c U_r$ on $\mathrm{SL}_2$.
After identifying the factor for $c-1$ zero sites with $U_r^*$
by this determinant, the map is
$$
 (U_r^*\otimes\textstyle\bigwedge^{j+1}B)
   \ \oplus\ (U_{r-2}\otimes\operatorname{Sym}^2X
                                 \otimes\bigwedge^{j-1}B)
    \longrightarrow U^*\otimes X\otimes\bigwedge^j B .                    \tag{2}
$$
The first summand differentiates a singleton into the missing zero
site. The second differentiates the ordinary double into a singleton.
Differentiating the exceptional site goes into a line of twist $-1$
and differentiating any extra singleton with all zero slots already
present would exceed their dimension.

Use the binary monomial basis normalized by square roots of factorials,
so multiplication $a_i^*$ by binary variable $i$ and differentiation
$a_i$ in that variable are adjoints, $i=1,2$. All their matrices
are real. Use exterior multiplication $\epsilon_{y\alpha}$ and its
adjoint $\iota_{y\alpha}$ for a basis element $y\otimes e_\alpha$
of $B$, with $y$ running through the chosen basis of $Y$ and
$e_\alpha$ through an orthonormal basis of $X$.
Write a vector of the target as $(w_{i\alpha})$.

Up to nonzero constants the adjoints of the two maps in (2) are
the vector $A$ and the part symmetric in $\alpha,\beta$ of $Z$
given by
$$
 A=\sum_{i,y,\alpha} a_i^*y\otimes\epsilon_{y\alpha}w_{i\alpha},
 \qquad Z_{\alpha\beta}=\sum_{i,y}a_i y\otimes\iota_{y\alpha}w_{i\beta}.
$$
The first factor in $A$ is written in the dual monomial basis.
These expressions follow by alternating the singletons and using
the adjoints of the binary multiplications on the affected sites.
The factor in $A$ is the transpose of the functional obtained by
filling the missing zero slot.

The exterior anticommutator and $a_i a_l^*=\delta_{il}+a_l^*a_i$
give
$$
 \begin{aligned}
 \|A\|^2
  &=\tfrac12 r(r+1)\|w\|^2
     -\sum_{i,y,\alpha,\beta}
          \langle\iota_{y\beta}w_{i\alpha},\iota_{y\alpha}w_{i\beta}\rangle
     -\sum_{\alpha,\beta}\langle Z_{\alpha\beta},Z_{\beta\alpha}\rangle\\
  &=\tfrac12 r(r-1)\|w\|^2+
      \sum_{i,y}\Big\|\sum_\alpha\epsilon_{y\alpha}w_{i\alpha}\Big\|^2
     -\sum_{\alpha,\beta}\langle Z_{\alpha\beta},Z_{\beta\alpha}\rangle .
 \end{aligned}                                                              \tag{3}
$$
Indeed in the first positive term
$\sum_y\langle a_i^*y,a_l^*y\rangle=\delta_{il}r(r+1)/2$.
In the cross term use
$\langle a_i^*y,a_l^*y'\rangle
=\delta_{il}\delta_{yy'}+\langle a_l y,a_i y'\rangle$.
If the symmetric part of $Z$ vanishes, its contribution to (3)
is nonnegative. Since $r\ge2$, a common kernel vector of the
two adjoints vanishes. This proves surjectivity.

## 3. The multiplication on cohomology

The sections row has no positive cohomology by §1. Thus the only
higher hypercohomology at $c\ge1$ is in degree one, denoted $C_c$,
and is canonically the kernel at $u=0$ of the row in §2. All
statements here are compatible with multiplication by $U_s$, the
symmetric multilinear binary forms. Surjectivity in §2 shows that
projection from $C_c$ onto the entire exceptional degree-$c+2$
term is onto. This term has character
$$
     U_1\otimes W_c,\qquad
 W_c=\operatorname{Hom}_{\mathrm{GL}(X)}
   \big(\mathbf S_\rho X,\operatorname{Sym}^{c+2}X
                              \otimes\bigwedge^j B\big).
$$
The first factor is $H^1(\mathcal O(-3))$. Let $L_c$ be the
kernel of this projection, so, as characters,
$C_c=U_1 W_c+L_c$.

The graded module $C=\bigoplus C_c$ over $\mathcal R=\operatorname{Sym} U_s$
has the following properties.

* $U_s$ kills each $L_c$ and carries $C_c$ into $L_{c+1}$.
  Indeed the line twist $-2$ moves to $-1$, and $-3$ moves to
  $-2$ at the only possible exceptional site.
* Write $J_c$ for the image of $U_s C_c$ in $L_{c+1}$.
  Then $J_c\preceq U_{s-1}W_c$. For a pure multilinear form $\xi^s$,
  the exceptional factor uses multiplication by $\xi$ on
  $H^1(\mathcal O(-3))$, which is contraction into
  $H^1(\mathcal O(-2))$ by Serre duality. The other sites use
  $\xi^{s-1}$. Thus the entire multiplication factors through
  $U_s\otimes U_1\to U_{s-1}$ on the first two factors, since
  pure powers span.
* $W_c=0$ unless $3\le c\le q-3$. The upper bound follows from the
  exceptional degree, and the lower bound from the small twists in §2.

## 4. Accounting for the syzygies

Write $H$ for the graded degree-zero hypercohomology and use Tor over
$\mathcal R$ against the residue field.
In the [base-point-free Koszul argument](../mean-two/GeneralRow.md#5-why-the-relations-separate),
every $\operatorname{Tor}_{i+2} C$ at column $-i-2$, $i\ge0$, maps
injectively on page two into the bottom $\operatorname{Tor}_i H$.
Indeed a row at height at least $s$ cannot reach that column of
height one. At $i>0$ this exhausts the bottom by acyclicity.
The remainder at $i=0$ is genuine, with generator degrees from
two to $s$ since the twist zero vanishes and the high rows come only
from negative twists. Also $\operatorname{Tor}_2 C$ has generator
degrees at most $q$ by the Koszul terms and $C_c=0$ at $c>q-2$.
Thus $H$ is generated by degree $s$.

In the Hilbert series of $H$ we obtain a genuine free part and
the Euler expression for the second syzygy of $C$. At degrees
$\ge s$ the latter uses just
$\operatorname{Tor}_1 C-\operatorname{Tor}_0 C$ as numerator
since $C$ itself vanishes there. This numerator is
$$
        \sum_c C_c(U_st^{c+1}-t^c)-\sum_c Q_c t^{c+2},                     \tag{4}
$$
where $Q_c$ is the image of
$\bigwedge^2 U_s\otimes C_c\to U_s\otimes C_{c+1}$, hence
$Q_c\preceq U_sJ_c$. Indeed the other images
$U_s\otimes C_c\to C_{c+1}$ cancel in the Tor difference.
Here $t$ is the internal-degree variable, so a numerator $t^g$
contributes $G(s,c-g)$ at degree $c$.

## 5. Comparison

At $x=0$ use generation, and at even gap the
[quotient transfer](../even-gap-transfer/Proof.md#3-one-map-at-all-twists).
Now take $1\le x<y$, $D=x+y$ odd, and use $D_h$ as in
[the contracting comparison](MarkedString.md).
A numerator $t^c$ gives $D_{s-c}$ in (1).
The genuine free part works by the
[positive twists](../odd-exterior/Proof.md),
[first twist](../occupied-splitting/Proof.md#5-the-first-positive-twist)
and [adjacent twists](../adjacent-twists/Proof.md).
At the adjacent gap only a scalar loss could occur at twist one.
This is excluded by odd parity of $ab-|\nu|$, since each free
summand has the homogeneous binary parity.

Write $L_c=J_{c-1}+L'_c$ as characters. The $L'_c$ terms in (4)
contribute
$$
                    L'_c(U_s D_{h-1}-D_h),\qquad h=s-c .
$$
These are genuine by the
[second syzygy comparison through degree three](../two-above-mean/TwoFirst.md#3-the-shifted-syzygies-through-shift-three),
since $3\le c\le q-2\le s-4$.

At each $W_c$ retain the $J_c$ part at degree $c+1$ and the
$Q_c$ term of (4) along with it. Together these contribute
$$
\begin{aligned}
 &W_c\big([s+2]D_{h-1}-[2]D_h\big)\\
 &\qquad +(U_{s-1}W_c-J_c)D_{h-1}
                   +(U_sJ_c-Q_c)D_{h-2} .
\end{aligned}
$$
This uses $U_1U_s=U_{s+1}+U_{s-1}$. The first line works by
[the contracting comparison](MarkedString.md) with $v=2$ since
$3\le c\le q-3$. The second line is genuine by the image
bounds and the positive twists since $h-2\ge2$.
This proves (1). $\square$
