# Repeated omissions at odd order

Use the notation of [the two-edge identity](Path.md). Take odd $n\ge5$, $d=n-2$, $m=n-1=d+1$, and put
$$
               b=\binom m2=\frac{d(d+1)}2 .
$$
This $b$ counts pairs in $M$. Let $F$ be a highest vector of
type $\mu$ in $m$ letters with $\mu_m=2$ and $B_n F=0$.
We prove $H=p_h^2F=0$ for every $h$.

## 1. What survives in the other slots

Suppose $H\ne0$. The [square identity](../adjacent-cofactors/MarkedSquare.md#1-a-repeated-cofactor)
gives $D_{u,M}H=0$. On these $m$ slots the polynomial is alternating
of degree $d$ in each. By [the odd critical theorem](../alternating-critical/Proof.md),
the only possible types here are $(b,b)$ and $(d^m)$. The latter
cannot occur, since the total type $\mu-(2^m)$ of $H$ has fewer
than $m$ parts. By Pieri the total highest weight must be
$$
                            (b+n-s,b,s),\qquad 0\le s\le n .
$$
Indeed $b\ge n$, and the factor on $h$ is a row of length $n$.

Use the first three letter coordinates. Write $h$ also for its slot variable,
$[ij]$ for the determinant on the first two coordinates of old slots
$i,j$, and $[hij]$ for the determinant on the first three in
that order. These are now polynomial brackets. With the pairs ordered
by $i<j$ in $M$, put
$$
 H_s=\frac{h_1^{n-s}}{\binom bs}\,[z^s]
              \prod_{i<j\text{ in }M}\big([ij]+z[hij]\big).            \tag{1}
$$
This is the required highest vector up to scalar. Each product consists
of initial minors. The product is alternating in $M$, and at fixed $h,z$
all its brackets come from one two-form on three letters, hence a decomposable
two-form. Thus its $M$-part lies in the binary Vandermonde type $(b,b)$.
At binary values of $M$, (1) is $h_1^{n-s}h_3^s\prod [ij]$, so it is nonzero.
Multiplicity one in the critical theorem and Pieri justify replacing $H$
by $H_s$ after a common scaling of $F$.

## 2. The binary scalar of the smaller map

For a two-dimensional letter space $U$, the map $B_d$ on $d$
alternating slots of degree $d$ satisfies
$$
         B_d=\beta D_{u,L},\qquad \beta=1+\frac{2}{d+1}
                                      \qquad(d\text{ odd}).            \tag{2}
$$
To see this, write $A_{ui}=E_{ui}s_{ui}$ on degrees $d,d-1$
at $u,i$. Then $s_{ui}D_{u,L-i}=A_{ui}^{-1}D_{u,L}$.
On the pair label $(2d-1-r,r)$ the scalar of $A_{ui}$ is
$(-1)^r(d-r)$ by the two-slot strings. The pair dimension in two
letters is $2(d-r)$, so the trace of $A_{ui}^{-1}$ is
$2\sum_{r=0}^{d-1}(-1)^r=2$.

On $S^d U\otimes\bigwedge^d S^{d-1}U$, the operator
$\sum_{i\in L}A_{ui}^{-1}$ acts by a scalar. Indeed the exterior
factor is a line, and the sum is equivariant. The sum acts by the partial
trace over $S^{d-1}U$, since the sum of an endomorphism acting once
in each position acts on a top exterior power by its trace. Apply this
entry by entry on $S^d U$. Its scalar is therefore $2/(d+1)$,
giving (2).

Now restrict just the slots in $L=M-p$ and the receiver $u$
to the first two letter coordinates, leaving $h,p$ free. All
transfers and swaps on the smaller map restrict to the corresponding
binary operations. From [the path formula (3)](Path.md#1-the-identity)
and (2), cancelling the strict transfers of $D_{u,L}$ in two letters,
we obtain
$$
               2\beta K=-(1-s_{ph})E_{ph}H
                        \quad\text{on binary } L.                      \tag{3}
$$

The signed maximal derivatives satisfy $\sum_j\partial_j p_j=0$
by expansion with a repeated row. Applying this to $p_h F$ and
contracting with $h$ gives
$$
                       n H+\sum_{p\in M}E_{hp}(p_h p_p F)=0 .
$$
Use (3) for each $p$ separately. This is valid after applying
$E_{hp}$, since $p$ is still unrestricted in its own equation.
Only now take all of $M$ binary. As $s_{ph} E_{ph}=E_{hp}s_{ph}$,
$$
          2n\beta H=\sum_{p\in M}
                       (E_{hp} E_{ph}H-E_{hp}^2s_{ph}H).              \tag{4}
$$

## 3. Evaluating the two sums

Choose $h=(1,0,1)$ and $x_i=(1,t_i,0)$ for $i\in M$, with distinct
nonzero $t_i$. Then $H=\prod_{i<j}(t_j-t_i)\ne0$. Put
$r_{pj}=t_j/(t_j-t_p)$, so that $r_{pj}+r_{jp}=1$.
Let $U_1,U_2$ be the respective sums on the right of (4), each
divided by $H$, before the minus sign. We claim
$$
 \begin{aligned}
  U_1&=nm-2s+(n-s)(b-s),\\
  U_2&=\frac{2}{\binom bs}\!
      \sum_{\substack{0\le j\le2\\0\le s-j\le d}}
       (-1)^{s-j}\binom m{s-j}\binom{b-d}j\binom{n-s}{2-j}.
                                                               \tag{5}
 \end{aligned}
$$

For $U_1$ use the coefficient of $\epsilon z$ in $H$ with
$$
              p\mapsto p+z h,\qquad h\mapsto h+\epsilon(p+z h).
$$
Here $p$ also denotes its vector. Select a uniformly random subset
of $s$ pairs in (1) to use the three-letter brackets. Relative to
their initial values the selected factors involving $p$ are unchanged,
and all other selected factors are multiplied by $1+\epsilon z$.
Unselected pairs $p,j$ contribute $1+zr_{pj}$ and the power
at $h$ contributes $(1+\epsilon(1+z))^{n-s}$.
Thus the desired coefficient after division is $n-s$ plus the number of
selected pairs avoiding $p$, plus $n-s$ times the sum of $r_{pj}$
over unselected incident pairs. Summing over $p$ and averaging gives
$m(n-s)+(m-2)s+(n-s)(b-s)$, the first formula.

For $U_2$ use twice the coefficient of $z^2$ with
$$
                     h\mapsto p+zh,\qquad p\mapsto h .
$$
If $j$ of the selected pairs avoid $p$, their ratios are $z$.
The $s-j$ selected pairs incident to $p$ have ratio $-1$
by exchanging the first and the $p$ column. For the unselected
incident pairs the ratios are $r_{pi}$. The power contributes
$(1+z)^{n-s}$. It remains to sum products on the $d-s+j$
unselected incident pairs. For $k=s-j$ this yields
$$
          \sum_{p\in M}\
               \sum_{\substack{J\subseteq M-p\\ |J|=d-k}}
                          \prod_{i\in J}r_{pi}=\binom mk .
$$
Indeed for fixed $J+p$ the sum over its possible distinguished
elements is the Lagrange interpolation formula for the constant
one evaluated at zero. There are $\binom{m}{m-k}$ choices of this
set. Counting also the pairs avoiding $p$ gives the second formula.

## 4. Strict separation

Equation (4) would require $U_1-U_2=2n\beta$. For $n=5$, direct
substitution in (5) gives, in order $s=0,\ldots,5$, the differences
$$
                   U_1-U_2-2n\beta:
                   \quad 15,\ 27,\ 15,\ 3,\ -9/5,\ -1 .
$$
None vanishes.

Take $n\ge7$ and put $g=n-s$. In the sum for $U_2$, use the
probabilities
$$
              \frac{\binom d{s-j}\binom{b-d}j}{\binom bs}
$$
of exactly $j$ nonincident selected pairs. They sum to at most one
over the indicated range. The absolute multiplier on each is
$$
                    \frac{2m}{g-1+j}\binom g{2-j} ,
$$
whose denominator is positive because $s-j\le d$.
For $j=0,1,2$ the values are $mg,2m,2m/(g+1)$, respectively,
when defined. Thus $|U_2|\le m\max(g,2)$.
If $g=0$ the only possible term has $j=2$ and is negative since
$d$ is odd. Also
$$
                 U_1=n(n-3)+g(b+2-n+g).
$$
For $g\ge2$ we have $b+2-n\ge m$, so
$U_1-U_2\ge n(n-3)$. At $g=1$ the same lower bound loses at most
one, since $b+3-n-2m=(n^2-9n+12)/2\ge-1$ for $n\ge7$.
Consequently $U_1-U_2\ge n(n-3)-1>2n(1+2/(n-1))$ throughout.
The contradiction proves $H=0$. $\square$
