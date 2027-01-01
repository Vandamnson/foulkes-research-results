# Mixed harmonics by the site Casimir

Research draft, 1 January 2027. This supplement accompanies the [restoration theorem](Proof.md#1-statement). Independent review is pending.
We work over the complex numbers. We keep the full ordered-site
polynomial ring until imposing the weight and permutation character.

## 1. Statement

At each of $n$ ordered sites use positive variables in $X\oplus Z$
and negative variables in $Y\oplus W$. Put $r=\dim(X\oplus Z)$,
$s=\dim(Y\oplus W)$, $h=\dim X$ and $k=\dim Y$.
In either alphabet the high letters $X$ or $Y$ precede the low
letters $Z$ or $W$. For the contraction between a positive letter
$i$ and a negative letter $j$ write
$$
 L_{ij}=\sum_{p=1}^n\partial_{x_{ip}}\partial_{y_{jp}} .
$$
Here $x$ and $y$ denote the two full alphabets.
Use the factorial inner product and the usual row operators
$E_{ij}=\sum_p x_{ip}\partial_{x_{jp}}$, or their negative-alphabet
counterparts. Define
$$
 C=\sum_{i,j}L_{ij}^*L_{ij}
      +\sum_{\mathrm{either\ alphabet}}\
          \sum_{\substack{i\text{ high}\\j>i}} E_{ij}^*E_{ij}.
$$

Consider a nonzero subspace $F$ of these polynomials at common
signed degree $d$ per site, transforming under the permutations of the
sites by either the sign or the trivial character $\epsilon$. Assume
that on $F$ the high letters have fixed weights $u,v$, written in
decreasing order, and the low groups have highest weights
$\sigma,\theta$. Impose all $L_{ZW}=0$. Write $|\cdot|$ for the sum
of parts. Suppose
$$
 |u|+|v|+|\sigma|+|\theta|\le a^{1+o(1)},\qquad
                          n-r-s\ge a^{1-o(1)},
$$

$$
   u_h-\sigma_1,\ v_k-\theta_1\ge a^{.98},\qquad
 \operatorname{tr}(P_F C)\le a^{1.30}\dim F .
$$
Omit either gap test if its high alphabet is empty and take an empty
low type to have first row zero. Here $P_F$ denotes orthogonal
projection. In particular $h+k\le a^{.02+o(1)}$.

Then for large $a$ there are two partitions $\rho,\tau$ with
$|\rho|-|\tau|=nd$ and
$$
 H_n^\epsilon(\rho,\tau;d)\ge\exp(-a^{.54})\dim F
$$
in the notation of the restoration theorem. The high parts
of $\rho,\tau$ differ coordinatewise from $u,v$ by at most $a^{.75}$.
Writing $\rho_{\rm low}$ after the first $h$ parts, and
$\tau_{\rm low}$ after the first $k$, one has
$$
 \rho_{\rm low}\subseteq\sigma,\qquad \tau_{\rm low}\subseteq\theta .
$$
The two differences together have at most $a^{.38}$ boxes. Every
column in each skew difference has at most $h+k$ boxes, hence
at most $a^{.19}$.

## 2. Site types and the contraction Casimir

Let the group $\mathrm{GL}_n$ act on the site index, with the positive
letters carrying the defining action and the negative letters its
dual. Its diagonal weights and permutation action are exactly the
signed degrees and the site permutations above. Each contraction
is an intertwiner for this group. The factorial inner product is
invariant under the compact groups of both sites and rows.

By matrix Cauchy, the summand of full row types $A,B$ carries
the site module $\mathbf S_A(\mathbb C^n)\otimes\mathbf S_B(\mathbb
C^n)^*$. Write $(\rho;\tau)$ for an occurring rational type whose
positive parts are $\rho$ and whose negative parts are minus the
reverse of $\tau$, allowing intervening zeros.

We have $\rho\subseteq A,\tau\subseteq B$. Indeed $B$'s dual is
contained in a tensor power of the dual defining module. Tensoring
by one such factor only subtracts a box in some position, by Pieri
after a determinant twist. This proves the first containment, and
duality proves the second. The common loss
$\delta=|A|-|\rho|=|B|-|\tau|$ is fixed once the site type and
the two total degrees are given.

Write $D^+_{pq}=\sum_i x_{ip}\partial_{x_{iq}}$ and
$D^-_{pq}=\sum_j y_{jp}\partial_{y_{jq}}$. The site matrix unit
acts by $D^+_{pq}-D^-_{qp}$, whence
$$
 \sum_{ij} L_{ij}^*L_{ij}=\sum_{pq}D^+_{pq}D^-_{pq}
                 =\tfrac12(c_n(A)+c_n(B)-c_n(\rho)-c_n(\tau))
$$
on these types. Indeed take the difference of the two individual
quadratic Casimirs and the diagonal one. Its eigenvalue on a weight
$\mu$ of a highest vector is
$c_n(\mu)=\sum_i\mu_i(\mu_i+n+1-2i)$
by commuting raising operators to the right. In particular
$c_n(\rho;\tau)=c_n(\rho)+c_n(\tau)$.
Each removed cell in row $i$, column $j$ reduces $c_n$ by
$n+2j-2i$. Thus
$$
        \sum L_{ij}^*L_{ij}\ge\delta(n+2-r-s).                    \tag{1}
$$
Consequently exactly the $\delta=0$ types are harmonic.
In each pair $A,B$ this site type occurs once, as the Cartan
summand with $\rho=A,\tau=B$. In particular its space of site
weight $(d^n)$ and permutation character $\epsilon$ has dimension
$H_n^\epsilon(\rho,\tau;d)$, using these ranks.

## 3. Finding good site types

Decompose into the full row types, site type, and subgroup types
$\xi,\sigma$ on the positive side and $\zeta,\theta$ on the negative
side, at high weights $u,v$. These decompositions are compatible by
the usual nested compact groups. On each summand all the pieces of
$C$ are scalar.

For instance the sum of the squares of the positive high raising
operators internal to $X$ is
$$
  \tfrac12(c_h(\xi)-c_h(u))\ge \tfrac12\|\xi-u\|^2 .
$$
This follows by the same Casimir expansion and dominance of $\xi$
over $u$. For the positive high-low terms one obtains
$$
 \sum_{i\in X,j\in Z} E_{ij}^*E_{ij}
       =\tfrac12(c_r(A)-c_r((\xi,\sigma)))
       \ge e_X(\xi_h-\sigma_1+1),\qquad
                        e_X=|A_{\rm high}|-|u| .                   \tag{2}
$$
Indeed subtract the two subgroup Casimirs from the full one and
commute the raising operators to the right. Here $(\xi,\sigma)$
denotes concatenation. The branching rule gives $\xi\subseteq A$
and $A_{\rm low}\subseteq\sigma$ by interlacing. Thus one moves
$e_X$ boxes from the last segment to the first to reach $A$,
increasing $c_r$ by at least $2(\xi_h-\sigma_1+1)$ per box.
Use zero for the corresponding sum when a segment is empty.
Define $e_Y$ in the same way.

Call a site type good if at least one of these summands has
$C\le a^{1.31}$. Since the trace of the projection to all its
complement in $F$ is at most $a^{-.01}\dim F$, projection to the
good site types has rank at least $(1-a^{-.01})\dim F$. For each
good site type choose one such witness summand. By (1)–(2)
$$
 \delta\le a^{.31+o(1)},\qquad
 \|\xi-u\|,\|\zeta-v\|\le 2a^{.655},\qquad
                         e_X,e_Y\le2a^{.33}.
$$
For the last bounds the gaps of $\xi,\zeta$ over the low types
are at least $a^{.98}/2$ eventually.
As $\rho\subseteq A$ with $\delta$ cells lost, and
$\xi\subseteq A_{\rm high}$ with $e_X$ cells lost,
the claimed high-coordinate control follows. Also
$$
   \rho_{\rm low}\subseteq A_{\rm low}\subseteq\sigma,\qquad
          |\sigma|-|\rho_{\rm low}|\le e_X+\delta ,
$$
and similarly for $\tau,\theta$. These bounds are properties of
the site type alone, even when other summands in it have large $C$.
We may project $F$ to the whole of each good site type. This preserves
its weights, permutation character, low highest conditions and low
contraction equations. There is no projection to the witness summand.

## 4. Low skew heights from the missing contractions

On one good site type consider all products of $\delta$ contractions.
Their joint map is injective. Indeed positive loss implies that
one contraction survives by (1), and this contraction has the same
site type with the loss reduced by one. Iterate. At loss zero the
result is harmonic and belongs to full row types $\rho,\tau$ by
Section 2.

The contractions commute and any involving a $Z,W$ pair gives
zero on our vectors. Recording the indices in the raw joint map
therefore embeds the projected input into
$$
 \mathbf S_\rho(X\oplus Z)\otimes\mathbf S_\tau(Y\oplus W)
 \otimes
 \operatorname{Sym}^\delta
 \big((X\otimes Y)\oplus(X\otimes W)\oplus(Z\otimes Y)\big)
 \otimes\mathbb C^{H_n^\epsilon(\rho,\tau;d)} .                     \tag{3}
$$
This is equivariant for the four separate row groups. One may
allow unused zero rows since none of the appearing types has
more rows than its degree.
The fourfold equivariance only concerns the maps and their ambient
spaces. It is not assumed that $F$ itself is invariant.

On any term of (3) contributing a highest vector of type $\sigma$
in $Z$, write $\sigma'$ for the $Z$-type coming from
$\mathbf S_\rho(X\oplus Z)$. Cauchy on the $Z\otimes Y$ slots
shows that the remaining $Z$-type has at most $k$ rows.
Hence $\sigma'\subseteq\sigma$ and each column of
$\sigma/\sigma'$ has at most $k$ cells by Littlewood–Richardson.
Interlacing gives
$$
                    \rho_{i+h}\le \sigma'_i\le\rho_i .
$$
Thus each column of $\sigma'/\rho_{\rm low}$ has at most $h$
cells. The two estimates give the required bound. The same
argument treats $W$, with $h,k$ exchanged.

## 5. Multiplicity costs

It remains to count the copies needed to contain these vectors.
The low highest weights let us restrict to the first
$\ell(\sigma),\ell(\theta)$ low rows, since no variable in any
later row occurs. Thus all relevant ranks and parts are polynomial
in $a$, including if $n$ is much larger. The number of possible
good site types is at most
$$
 \exp\big(O((1+h+k+a^{.33})\log a)\big)
$$
by recording the high parts and the at most $O(a^{.33})$ deletions
from the two fixed low types.

In (3), ignore the high subgroup conditions. For fixed $\sigma'$
the multiplicity of $\mathbf S_{\sigma'}Z$ in
$\mathbf S_\rho(X\oplus Z)$ counts chains of $h$ interlacings
from $\rho$ to $\sigma'$. At each step record all the as yet
undeleted high parts, at cost $O(h^2\log a)$ over the chain.
Align the low tails after these successively shorter high segments.
Then the low parts increase weakly by interlacing. Their total
increase is at most $e_X+\delta$ since $\sigma'\subseteq\sigma$.
Record each increment by step and row. The same argument works
for the other alphabet. The number of choices of $\sigma',\theta'$
also fits this bound.

Finally the slot factor is contained in the sum of ordered tensors
using $\delta$ pairs. Retaining the high slots as free indices costs
$\exp(O(\delta\log a))$. The number of copies of $\sigma$ from
$\sigma'$ after tensoring with the low slots is at most the number
of paths adjoining one cell per slot, by Pieri. This adds
$\exp(O(\delta\log a))$ as well, including the $W$ contribution.
Thus the overall loss, including summing over good types, is bounded
in logarithm by $O((1+h^2+k^2+a^{.33})\log a)<a^{.54}/2$.
Comparing to the projection rank in Section 3 proves the claim.

### Small checks

The accompanying [finite check](cross_check.py) compares the two Casimir operators
on ordered monomials over the integers. It also enumerates small
spaces at fixed site highest weight and low row highest weights
and stacks their defining equations with all products of the
required number of contractions omitting the low-low pairs.
Ranks in this second test are taken modulo $1000003$.
The conditions reach the predicted height limit, and dropping
the low-low contraction equations permits forbidden heights.
These are finite checks only.

There is also a direct illustration of the role of these equations.
For $h=k=1$ and three low rows per alphabet, with at least eight
sites, the determinant of the $3$-by-$3$ low block $ZW^\mathsf t$
is a site invariant of low types $(1,1,1)$ and $(1,1,1)$.
Its site type has empty low parts, so the skew height is three
on both sides. This exceeds $h+k=2$ when the low equations are
omitted. This example only concerns the algebraic height step.

## 6. A version without a bound on the total loss

There is a useful variant when the total number of boxes removed from low rows can be large. Keep the size and rank hypotheses of Section 1 with $h+k\le a^{0.03}$, and keep the low highest types and the low-low contraction equations. The high weights need not be specified if the two full degrees are fixed. Drop the gap and trace requirements. Then among the site types occurring in $F$ there is a pair $(\rho;\tau)$ with
$$
             H_n^\epsilon(\rho,\tau;d)
                        \ge \exp(-a^{0.54})\dim F .                   \tag{4}
$$
Here occurring means with nonzero orthogonal projection. For every such pair the low tails are still contained in $\sigma,\theta$ with the column height losses at most $h+k$. There is no bound here on individual changes of the high weights. The conclusion applies also after projecting onto any prescribed collection of site types and using the dimension of that image.

The height proof of Section 4 uses only the vanishing of the low-low contractions. For the dimension bound put $M$ equal to the sum of the two full degrees. There are at most $\exp(O(\sqrt{M+1}\log(M+2)))$ partitions of size at most $M$, by recording the parts above $\sqrt M$ and the multiplicities below. Hence even recording a chain of $O(1+h+k)$ arbitrary partitions costs at most $\exp(a^{0.53+o(1)})$. This suffices to count the possible site types as well as the successive restrictions of the two full row representations in (3) to their low groups.

The factor $\operatorname{Sym}^\delta$ in (3) splits by the three summands inside it. The part on $X\otimes Y$ costs at most $(M+1)^{hk}$. The part on $Z\otimes Y$, on forgetting $Y$, is a sum of products of $k$ symmetric powers of $Z$, with at most $(M+1)^k$ choices of their degrees. Its multiplicities after tensoring with the low representation are counted by $k$ horizontal strips by Pieri. Use the same argument on $W$ with $h$ strips. All costs, including the choice of degrees, still have logarithm at most $a^{0.53+o(1)}$. This proves (4) by the injection in Section 4. The small alphabet controlling the skew heights is also what bounds the multiplicity cost.
