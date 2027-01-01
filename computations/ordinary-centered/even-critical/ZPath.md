# Restoring two donors excludes the exceptional six-slot type

Work over $\mathbb C$, with the slot action twisted by $\det^{-d}$.
Let $q\ge1$ be odd, and $P=q(q+3)-1$. Consider the rows
$$
\begin{aligned}
 A&=(P,0,0,-P-2),\\
 X&=(P,q,0,-q-1,-P-3),\\
 Z&=(P,q,q,-q-1,-q-1,-P-4).
\end{aligned}
$$
Take a vector $G$ of weight $(P,-P,-1,-1,-2,-2)$ in the order
$x,y,u,v,z,z'$, with successive types $A,X,Z$ on the first
four, five and six slots.

**Lemma.** If $G$ lies in the image of $E_{v,z}E_{v,z'}$, then $G=0$.
This applies in particular to the image of all four transfers
$E_{u,z}E_{u,z'}E_{v,z}E_{v,z'}$. Projection to the full type $Z$
preserves the image. The hypotheses on $A,X$ need only hold for
the resulting vector, not for the preimage.

## 1. A three-slot obstruction

The $x$ weight is already the largest part $P$. The space of this
weight is killed by all raises into $x$. Its remaining type is
obtained by dropping that part. This follows by taking a highest
vector for all remaining slots. Likewise for the smaller prefixes.
Since the two transfers in the lemma preserve the $x$ weight,
we are reduced to the following Gelfand–Tsetlin pattern $g$
in the order $y,u,v,z,z'$.
$$
\begin{array}{l}
(-P)\\
(0,-P-1)\\
(0,0,-P-2)\\
(q,0,-q-1,-P-3)\\
(q,q,-q-1,-q-1,-P-4).
\end{array}                                                              \tag{1}
$$
The second row is forced by interlacing and the weights.
Multiplicity spaces are spectators.

On $v,z,z'$ twist further by $\det^2$, to weights $(1,0,0)$.
The last two slots have spin one. Indeed at fixed third and fifth
rows the fourth row has its first three entries fixed and its last
entry can vary from $-P-4$ to $-P-2$. The branching space therefore
has three one-dimensional weights, of differences $-2,0,2$,
and is a single spin-one representation. In particular
$$
                           g_-=E_{z',z}g\ne0                              \tag{2}
$$
is a multiple of the pattern with last entry $-P-4$ in row four.
We will show that
$g$ has nonzero projection to the following three-slot type in
the new convention.
$$
                         (q+1,0,-q).                                     \tag{3}
$$

This suffices. Indeed project to (3), which commutes with
$E_{v,z}E_{v,z'}$ and with the spin test.
In the dual type $(q,0,-q-1)$ use the traceless model
$X_i,Y_i$, $T_i=X_iY_i$ modulo $T_v+T_z+T_{z'}=0$ as in
[the one-receiver calculation](../critical-factor/Pair.md#1-one-receiver).
The annihilator of the image contains the dual vector
$$
  Y_v\,\frac{T_z^{q+1}-T_{z'}^{q+1}}{T_z+T_{z'}}
          = Y_v\sum_{i=0}^{q}(-1)^i T_z^{q-i}T_{z'}^i.
$$
Indeed it is killed by the same two transfers in the dual action,
since their transposes act with a minus sign and the transfers commute.

At $v$ weight $-1$ the dual is freely represented by $Y_v$ times
bidegree $(q,q)$ in the two remaining standard and dual variables.
This follows by eliminating every $X_vY_v$ with the relation.
The action on the last two slots gives one copy of each spin
from zero to $q$ by Clebsch–Gordan. The weight-zero line of spin
one has polynomial $(T_z-T_{z'})(T_z+T_{z'})^{q-1}$ after omitting
$Y_v$, by the traceless endomorphisms multiplied by an invariant.
The displayed annihilator has nonzero projection to this line.
In the invariant factorial inner product its pairing with the line
is a positive factor times
$$
                    \sum_{i=0}^q(-1)^i(q-2i)i!(q-i)! .
$$
Reflection doubles the first half, whose terms alternate with
strictly decreasing positive magnitudes. Thus the annihilator is
nonzero on the unique spin-one weight line in (3), proving the lemma
once (2) and the nonzero projection are verified.

## 2. The central operators

Use local indices $1,2,3$ for $v,z,z'$, respectively, with
the extra twist by $\det^2$. Write $C(a)$ for the column determinant
$$
 \sum_{\sigma\in S_3}\operatorname{sgn}(\sigma)
 \prod_{j=1}^{3}\left(E_{\sigma(j),j}
                     +(a+2-j)\delta_{\sigma(j),j}\right)
$$
in $a$, with factors in increasing column order.
It is central. To see this introduce exterior variables $e_i$
commuting with the matrix units and put
$\eta_j=\sum_i e_i E_{ij}$, $\omega_j(t)=\eta_j+t e_j$.
The commutators give
$\eta_i\eta_j+\eta_j\eta_i=\eta_j e_i+\eta_i e_j$,
so
$$
         \omega_i(t+1)\omega_j(t)=-\omega_j(t+1)\omega_i(t).
$$
The product $\omega_1(a+1)\omega_2(a)\omega_3(a-1)$ is therefore
alternating in the three column labels. Under the commutator
action on the enveloping algebra together with the dual action on
the $e_i$, each $\omega_j(t)$ transforms as a dual basis element.
Thus the product has inverse determinant character, also the
character of $e_1e_2e_3$. Its coefficient, the column determinant,
is central as claimed.

On a highest weight $\alpha$ the determinant acts by
$\prod_i(a+\alpha_i+2-i)$, since the rightmost moved column
in each nonidentity term acts first among the off-diagonal
factors and is a raising operator.

For a type $\alpha$ on the three slots supporting $g_-$,
write $\chi=(\alpha_1+1,\alpha_2,\alpha_3-1)$.
Interlacing with the last row in (1), using the extra twist
by $\det^2$, gives $\chi_1\le q+3$ and $\chi_3\le-q$.
Interlacing with the pair type $(1,-1)$ gives
$\chi_2\in\{-1,0,1\}$ and $\chi_3\le-2$.
Thus the product
$$
               C(-q-3)\,C(q)\,C(-1)                                      \tag{4}
$$
kills all possible types except (3). Indeed a surviving type has
$\chi_1\le q+2$, $\chi_2\le0$, $\chi_3\le-q-1$, and the sum of
these upper bounds is already the required sum one. At $q=1$ we
omit $C(q)$ because $\chi_3\le-2$ already suffices.
We prove that (4) is nonzero on $g_-$. By centrality this proves
that $g$ has nonzero projection to (3).

## 3. A coefficient reached in three steps

Write $l=3$ for $q\ge3$ and $l=2$ for $q=1$.
The factors of (4) operate on the weight $(1,-1,1)$ of $g_-$.
We use [Molev, Theorem 2.3, formulas (2.6)–(2.7)](https://arxiv.org/pdf/math/0211289#page=11)
in the order of (1), with the original rows before the twist by
$\det^2$. Twisting does not change the off-diagonal operators.
For an entry $r$ in shifted coordinates, subtracting $i-1$ in
position $i$, the step increasing it by one has coefficient
$$
              -\frac{\prod_j(r-a_j)}{\prod_{j\ne i}(r-r_j)}
$$
where $a_j$ are the shifted entries of the row just above it
in size, and $r_j$ of the row being changed. The step decreasing
it uses the shorter neighboring row instead and has no minus sign.
Every legal step has strictly positive coefficient by interlacing.

Only rows three and four can change. Denote them by $\rho,\nu$.
For the local indices defined above, $E_{12}$ increases one
entry of $\rho$ and $E_{23}$ increases one entry of $\nu$.
The opposite operators decrease the corresponding entries.
We use $E_{13}=[E_{12},E_{23}]$, $E_{31}=[E_{32},E_{21}]$.

Our initial and desired final rows, in unshifted coordinates,
are the following pairs at $(k,\delta)=(0,0)$ and $(l,1)$.
$$
  \rho(k,\delta)=(k-\delta,-k,-P-2+\delta),\qquad
  \nu(k)=(q,-k,-q-1,-P-4+k).                                               \tag{5}
$$
In a single factor $C(t)$ each row can have at most one increase
and one decrease. This follows by expanding the column determinant.
The terms that can change both rows are
$$
           (1-t)E_{31}E_{13}
                   + E_{21}E_{32}E_{13}+E_{31}E_{12}E_{23},                \tag{6}
$$
where $1-t$ uses the local second weight $-1$.
To reach the desired end, both second entries must decrease
at each step and the fourth entry of $\nu$ must increase at
each step. In $\rho$ one step must increase the third entry,
and all others increase the first. Thus every contributing
path passes through (5) after $k$ steps, with $\delta=1$ if the
third entry has been increased and zero otherwise.

For such a step let $r$ be the shifted entry of $\rho$ to increase,
and $a=-P-7+k$ the shifted last entry of $\nu$. The step coefficient
in $C(t)$ is a positive constant independent of $t$ times
$$
             t+r-a-2=
             \begin{cases}
                t+P+5-\delta &\text{for the first entry},\\
                t+1-k        &\text{for the third entry}.
             \end{cases}                                                  \tag{7}
$$

Indeed the two second entries in (5) agree, so $E_{21}$
must decrease the second entry of $\rho$ before $E_{32}$
decreases that of $\nu$. Let $A$ be the coefficient for the
word $E_{32}E_{21}E_{23}E_{12}$, read right to left.
All four steps interlace. In detail the increase of the first entry
of $\rho$ never exceeds $q$, and the increase of the third reaches
$-P-1$, the last entry of row two. After this increase in $\rho$
the last entry of $\nu$ can increase because the new $\delta$ is
at least $k-1$ for each of the paths. Both second entries can
then decrease in the stated order since $k+1\le q+1$ and
$P\ge q$. Hence $A>0$.

The coefficient $B$ for $E_{32}E_{21}E_{12}E_{23}$ is
$A(r-a-1)/(r-a)$. Only the numerator of the increase at $r$
sees the change of order. If increasing $a$ first is illegal,
the two entries coincide before shifting, so $r-a=1$ and the
same formula gives zero. In all cases $r-a>0$.
Expanding (6) now gives
$(1-t)(B-A)+B=A(t+r-a-2)/(r-a)$, proving (7).

## 4. The path sum

Let $c_j>0$ be the product of the positive constants of (7)
on the path whose third entry increases at step $j$,
numbering the steps from zero. Normalize the initial vector
to be the basis pattern. At $q=1$ take $t=-1,-4$ in order.
The first choice kills the path $j=0$ and the path $j=1$
has factors $P+4$ and $-4$, giving nonzero coefficient.

Suppose $q\ge3$ and apply $C(-1)$ first. Again $j=0$
is killed. For subsequent parameters $t,u$ the coefficient
at the final pattern is
$$
         (P+4)\left(c_1\,t(u+P+4)+c_2(t+P+5)(u-1)\right).
$$
Centrality makes this symmetric in $t,u$. Comparing the two
linear coefficients gives
$$
                      c_1(P+4)=c_2(P+6).
$$
At $t=q$, $u=-q-3$ the expression is strictly negative.
Indeed
$$
        q(P-q+1)(P+6)<(q+4)(P+q+5)(P+4),
$$
since $P\ge q$ gives $q(P+6)<(q+4)(P+4)$.
Thus (4) has the required nonzero coefficient in all cases.
This proves the lemma. $\square$
