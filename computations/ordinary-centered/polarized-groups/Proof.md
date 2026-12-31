# Taking letters from several donors into interchangeable sites

Research draft developed with OpenAI Codex. Work over $\mathbb C$.
Independent mathematical review and formal verification are pending.

## 1. One symmetric receiver space

Write $V_n=\operatorname{Sym}^n V$ with $0<\dim V<\infty$. Use
$t$ sets of donor letters $x_1,\ldots,x_t$ and a new polynomial
algebra whose space of generators is $W=V_t$. In coordinates define
$$
  F=\sum_{a_1,\ldots,a_t}
     [v_{a_1}\cdots v_{a_t}]\,
     \partial_{x_{1,a_1}}\cdots\partial_{x_{t,a_t}}.                 \tag{1}
$$
Here $v_a$ is a basis of $V$. Each bracket denotes **one** generator
of $\operatorname{Sym} W$. The operation is equivariant, being
polarization in the separate factors followed by multiplication in a
symmetric power. The brackets created by (1) commute with those already
present.

**Theorem 1.** For $r\ge0$, $g\ge1$, suppose the $t$ final donor
degrees can be ordered with
$$
                         d_j\ge r+j-1 .
$$
Then
$$
 F^g:\ \bigotimes_{j=1}^t V_{d_j+g}\ \otimes\operatorname{Sym}^r W
 \ \longrightarrow\
 \bigotimes_{j=1}^t V_{d_j}\ \otimes\operatorname{Sym}^{r+g} W
                                                                    \tag{2}
$$
is injective. In particular for $d\ge r+t-1$ and every
$\tau\vdash t$ there is an injection
$$
 \mathbf S_\tau(V_{d+g})\otimes\operatorname{Sym}^r V_t
   \lhook\joinrel\longrightarrow
 \mathbf S_\tau(V_d)\otimes\operatorname{Sym}^{r+g} V_t .           \tag{3}
$$
For $r=0$ this is the familiar extraction of one symmetric column at
a time, as in [the linear presentation, Lemma 2](../cartan-relations/Presentation.md).
For $t=1$ it is a two-position $\mathfrak{sl}_2$ transfer. Here the
number $g$ can grow without changing the bound on the final degrees.
The proof uses one extra copy of $W$ to reduce (2) to these two facts.

**Proof.** Write $F_y$ for (1) with an initially empty set $y$ of
bracket generators and write $F_z$ for (1) in the original generators
$z$. We use two elementary observations.

* When the $y$ degree is zero, one application of $F_y$ is injective
  if the current donor degrees satisfy $n_j\ge j$. Indeed identify
  the one output bracket with a polynomial of degree $t$ in a fresh
  vector variable $u$. The operation then factors as the product of
  $u\cdot\partial_{x_j}$. Before step $j$ the degree in $u$ is $j-1$.
  The two-position lowering operator is injective from a strictly
  positive weight by the weight strings of $\mathfrak{sl}_2$.
* With empty $y$ initially, $F_y^s$ is injective if the **final**
  degrees are at least $j-1$. To see this, use a separate fresh bracket
  at each step. These operations commute, and permutation of the $s$
  outputs fixes the result pointwise. Their product thus already takes
  values in the symmetric tensors. Identifying those tensors with
  the symmetric power gives $F_y^s$. The preceding observation applies
  at each step.

Put $E=\sum_A z_A\partial_{y_A}$, with $A$ indexing any basis of $W$.
Then $[E,F_y]=F_z$ and $F_z$ commutes with both $E$ and $F_y$.
For an input $v$ in (2), independent of $y$, we obtain
$$
     E^g F_y^{r+g}v = \frac{(r+g)!}{r!}\, F_y^r F_z^g v .          \tag{4}
$$
On the left the first operation is injective since its final donor
degrees are $d_j-r\ge j-1$. After it the bidegree in $(y,z)$ is
$(r+g,r)$. Thus $E^g$ is injective as well, from weight $g$ to
weight $-g$. This proves (2). Permutations of the equal donors
commute with (1), so taking their multiplicity spaces gives (3).
$\square$

The fresh-bracket step is needed. Introducing the original receivers
one at a time and applying a one-step bound at each stage would count
earlier insertions against the final donor degrees.

## 2. Several groups acting on the same donors

We give a scalar test for injectivity. With one donor and higher
extraction degrees the [Veronese argument](../veronese-transfer/Comparison.md)
has a sharper degree bound and describes the representation of the kernel.

Use $m$ donors. Each group $l=1,\ldots,L$ has a nonzero vector
$w_l=(w_{l1},\ldots,w_{lm})$ of nonnegative integers. Set
$t_l=\sum_j w_{lj}$ and $W_l=V_{t_l}$. Groups are separate even
when their degrees agree. Define $F_l$ by (1), repeating donor $j$
exactly $w_{lj}$ times and using the bracket generators of group $l$.
Thus one application takes $w_{lj}$ letters from every donor $j$
and creates one bracket. The operators commute. Write
$w\alpha=\sum_l\alpha_l w_l$ and $F^\alpha=\prod_l F_l^{\alpha_l}$.

Fix a degree vector $n$. A profile $\alpha\in\mathbb N^L$ with
$w\alpha\le n$ denotes
$$
   U_\alpha=\bigotimes_j V_{n_j-(w\alpha)_j}
                  \otimes\bigotimes_l \operatorname{Sym}^{\alpha_l}W_l.
$$
Take finite lists of input profiles $\alpha^i$ and output profiles
$\beta^k$, allowing repetitions. A scalar matrix $M=(m_{ki})$ with
$m_{ki}=0$ unless $\alpha^i\le\beta^k$ defines
$$
       \mathcal M=(m_{ki}F^{\beta^k-\alpha^i})_{ki}:
                   \bigoplus_i U_{\alpha^i}\to\bigoplus_k U_{\beta^k} ,
                                                                    \tag{5}
$$
with zero maps at zero entries. Assume there are no zero rows or
columns. Zero rows can be discarded and a zero column forces a kernel.

**Theorem 2.** Choose integers
$N_l\ge\max_{m_{ki}\ne0}(\alpha^i_l+\beta^k_l)$.
Put $d=n-wN$ and assume $d\ge0$. For each group suppose its donors
with positive $w_{lj}$ can be ordered so that
$$
              d_j\ \ge\sum_{u\text{ before }j} w_{lu}.             \tag{6}
$$
Then $\mathcal M$ is injective if and only if $M$ is injective.
The sufficient direction persists on restriction to input symmetries
preserved by the operators.

**Proof.** Use a fresh $y_l$ alongside the original $z_l$ for each
group, with creation operators $F_{l,y}$ and $F_{l,z}$. For every
listed profile $\alpha$ there is an injection
$$
  J_\alpha=\prod_l\frac{F_{l,y}^{N_l-\alpha_l}}{(N_l-\alpha_l)!}:
 U_\alpha\to\bigotimes_j V_{d_j}\otimes
  \bigotimes_l\left(\operatorname{Sym}^{N_l-\alpha_l}W_l
         \otimes\operatorname{Sym}^{\alpha_l}W_l\right).
$$
As in Section 1 first use independent fresh brackets. At a step for
group $l$, take $w_{lj}$ letters from donor $j$ by that power of the
two-position lowering operator. Its starting donor degree is at least
$d_j+w_{lj}$ and the receiving vector has degree the sum in (6).
Thus each step is injective. The fresh brackets are symmetric in
each group.

Write $E_l=z_l\cdot\partial_{y_l}$. For nonzero entries the
commutator calculation in (4) gives
$$
  J_{\beta^k} F_z^{\beta^k-\alpha^i}
       =\left(\prod_l E_l^{\beta_l^k-\alpha_l^i}\right)J_{\alpha^i}.  \tag{7}
$$
For each group take the direct sum of all bidegrees $(N_l-u,u)$.
Split it into two-position weight strings with successive basis
vectors obtained by applying $E_l$. Each string is supported on an
interval $[s_l,N_l-s_l]$ in the index $u$. Fix one string per group.
If an input lies on all the chosen strings, all its incident outputs
lie there too, since
$$
  s_l\le\alpha^i_l\le\beta^k_l\le N_l-\alpha^i_l\le N_l-s_l .
$$
In these coordinates the system on the right of (7) is $M$
restricted to the active columns, with only zero rows possibly
removed. Thus independent columns suffice. Sum over strings and
use injectivity of the input maps $J_{\alpha^i}$.

Conversely keep just one letter of $V$. In each profile take the
product of the donor powers divided by their respective factorials,
times the prescribed monomial of bracket generators. Each transfer
takes this basis element to the corresponding output element. Thus the
full system contains the scalar matrix. $\square$

A scalar relation may disappear on a chosen nontrivial symmetry
type. The necessity in Theorem 2 concerns the full input.

## 3. Subspaces of the ordinary mixed quotients

Recall the ordinary multiplicity
$$
 f(r,c)=[s_{(rc-d,\mu)}]\,h_r[h_c],\qquad d=|\mu|,\quad m=\mu_1,
$$
using zero for invalid partitions and taking a nonempty tail. Let
$B(r,c)=f(r,c)-f(r-1,c)-f(r,c-1)+f(r-1,c-1)$.
In the model of [Adding sites, §1](../polarized-quotient/Comparison.md),
$f(r,c)$ counts copies of type $\mu$ among translation invariants
on $r$ symmetric sites of cap $c$. Use $\dim V\ge\ell(\mu)$.
Homogenizing each site to degree $c$ with an initial letter $x$
identifies simultaneous derivatives with raising operators into $x$
after setting $x=1$. The mixed quotient giving $B$ discards
invariants from fewer sites and from smaller cap. Indeed embed by
averaging in the first case and inclusion in the second. In the
monomial orbit basis the images are the invariants supported on
monomials with an empty site and those supported on monomials with
all degrees below $c$, respectively. Their intersection has both
restrictions. Averaging from fewer sites is injective on the orbit
basis and intertwines simultaneous derivatives, which also gives the
asserted image description on invariants. Thus projection to monomials with all sites occupied and
at least one of degree $c$ kills their sum.

Fix $i>j$ and now use $c=j-1$. Take $1\le t\le j-2$ and $p+q=j-t$
with $p\ge2$ and $q\ge0$. Choose a multiset $\rho$ of $q$ positive
degrees at most $t$ and put
$$
 B_\rho=\bigotimes_{v=1}^t \operatorname{Sym}^{m_v(\rho)} V_v,
 \quad l=|\rho|,\quad D=d-ti-l,\quad R=pc-D .
$$
Here $m_v$ counts occurrences and $|\rho|$ is the sum of the entries.
Use just the choices with $D\ge0$ and $R\ge m$.

Let $W_{p,t+1}^{(c)}[D]$ be the degree $D$ image of translation
invariants on $p$ symmetric sites of cap $c$, allowing constants,
by projection onto monomials with every site of degree at least
$t+1$. Write $W_*$ for this image. The finite upper cap matters.

**Proposition 3.** Put $g=i-j$, $\rho^+=\rho\cup(t^g)$, and
$$
 \begin{aligned}
 S_*&=\sum_{t,p,\rho}
    [\operatorname{Sym}^t V_i\otimes B_\rho\otimes W_*]_\mu,\\
 T_*&=\sum_{t,p,\rho}
    [\operatorname{Sym}^t V_j\otimes B_{\rho^+}\otimes W_*]_\mu.
 \end{aligned}                                                     \tag{8}
$$
With the common restrictions above,
$$
        S_*\le B(j,i),\qquad S_*\le T_*\le B(i,j).
$$
The middle comparison comes from injections on the listed summands,
even with repeated sites of degree $t$. They use exactly $t$ sites
at the cap on each side in their leading monomials.

**Proof.** In (3) take the trivial donor permutation symmetry,
$d$ there equal to $j$ and $r=m_t(\rho)$. We have
$r+t-1\le q+t-1=j-p-1<j$. This compares (8) term by term.
The removed degree $gt$ reappears in the $g$ extra low sites.

We verify the two outer bounds simultaneously. In either orientation
the cap $C$ is $i$ or $j$, the prescribed high block consists of
$t$ sites of degree $C$ and the prescribed low block has profile
$\sigma=\rho$ or $\rho^+$. Their combined degree is $ti+l$.
The middle block has $p$ sites of cap $c<C$ and will provide $W_*$.

Choose an equivariant lift of $W_*$ to the original invariant
space. After homogenization each type $\alpha$ in this lift is the
top $x$-weight space of a copy of type $(R,\alpha)$ on the middle
sites. Independent copies lift independently by semisimplicity.
Extend the functor $\operatorname{Sym}^t V_C\otimes B_\sigma$
to the full alphabet $(x,V)$. A summand of type $\gamma$ in this
functor couples to $(R,\alpha)$ with multiplicity
$c^\mu_{\alpha,\gamma}$ at $(R,\mu)$, since $R\ge m$ and the
skew diagram is exactly $\mu/\alpha$ below the first row.

On this highest space, projection to the terms using $x$ only
on the middle sites is injective. Indeed, take the component of
maximal $x$ degree in the middle block in a nonzero highest vector.
Raising into $x$ there must kill that component, since raising on
the other sites cannot increase this degree. In the irreducible
$(R,\alpha)$ the common kernel of these raises has $x$ degree
exactly $R$ by highest-weight theory. This accounts for all $x$
letters in the coupled vector. Thus the projection has precisely
the multiplicity in (8) by the Littlewood–Richardson rule.

Multiply every site of prescribed homogeneous degree $v$ by
$x^{C-v}$, with $v=c$ on the middle sites. This preserves highest
vectors and brings every site to cap $C$. Average over all sites,
put $x=1$, and project to fully occupied monomials with a cap site.
Order the surviving monomials first by number of cap sites, then by
number of sites of degrees strictly between $t$ and $C$, and then
by total degree in sites of degrees at most $t$. For the second
and third comparisons use the fixed first count $t$ of that grade.

The leading counts are $(t,p,|\sigma|)$. At these counts the three
groups are recovered from their degrees, with low multiset
$\sigma$. The projection is the preceding $x$-free projection on
the high and low sites, followed by the defining projection of the
middle block to $W_*$. Averaging simply multiplies its orbit
coefficients by nonzero factors. A term with some $x$ on the high
sites before padding loses a cap site. At full cap count a middle
site of degree at most $t$ lowers the second count. At both maximal
counts any $x$ on a low site before padding lowers the third count.
Distinct low multisets at fixed counts have disjoint projections.
Thus all these leading terms are independent, giving the desired
bounds on the mixed quotients. $\square$

The construction couples the middle block separately on each
side. It does not require the operator (1) to commute with the
simultaneous derivatives. For $t>1$ differentiation of the new
bracket generally gives a nonzero commutator.

## 4. One example and an obstruction to a stronger approach

For $j=21$, $i=22$, $\mu=(34,34)$ take $t=p=2$,
$\rho=(2,1^{16})$. Then $D=6$ and $R=34$. On two sites in degree
six the invariant polynomials are sextics of the difference vector.
Projection to bidegree $(3,3)$ is injective by polarization.
Thus $W_*=V_6$. The selected source and target have
multiplicities $11$ and $22$, respectively, in
$$
 \operatorname{Sym}^2 V_{22}\otimes V_2\otimes V_{16}\otimes V_6,
 \qquad
 \operatorname{Sym}^2 V_{21}\otimes\operatorname{Sym}^2 V_2
                         \otimes V_{16}\otimes V_6 .
$$
Here one new quadratic site mixes with an old one.
The [direct calculation](quotient.txt) gives
$B(21,22)=430904$ and $B(22,21)=521770$. This illustrates how much
can remain outside a chosen part of (8).

A separate limitation holds even before imposing translations.
For $j\ge3$ consider all positive degree lists of length $j$,
maximum $j+1$ and sum $d=j(j+1)-2$, and the analogous lists with
length and maximum reversed. Associate to a list $\rho$ its product
$B_\rho$ of symmetric powers at the respective degrees. There are
two lists on each side, according as the two missing boxes lie at
one site or two. For $\dim V\ge2$ there is **no** matching in which
each source representation embeds equivariantly into its assigned
target representation.

Indeed specialize to two letters $(1,z)$, setting other letters
to zero. Write $\binom{n}{k}_z$ for the Gaussian binomial and
$[u]_z=1+\cdots+z^{u-1}$. A factor $\operatorname{Sym}^s V_v$
has character $\binom{s+v}{s}_z$ by counting multisets. The target
with one site of degree $j-2$ has character
$$
       Y=\binom{2j}{j}_z [j-1]_z.
$$
The first source has character $X=\binom{2j}{j-1}_z [j]_z$. But
$$
    \frac YX=\frac{(1-z^{j+1})(1-z^{j-1})}{(1-z^j)^2}
                 =1-\frac{z^{j-1}(1-z)^2}{(1-z^j)^2}.
$$
So $Y-X$ has coefficient $-1$ in degree $j-1$. The other source is
$\operatorname{Sym}^{j-2}V_{j+1}\otimes\operatorname{Sym}^2 V_j$.
Its coefficient in degree two is five for $j\ge4$ and four for
$j=3$, whereas $Y$ has coefficient four and three, respectively.
Thus neither source can embed into this target. The constant
coefficient is one per list, so the two sources cannot both go
into the other target either.

Nevertheless the **sum** comparison holds in dimension two.
Denote the other two characters by $X'$ and $Y'$, respectively, and
write $A=\binom{2j-1}{j-2}_z$. From the product formulas,
$$
 \begin{aligned}
   (Y-X)/A&=-z^{j-1}(1+z^j)/[j-1]_z,\\
   (Y'-X')/A&= z^{j-1}[j+1]_z/[j-1]_z,\\
    Y+Y'-X-X'&=z^j A .
 \end{aligned}
$$
For the second line use
$[j+1]_z[j]_z-[j+2]_z[j-1]_z=z^{j-1}[2]_z$.
By homogeneity the difference represents
$(\det V)^j\otimes\operatorname{Sym}^{j-2}V_{j+1}$.

### Inside actual mixed quotients

The preceding lists alone have too much degree to occur as a
nonzero source of a legal mixed comparison, since the first row
would have length two. Here is a way to realize the same obstruction
in genuine subspaces. Use $j\ge4$ and choose $n$ with
$2n\ge j^2+9j+31$. Keep the two source and two target lists and
append the following factors.

| Group | Source | Target |
|---|---|---|
| One site at the cap | $n+1$ | $n$ |
| One more site | $j+2$ | $j+3$ |
| Linear sites | $n-j-6$ copies | $n-j-6$ copies |
| Middle block | four sites of degree $j+4$ | the same |

For the middle block use one copy of $V_{4(j+4)}$. It is available
by summing over the three partitions into pairs of four sites.
In each pairing take the product of the two differences of a fixed
coordinate raised individually to $2(j+4)$. This is symmetric after
summation, translation invariant, and the coefficient with all
degrees $j+4$ is three times the square of the central binomial
coefficient. Its highest vector therefore survives projection.

The lists now have $n$ and $n+1$ sites, respectively. Their common
degree is $d'=2n+j^2+5j+11$. Apply the outer-bound construction
of Section 3 with one cap site, middle cap $n-1$, and low cutoff
$j+3$ in place of $t$. That proof only needs separation of the
three groups for the outer bounds. The lower cutoff can differ
from the cap count. Here $R=4(n-1)-4(j+4)\ge d'$, so every tail
type of degree $d'$ is allowed in the construction. The two low
profiles on each side remain distinct, with no new equalities of
degrees since $j\ge4$. Thus these are simultaneous subspaces in
the mixed quotients with parameters $(n,n+1)$ and $(n+1,n)$,
as representations on the tail letters.

In two letters the appended factors have the same character through
degree $j-1$ in $z$, with constant coefficient one. Hence the first
negative coefficient of $Y-X$ and the degree-two obstruction for
$Y-X'$ persist. On the other hand their joint comparison still
holds. The new two unequal sites change from
$V_{n+1}\otimes V_{j+2}$ to $V_n\otimes V_{j+3}$, an increase
by Pieri, and all other appended factors are common. This shows
the need to allow mixing even in this selected comparison.
Other summands of the mixed quotients are available. We make
no assertion that these subspaces exhaust either side or that
a different division into groups is impossible.
