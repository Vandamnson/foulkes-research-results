# A bound on the distance from the square in ordinary Foulkes comparison

Research draft, 1 January 2027. The theorem below combines a proposed argument for several long rows with three earlier project results. Independent mathematical review and formal verification are pending. There is no numerical onset in this draft.

## The proposed bound

For $\lambda\vdash ab$ let
$$
        S=[s_\lambda] h_a[h_b],\qquad T_b=[s_\lambda] h_b[h_a]
$$
over $\mathbb C$, with $b\ge a$. Pad by zeros. By Pieri $S=0$ at heights greater than $a$. Write $g=b-a$. The number of boxes to the right of the $a$ by $a$ square and the number missing from it are
$$
        E=\sum_{i\le a}(\lambda_i-a)_+,\qquad
        F=\sum_{i\le a}(a-\lambda_i)_+ .
$$
At height at most $a$ one has $E-F=ag$. When $g=0$ the comparison is equality.

**Theorem.** For every fixed $\eta>0$, for all sufficiently large $a$, uniformly in $b$ and the height,
$$
   \boxed{\qquad \sum_{i=1}^a |\lambda_i-a| \ \ge\ a^{1+\eta}
                      \quad\Longrightarrow\quad S\le T_b .\qquad}
$$
In particular this also holds with hypothesis $\lambda_1\ge a^{1+\eta}$, by applying the displayed bound with $\eta/2$. Any sequence of failures with $a\to\infty$ must have
$$
    E+F=a^{1+o(1)},\qquad \lambda_1=a^{1+o(1)}.
$$
The lower bounds follow from $g\ge1$ and $\lambda_1\ge b$. A further consequence is that for each fixed $t>0$, at most $a^{1-t+o(1)}$ of the first $a$ rows differ from $a$ by at least $a^t$. Thus the bound controls the sum of the deviations even when no single row accounts for most of it. The region permitted by the theorem still includes the adjacent degrees $b=a+1$ and unbounded deviations. The unrestricted comparison remains open in this work.

### The estimate for long rows

Fix $d\ge2$, take $g>0$ and write
$$
        \lambda=(A_1,\ldots,A_d,\nu),\qquad k_i=A_i/a-1,
            \qquad m=a-d,\quad q=\nu_1,\quad e=a-q .
$$
Pad $\nu$ to length $m$, let $z$ be its lower median and set
$$
 M_d=a^{-1}\sum_{j=1}^m|\nu_j-z|,\quad
             Q=\lfloor19a/20\rfloor,\qquad L=\max(1,\#\{j:\nu_j\le Q\}) .
$$
Write $M=M_d$ when the rank is understood.

**Proposition.** For fixed $0<\epsilon<1$, suppose along a sequence
$$
 a\longrightarrow\infty,\qquad k_1=o(a),\qquad k_d\ge a^\epsilon,
                \qquad M=o(k_d),\qquad g+L=a^{o(1)}.                \tag{1}
$$
Then eventually
$$
                       T_b\ge a^{a^{\epsilon/5}} S .
$$
Only the weak comparison is needed below. Sections 1–9 prove the proposition without the earlier estimates used in the reduction.

### Derivation of the theorem

Assume $S>T_b$ along a sequence with $a\to\infty$. We use these inputs.

* The [polynomial-gap corollary](../corner-response/Proof.md#1-statements) gives $k_1=o(a)$ and $g+L=a^{o(1)}$ at every fixed rank.
* The [absolute row bound, Corollary 2](../absolute-rows/Absolute.md#1-a-product-and-a-family-of-bounds) gives for each fixed $r\ge3$ a center $0\le c\le2a$ with
  $\sum_{i=r}^b|\lambda_i-c|=O_r(a^{1+1/(r-1)})$.
* The [middle-interval bound](../middle-interval/Proof.md#4-consequences-and-a-family) gives $\lambda_1=O(\lambda_2+a(1+M_2+g))$.

First suppose $k_2\ge a^\xi$ along a subsequence for some fixed $\xi>0$. Choose a fixed integer $r>2+2/\xi$ and pass further so that
$$
                p_i=\lim\frac{\log\max(1,k_i)}{\log a}
                        \qquad(2\le i\le r)
$$
exist. The absolute row bound gives $p_r\le1/(r-1)<\xi/2$. Choose the first $d\ge2$ with $p_d>p_{d+1}$. Then $p_d=p_2\ge\xi$ and $k_d\ge a^{\xi/2}$ eventually. Using the center from row $r$ and the minimizing property of the median,
$$
       M_d\le a^{-1}\sum_{i=d+1}^b|\lambda_i-c|
                  =O_r(1+\max(0,k_{d+1})+a^{1/(r-1)})=o(k_d).
$$
This contradicts the proposition. Thus $\lambda_2/a\le a^{o(1)}$.

Using the same sum with $d=2$ and any arbitrarily large fixed $r$, we obtain $M_2\le a^{o(1)}$. The middle-interval bound gives $\lambda_1/a\le a^{o(1)}$. For the median $z_2$ below row two, the size identity gives
$$
      (a-2)|a-z_2|\le ag+|\lambda_1-a|+|\lambda_2-a|+aM_2.
$$
Consequently the sum of absolute deviations of all $a$ rows from $a$ is at most $a^{1+o(1)}$. This proves the theorem, conditional on the proposition and the three earlier inputs. Every rank used here is fixed before taking the corresponding limit. No estimate uniform in $r$ is required.

### A family at gap one

Let $t$ tend through the positive even integers, $a=t^6+1$ and $b=a+1$. Prescribe
$$
     \lambda_4=2ta,\qquad \lambda_5=\cdots=\lambda_a=a-2t^2-1 .
$$
Divide the remaining boxes as evenly as possible into three even parts in decreasing order. These are asymptotic to $2at^2/3$, so the parts are ordered for large $t$. The source is positive. Indeed, $b$ and every part are even. A nonzero real highest polynomial of weight $\lambda/2$ and site degrees $b/2$ exists by matrix Cauchy and the two-coordinate strings, which allow balancing the weight. Squaring and summing over permutations gives a nonzero real sum of squares.

Here $k_3\sim2t^2/3$, $M_3\sim2t$, $L=1$ eventually. The proposition with $d=3$ and $\epsilon=1/4$ applies even though $q/a=2t$ diverges and $M_2$ is of the same order as $k_2$. The product $\prod_{i=2}^r(\lambda_i/a)$ is $o(a)$ for every fixed $r\ge3$. In particular the large product criterion in the absolute row bound does not itself give this comparison.

### How the proof works

We bound both multiplicities using leading powers at individual sites and a complementary Schur module in the other rows. In Sections 2–5 we use one extra row of the module to store information about the old powers. Its remaining length produces a dimension gain. In Sections 6–9 we recover the specified leading weights and full symmetry. The small set of sites with too little degree to pay for all these operations is treated separately and recovered in two steps.

## 1. Two descriptions of the transverse rows

A multiplicity is the dimension of the space of highest polynomials
of weight $\lambda$ on a matrix with one column per site, invariant
under site permutations, homogeneous of degree $b$ at each of $a$
source sites or degree $a$ at each of $b$ target sites. This follows
by matrix Cauchy and polarization. Our convention is invariance
under adding earlier rows to later ones. Let $X_i\in U=\mathbb C^d$
be the first $d$ coordinates of column $i$. Call the remaining
rows $Z$ transverse. We give the details of the determinant
duality used on the two sides.

At the source set the transverse columns at $d$ prescribed labels
to zero. This loses no dimension, since whenever their $X_i$ are
independent these zeros can be achieved by row additions. Record
their leading monomials, at polynomial cost in $a$ throughout
since $d$ is fixed. On the $m$ ordinary sites the transverse
highest space is given by determinant complementation
$$
 \omega=(q-\nu_m,\ldots,q-\nu_1),\qquad
 S_\nu\mathbb C^m\simeq \det^q\otimes S_\omega((\mathbb C^m)^*).
$$
Hereafter a raw weight counts the occurrences of coordinate
covectors, and on permutations the twist is $\operatorname{sgn}^q$.
At raw weight $v$ the transverse degree at site $p$ is $q-v_p$.
Put $F_p=e+v_p$. For the old exponent tuples $x_p$ in rows
$2,\ldots,d$ we therefore have
$$
    |x_p|\le F_p+g,\qquad
          A_i-db\le\sum_p x_{pi}\le A_i\quad (2\le i\le d).         \tag{2}
$$
Row one then has determined exponents. The coefficient data
remain invariant under ordinary permutations. We only use these
necessary conditions on the source.

At the target take the same $m$ ordinary labels, $d$ ordered
anchors $z_1,\ldots,z_d$ and $g$ ordered extra labels $y_1,\ldots,y_g$.
Call all $h=d+g$ special sites marks. We start with
$$
    \beta=(q^g,\omega),\qquad
    W=\operatorname{sgn}^q S_\beta((\mathbb C^{b-d})^*)
$$
on the nonanchor coordinate covectors, with the twist on ordinary
permutations. At a raw weight $w$ put $D_p=e+w_p$ on nonanchors.

For a leading matrix $X$ of rank $d$, put $V_X=\ker X$ and
contract the standard volume in $\bigwedge^b\mathbb C^b$ by the $d$
rows of $X$ in order, giving $\Phi_X\in\det V_X$. Use the map
$$
   \rho_X(f)=\Phi_X^{\otimes q}\otimes f|_{V_X}\in S_\nu V_X
           \qquad(f\in S_\beta((\mathbb C^b)^*)).
$$
Its values are interpreted as transverse highest polynomials
evaluated on $Z$. This gives a polynomial even on rank-deficient
matrices. Indeed realize Schur modules by exterior columns.
Contract each covector column on one $\Phi_X$, including empty
columns through width $q$, reversing the order of the columns.
Exterior duality identifies the Cartan summands by uniqueness
of the type obtained by adding column weights. A raw weight $w$
now including anchor entries has site degrees $q-w_p$ in
$(X_p,Z_p)$ by these determinant formulas.
The map is invariant under leading $\mathrm{SL}_d$ and under
adding leading rows to transverse ones. Permutation of the volume
gives precisely the sign twist. When the anchors are independent,
the nonanchor covectors restrict to a basis of $V_X^*$, so
$\rho_X$ is injective on their Schur space.

## 2. Parameters and the intermediate dimension

Let $C>1$ be a large constant depending only on $d$, to be fixed
in §8. Set
$$
 \begin{gathered}
 \delta=\max(1/\log a,\sqrt{(1+M)/k_d}),\qquad
 T_i=\lfloor\delta k_i\rfloor\ (2\le i\le d),\quad T=T_2,\\
 \theta=1-1/(1000d),\qquad\theta_i=\theta-100i\delta\ (i>1),
                    \qquad P=\lfloor a^{\epsilon/4}\rfloor .
 \end{gathered}
$$

Thus $\delta\to0$, $P=o(T_d)$ and $T=o(a)$.
Since $\sum\nu_i=ma+a(g-\sum k_i)$ and $M=o(a)$,
$z\sim a$ and
$$
               Q\le q\le z+aM=o(aT_d).                              \tag{3}
$$

Form a direct sum, retaining a subset $I$ of the ordinary sites
as additional data. Impose
$$
 \begin{gathered}
 |I|\le 6a(1+M)/k_1,\qquad D_{y_j}\ge0.2a,\\
 0\le D_p\le2CT\quad(p\in I),\qquad D_p\ge CT
                          \quad(p\ \text{ordinary outside }I).
 \end{gathered}                                                       \tag{4}
$$
In particular $|I|=o(a)$ and
$$
                    C|I|T=o(aT_d).                                  \tag{5}
$$
Call the labels of $I$ deficient and the other ordinary labels
regular. At ordinary site $p$ take a scalar monomial in the $d$
leading letters with exponent tuple $\alpha_p$ and total degree
$$
       m_p=\begin{cases}
          \min(D_p,3T),&p\in I,\\
          \lfloor\theta D_p+100dT\rfloor,&p\ \text{regular}.
       \end{cases}
$$
Take $m_p=0$ at all marks. We assume $(1-\theta)C>100d$ so
$m_p\le D_p\le a$ at ordinary sites.

For the sums $B_i=\sum_p\alpha_{pi}$ require
$$
             |B_i-\theta_i ak_i|\le20aT_i\qquad(i>1).                \tag{6}
$$

For $i<j$, call an ordered pair of distinct regular sites $p,p'$
adjacent if $w_p=w_{p'}$ and $\alpha_{p'}=\alpha_p+e_i-e_j$,
using unit vectors $e_i$ in the exponent indices. Impose
$$
  \sum_{p,p'\ {\rm adjacent\ in}\ i,j}\alpha_{pj}\alpha_{p'i}
                       \le a^2 k_i/\delta^2 \qquad(i<j).            \tag{7}
$$
Let $\mathcal J$ be the ordinary permutation invariant dimension
pairing $W_w$ with these scalar monomials, summed over $I,w$
and tuples obeying (4), (6), (7), with all the data permuted
together. We will show
$$
 \mathcal J\ge\exp(c_dP\log a)S,\qquad
 \mathcal J\le\exp(O_d((g+1)\log a))T_b                              \tag{8}
$$
for $c_d>0$. This suffices by (1).

## 3. Encoding the old powers

At the source put $I=\{p:F_p<CT\}$. The list $F$ is majorized
by the list of $a-\nu_i$ by the weight bound on $S_\omega$.
The mean is $a(\sum k_i-g)/(a-d)\ge k_1/2$ and the sum of
absolute deviations from the mean is at most $2aM$.
Since $CT=o(k_1)$ this gives (4)'s size bound, and (5).

Tag every old tuple together with its deficiency flag.
Each distinct tag will receive a scalar position, which is
an output tuple for letters $2,\ldots,d$, and a color, which
is an additional nonnegative degree in $W$. Tags at one
position must have distinct colors. We require whole classes
of sites of the same tag to stay together, except for a
small number of explicitly separated sites.

**Regular tags.** Use the rectangular blocks
$u_i T_i\le x_i<(u_i+1)T_i$ in coordinates $i>1$, with all
$u_i\ge0$. Number their $N=\prod_{i>1}T_i$ locations starting
at zero. Add a common cyclic shift modulo $N$ to each index
and take as color the quotient on division by $\lfloor0.9N\rfloor$.
The color is zero or one. With a uniform shift the expected
sum, counting all multiplicities, is at most $0.11a$ eventually.
Choose the first shift with sum at most $0.12a$. Record it
at polynomial cost. Each block gives at most $0.9N$ possible
indices of each color, whether occupied or absent.

For the new positions use the block with side lengths
$T'_i=\lfloor\theta_i T_i\rfloor$, starting at $u_iT'_i$.
Add $4T$ to the second coordinate throughout. The new block
size $N'=\prod T'_i$ exceeds $0.98N$ eventually. Before the
shift by $4T$, any new position $\alpha_{pi}$ in the block obeys
$$
     -2T_i-x_{pi}/T_i\le\alpha_{pi}-\theta_i x_{pi}\le T_i,
                        \qquad i>1.                                 \tag{9}
$$

If fewer than $P$ color-zero regular tags are occupied, peel
$\lfloor P/4\rfloor$ individual sites from one such class
into distinct singleton tags assigned to the output block zero.
Indeed among color-zero regular labels at least $0.7a$ have
$x_{pi}\le 100d k_i$ for every $i>1$, by (2). One eligible
class therefore has $\ge0.7a/P$ members, more than enough
as $P^2=o(a)$. Record this class at polynomial cost. The old
permutation stabilizer is refined, which can only increase
the invariant dimension.

**Deficient tags.** For tuples of total at most $2T$ keep
their positions equal to the old tuples and use color zero.
Assign all greater ones through total $(C+1)T$ cyclically
to positions of degree in $(T,2T]$, in order of total degree
with lexicographic ties, using the positive pass numbers
as colors. The number of colors at one position is bounded
in terms of $d,C$, by counting tuples through each of these
degrees. The new total never exceeds the old one. All inputs
are included by (2). In the next step treat all tags at one
deficient position as a single group. Elsewhere one tag is
one group, including the peeled singletons. Each group is
a sum of coordinate directions. Give it the total weight of
its colors with multiplicity. The total weight $W_0$ is
at most $0.2a$ eventually, by $|I|=o(a)$.

**A distribution of assignments.** Use
$\alpha_*=\sqrt P/(1000a)$. Take
$0=f_0<f_1<\cdots<f_J=0.9<f_{J+1}=1$
with $f_1,\ldots,f_J$ in geometric progression of ratio $1.1$,
$\alpha_*/1.1<f_1\le\alpha_*$. Then $J=O(\log a)$.
Set $\gamma_s=\max(f_s,\alpha_*)$ for $0\le s\le J$.
Give every possible group, present or absent, an independent
uniform time in $(0,1)$. Its batch is $s$ if its time is in
$(f_{s-1},f_s]$. Within the final batch, regular color-zero
tags of time above $0.99$ are set aside as terminal, including
any such peeled tags. All other groups are processed in
their batches.

For each regular block and each batch of probability $\pi$,
allocate $\lceil 0.92N\pi+C_d\log a\rceil$ positions, sharing
them between colors. Allocate a separate such allotment with
$\pi=0.01$ for terminals. Use a fixed order of the indices of
each color in assigning its positions, before ignoring absent
indices. With probability $1-o(1)$ every count fits, for large
fixed $C_d$. Each is binomial with mean at most $0.9N\pi$,
so a fixed sufficiently small positive exponential moment
bounds overflow by $a^{-c C_d}$ for some absolute $c>0$.
There are only polynomially many indices, taking all blocks
meeting the range $0\le x_i\le b$. Reserve also $P$ separate
positions in each block for exceptions described below, and
another $P$ in block zero for peeled tags. All this fits since
$0.92(1.01)<0.98$, $P+\log^2 a=o(N)$. The terminal count
among occupied tags is at least $P/800$ with probability
$1-o(1)$ by independence on at least $\lfloor P/4\rfloor$
candidate tags.

Require the cumulative weight through each batch $s\le J$
to be at most $1.1 f_s W_0$. This has probability at least
$1/11$ by the circle estimate. Indeed for $W_0>0$ rotate
all times by a common uniform angle. For the periodic atomic
measure $\mu$ with normalized weights, the cumulative function
$H(x)=\mu([0,x))-1.1x$ extended to the real line drops by $0.1$
per period. Its future supremum $\sup_{y\ge x}H(y)$ is
continuous, has this same drop, and has slope zero except
when it equals $H$ and has slope $-1.1$, away from finitely
many breakpoints per period. Hence the desired starting
points occupy at least $1/11$ of a period.

The simultaneous event just specified has probability at least
$1/20$ eventually. It works after removal of any at most
$\sqrt P$ occupied groups as exceptions at time zero, since
the remaining cumulative costs can only decrease and at least
$P/1000$ terminal tags remain. All exceptional tags have their
colors reset to zero and their own positions. Use the regular
reserves for regular exceptions. At deficient exceptions keep
the old zero-color positions, and assign the positive-color
tags from all these groups in increasing order of old tuple
to consecutive positions starting immediately above degree
$2T$ in the same ordering. Their new degrees are at most their
old degrees and at most $3T$ since there are $O_{d,C}(\sqrt P)$
such tags. Record exceptions and their occupied tags. Thus the
roles of all positions, including batches and exceptions,
are determined by the recorded information and time list.
At one position the color determines the tag. The deficient
positions have sum at most $3T$, separated from regular
positions by the shift of $4T$.

## 4. A finite list of simultaneous projections

Here is a proof of the needed independent-time version of the
[chain projection argument](../carrying-exponents/Stages.md).
We may restrict the preceding choices to a common list of
polynomially many time realizations. On a fixed input use
only listed realizations satisfying the simultaneous event of
§3 and all admissible exceptional sets. For each choice take
the nested subspaces of ordinary coordinate covectors remaining
after exceptions and through each batch $s=0,\ldots,J$.
Take simultaneous isotypic projections in $S_\omega$ onto
types $\mu_s$ of their general linear groups satisfying
$$
                   (\mu_s)_1\le q-0.9\gamma_s Q.                    \tag{10}
$$
We claim joint injectivity over the choices. The projectors for
a chain commute, since each larger group's projectors commute
with the smaller group action. They also commute with individual
coordinate weights and within-tag permutations.

There are at most $\exp(a^{O_d(1)})$ simultaneous events to
consider, since group names, counts and weights have polynomial
ranges. Take a list preserving the probabilities of every
such event and all one- and two-group time indicator moments
at all stages within $a^{-20}$. To see this, the exponential moment of a centered indicator is
at most $\exp(t^2/8)$ at parameter $t$. The second derivative
of its log moment generating function is a Bernoulli variance,
at most $1/4$. Thus the probability that an empirical average of
$n$ independent trials differs from its mean by more than $u$
is at most $2\exp(-2nu^2)$. A union bound gives the required list
with $n$ polynomial in $a$.

By Cartan inclusion write $S_\omega$ inside
$S_\chi\otimes S_\zeta$ with $\zeta_i=\min(\omega_i,q-Q)$.
Then $\chi_1\le Q$ and $\ell(\chi)\le L$. It suffices to
prove joint injectivity for $S_\chi$ at residual widths
$(1-0.9\gamma_s)Q$. In fact each good space tensored with
$S_\zeta$ lies in the full good space by Littlewood–Richardson,
including on intersection over stages, and the full orthogonal
projections preserve the Cartan summand. Use inner products
from the unitary groups throughout.

Realize $S_\chi Z'$ for the space $Z'$ of ordinary covectors
as the auxiliary highest space in $\operatorname{Sym}^n(A\otimes Z')$,
where $n=|\chi|\le LQ$ and $A=\mathbb C^L$. Embed into the tensor
power. For a given nonzero vector choose a nonzero component
with ordered slots assigned to groups in $Z'$ and normalize it
to a unit vector $v$. It has auxiliary total type $\chi$.
For any remaining set of groups the type projectors on their
sum equal those on the auxiliary slots paired with that sum,
by matrix Cauchy on the symmetric power after splitting $Z'$.
The latter projectors act on the full tensor space by using
the auxiliary action only where the $Z'$ factor lies in the
relevant sum, and commute with ordered slot assignment.
Thus a nonzero good projection on $v$ suffices.

Let $n_i$ count slots assigned to group $i$. Include each
occupied group independently as an exception with probability
$$
          p_i=\min(1,\alpha_*+10^6(J+1)L n_i/Q),
$$
independently of the list. The expected count is at most
$\sqrt P/1000+10^6(J+1)L^2$, so the probability of exceeding
$\sqrt P$ is below $1/100$ eventually.

At stage $s$ write $\gamma=\gamma_s$ and first use the original
independent times. Each group is removed with probability
$p_i'=p_i+(1-p_i)f_s\ge\gamma$. On removed groups independently
select individual slots with probability $\gamma/p_i'$,
giving a set $D$ with complementary slots $R$. This selection
only tests the current stage. Write $E_{ij}(V)$ for the sum
of matrix units acting on auxiliary slots in $V$.
The quadratic Casimir $\sum_{ij}E_{ij}(V)^*E_{ij}(V)$ has value
$c_\sigma=\sum_i\sigma_i(\sigma_i+L+1-2i)$ on type $\sigma$,
by commuting raising operators to the right. Therefore
$$
 \begin{aligned}
 \mathbb E\sum_{ij}\|
   (E_{ij}(R)-(1-\gamma)E_{ij}({\rm all}))v\|^2
 &\le \gamma L n+\gamma^2\sum_{p_i<1} n_i(n_i+L)/p_i'\\
 &\le 2\gamma L^2Q+\gamma^2 Q^2/(10^6(J+1)).
 \end{aligned}                                                       \tag{11}
$$
The first bound uses conditional slot variances and then the
variance of the conditional means, with independence between
groups. A single slot costs $L$, and a group at most
$n_i(n_i+L)$. Passing to the empirical distribution changes
(11) by $O(a^{-20}Ln^2)$, since only one- and two-slot
moments enter and the thinning probabilities are unchanged.

For fixed $R,D$, the squared discrepancy operator on their
respective auxiliary types $\sigma,\rho$ in total type $\chi$
has eigenvalue
$$
    \gamma c_\sigma+(1-\gamma)c_\rho-\gamma(1-\gamma)c_\chi
                     \ge\|\sigma-(1-\gamma)\chi\|^2 .
$$
The equality with the Casimir combination follows by expansion.
For the inequality, $\chi-\sigma$ is a weight of $S_\rho A$.
Indeed a maximal first-factor weight in a highest vector of
$S_\sigma A\otimes S_\rho A$ is killed there by every raising
operator. Thus $\|\chi-\sigma\|\le\|\rho\|$ by dominance.
The linear terms have nonnegative sum since $\chi$ is dominated
by $\sigma+\rho$, and each partition pairs nonnegatively
with the decreasing list $(L+1-2i)$.

The actual remaining slots are contained in $R$. A bad type
on them forces $\sigma_1>(1-0.9\gamma)Q$ by tensor branching,
costing at least $0.01\gamma^2Q^2$ in this operator. Divide
(11) by this amount and sum over the stages. The expected
sum of squared bad projections on $v$ is at most
$$
       200(J+1)L^2/(\alpha_* Q)+10^{-4}+o(1)=10^{-4}+o(1).
$$
The admissible choices with the simultaneous event have
probability at least $1/40$ eventually. If all had zero joint
good projection, the sum of squared bad projections would be
at least one on every such choice, by commutativity. This
contradiction proves the claim.

## 5. Growing a first row

In the source sum take one representative of each tag
histogram, working with the stabilizer of its tags. This
costs no binomial factor, since invariants on a direct sum
over one orbit are determined by invariants of one summand
under its stabilizer. Keeping the old weights satisfying (2)
is legitimate since the tags give the old tuples and the
projectors of §4 commute with individual weights. When
peeling sites use the refined stabilizer. At fixed output
position histogram, record the shift, donor tag if peeled,
time-list index and exceptional information from §3.
These data have logarithmic cost $O_{d,C}((1+\sqrt P)\log a)$.

Write $Y$ for the exceptional space, $X_s'$ for successive
batch spaces, and $Z'$ for the terminal space, all on the
ordinary coordinate covectors. These are fixed by the positions
and record, even when several tags share a position. A good
source branch has factors
$$
 S_{\omega/\mu_0}Y\otimes
 \bigotimes_{s=1}^{J+1} S_{\mu_{s-1}/\mu_s} X_s'
                         \otimes S_{\mu_{J+1}}Z'.
$$
Use the common sign twist. The types through $J$ obey (10).
In the target start with $(q,\omega)$ by adjoining $y_1$.
If $C_s$ is the cumulative assigned color through batch $s$,
put $C_0=0$ and use remaining shapes $(q-C_s,\mu_s)$.
Indeed for $s\le J$
$$
       C_s\le 1.1f_s W_0\le1.21\gamma_{s-1}\,0.2a
                        \le0.9\gamma_{s-1}Q,
$$
and $C_{J+1}\le0.2a\le0.81Q-Q/20$.

The exceptional skew shape stays the same. Each successive
batch acquires a detached top strip, hence the old factor
tensored with a symmetric power. In this extra factor take
the monomial orbit of the assigned colors under permutations
preserving the positions. Its stabilizer is exactly the old
tag refinement. By Frobenius reciprocity this recovers the
old invariant dimension with the sign twist. The construction
respects coordinate weights by adding the
specified color to the old raw weight, translating both
together under the position groups. At fixed positions and
record the target chain recovers the old chain and cumulative
colors. Within it distinct tag histograms are distinguished
by the color orbits since the color at a position decodes
the tag.

Write $\mu=\mu_{J+1}$, $R=q-C_{J+1}$. At the end
$R-\mu_1\ge Q/20$. On $Z'$ and $y_1$, the shape $(R,\mu)$
contains on restriction
$$
         S_\mu Z'\otimes\operatorname{Sym}^j Z'
                        \quad(0\le j\le\lfloor Q/20\rfloor)
$$
at $y_1$-weight $R-j$ by one-coordinate branching and Pieri.
Indeed these are exactly the extensions of $\mu$ by a horizontal
strip of size $j$ and the first row fits under $R$.
Each terminal class gives an independent invariant linear
form by summing its directions. Using just monomials in these
sums gives the additional dimension factor
$$
         \binom{\lfloor Q/20\rfloor+\lceil P/1000\rceil}
                   {\lceil P/1000\rceil}
                     \ge\exp(cP\log a)
$$
for some $c>0$, since $\epsilon<1$. No terminal class shares
a position. Its weights can only increase. Adjoin the other
$y_j$ at weight $q$ each by successive branching, obtaining
the space in $W$.

Apply the common operator $\prod_{p\in I}\prod_{j=1}^g E_{p,y_j}$
on covectors, transferring one occurrence per pair.
Before these shifts every donor has effective degree
$\ge a-0.2a-Q/20$ and loses $|I|=o(a)$. Each receiver starts
at most at $CT+O_{d,C}(1)$ and gains $g$, since deficient
positions never receive terminal powers. Each step is
injective on the full contributing range by the two-coordinate
strings, as donor weight exceeds receiver weight. The operators
commute, preserve the position symmetry in product, and the
common shift preserves separation of raw weights. Now (4)
holds and $D_p\ge F_p+g$ on $I$, so the deficient positions
fit $m_p$. For regular sites $D_p\ge F_p$. The sum of their
position coordinates is at most
$\theta(F_p+g)+(d+4)T\le m_p$, by (9) and the shift, also
for peeled tags in block zero. Fill first powers to $m_p$.

For each $i>1$ the aggregate error from (9) is at most
$2aT_i+A_i/T_i=(2+o(1))aT_i$. The additional shift costs
$4aT$ in row two. Peeled sites cost $O_d(P k_i)=o(aT_i)$,
the old and new deficient powers cost $o(aT_d)$ by (5),
and replacing the old row sum by $ak_i$ costs $O_d(a)$
by (2). Thus (6) holds for all choices within the regular
output blocks.

Finally we may permute positions within each regular output
block, transporting all roles with them. Use a polynomial
list of simultaneous permutations in which any ordered pair
of distinct positions has probability $\le3/N'$ of realizing
any one prescribed difference of lower exponent tuples of
the form in (7). Independent uniform permutations have bound
$1/(N'-1)$ by conditioning on the first image. Sampling as
in §4 preserves all the bounds to within $1/N'$.

For fixed raw weights and positions before this last
permutation, bound each lower power by its block maximum
and the first power by $m_p$. These upper bounds sum to
$O_d(ak_i)$ for each coordinate $i$ by the preceding calculation
and $\sum_{p\ {\rm nonanchor}}D_p=a\sum k_i$.
Equal positions cannot be adjacent. Thus the expected
sum in (7) is
$O_d(a^2 k_i k_j/N')=O_d(a^2 k_i/\delta)$
since $N'\ge0.98T$ and $j>1$. Markov and a union bound
give some listed permutation satisfying all of (7).

Prior to (7), the raw weight and position orbits are
independent summands. For each fixed listed permutation
there is no coalescence of these orbits, as their lower
powers can be read back and the first powers are determined.
Consequently projection to the good orbits after all listed
permutations is jointly injective. The permutation index costs
$O_d(\log a)$ in logarithm. Combining the gain at the terminal
classes with all record costs, summing over output histograms
and using joint injectivity of §4 on the inputs proves the
first inequality of (8).

## 6. Controlling the leading types

Fix $I,w$ up to ordinary permutations, use their stabilizer,
and fix $B_i$. Regard the monomials as vectors in
$\bigotimes_p\operatorname{Sym}^{m_p}U$ with standard unitary
inner product, paired with their transverse coefficients.
Writing $E_{ij}$ for the diagonal matrix unit action in the
scalar product representation, put
$$
                      R_i=\sum_{j>i} E_{ji}E_{ij}.
$$
The normalized trace of the orthogonal compression of $R_i$
to our invariant subspace is at most
$$
           C_d a^2 k_i/\delta^2+o(a^2 T_d^2).                        \tag{12}
$$

To verify (12), take an orthonormal basis on individual
tuple orbits, with unitary normalized monomials. Terms of
$E_{ji}E_{ij}$ acting twice at one site cost
$\sum_p\alpha_{pj}(\alpha_{pi}+1)\le(a+1)B_j$.
An off-site term returning to the same orbit must exchange
two exponent tuples, at sites with equal raw weight and
the same deficiency flag. Its normalized coefficient is
$\alpha_{pj}\alpha_{p'i}$ by multiplying the two square
roots from the monomial basis. The coefficient vectors have
equal norms over the orbit by invariance, so Cauchy–Schwarz
bounds the expectation by the sum of these coefficients at
one assignment. For two regular sites this gives (7). For
two deficient sites the sum is at most
$(\sum_{p\in I}m_p)^2=o(a^2T_d^2)$ by (5), proving (12).

From (4)–(6) and the cap definition,
$$
 B_1=\theta ak_1+\sum_{i>1}100i\delta ak_i
                       +100d aT+E,\qquad |E|\le21d aT
$$
eventually. Indeed the omitted marked capacities are at most
$ga=o(aT_d)$, the deficient corrections cost $o(aT_d)$ and
the missing terms of $100dT$ cost $o(aT)$.
Thus $B_i-B_j\ge\delta ak_i$ for $i<j$. For $i>1$ use
the gap $100\delta$ between successive $\theta_i$ and the
tolerances in (6). For $i=1$ use the positive main difference
and the reserve $100d aT$.

Project to chains of types on the nested suffix groups of
coordinates $i,\ldots,d$, preserving the weights $B_i$.
These commuting projections diagonalize all $R_i$ there.

Indeed for successive types $\mu,\sigma$ at $i,i+1$
number the parts by actual coordinates. Then $d_j=\sigma_j-\mu_j\ge0$
for $j>i$ and $\mu_i=B_i+D'$, where $D'=\sum_{j>i}d_j$.
One has
$$
     R_i=\sum_{j>i}d_j(B_i-\sigma_j+j-i)
                         +\tfrac12((D')^2+\sum_{j>i}d_j^2).
$$
Twice $R_i$ is the difference of the suffix Casimirs less
$B_i^2+\sum_{j>i}(B_i-B_j)$, giving the formula by substitution.

Keep the chains with each $R_i$ at most $4d$ times the bound
(12). This projection has rank at least three quarters of
our dimension, since the compressed trace of the sum of bad
projectors is at most one quarter of the dimension, and
projectors have norm at most one. No invariance under the
suffix groups is needed. Inducting backwards, each suffix
type differs from the corresponding $B_j$ by $o(aT_d)$
in each part. Indeed the last one is exact, and then
$B_i-\sigma_j\ge\delta ak_i/2$ by the induction hypothesis.
The preceding formula bounds the cost $D'$ by
$$
     O_d(a/\delta^3)+o(a^2T_d^2/(\delta ak_i))=o(aT_d)
$$
since $\delta\ge1/\log a$ and $k_d$ grows at least polynomially.
In particular the full type $\xi$ satisfies
$$
         \xi_1=\theta ak_1+O_d(aT),\qquad
         \xi_i=\theta ak_i+O_d(aT_i)\quad(i>1).                    \tag{13}
$$
The constants here can be taken independent of $C$,
which affects only terms tending to zero in these estimates.

All types and their dimensions cost polynomial factors by
fixed rank. It therefore suffices to bound the multiplicity
spaces of the types (13) under each stabilizer, summed over
weight and set orbits. By polarization these spaces have
the dimensions of invariant equivariant polynomial maps with
values in $W_w\otimes S_\xi U$, of degrees $m_p$ at the sites.
Indeed the multiplicity module for the scalar tensor product
is replaced by its dual when taking these maps, which preserves
its character since the stabilizer is a product of symmetric
groups. Reading the highest coordinate of a map gives a
leading highest polynomial, and this coordinate determines
the map by equivariance and irreducibility.

## 7. Symmetric tests and corrections

We need the following spanning fact in any fixed rank $r\ge2$.
For $n,t\to\infty$, and any integer
$$
                 0\le l\le nt/(10(r+3)),\qquad l\equiv nt\bmod r,
$$
the symmetric $\mathrm{SL}_r$-equivariant polynomials of degree
$t$ in each of $n$ vectors, with values in
$(\mathbb C^r)^{\otimes l}$, span this tensor power at a generic
tuple. For any direct summand take the projections, needing
only as many tests as its dimension.

To prove this, choose $r+3$ generic reference vectors. On a
block of $r+3$ sites isolate the assignment of these vectors
in a fixed order by a separately homogeneous invariant of
bounded individual degrees. First take the product of determinants
on every $r$-subset, forcing distinct choices on this finite alphabet.
For every nonidentity permutation omit a moved index. On the
remaining $r+2$ indices take the ratio
$$
                   \frac{[Rij][Rkl]}{[Rik][Rjl]},
$$
where $R$ has $r-2$ indices and brackets denote determinants.

This ratio depends nontrivially on every displayed vector.
Varying one can make a numerator determinant zero without
killing either denominator determinant for generic other vectors.
The permuted ratio depends on a different set of variables.
Thus subtracting the denominator times the ratio's value at the
permuted tuple from the numerator kills that assignment but
preserves a nonzero value on the ordered tuple. Multiply these
factors for all nonidentity permutations.

Use complete blocks and prescribe any remaining sites so
direction counts differ by at most one. Force each such site
to its prescribed direction by taking, for each wrong choice,
a determinant containing that site, a reference in the final
complete block for that wrong direction and $r-2$ other
references avoiding both choices. This still costs bounded
degrees per site. Draw a prescribed tensor word of length
$l$ in the first $r$ directions by distributing uses of each
evenly over its sites, costing at most $t/5$ per site eventually.
Complete the remaining degrees to $t$ by determinants using
$r$ distinct directions. Indeed the total remainder $N_*$ is
divisible by $r$, at least $nt-l-O_r(n)$, and each direction
requires at most $t\lceil n/(r+3)\rceil\le N_*/r$ units.
List the units consecutively by direction and group at offsets
$0,N_*/r,\ldots,(r-1)N_*/r$ to get distinct directions.
Symmetrization now gives a nonzero multiple of the prescribed
word at this tuple, since all surviving assignments coincide.
This proves the spanning fact.

**A reserve to detect deficient labels.** Choose $s\in[2,d]$
with $k_s-k_{s+1}\ge k_2/(d-1)$, setting $k_{d+1}=0$ here.
Put
$$
 U_0=s\lceil4T/s\rceil,\quad V_0=100d^2 U_0,\quad
 J_0=\{p\in I:D_p<V_0+4T\},\qquad b'=b-|I| .
$$

In addition to $\xi$, fix $|I|,|J_0|,\sum_{p\in I}D_p$
and $\sum_{p\in J_0}D_p$ at polynomial cost. Work with
representatives $J_0\subseteq I$ under the ordinary permutations,
using their common stabilizer. This costs no binomial factor.

Write $X_p^{[s]}$ for the first $s$ coordinates of $X_p$.
In §9 we will multiply by
$$
             \prod_{p\notin I}Y_0(X_p^{[s]})^{U_0}                  \tag{14}
$$
with a free linear form $Y_0$ on $\mathbb C^s$. Pair the resulting
indices with symmetric tests in those $s$ letters at the
$b-|J_0|$ sites outside $J_0$, of degree $V_0$ per site.
The dual tensor degree $(s-1)U_0 b'$ satisfies the spanning
bound and the residue above, since $U_0,V_0$ are multiples of $s$
and $(\mathbb C^s)^*\simeq\bigwedge^{s-1}\mathbb C^s$ on $\mathrm{SL}_s$.
These factors together are highest of rectangular type $(G^s)$,
where $G=(b'U_0+(b-|J_0|)V_0)/s=O_d(aT)$. Before this last step
use desired leading weights
$$
                  A'_i=A_i-G{\bf1}_{i\le s}.
$$
Since $\delta\to0$, the loss $G$ is at most
$(1-\theta)a(k_s-k_{s+1})/4$ eventually.

**Correcting excess differences.** Starting with type $\xi$,
address successive differences $j=1,\ldots,d-1$. For the
current type $\xi'$ put
$$
         l_j=(\xi'_j-\xi'_{j+1}-(A'_j-A'_{j+1}))_+ .
$$

If $l_j=0$, skip this step and set its charges to zero.
Otherwise use $r=j+1$ and choose $0\le v_j<r$ with
$l_j+v_j\equiv0\bmod r$. Multiply by the $v_j$th power of the
minor on the first $j$ rows and the first $j$ ordered anchors.
On the first $r$ rows apply Cartan inclusion extracting the
factor $((l_j+v_j)^j,0)$. Subtraction of that shape leaves
a partition by the definition of $l_j$. On $\mathrm{SL}_r$
the dual of the extracted factor is
$\operatorname{Sym}^{l_j+v_j}\mathbb C^r$. Pair with the
symmetric tests on the $b'$ sites outside $I$, of degree $t_j$
per site the least multiple of $r$ at least
$$
                 \max(T_d,10(r+3)(l_j+v_j)/b').
$$
These pairings jointly preserve injectivity by generic spanning.

More explicitly, pass from the highest polynomial to its
covariant in the first $r$ letters, apply inclusion and
pairing, then read the remaining highest coordinate. All
unipotent relations from earlier rows into rows after $r$
are preserved. The space they fix is stable under the
first $\mathrm{GL}_r$ and under multiplication by polynomials
in these first $r$ rows only. The new first $r$ parts change by
$$
   \rho_j-l_j\quad(i\le j),\qquad \rho_j\quad(i=r),\qquad
                  \rho_j=(j(l_j+v_j)+b't_j)/r .
$$
Indeed their differences follow by subtraction of the
extracted type after minor multiplication, and their total
increases by $jv_j+b't_j$. Later parts are unchanged.
This corrects the difference at $j$, leaves earlier differences
unchanged, and can only add $\rho_j$ to the next one.

At $j=1$ we have $l_1,\rho_1=O_d(aT_2)$ by (13).
Inductively at $j>1$ the only previous addition to the
difference is $\rho_{j-1}=O_d(aT_j)$, giving
$$
     l_j\le\left(-\tfrac34(1-\theta)a(k_j-k_{j+1})
                                      +O_d(aT_j)\right)_+ .
$$
When positive this forces $k_j/k_{j+1}\to1$.
Thus $l_j,\rho_j=O_d(aT_{j+1})$ and $t_j=O_d(T_{j+1})$,
with bounds independent of $C$. The final type $\xi''$ has
$$
      \xi''_i-\xi''_{i+1}\le A'_i-A'_{i+1}\ (i<d),\qquad
                    \xi''_d\le\theta ak_d+O_d(aT_d).              \tag{15}
$$
The corrected polynomials have unchanged degrees $m_p$
at the deficient sites.

## 8. Anchors and remaining capacities

Reserve $F_0=d\lceil T_d/d\rceil$ at each site outside $I$
for the marks and final rank-$d$ tests together. Put
$$
 \begin{gathered}
 c=\lfloor F_0/(10^4d^4)\rfloor,\qquad
 H=c\left\lceil(F_0+U_0+V_0+\sum_j t_j+2d^2-e)_+/c\right\rceil,
                   \qquad Q'=c(m-|I|)-H .
 \end{gathered}
$$
Here $H/c=o(a)$ by (3), $T=o(a)$ and $c\asymp_d T_d$.
If $H>0$, every regular site satisfies $w_p\ge CT-e\ge H+c$
for sufficiently large $C$. We give an injective way to use
these sites to supply degree to all anchors.

For each ordered choice of disjoint sets $D^{(j)}$ of $H/c$
regular sites, $1\le j\le d$, replace $c$ occurrences from
each $p\in D^{(j)}$ by the anchor covector $e_{z_j}^*$.
Use precisely the simultaneous coefficient of $\prod t_p^c$
in substituting $e_p^*\mapsto e_p^*+t_pe_{z_j}^*$ there.
Apply $\rho_X$, multiply by
$$
          \prod_{j=1}^d\prod_{p\ {\rm regular},\,p\notin D^{(j)}}
                               Y_j(X_p)^c
$$
for free linear forms $Y_j$, and sum over the choices.
This map has auxiliary factors $(\operatorname{Sym}^{Q'} U)^{\otimes d}$.
It commutes with ordinary permutations preserving $I$,
using the sign twist on the input.

The map on the entire sum of initial weights is injective
over the rational function field in $X,Y_j$, also when the
leading columns at $I$ are set to zero within $\rho_X$.
To verify this rank assertion, choose independent anchors.
Fix one set choice and specialize $X_p=X_{z_j}$ on $D^{(j)}$.
Take $Y_j$ killing this anchor and none of the others, with
all other regular columns avoiding these hyperplanes. Only the
chosen term survives, with nonzero multiplier. In the nonanchor
basis of $V_X^*$ the restriction $u$ of $e_{z_j}^*$ has
coefficients $-1$ on its own set and zero on all other sets,
by the leading row relations. Thus the coefficient substitutions
can be made successively, leaving each other's donor weights
unchanged.

For one set, list each donor $c$ times in arbitrary order
$p_1,\ldots,p_H$. At step $n$ apply
$$
                     \sum_i u_i E_{i,p_n}-(n-1)u_{p_n}\mathrm{Id}
$$
in the nonanchor basis. The product divided by
$(c!)^{H/c}$ is the desired coefficient. In tensor slots
the correction cancels the contribution from the $n-1$
slots already replaced by $u$, and the factorials remove
the orderings of fresh slots. This passes to Schur functors.
At step $n$ the donor weight is at least $H$ since it loses
at most $c$ units in all. The operator on weight $w'$ in
that donor direction has diagonal $u_{p_n}(w'-n+1)\ne0$,
and all other terms lower this weight. Taking the largest
weight present proves injectivity step by step. This exhibits
a nonzero maximal minor, proving generic injectivity even
for inputs with coefficients depending on $X$.

**Site degrees.** The effective degrees to be supplied
outside the preceding map are $D_p-dc$ at regular sites,
$e+H$ at anchors and $D_p$ otherwise. Indeed a donor pays
$c$ through the transfer and $(d-1)c$ in the multiplier.
All these degrees are at most $a$, since $e+H=O_d(T)$
if $H>0$ and $e\le a$ otherwise.

Subtract the initial $m_p$, the correction costs $\sum_jt_j$
outside $I$ with the extra minor degrees $\sum_{j\ge i}v_j$
at anchor $z_i$, the reserve $F_0$ outside $I$, and the
degrees $U_0$ outside $I$, $V_0$ outside $J_0$. Write $c_p$
for the remaining capacities.

These capacities are nonnegative with at least $d$ units
remaining at every anchor. Indeed the regular margin
$D_p-m_p\ge ((1-\theta)C-100d)T$ covers all the $O_d(T)$
charges for sufficiently large $C$, which we now fix using
the bounds above independent of $C$. At $y_j$ use
$D_{y_j}\ge0.2a$. At anchors the extra $2d^2$ covers the
unary minor degrees and leaves the claimed margin.
On $I\setminus J_0$ use $D_p\ge V_0+4T$ and $m_p\le3T$,
and on $J_0$ there is no charge after $m_p$.

**A residual factor.** By (15) the needed free type
$\tau_i=A'_i-A'_d-\xi_i''+\xi_d''$ is a partition.
The excess is
$$
        u=\sum c_p-|\tau|
             =d(A'_d-q-\xi_d'')-b'F_0-dQ'\ge0.0005ak_d             \tag{16}
$$
eventually. Indeed the $m_p$ and correction charges sum to
$|\xi''|$, and the detector uses $sG$ units. For the bound
use (3), (15), $d(1-\theta)=0.001$ and when $s=d$ the
bound $G\le(1-\theta)ak_d/4$.

Take $(2d+1)b\le l<(2d+1)b+2d$ congruent to $u$ modulo $2d$.
Construct an equivariant multiplier of degrees $c_p$ with
values in $S_\tau U\otimes\operatorname{Sym}^l U$ for
$\mathrm{SL}_d$. Take $\tau_i-\tau_{i+1}$ wedge factors of
size $i$ for each $i<d$, projecting to the Cartan component.
If their number is odd, put one on the first $i$ ordered
anchors. Use all others in pairs of identical wedges.

Also take $(u-l)/(2d)$ pairs of identical determinants of
size $d$, and $l$ single vectors multiplied in the symmetric
algebra. Use distinct sites within each wedge or determinant
and at most one site of $I$ in each. Sum over all admissible
choices realizing the degrees. The pairs make the sum
independent of orientation and symmetric under the weight
stabilizer fixing the marks and preserving $I,J_0$.

Such choices exist. Pay the unpaired anchor wedges first.
Use each pair of units available locally at a deficient
site in a separate determinant pair, completed by $d-1$
other sites outside $I$. This is possible since the total
deficient capacity is $o(aT_d)$ by (5), so throughout this
part the total capacity outside $I$ remains at least
$u/2\gg da$, with each individual capacity at most $a$.
Every site in $I$ then has at most one unit. Fill all
remaining pairs greedily. If fewer than $d$ sites had
at least two units, the total would be at most $(d-1)a+b<l$.
The last $l$ units give the single vectors.

Read the highest coordinate in the free type, keeping the
symmetric slots as auxiliary indices. This is a nonzero
polynomial even on setting all $X_p$ on $I$ equal to the
first basis vector. Indeed take the other columns generic
real with first coordinate one and evaluate the symmetric
slots on the first-coordinate functional. The highest
coordinate of a wedge uses its first rows, the paired
factors give positive squares, and the unpaired anchor
wedges give a common nonzero factor.

## 9. Passing to all permutations and recovering the inputs

Multiply the corrected leading polynomial at each $w$
by the preceding highest coordinate, retaining the auxiliary
slots. The highest readings multiply by the Cartan rule.
Sum translates under ordinary permutations preserving $I,J_0$,
and sum over the raw weight orbits for the fixed data of §7.
Their original raw weight spaces are independent.

Apply the common transfer and $\rho_X$ of §8. To distinguish
marks use, for each $p\notin I$, the tag
$$
       L_p=X_p\otimes\prod_{i\notin I,\,i\ne p}X_i
                     \in U\otimes\operatorname{Sym}^{b'-1}U .
$$
These tags are independent at generic columns because evaluating
the second factor on a functional killing $X_p$ and no other
column isolates this tag. Multiply by the ordered tensor of
the $h$ tags at the marks. The auxiliary space is now
$$
 \operatorname{Sym}^l U\otimes
 (\operatorname{Sym}^{Q'} U)^{\otimes d}\otimes
 (U\otimes\operatorname{Sym}^{b'-1}U)^{\otimes h}.
$$
Pair against a family of symmetric tests spanning its dual
generically, using the $b'$ sites outside $I$ at degree
$F_0-h$ per site. This is possible by §7 since the dual
tensor degree
$$
          (d-1)(l+dQ'+b'h)\le b'(F_0-h)/(10(d+3))
$$
eventually by $Q'\le b'F_0/(10^4d^4)$, $l=O_d(b)$ and
$h=o(F_0)$. Its residue is $-l-b'h\equiv b'(F_0-h)\bmod d$
by (16). Finally multiply by (14), apply the corresponding
rank-$s$ tests of §7 and average over all $b$ sites.

This gives target polynomials of degree $a$ in each site.
The auxiliary contractions are equivariant, so the leading
highest differences are the corrected differences plus the
free type differences and the detector contribution, exactly
those of $A$. The transverse highest equations and additions
of leading rows into transverse rows hold by §1. The transverse
type $\nu$ and the total degree now force the full weight
$\lambda$.

**Joint injectivity.** Suppose all averages vanish for the
fixed data. First retain terms whose transverse degree at
each site of $J_0$ exceeds $a-(V_0+4T)$ and whose total
there is $|J_0|a-\sum_{p\in J_0}D_p$. Outside $J_0$ the
individual degree is at most this threshold. At regular
sites a donor loses at most $c$ occurrences, and
$CT-c\ge V_0+4T$ by our choice of $C$. At the marks use
the anchor allowance and the $0.2a$ bound. Thus only terms
with exactly this set $J_0$ remain. At any $p\in J_0$ the
maximum transverse degree is $a-D_p$, with no transfers
there. The sum condition therefore takes the part with all
these maxima, precisely the result of setting the leading
columns on $J_0$ to zero **inside $\rho_X$ alone**.
All other factors retain their original columns.

The rank-$s$ probes are symmetric outside $J_0$ and span
there generically. We recover a zero polynomial identity
with $Y_0$ free. Set $Y_0$ to the $s$th coordinate functional
and reduce modulo
$$
              (X_{sp}^{U_0}:p\in I\setminus J_0).
$$
Any other possible $I'$ omits some $p$ in this difference
since the sizes agree and both contain $J_0$. Its factor
(14) vanishes. For the surviving $I$ this factor is a unit
over the function field of columns outside $I$.
Extract total transverse degree $|I|a-\sum_{p\in I}D_p$ on
$I$, which sets the leading columns on all of $I$ to zero
inside $\rho_X$. This extraction commutes with reduction
in the leading variables.

The rank-$d$ probes and the mark tags have left inverses
over the field of columns outside $I$, hence also over
this quotient. They recover the vanishing of the tensor
for each ordered placement of the marks. For the original
placement all remaining permutations preserve $I,J_0$ and
fix the marks, giving identical translates with nonzero
multiplicity. The common transfer map with the indicated
specialization likewise has full column rank there by §8,
using free $Y_j$ if needed. Cancel it, then separate the
initial raw weights.

For each weight we have recovered that the corrected
polynomial times the residual multiplier vanishes in the
quotient. Adjoin all remaining leading variables, apart
from the truncated ones, and the auxiliary variable for
the symmetric slots to the coefficient field. The multiplier
has nonzero constant term in the truncated variables by
the specialization at the end of §8, since $s\ge2$.
Hence it is a unit. The corrected polynomial has separate
degree at most $3T<U_0$ at the truncated sites. Its
vanishing in the quotient is therefore an identity.
The prior joint injectivity of the corrections recovers
the original input. The same argument includes empty sets.

The parameters fixed in §§6–7 and all probes except the
mark tags cost polynomial factors in $a$. There are finitely
many correction steps and only bases of the desired Schur
or symmetric summands are used. The mark tensor costs
$\exp(O_d(h\log a))$ by fixed rank. Hence the joint tests
give the second inequality in (8). As $g=a^{o(1)}$ and
$P=\lfloor a^{\epsilon/4}\rfloor$, the two inequalities give
$T_b\ge a^{c_dP-O_d(g+1)}S\ge a^{a^{\epsilon/5}}S$ eventually.
This proves the proposition. $\square$
