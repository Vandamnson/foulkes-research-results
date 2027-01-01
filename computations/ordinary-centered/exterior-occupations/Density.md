# Exterior multiplicities from independent occupations

Research draft of 1 January 2027. Work over $\mathbb C$.
Here the common length is the largest part. [The mixed argument](Mixed.md) allows parts above it as well.
The central device is a positive density matrix on a full exterior
algebra. Its trace against a highest-vector projection is bounded
below by averaging a single matrix coefficient. Concentration of
the independent occupations gives a multiplicity estimate.

## 1. Result

Let $b=a+g>a$, $\lambda\vdash ab$ of length at most $a$,
padded with zeros. Write
$$
 \begin{split}
     &q=\lambda_1=a+r>b,\qquad q\text{ odd},\qquad d=r-g,\\
     &(q-\lambda_a,\ldots,q-\lambda_1)
                      =(\omega_1,\ldots,\omega_h,0,\ldots,0),\\
     &\omega_h>0,\qquad n=g+h,\qquad \alpha=(q^g,\omega).
 \end{split}
$$
Assume $a\to\infty,\ n=a^{o(1)}$. We put no restriction on
the ratios of the positive parts of $\omega$.
Since $ad=|\omega|$, $br=|\alpha|$, one has
$r\le g+(1+r/a)h\le 2n$ eventually.

**Theorem.** In this range put
$S=[s_\lambda]h_a[h_b]$, $T=[s_\lambda]h_b[h_a]$.
Then eventually
$$
                    T\ \ge\ \exp(c a/n^3)\,S                       \tag{1}
$$
for some absolute constant $c>0$.

By determinant complementation on the site spaces inside width $q$,
$$
                  S=[s_\omega]e_a[h_d],\qquad
                  T=[s_\alpha]e_b[h_r].
$$
Indeed the site degrees become $d,r$ respectively in the
complementary Schur modules, and the determinant changes the
permutation character to sign since $q$ is odd.
In particular $S$ is at most the number of size-$a$ subsets of
$$
                 \{J\in\mathbb Z_{\ge0}^h:|J|=d\}
$$
with vector sum $\omega$, by forgetting highest equations.
We assume $S>0$. These subsets force $d\to\infty$, as
the number of available patterns is at most $(h+d)^d$,
so also $n\to\infty$. Throughout the argument a factor
$\operatorname{poly}(n)$ is bounded above by a fixed power
of $n$, and $r\le2n$.

Call the first $g$ coordinates of the target alphabet new,
denoted $Y_i$. The remaining $h$ are old, denoted $X_i$.
The first coordinate, used for all degree adjustments below, is
$Y_1$. Patterns of degree $r$ label the normalized monomial
basis of $W=\operatorname{Sym}^r\mathbb C^n$, with the tensor
metric. We work in the full exterior algebra $\bigwedge W$.
Its type $\alpha$ occurs only in degree $b$, and its
highest-vector space of type $\alpha$ has dimension $T$.

## 2. Tags for small rows

Call coordinates with $\alpha_i\ge a^{.1}$ active and
those with $\alpha_i\ge a^{.9}$ large. All new coordinates
are large. Split the letters into the active prefix $A$
and the remaining small suffix $B$. Write $\beta=\alpha_B$,
$t=|\beta|\le a^{.1+o(1)}$. We use $t$ distinct auxiliary
patterns $I_1,\dots,I_t$ of degree $r-1$ on the large letters,
each with exponent seven at $Y_1$.

To see their existence, take any source subset as in §1.
At least $a-na^{.9}$ patterns use only large old letters.
Starting with each such $J$, adjoin $Y_2=\cdots=Y_g=1$
and $Y_1=7$, then remove seven units from old letters by
a fixed rule. This is possible since $d\to\infty$.
The resulting degree is $d+g-1=r-1$. Each result has at most
$n^7$ preimages, enough since $t\le a^{.1+o(1)}$.

At tag $k$ use the letter module with orthonormal basis
$\{e_{I_k+e_i}:i\in B\}$ inside $W$, where $e_P$
denotes a normalized monomial. The tag modules are orthogonal,
and under the small unitary group each is a copy of the
defining representation. Wedging in order thus embeds
$(\mathbb C^B)^{\otimes t}$ isometrically. Fix a unit
highest vector $v$ of type $\beta$ in this image, using
e.g. initial wedges of lengths $\beta'_j$. It has active
weight $D=\sum_{k=1}^t I_k$, supported on the large rows.
If $B$ is empty, use $v=1,\ D=0$.

## 3. Active Bernoulli occupations

Let $\mathcal M$ be the set of all degree-$r$ patterns
on $A$ with $Y_1$-degree at most two. Write $h_2(x)$
for binary entropy in natural logarithms. We will choose
independent Bernoulli occupation probabilities $p_P$
on $\mathcal M$ with
$$
 \begin{split}
      &\sum_P p_PP=\alpha_A-D,\qquad
                   \sum_P p_P=b-t,\\
      &\mathcal H=\sum_P h_2(p_P)\ge \log S+c_0 a/n^3,               \tag{2}
 \end{split}
$$
where $c_0>0$ is absolute. The second identity in the first
line follows from the first by taking sums. We will also have
a quantitative supply of neighbors.

Take the uniform distribution on all source subsets in §1
with the required weight. Let $u_J$ be the probability of
membership. The entropy $\sum_J h_2(u_J)$ is at least
$\log S$ by subadditivity. Discard patterns using any small
letter, of aggregate mass at most $t$. For each remaining
pattern write $P(J)=(1^g,J)$. The omitted small entries are zero.
Let
$$
           N=\sum_{\rm retained}u_J,\qquad
           m_i=\sum_{\rm retained}u_J P(J)_i.
$$
We have $a-t\le N\le a$,
$0\le \omega_i-m_{g+i}\le dt$ on active old rows,
and $m_i=N$ on the new ones.

### Construction

Start on the original patterns $P(J)$ with masses
$\xi u_J$, where $\xi=(b-t)/N=1+O((g+t)/a)$.
For each $i\ne1$ in $A$, let
$\Delta_i=\alpha_i-D_i-\xi m_i$. Then
$$
       |\Delta_i|\le a^{.1+o(1)},\qquad
       \Delta_i^-\le a^{-.8+o(1)}m_i,                              \tag{3}
$$
where superscripts $+,-$ denote nonnegative parts.
For the second bound the new rows and large old rows have
$m_i\gg a^{.9}$, and otherwise $D_i=0,\ m_i\le\alpha_i$.

Some active old index $i_0$ satisfies
$m_{i_0}/r\ge a/(4n)$ if $d\ge r/2$, by the sum of the
old entries. More generally there is an index $i_0\ne1$
in $A$ with
$$
                           m_{i_0}/r\ge a/(4n).
$$
Indeed if $g\ge2$ use $Y_2$, and if $g=1$ use
$\sum_{\rm old}m_i=dN$ and $d=r-1$.
Set $\rho_{i_0}=1/(100r)$, and
$\rho_i=n^{-14}$ on the other indices $i\ne1$.

For each such $i$, from each center $P=P(J)$ move masses
$$
 \begin{array}{ll}
       u_J(\rho_i m_i+\Delta_i^+)/N
                   &\text{to }P-e_1+e_i,\\
       u_J P_i(\rho_i+\Delta_i^-/m_i)
                   &\text{to }P+e_1-e_i .
 \end{array}                                                       \tag{4}
$$
Use zero for a zero ratio and omit invalid moves of zero mass.
The net increase in coordinate $i$ is $\Delta_i$.
All patterns remain in $\mathcal M$ and both families are
disjoint from the centers. By (3), and $P_i,m_i/N\le r$,
the mass left at a center lies between $u_J/2$ and
$(1-c_1/n)u_J$ for some absolute $c_1>0$, since the
$i_0$ forward transfer alone removes at least $u_J/(400n)$.
For each fixed direction and $i$ the operation is injective.
Consequently each neighboring pattern has total mass at most
$1/2$, by summing the same bounds over $i$.
Denote the resulting probabilities by $p_P$.
The active totals are correct by construction for all $i\ne1$,
and also for the first coordinate by the total size identity.

### Entropy and neighbors

First implement only (4) for $i_0$, starting from $u_J$
with $\xi=1$ and dropping the $\Delta^\pm$ terms.
The centers and two families of neighbors are then pairwise
disjoint, and each split increases entropy by at least
$(\log 2)\rho_{i_0} u_J m_{i_0}/N$. Indeed for
$-x\log x$ the increase is the mass times the entropy of
the proportions. The forward proportion is at most $1/2$.
The contribution of $-(1-x)\log(1-x)$ cannot decrease by
concavity and value zero at zero. This gains at least a
constant times $a/n$.

Discarding the small-letter patterns and making the remaining
changes to reach (4) costs $o(a/n^3)$ in entropy. The total
mass of the discarded patterns and the sum of the absolute
changes in the other probabilities are together at most
$Z=O(a n^{-12})+a^{.1+o(1)}$, by $n r n^{-14}=O(n^{-12})$,
(3), the scaling and the bound on $t$.
The total number of entries under consideration is at most
$L=\exp(O(n))$ by compositions. For two probability lists
on these entries the entropy change is at most
$Z\log(eL/Z)$ when $Z\le L$. This follows from
$|h_2(x)-h_2(y)|\le h_2(|x-y|)$ and concavity. Use
the actual total change if needed. The bound is
$O((1+Z)n)=o(a/n^3)$ since $z\log(1/z)\le1$ for
$0<z\le1$. This proves (2).

For $w_P=p_P(1-p_P)$, the construction gives
$$
    w_{P(J)}\ge \frac{u_J}{\operatorname{poly}(n)},\qquad
    w_{P(J)-e_1+e_i}
        \ge\frac{u_J\alpha_i}{a\operatorname{poly}(n)}
                                    \quad(i\in A,\ i\ne1).          \tag{5}
$$
For the second inequality note that $D_i=o(\alpha_i)$
uniformly on $A$ because $D$ is supported on large rows.
Hence $m_i+\Delta_i^+\ge c_2\alpha_i$ for an absolute
constant $c_2>0$. Use (4) and the upper bound $1/2$
on each neighboring occupation.

## 4. The projection and entropy principle

Write $\mathcal X\subset W$ for the span of the monomials
in $\mathcal M$, and $\mathcal Z$ for the direct sum of
the tags in §2. These spaces are orthogonal by their disjoint
$Y_1$-degrees. For each subset $E\subseteq\mathcal M$
write $e_E$ for the exterior product of its members in a
fixed order. The vectors
$$
                          v_E=e_E\wedge v
$$
are orthonormal in $\bigwedge W$, and each is highest for
the group on $B$, of type $\beta$.
Give them the probabilities
$$
       \pi_E=\prod_{P\in E}p_P\prod_{P\in\mathcal M\setminus E}(1-p_P).
$$
Thus $\rho=\sum \pi_E v_E v_E^*$ is a positive density matrix.

Let $\mathcal P$ project onto the highest-vector space of type
$\alpha$, and let $R$ be the representation on $W$.
Write
$$
 \begin{split}
    K(U)&=\operatorname{tr}\!\left(\rho\,\bigwedge R(U)\right),
       &m_\alpha(U)&=\langle v_\alpha,\mathbf S_\alpha(U)v_\alpha\rangle
 \end{split}
$$
for a unit highest vector $v_\alpha$, with inner products
linear in the second argument. By Schur orthogonality,
$$
         \operatorname{tr}(\rho\mathcal P)=
             \dim(\mathbf S_\alpha)\int_{U(n)}
                  K(U)\overline{m_\alpha(U)}\,dU,                   \tag{6}
$$
where Haar measure has mass one. The integral identities below
will show
$$
              \operatorname{tr}(\rho\mathcal P)
                      \ge \exp(-O(n^2\log a)).                     \tag{7}
$$

Here is why (7) proves the theorem. A product outcome of probability
above $\exp(-\mathcal H+a^{.8})$ belongs to a set of total
mass at most $\exp(-a^{.5})$ for large $a$.
Indeed write $-\log\pi_E$ as a sum of independent information
variables, each equal to $-\log x$ with probability $x$
for $x=p_P,1-p_P$, omitting zero-probability values.
The sum of their second moments is at most $a^{1+o(1)}$.
For probabilities $x\ge e^{-n^2}$, use
$\sum_P p_P=O(a)$ for terms with $x=p_P$, and for
the complementary terms use the same estimate when $p_P>1/2$,
or $ -\log(1-p_P)\le2p_P$ otherwise.
For smaller $x$ the contribution is at most
$\exp(O(n))n^4e^{-n^2}$. For nonnegative $X$ use
$e^{-sX}\le1-sX+s^2X^2/2$ and multiply the expectations,
taking $s=a^{-.25}$, to get the claimed lower-tail bound.

Discarding these outcomes from (7) leaves at least half its
right side. Since the $v_E$'s are orthonormal and
$\operatorname{rank}\mathcal P=T$, the remaining trace is
at most $T\exp(-\mathcal H+a^{.8})$. Equation (2) proves (1).

## 5. Global decay on the active columns

For unitary $U$ define $u_P=\|(R(U)-I)e_P\|$. We first show
$$
       |K(U)|\le\exp\!\left(-\tfrac12\sum_{P\in\mathcal M}
                                               w_P u_P^2\right).    \tag{8}
$$
Let $p$ denote the diagonal matrix of $p_P$ on $\mathcal X$.
Use the operator $L(U)$ on $\mathcal X\oplus\mathcal Z$
given by the blocks
$$
        \begin{pmatrix}
           I-p+p R_{\mathcal X\mathcal X} &p R_{\mathcal X\mathcal Z}\\
           R_{\mathcal Z\mathcal X}       &R_{\mathcal Z\mathcal Z}
        \end{pmatrix},\qquad R=R(U).
$$
Let $\Omega$ be the exterior product of the ordered basis
of $\mathcal X$. Then
$$
          K(U)=\langle\Omega\wedge v,
                  (\bigwedge L(U))(\Omega\wedge v)\rangle.          \tag{9}
$$
Indeed expand each first-block row between the identity row
and the corresponding row of $R$. For each term remove the
identity rows and matching columns in the minors. This gives
exactly the weight $\pi_E$ and matrix coefficient at $v_E$,
even after expanding $v$ in the tag basis.
Identity (9) also holds for nonunitary $U$.

For the bound on (9), act on the first argument by the adjoint.
The resulting wedge of the $\mathcal X$ basis rows has norm at
most the product of their lengths by Hadamard, and is decomposable.
Exterior multiplication by a decomposable element has norm at
most its own norm, by extending an orthonormal basis of its span.
The remaining action on $v$ has norm at most one, since the
$\mathcal Z$ rows are a compression of a unitary. The squared
length of each first-block row is at most
$1-w_P u_P^2$, by including all columns of $R$ before
compression. This proves (8).

Set
$$
       \mathscr D(U)^2=
          \min_{\zeta^r=1}\sum_{i\in A}
                                 \alpha_i\|(U-\zeta I)e_i\|^2 .
$$
We claim
$$
               \mathscr D(U)^2\ \le\
                    \operatorname{poly}(n)\sum_P w_P u_P^2.        \tag{10}
$$
Write $Q=\sum_P w_P u_P^2$. For a center $P=P(J)$
let $P_i=P-e_1+e_i$ in this paragraph, so $P_1=P$.
The infinitesimal operator $A_i=dR(E_{i1})$ has norm at most
$r$ and carries $e_P$ to a multiple of $e_{P_i}$.
Therefore
$$
   \|dR(UE_{i1}U^{-1}-E_{i1})e_P\|
             \le r(u_P+u_{P_i}).
$$
This follows by inserting $R(U)A_iR(U)^{-1}$. In particular for
$k\ne1$, taking the coefficient on $e_{P-e_1+e_k}$ gives
$$
           |U_{ki}\overline{U_{11}}-\mathbf1_{k=i}|
                      \le r(u_P+u_{P_i}),                          \tag{11}
$$
since the matrix-unit coefficient is at least one. Multiply its
square by $\alpha_i u_J/a$ and sum over centers and
$i\in A,\ k\ne1$. The result, using (5), $N\sim a$
and injectivity of each forward move, is
$$
       \sum_{i\in A}\alpha_i\sum_{k\ne1}
          |U_{ki}\overline{U_{11}}-\mathbf1_{k=i}|^2
                                   \le \operatorname{poly}(n) Q.   \tag{12}
$$

There is some $i\in A\setminus\{1\}$ with
$\alpha_i\ge a/(2n)$, since $\sum\omega_i=ad$.
Thus if $|U_{11}|\le1/2$, (12) implies (10) immediately.
Otherwise write $z=U_{11}/|U_{11}|$.
The $i=1$ case of (12) controls the off-diagonal part of
column one, hence also that of row one with the same norm,
and $1-|U_{11}|^2$. Since $\alpha_i\le\alpha_1$ and
$\sum\alpha_i=br$, (12) then gives
$$
                \sum_{i\in A}\alpha_i\|(U-zI)e_i\|^2
                                      \le\operatorname{poly}(n)Q.  \tag{13}
$$
For each center $P$, telescoping the $r$ tensor factors
and Cauchy–Schwarz give
$$
        \|(R(U)-z^rI)e_P\|^2
                   \le r\sum_{i\in A}P_i^{\rm exp}\|(U-zI)e_i\|^2,
$$
where $P_i^{\rm exp}$ is the original exponent of letter $i$.
In fact the one-letter density matrix of the normalized
symmetrized word is diagonal with entries $P_i^{\rm exp}/r$.
Multiply by $u_J$, sum, use (13) and $m_i\le\alpha_i$.
Also $\sum u_J u_{P(J)}^2\le\operatorname{poly}(n)Q$
by (5). The triangle inequality thus gives
$a|z^r-1|^2\le\operatorname{poly}(n)Q$.
Replace $z$ in (13) by the nearest $r$-th root of unity to
obtain (10).

## 6. Cancelling the small block

Define the central region by $\mathscr D(U)^2\le a^{.01}$.
Outside it the integrand of (6) has absolute value at most
$\exp(-a^{.01}/\operatorname{poly}(n))$ by (8),(10).
The integrand is invariant under multiplication by $\zeta I$
with $\zeta^r=1$, because the total degree is a multiple of
$r$ in each exterior degree. In the central region choose such
a phase to put
$$
      J=(U-I)|_A,\qquad
      \sum_{i\in A}\alpha_i\|Je_i\|^2\le a^{.01},
                      \qquad \|J\|_{\rm F}\le a^{-.045}.            \tag{14}
$$
Further $\|(U-I)e_i\|\le a^{-.445}$ on every large letter,
also for $U^*$ by unitarity. Put $G=U_{AA}$, $C=U_{BB}$.
The norm of $U_{BA}$ is at most $\|J\|$, and $U_{AB}$
has the same norm by unitarity. Thus $C$ is invertible and
$\|C^{-1}\|\le1+O(\|J\|^2)$. Write
$$
                     U'=\operatorname{diag}(I_A,C^{-1})U .
$$
Then $\|U'-I\|=O(\|J\|)$, and $U'_{BB}=I_B$.

Average the integrand on the left by $\operatorname{diag}(I_A,H)$
for $H$ unitary on $B$. This leaves the central region and
the minimizing phases unchanged. We claim that its average equals
$$
                  \frac{K(U')\,\overline{m_{\alpha_A}(G)}}
                             {\dim\mathbf S_\beta\mathbb C^B}.      \tag{15}
$$
For the highest coefficient use the realization as a tensor
of initial wedges. Thus $m_\lambda(Z)$ is the product of
the initial $i$-minor determinants raised to powers
$\lambda_i-\lambda_{i+1}$, also for nonunitary $Z$.
The Schur complement of $G$ in $U$ is $(C^*)^{-1}$
by the inverse block formula. Hence
$$
        m_\alpha(\operatorname{diag}(I_A,H)U)
            =m_{\alpha_A}(G)\;m_\beta(H(C^*)^{-1}).
$$
At each $E$ in the density matrix choose the small-group
irreducible copy generated by $v_E$, with $v_E$ as its unit
highest vector. Its orthogonal projection commutes also with
the complexified small group. In the coefficient for $K$
we may project $(\bigwedge R(U))v_E$ to that copy before
acting by $H$. Schur orthogonality over $H$ against the second
coefficient in the last display contracts this projection with
$\mathbf S_\beta((C^*)^{-1})v_E$, divided by the dimension.
Moving the adjoint across applies $\mathbf S_\beta(C^{-1})$
to the projection, which is the coefficient for $K(U')$.
Summing proves (15). At empty $B$, omit the averaging and
use dimension one.

### Separating the tags exactly to leading order

Set
$$
          L_0=I-p+p R(U')_{\mathcal X\mathcal X},\qquad
                         K_0=\det L_0 .
$$
The block $R(U')_{\mathcal X\mathcal X}$ is the compression
of $\operatorname{Sym}^r G$ to $\mathcal X$. Since
$\|R(U')-I\|\le O(r\|J\|)=o(1)$ by (14), the inverse
of $L_0$ has norm at most two. Equation (9) and the block
determinant identity on every tag minor give
$$
        K(U')=K_0 \,\langle v,\bigwedge^t L_1\,v\rangle,\qquad
  L_1=R(U')_{\mathcal Z\mathcal Z}
     -R(U')_{\mathcal Z\mathcal X}L_0^{-1}p R(U')_{\mathcal X\mathcal Z}.
                                                                    \tag{16}
$$
We show $\|L_1-I\|\le a^{-.4}$ eventually.

For either off-diagonal block the $Y_1$ count must change
by at least five. Split $U'$ into its diagonal blocks with
respect to the letter $Y_1$ and the complementary letters,
and the two off-diagonal blocks of this splitting. Each
off-diagonal block has norm $O(a^{-.445})$, from the large
row and column bounds and the bound on $C^{-1}$.
Thus a contributing term of $U'^{\otimes r}$ uses at least
five off-diagonal factors. Their summed norm is bounded by
$$
        \sum_{j\ge5}\binom rj O(a^{-.445})^j
                              (1+O(\|J\|))^{r-j}
                            \le a^{-2}
$$
eventually. Compression to the stated blocks can only decrease
this norm.

For the tag diagonal block, the input has $r-1$ large letters
and one small letter. On the span of large letters $U'$
agrees with the identity up to $a^{-.445+o(1)}$ in norm.
Replace these columns by the identity columns, leaving the
others fixed. The induced error on the tensor power is at most
$a^{-.445+o(1)}$ by telescoping and $r\|J\|=o(1)$.
After replacement the tag-to-tag compression is exactly the
identity. Indeed the small-to-small block is the identity and a move
of the sole small letter out of that block leaves no small
letter. This proves the claim. Since $t\le a^{.1+o(1)}$,
(16) now implies
$$
                      K(U')=K_0(1+o(1))                            \tag{17}
$$
uniformly on the central region.

## 7. The active phase

On the central region put $X=\log G$ near zero and
$s=\|J\|_{\rm F}$. We have, for $i\in A$,
$$
 \|X\|=O(s),\quad
 \|Xe_i\|+\|X^*e_i\|=O(\|Je_i\|),\quad
 \|(X+X^*)e_i\|=O(s\|Je_i\|).
$$
Indeed write $F=G-I$. Then
$F+F^*=-J^*J$, and both $F,F^*$ on these columns are
bounded by $\|Je_i\|$ by unitarity. Sum the logarithm series.

We record the weighted expansion used twice below. Let
$Y=d\operatorname{Sym}^l(X)$ for $l=1$ or $r$, and
$0\le P\le I$ diagonal on normalized monomials $e_m$
of degree $l$. Define
$$
                   b_i'=\sum_m P_{mm}m_i,\qquad
                   Z=\sum_{i\in A} b_i'\|Je_i\|^2.
$$
Then
$$
 \begin{split}
  \log\det(I+P(e^Y-I))
     &=\sum_i b_i' X_{ii}
           +\tfrac12\operatorname{tr}(PY^2-PYPY)+O(l^2s Z),\\
  |\operatorname{tr}(PY^2-PYPY)|&=O(l Z),\\
  |\Im\operatorname{tr}(PY^2-PYPY)|&=O(l^2s Z).                     \tag{18}
 \end{split}
$$
For proof, $\|Y\|=O(ls)$, and as in the tensor bound after
(13), the squared Hilbert–Schmidt norms of $YP^{1/2}$ and
$Y^*P^{1/2}$ are $O(lZ)$. Each action is the sum over
$l$ tensor positions, with the squared norm bounded by $l$
times the sum of the squared norms there.
The corresponding bound with $Y+Y^*$ is $O(ls^2 Z)$.
In the convergent trace logarithm series, every word of degree
$k\ge2$ in $Y$ starts, after cyclic rotation, with a factor
$P$ between two $Y$'s. Bound these two adjacent operators
by Hilbert–Schmidt Cauchy–Schwarz, splitting the intervening
$P=P^{1/2}P^{1/2}$. All remaining $Y$'s cost $O(ls)$
each, and $P$ has norm at most one. At degree $k$ there
are at most $2^k$ words, each with coefficient of modulus
at most one. This proves the first two assertions. The quadratic
trace is real when $Y$ is skew Hermitian. Replacing it by
its skew part costs $O(ls Z)$ by the same endpoint bounds
with $Y+Y^*$. This proves (18).

Take $l=r$ and $P$ equal to $p$ on $\mathcal X$ and
zero on all remaining active monomials. The determinant is
$K_0$, and $b_i'=\alpha_i-D_i$ by (2). For
$m_{\alpha_A}(G)$, apply (18) with $l=1$ and $P$
successively the diagonal projectors to initial segments.
The determinants are the leading minors. On summing their
logarithms with the prescribed nonnegative exponents,
the resulting $b_i'$ equal $\alpha_i$.
In both cases the weighted sum $Z$ is at most $a^{.01}$
by (14). The linear terms differ only by $\sum D_i X_{ii}$,
which is $O(tr a^{-.445})=o(1)$ since $D$ is supported
on large letters. The imaginary errors are at most
$O(r^2s a^{.01})=o(1)$. Hence
$$
            \arg\big(K_0\overline{m_{\alpha_A}(G)}\big)=o(1)
                                    \pmod{2\pi}.                    \tag{19}
$$

By (15),(17),(19), throughout the central region the real part
of the averaged integrand is nonnegative for sufficiently large
$a$. On the ball $\|U-I\|_{\rm F}\le a^{-2}$, (18) also
bounds the full logarithms by $o(1)$, using
$\sum\alpha_i=br$. Thus the real part there is at least
$1/(2\dim\mathbf S_\beta\mathbb C^B)$.
The ball has Haar mass at least $(1+2a^2\sqrt n)^{-2n^2}$
by a maximal separated-set cover and disjoint half-radius
balls in the ambient matrix space. The omitted dimension
costs at most $\exp(O(n^2\log a))$ by Weyl's formula.
The bound outside the central region in §6 is negligible
compared with this positive contribution. This proves (7)
and thereby (1). $\square$
