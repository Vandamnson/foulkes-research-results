# A quadratic second row in ordinary Foulkes multiplicities

Research draft of 21 December 2026. This proof and the earlier research drafts it uses await independent mathematical review. There is no numerical onset and no formal verification.

## 1. Result and outline

For $\lambda\vdash ab$ in characteristic zero write
$$
       S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],
       \qquad \lambda=(ab-B-p,B,\nu),\quad p=|\nu|.
$$

**Theorem 1.** For every fixed $\delta>0$ there exists $a_0(\delta)$ such that
$$
                    \boxed{\quad b>a\ge a_0(\delta),\quad
                              B\ge\delta a^2\quad\Longrightarrow\quad S\le T.\quad}   \tag{1}
$$
There are no further shape restrictions. In particular on any sequence of failures with $a\to\infty$ one would have $\lambda_2=o(a^2)$. By the earlier [fixed relative gap theorem](../relative-gap/Ratio.md#1-main-assertion-and-inputs), one would also have $b/a\to1$. The unrestricted comparison remains open in this work.

We use three earlier drafts repeatedly. The [last section](Second.md#13-a-limiting-ratio-for-a-hook-below-the-second-row) gives a concrete example with a positive limiting third row divided by $a$ and a positive limiting height divided by $a$.

* [L, A height bound](../cycle-sums/Cycles.md), especially Sections 3–5 on marked permutation sums.
* [P, Column heights](../column-profile/Profile.md), for the one-sided coefficient integral, relative inversion at ties and the estimates on binary characters.
* [M, A short third row](../moving-center/Center.md), for the product of two symmetric groups and the two inverse-moment integrals.

M treats a sufficiently short third row. In the remaining problem both individual rows and individual columns below the first two may have length proportional to $a$. We keep long rows as ordinary variables and long columns as exterior variables. On what remains, the limits of the contents of a removed box can have both signs. To control the factors between retained and omitted letters we choose their cutoffs together and use a falling factorial bound for removing strips. The boundary calculation combines a distance from an odd rectangle with a least sum of squares. It permits long rows and a linear number of other changed boxes at the same time.

**Reduction.** Consider a sequence of failures with $a\to\infty$. Take $\ell(\lambda)\le a$ by Pieri and pad by zeros. We have $g=b-a=o(a)$. By M, after a subsequence $\liminf\nu_1/a>0$. By [linear deviation](../thin-classes/Thin.md#1-the-comparison) there are integers $c\ge0$ with
$$
                  \sum_{i=1}^{b-2}|\nu_i-c|=O(a).                              \tag{2}
$$
In particular $cg=O(a)$. If $c$ is unbounded pass to $c\to\infty$ and move it by $O(1)$ to a width occurring at least $\zeta a$ times for fixed $\zeta>0$, possible by (2). If $c$ is bounded then $p=O(a)$. Take limits of each $\nu_i'/a$ where the prime means transposition, and in this case take $c$ to be the number of these limits equal to one. This changes $c$ by a bounded amount and again at least $\zeta a$ rows have length $c$, counting zeros. The latter choice makes the total deficit $o(a)$ for bounded $c$.

Fix the parity of $c$ and take limits
$$
       c/a\to r,\qquad L_0=1-r,\qquad cg/a\to\theta,\qquad
                       B/a^2\to v\in[\delta,L_0/2].
$$
Indeed $p=(b-2)c+O(a)$, so $L_0\ge2\delta$. If $r>0$ take $g$ fixed. We write $(n,f)=(a,b)$ for $S$, $(b,a)$ for $T$, using $n$ on limits to indicate the choice of orientation.

## 2. The two profiles

For each orientation let $\rho^+$ be the partition of the positive parts of $\nu_i-c$, and $\rho_n^-$ the reverse list of the positive deficits $c-\nu_i$ through $i=n-2$. Then $\rho_b^-=(c^g,\rho_a^-)$, with zeros omitted. Suppress the site subscript when clear. For $s=+,-$ take limits
$$
        t_i^s=\lim \rho_i^s/a,\qquad h_i^s=\lim(\rho^s)'_i/a,\qquad
        D_n^s=\lim|\rho^s|/a-\sum_i(t_i^s+h_i^s)\ge0 .                       \tag{3}
$$
The inequality follows by taking any fixed number of rows and columns, subtracting their bounded overlap, and then increasing both numbers. Write $D_n=D_n^++D_n^-$. The column limits agree on the two sides and $h_1^++h_1^-<1$. For $r=0$ the row limits agree as well, $t_i^-=0$ and $D_b=D_a+\theta$. For $r>0$ the target inserts $g$ additional deficit rows of limiting size $r$ at the front, with no change to $D_n^s$.

Let $t$ denote the combined list of positive row limits and $h$ the combined list of positive column limits, retaining the signs as labels. For a finite subset $I$ of the column indices put $\epsilon_I=(c+|I|)\bmod 2$. Define $x_+=\max(x,0)$ for a real $x$. Set
$$
 \begin{aligned}
 \gamma_n&=\max_{\epsilon_I=1}
       \left(1-D_n-\sum_{i\in I}(1-h_i)-\sum_{i\notin I}h_i\right)_+\\
 &=\lim\max_{j\ge1\ {\rm odd}}
       \left(1-\frac1a\sum_{i=1}^{n-2}|\nu_i-j|+\sum_i t_i\right)_+ .
 \end{aligned}                                                               \tag{4}
$$
Use zero for an empty maximum. In the second line of (4) only $j=c+O(1)$ can contribute. Moving the width by a fixed number flips the corresponding initial segment of column coordinates and leaves the long-row limits unchanged. A mixed subset costs at least $2-h_1^+-h_1^->1$. Within one sign an initial segment is optimal. A missing coordinate costs at least one, and there are at most $c$ deficit columns. These observations prove (4), including when $c=0$. If the maximum is positive, the relevant odd width is unique eventually by the distance between odd vertices. Thus $\gamma_b=(\gamma_a-\theta)_+$ for $r=0$ and $\gamma_b=\gamma_a$ for $r>0$.

Index vectors $I$ on the column list will be distinguished from nonnegative integer vectors $\alpha$ of finite support on the row list. For $\gamma=\gamma_n$ consider the constraints
$$
       0\le y_\alpha\le L_0,\qquad \sum_\alpha y_\alpha=\gamma,\qquad
                             \sum_\alpha \alpha_i y_\alpha\le t_i.             \tag{5}
$$
We use the energy $\frac12\sum_\alpha y_\alpha^2$. The following two implications will suffice.

* A nonzero source along a sequence supplies (5) on the source side with energy at most $v$.
* For $r=0$ write $E_n$ for the minimum in (5). We prove the comparison at $v=E_a=E_b$ separately. Above $E_b$ the target is interior. For $r>0$ the extra deficit rows force an interior target whenever the source is nonzero.

Here interior means that the parameters of Section 4 exist with the stated strict bounds.

**The minimum for $r=0$.** In this case $L_0=1$, and there is a positive row limit by the reduction. For $\gamma>0$ the unique minimizer is
$$
   y_\alpha=(A_0-w\cdot\alpha)_+,\qquad
       0<A_0<\gamma,\quad 0<\inf_i w_i\le w_i<A_0,\qquad
         \sum_\alpha\alpha_i y_\alpha=t_i.                                   \tag{6}
$$
For a finite list maximize $A_0\gamma-w\cdot t-\tfrac12\sum_\alpha(A_0-w\cdot\alpha)_+^2$ on $w\ge0$. This uses the [quadratic minimum argument](../two-fractions/Theorem.md#3-a-quadratic-minimum) with mass $\gamma$. A small multiple of $(1,w')$ with $w'>0$ and $w'\cdot t<\gamma$ gives a positive value. At a positive level the zero term bounds $A_0$ and the linear penalty bounds every $w_i$. At a finite maximizer $A_0>0$ every $w_i>0$ by summing on its axis. Differentiation of a locally finite sum proves the constraints at equality. The positive means force $w_i<A_0$ and $A_0<\gamma$.

In finite truncations approaching a countable list, mass at vectors involving any index past $k$ is at most $\sum_{i>k}t_i$, and mass at total degree above $M$ is at most $\sum_i t_i/M$. This gives tightness and bounds $A_0$, the largest occupancy, away from zero. Summing along each axis then bounds $w_i$ away from zero uniformly. Thus all supported degrees are bounded, and a diagonal limit gives (6), including every first moment. For any nonnegative summable $z_\alpha$ of finite first moments the identity
$$
\begin{aligned}
 \tfrac12\sum z_\alpha^2-E_n
   ={}& A_0\left(\sum z_\alpha-\gamma\right)
              +w\cdot\left(t-\sum\alpha z_\alpha\right)\\
      &+\tfrac12\sum(z_\alpha-y_\alpha)^2+
                      \sum(w\cdot\alpha-A_0)_+ z_\alpha
\end{aligned}                                                                 \tag{7}
$$
with $E_n=\frac12\sum y_\alpha^2$ proves minimality and uniqueness. The same truncation proof works for $\gamma$ tending to a positive limit. At zero use all mass at the origin for an upper bound. Thus the finite minima converge, and when $\gamma_b<\gamma_a$ the target minimum is strictly smaller by scaling a source minimizer.


## 3. What support requires

If $\gamma_n=0$, take all $y_\alpha=0$. Otherwise use the odd width $j$ attaining (4) and form the positive and deficit partitions relative to $j$ instead of $c$. Their row limits are unchanged. Put $F=f-j$ and $\omega=\lambda_1-B$. We use [P (19)](../column-profile/Profile.md#7-an-odd-rectangle) with this width. With binary letters $X=(z,z^{-1})$ and positive and deficit alphabets $P_+,P_-$, it is the binary multiplicity of $U(\omega)$ after extracting the two Schur coefficients for the changes from $j$ in
$$
 \begin{aligned}
 &\prod_{u\in P_+,x\in X}(1-u/x)
     \prod_{v'\in P_-,x\in X}(1-xv')\prod_{u\in P_+,v'\in P_-}(1-uv')\\
 &\quad\cdot\bigwedge^n\!
    \left(\bigoplus_{i,l\ge0}U(F-i+l)\otimes
                   \operatorname{Sym}^i P_+\otimes\operatorname{Sym}^l P_-\right).
 \end{aligned}                                                                \tag{8}
$$
Here $U(m)=\operatorname{Sym}^m\mathbb C^2$, with zero for negative degree. The identity applies by (2) and $B\ge j$. A list fixes prefactor degrees and the Cauchy labels at each site type $(i,l)$. Use $\kappa_{il}$ for the binary label, so the other label is $\kappa_{il}'$. A relevant list has positive color multiplicity after removing the prefactor signs and binary maximum at least $\omega$. Such a list exists if the coefficient is positive. Write $n(\kappa)=\sum(i-1)\kappa_i$. Each list uses $O(a)$ color letters by (2). The maximum condition gives
$$
                 \sum_{i,l} n(\kappa_{il})\le B-j+O(a).                        \tag{9}
$$
Indeed the maximum of a binary Schur factor is $|\kappa|$ times its binary degree minus $2n(\kappa)$ and prefactor weights cost $O(a)$.

Choose a torus term with the required color weights. Within each type count the occurrences of each monomial in the two color alphabets. Their sorted counts $v_{il}$ are dominated by $\kappa_{il}'$ by the tableau rule. Thus
$$
    2n(\kappa_{il})+|\kappa_{il}|=\|\kappa_{il}'\|^2
                     \ \ge\ \|v_{il}\|^2+\|\kappa_{il}'-v_{il}\|^2,            \tag{10}
$$
since the inner product of $v_{il}$ with $\kappa_{il}'-v_{il}$ is nonnegative by summation by parts. This is the [binary support estimate](../two-fractions/Support.md#2-the-individual-monomial-counts).

Take an increasing finite part of the positive row limits in both alphabets sufficiently slowly that the selected total divided by $a$ tends to $\sum t_i$, with convergence of the selected vectors in sum norm. If a list of positive limits is finite take all its indices. Call a site pure if its color monomial uses only selected indices, including the type $(0,0)$. All other sites need at least one of the remaining letters. The remaining degree divided by $a$ tends to $1-\gamma_n$ by (4). Hence at least $(\gamma_n-o(1))a$ sites are pure.

Divide the pure counts by $a$ and pass to a limit $z_\alpha$. There is no loss of mass by the tightness argument of Section 2. The means are at most $t_i$. For fixed $\alpha$ its count is at most $\ell(\kappa_{il})\le F-i+l+1$, so $z_\alpha\le L_0$. By (9)–(10) its energy is at most $v$. Reduce the mass to $\gamma_n$ by scaling if necessary. This proves the first implication of Section 2, for either orientation with positive coefficient.

**At equality with $r=0$.** Suppose $v=E_n>0$. The pure counts converge to (6), with all the selected means attained, by (7). Indeed the equality case forces mass $\gamma_n$, every mean at its bound since every $w_i>0$, and vanishing square error. Convergence of the means in sum norm follows from the summable upper bounds and convergence on fixed coordinates. Thus only $o(a)$ selected letters are spent outside pure sites, including those in prefactors. All but $o(a)$ of the unselected letters are spent one per nonpure site. In particular the total prefactor degree is $o(a)$. Each unselected letter has multiplicity $o(a)$ uniformly. No occupied type has $i+l$ of order $a$, since pure counts have no escaping first moment and the excess degree elsewhere is $o(a)$. The sum of squared differences in (10) is $o(a^2)$, since the pure squares already give $2v$ after normalization.

Write $G$ for the count of type $(0,0)$. The separation in (6) gives, for some fixed $\zeta_0>0$,
$$
 \begin{gathered}
        G/a\to A_0\in(0,1),\qquad
           \ell(\kappa_{il})\le (A_0-\zeta_0)a\quad(i+l>0),\\
       i+l=o(a)\ \text{on occupied types},\qquad
                \sum n(\kappa_{il})/a^2\to v .                               \tag{11}
 \end{gathered}
$$
These statements are uniform on relevant lists by taking a violating sequence of lists. The first row of the diagram of positive changes itself need not be smaller than $G$. It is the individual binary labels that satisfy (11).


## 4. Interior parameters

Use ordinary variables $T_i$ for the row list and exterior variables $X_i$ for the column list, with the sign labels retained. Here $T_i$ denotes a variable and $T$ alone the target multiplicity. Write $T^\alpha=\prod T_i^{\alpha_i}$ and $X_I=\prod_{i\in I}X_i$. Set
$$
\begin{gathered}
   \phi_0(u)=-\log(1-u),\qquad \phi_1(u)=\log(1+u),\\
   G(u)=\sum_{\alpha,I}\phi_{\epsilon_I}(u T^\alpha X_I)
                          +u(e^d-1)\prod_i(1-T_i)^{-1}\prod_i(1+X_i),\\
   \mathcal H=\int_0^{L_0}G(ze^{\kappa s})\,ds .
\end{gathered}                                                                \tag{12}
$$
The variable $d$ is positive for $D_n>0$ and zero otherwise. Require positive radii, $T_i<1$, summability of the two lists and arguments strictly below one for the geometric terms $\phi_0$ at both endpoints. Use log coordinates except for $\kappa$, omitting $d$ when zero. The equations are
$$
 \partial_{\log z}\mathcal H=1,\quad
 \partial_\kappa\mathcal H=v,\quad
 \partial_{\log T_i}\mathcal H=t_i,\quad
 \partial_{\log X_i}\mathcal H=h_i,\quad
 \partial_{\log d}\mathcal H=D_n\quad(d>0).                                    \tag{13}
$$

**Lemma 2.** The equations have a unique solution for $r=0$ and $v>E_n$. For $r>0$ they have a unique target solution if the source has the support witness (5) of energy at most $v$.

**Finite support calculation.** First use finite lists of indices, with arbitrary nonnegative integral exponents on the ordinary letters. View a site as a density on $[0,L_0]$ at a column vertex $I$ and row exponent $\alpha$. An unmarked odd vertex has density at most one separately for each $\alpha$, an even vertex has no upper bound. At any vertex and exponent one may also use unrestricted densities carrying a positive integer mark from the exponential term in (12). The moments are mass, first moment in $s$, means of the two lists and total mark.

For unit mass with given column means, [P, Section 2](../column-profile/Profile.md#2-the-parameters-and-the-boundary) gives a distribution with odd mass equal to the largest positive shortfall of distance from one to an odd vertex, or zero if none. If positive, all this mass is at one odd vertex. This follows by mixing that vertex and its one-coordinate flips, and in the other case using the even-vertex hull cut out by the distance inequalities. Mark this odd mass first. This leaves exactly $\gamma_n$ constrained mass at one vertex when it is positive. Extra marks can be assigned to unrestricted mass, including by mixtures of adjacent integer counts. Use $D_n$ unchanged on finite truncations, computing the shortfall on the truncated column list.

We need bounded densities realizing a neighborhood of the requested moments. It suffices to have at the constrained vertex a finite distribution of mass $\gamma_n$, with each atom strictly below $L_0$, energy strictly less than $v$ and every row mean strictly below its prescription. If $\gamma_n=0$ use the empty distribution. To see sufficiency, vary the moments slightly, normalizing the columns by total mass before computing the required constrained mass. This mass varies continuously, with the positive shortfall multiplied by total mass before subtracting the mark total. Adjust the distribution by scaling if positive, or at the zero index for small mass near zero. Retain the strict bounds. One may also vary the total mark when it is present, keeping it positive.

When there is unrestricted mass, put the residual row means on it using finite mixtures of nonnegative integral vectors. When all mass is constrained, assign the residual means at large multiples of the unit vectors using arbitrarily little mass. Explicitly scale down the distribution by $1-\eta$ and distribute the freed mass $\eta\gamma_n$ with these residual means by rounding each coordinate of the desired mean vector divided by the freed mass. Small enough $\eta$ preserves the strict energy and cap bounds. This procedure also permits a choice with finite support when the residual means are zero. Place the constrained atoms as initial intervals of their given lengths and the unrestricted mass arbitrarily close to zero with bounded density. This gives a first moment less than $v$. Reflection gives one greater than $v$ since $v\le L_0/2$. The margins persist in a neighborhood, including changes of the total mass. Interpolating gives the desired first moment.

For $r=0$ and $v>E_n$ the finite minima of Section 2 have a strict energy margin for all sufficiently long truncations. For positive constrained mass and at least one row, mix slightly toward the zero index to make all row inequalities strict, retaining the cap by (6). The row list is nonempty here. For $r>0$, if the constrained mass is positive, start with the source witness on the old row coordinates. Assign zero to the $g$ new deficit coordinates. Move a small fixed fraction of this distribution to the unit vector of a new coordinate. This decreases its energy strictly, makes the cap strict uniformly, and introduces strict slack in every row mean. It works also when the original support is a single atom. For finite truncations project the omitted coordinates to zero. The mass moved by projection tends to zero by summability of the tail means. The energy and the largest atom thus change by $o(1)$. Rescale to the truncated constrained mass if necessary, using the uniform fractional slack in the old row means. This proves the required interior property.

**Minimization.** For the finite lists subtract the prescribed linear form from $\mathcal H$. It is coercive by the preceding neighborhood construction as in P. In detail, choose finitely many nearby vectors enclosing the prescribed one. Their linear forms are bounded above by $\mathcal H$ plus constants by the density bounds, using $\log(1+e^u)\ge l u$ for $0\le l\le1$, the nonpositive log argument in geometric terms and the exponential bound for arbitrary bounded nonnegative slopes on marked terms. At $T_i\uparrow1$ the axis sum diverges. At an even pole the inward gain on reducing $\log z$ has infinite derivative. A minimum is therefore interior. The empty, unit and first marked modes and variation of $s$ give strict convexity. This proves (13) on finite lists.

To bound the solutions uniformly, subtract the harmless constants by using $t_i\log(T_i/t_i)$ and $h_i\log(X_i/h_i)$ in the prescribed linear form. A fixed trial taking radii proportional to the means with sufficiently small constant, small $z$, $\kappa=0$ and $d=1$ if present gives a uniform upper bound. Beyond a fixed long initial cut use just the singleton modes to absorb the log penalties. For a small tail mean $t$ one has
$$
               \phi_\epsilon(u)\ge (t/L_0)\log(u L_0/t)
$$
for either parity on its domain. Integrating leaves the additional term $t(\log z+\kappa L_0/2+\log L_0)$. Thus the lower bound reduces to the initial problem with its mass reduced by the sum of tail means and first moment reduced by $L_0/2$ times that sum. These reduced data stay uniformly interior for a sufficiently long initial cut. Indeed in the finite support calculation the constrained mass varies by at most a constant times the tail sum. The strict energy and cap margins can be fixed independent of the cut by (6) and convergence for $r=0$, or by the fixed fraction moved for $r>0$. The row slack can likewise be a fixed fraction of each mean, so that rescaling up by a small fixed fraction is permitted. Near zero constrained mass the zero vector suffices. The fixed initial parameters hence stay in bounded log ranges.

The singleton derivatives now give $T_i\le C t_i$ and $X_i\le C h_i$ on the tail. The count equation gives a uniform even pole gap and bounds the ordinary radii away from one by the axis sums. Termwise differentiation then gives the reverse bounds. Passing to a diagonal limit proves existence. Log differences between solutions are bounded and the differentiated sums on their log segment converge by domination, giving uniqueness by strict convexity. This proves Lemma 2.

Write
$$
         A=\int_0^{L_0} ze^{\kappa s} e^d
                         \prod_i(1-T_i)^{-1}\prod_i(1+X_i)\,ds .
$$
The radii are ordered strictly with their means within each kind, allowing equality precisely at ties. For small means,
$$
            t_i=A T_i+O(T_i^2),\qquad h_i=A X_i+O(X_i^2).                      \tag{14}
$$
This follows by keeping terms linear in the specified letter. Also $X_i^+X_j^-<1$, by pairing subsets containing both with those containing neither as in M, Section 3 and using $h_1^++h_1^-<1$. Finally $\kappa\le0$ with equality only at $v=L_0/2$, by monotonicity of $uG'(u)$.


## 5. Retaining rows and columns together

In an interior orientation retain $u_s$ rows and $k_s$ columns of positive limiting size in each $\rho^s$. The lists end at gaps. The precise cutoff is in Section 8. Extract the rows first, transpose the remainder and extract the columns. Write
$$
  b_i^s=(\rho^s)'_i-u_s\quad(1\le i\le k_s),\qquad
  \xi_s=\big(((\rho^s)'_i-u_s)_+\big)_{i>k_s},\quad
                  m_s=|\xi_s|,\qquad \mu_s=\lim m_s/a .
$$
Then $\mu_s=D_n^s+\sum_{i>u_s}t_i^s+\sum_{j>k_s}h_j^s$. The limiting rows of $\xi_s/a$ are the omitted column means, and its limiting columns are the omitted row means. Let $T_s,X_s$ now denote the retained ordinary and exterior variables. Use a symmetric-function alphabet $Y_s$ for $\xi_s$. Put
$$
    R_+=(1,x,T_+),\qquad R_-=T_-,\qquad Z_s=X_s+Y_s,\qquad
    E_l(Y;q)=\exp\!\left(\sum_{j\ge1}(-1)^{lj-1}p_{lj}(Y)q^j/j\right).
$$
Powers of $z$ count sites and $x=e^{\kappa/a}$ marks the second binary exponent. For $\alpha,I$ on the retained sets write
$$
       M=f-c-|\alpha_+|+|\alpha_-|-|I_+|+|I_-|.
$$
The site product $\mathcal F$ has formal log
$$
\begin{aligned}
 \sum_{l\ge1}\frac{z^l}{l}
   \sum_{\alpha,I}(-1)^{(c+|I|)(l-1)}(T^\alpha X_I)^l
      \sum_{i,j\ge0}&h_{M-i+j}(1,x^l)\\
            &{}\cdot[q^i]E_l(Y_+;q)\,[q^j]E_l(Y_-;q).
\end{aligned}                                                                 \tag{15}
$$
Here negative complete indices give zero. With $\Delta_0(U)=\prod_{i<j}(1-U_j/U_i)$ use the crossing product
$$
\begin{aligned}
 \mathcal C={}&
 \prod_s\left(\Delta_0(R_s)\Delta_0(X_s)
       \prod_{i\le k_s,y\in Y_s}(1-y/X_i^s)\right)\\
 &\cdot
 \frac{\displaystyle\prod_{u\in R_+,v'\in R_-}(1-uv')
                         \prod_{u\in Z_+,v'\in Z_-}(1-uv')}
      {\displaystyle\prod_{s}\prod_{v'\in Z_s}
             \left(\prod_{u\in R_s}(1+v'/u)
                              \prod_{u\in R_{-s}}(1+uv')\right)} .
\end{aligned}                                                                 \tag{16}
$$
The desired multiplicity is the coefficient in $\mathcal C\mathcal F$ at
$$
        z^n x^{B-c}\prod_s
           \left(\prod_{i\le u_s}(T_i^s)^{\rho_i^s}
                      \prod_{i\le k_s}(X_i^s)^{b_i^s}\,s_{\xi_s}(Y_s)\right).
                                                                                \tag{17}
$$
Indeed apply the [mixed character identity](../mixed-center/Mixed.md) and Weyl extraction for the retained ordinary rows including the binary ones. The remaining involutions turn the two sets of row crossing factors into the denominators in (16), leaving the contraction between transposed alphabets unchanged. Taking Adams powers before these involutions gives (15). On the retained exterior letters in cycle $l$ one occurrence has sign $(-1)^{l-1}$ and a repeated occurrence of the same letter is excluded by the elementary generating function. This derivation can be made before specializing any remaining alphabet, since every required Schur coefficient fits its original length. With no $Y_s$ the factors are $(1-z T^\alpha X_I x^j)^{-1}$ or $1+zT^\alpha X_I x^j$ according to parity, for $0\le j\le M$. The latter stay polynomial.

**Contours.** The ordinary variables other than $1,x$ stay strictly inside the unit circle. Start the exterior circles near zero. On enlarging a retained $X_i^s$ there are possible poles at $-U$ for $U\in R_s$ and $-1/U$ for $U\in R_{-s}$. Each residue vanishes after the $U$ extraction. For the same sign the two choices of whether to include $X_i^s$ cancel all positive powers of $U$ in a site. For opposite signs at cycle length $l$ the sum over the $U$ powers telescopes to $-U^{-l}$ times a site expression independent of $U$, with its binary cap shifted by one. This follows by writing the two sums with indices $k$ and $k-1$ for $k\ge0$, using the zero convention. For a binary letter use the same calculation before fixing its value. Thus after $z^n$ the respective powers are $0,-n$.

The remaining factors involving $U$ cancel up to monomials. Pair a factor on every other ordinary or exterior letter in the row of $U$ with its partner for $X_i^s$ in (16), using $(1-v)/(1-1/v)=-v$ for reversed orders. All factors involving $U$ on the formal letters cancel exactly. In detail, at $X_i^s=-U$ the factor on another same-sign exterior letter $Y$ is $1+Y/U$ and cancels its denominator, and on an opposite exterior letter it is $1+UY$. At $X_i^s=-1/U$ these roles are reversed. Including division by $(X_i^s)^{b_i^s}$ leaves exponent $-b_i^s+O(1)$ or $b_i^s-n+O(1)$, respectively. The constants depend only on the retained lists. Neither equals a required positive row exponent of linear or quadratic order. For the unit letter use homogeneity as in P, Section 3. Take $z^n$ first for the residue argument. Series in opposite ordinary letters converge as their moduli are below one, and the sum over an ordinary pair in (15) converges geometrically even at the pole after the indicated telescoping. The $z$ circle may subsequently be moved within the geometric pole gap. As in P, polynomially small perturbations of the finite set of radii separate all pole moduli at polynomial cost. Near the positive point the original stationary contours can be restored.

## 6. Signed contents

We specify the changes to [M, Lemma 2](../moving-center/Center.md#4-two-sets-of-labels). Use one or two shapes $\tau_s$, of total size $O(a)$ and individual width and height at most $\beta a$ for sufficiently small fixed $\beta$. In M (10) write
$$
 \mathcal P_\tau(H)=\Big(\prod_s d_{\tau_s}^{-1}\Big)
        \left[\prod_s s_{\tau_s}\right]e^{\sum_s p_{s,1}}H,\qquad
 F_\tau=\mathcal P_\tau(e^{B_{\ast}}),\qquad d_\tau=f^\tau/|\tau|!,
$$
where $p_{s,l}=p_l(Y_s)$ and $f^\tau$ is Specht dimension. Here
$$
 B_{\ast}=\sum_\alpha a^{1-|\alpha|} b_\alpha\prod_s p_{s,\alpha_s},
           \qquad \sum_{|\alpha|=j}|b_\alpha|\le C^j .
$$
In this formula $\alpha$ is a nonempty list of partitions with all parts at least two. The nonvanishing and marked bounds M (12) require only small width and height. In particular the fixed-point-free estimate of Larsen and Shalev [reported by Shalev, Theorem 1.2(i)](https://ems.press/content/serial-article-files/46123#page=7) is applied on the selected labels as in L (5). The limit calculation in M assumed sublinear height. We need the following version.

**Lemma 3.** Let the limiting positive lengths of rows and columns divided by $a$ be $u_i^s,v_i^s$, respectively, and $\mu_s=\lim|\tau_s|/a$. In the limiting marked equations, with $B_\infty$ defined by the coefficient limits, replace M (11) by
$$
 \begin{aligned}
 R_s(x)&=\frac{x}{1+\sum_{l\ge2}l R_s(x)^{l-1}\partial_{P_{s,l}}B_\infty},\\
 P_{s,l}&=\sum_i R_s(u_i^s)^l-\sum_i R_s(-v_i^s)^l\qquad(l\ge2).
 \end{aligned}                                                               \tag{18}
$$
Use the small solution for $|x|\le\beta$. The derivative rule for $\log F_\tau/a$ still holds. For sufficiently small fixed $\beta$ all adjacent deletion ratios satisfy, uniformly at large $a$,
$$
               |\log(F_{\tau-\square}/F_\tau)|\le C_1\beta .                   \tag{19}
$$
The constant $C_1$ is independent of $\beta$ for fixed coefficient and total-size bounds. The same bounds apply to fixed derivatives on smaller analytic neighborhoods.

**Proof.** Suppose first $\mu_s>0$. Give mass $f^{\tau_s-\square}/f^{\tau_s}$ to the content of each removable box divided by $a$. Its weak limit is
$$
 \mu_s^{-1}\left(\sum_i u_i^s\,\delta_{u_i^s}+\sum_i v_i^s\,\delta_{-v_i^s}
                 +(\mu_s-\sum_i(u_i^s+v_i^s))\delta_0\right).                  \tag{20}
$$
To see this write $h=\ell(\tau_s)$, $b_i=\tau_{s,i}+h-i$. The deletion weight is $b_i/|\tau_s|$ times $\prod_{j\ne i}(1-1/(b_i-b_j))$. In a fixed positive tied group of limiting row length $u$, let $h/a\to H$. Outside that group the product tends to $u/(u+H)$. Indeed outside a fixed initial segment the denominators have order $a$, and replacing $\tau_{s,j}$ by zero in those denominators costs $O(\sum_j\tau_{s,j}/a^2)=o(1)$ in the log. The resulting product telescopes. The finitely many other separated factors tend to one. Inside the tied group the internal products sum to the group size by partial fractions as in L (13). The prefactor tends to $(u+H)/\mu_s$. This gives the positive atoms. Transpose for the negative ones. Away from any neighborhood of zero only finitely many such rows or columns can contribute, proving (20).

The marked recurrence, the insertion of a label and the branching average are [L (14)–(15)](../cycle-sums/Cycles.md#5-limits-of-marked-cycles) in the indicated sign as in M, Section 4. At scaled content $x$ the limiting deletion ratio is $R_s(x)/x$, interpreted as one at zero. Closing a cycle of length $l$ uses $\mu_s$ times the integral of $R_s(x)^{l-1}R_s(x)/x$ against (20). The negative atoms therefore enter with a minus sign in (18). The contraction on $R_s(x)/x$ uses absolute sizes, unchanged by signs since $\sum(u_i^s+v_i^s)$ is bounded. The proof by induction in the common multiplier of the block weights and the number of marked positions applies verbatim with this measure. For $\mu_s=0$ a closed cycle in that sign tends to zero by fixing its first position in $o(a)$ ways before applying M (12). The same recurrence at a removed box has limiting $x=0$ and ratio one.

Uniformly over coefficient limits, $R_s(x)/x=1+O(|x|)$ by the convergent denominator in (18). If (19) failed for a sufficiently small fixed $\beta$ and a sufficiently large universal $C_1$, take a violating sequence and pass to limits of the shapes, chosen contents and all coefficients. The just proved ratio limit gives a contradiction. The log uses the small branch by M, Lemma 2. Cauchy's estimate gives the derivative assertion. This proves Lemma 3.

## 7. Conditional coefficients

Keep the retained variables, including $z,x$, at positive radii tending to their prescribed values. Factor out $\mathcal F|_{Y=0}$ from (15). Multiply the remaining product by $\prod_{u\in Y_+,v'\in Y_-}(1\pm uv')$. Denote the coefficient of $\prod s_{\tau_s}(Y_s)$ by $H^\pm_\tau$, and divide it by $\prod_s d_{\tau_s} a^{|\tau_s|}$ to obtain $Q^\pm_\tau$. There are no other crossings here. On the retained circles the absolute value of the minus coefficient is at most the plus coefficient at positive radii. Indeed splitting the original site spaces according to retained monomials and remaining bidegree gives symmetric or exterior algebras on actual representations. Transposition preserves Schur positivity. In detail, for retained exterior subset $I$ the residual site has parity $c+|I|$ before transposition of the residual alphabets, as is also seen by undoing the involutions in (15). The part of bidegree zero splits off. The mixed plus product is Schur positive by dual Cauchy and majorizes the minus product.

Take $\tau_s\subseteq\xi_s$ and suppose that both dimensions of each $\xi_s$ are at most $\beta a$. Write $h=\sum_s(m_s-|\tau_s|)$.

**Lemma 4.** For sufficiently small fixed $\beta$ the two conditional coefficients are eventually positive. Along any subsequence with $h/a\to d'$,
$$
 \limsup\frac1a\log\frac{Q^+_\tau}{Q^-_\xi}
       \ \le\ -d'\log A+C_2\beta d'+C_2(d')^2 .                               \tag{21}
$$
The constants are independent of the cutoff. The two sides may use different converging radii with the same limits and values of $f$ differing by $o(a)$.

**Integral for the rate.** Take a subsequence with shape limits as in Lemma 3, and in this proof write $\mu_s$ for $\lim|\tau_s|/a$. First take the signs with $\mu_s>0$. Leave any other signs on small formal power sum discs. Substitute $p_{s,1}=y_s$ for the first signs. Write the conditional log before Schur extraction and the associated block polynomial as
$$
 \begin{aligned}
 H_f^0+\sum_\alpha h_{\alpha,f}\prod_s p_{s,\alpha_s},\qquad
 B_{\ast}=\sum_\alpha h_{\alpha,f}
                    \prod_s (y_s/(aU_s))^{|\alpha_s|}p_{s,\alpha_s}.
 \end{aligned}                                                               \tag{22}
$$
Here all parts in $\alpha$ are at least two, and $H_f^0$ includes the mixed singleton term. For the positive mass signs put $m'_s=|\tau_s|$. After removing their shape factors $d_{\tau_s}a^{m'_s}$, their exact extraction is
$$
     \left(\prod_s a [y_s^{m'_s}]\right)
          \int_{U_s>0} e^{H_f^0}F_\tau\prod_s e^{-aU_s} U_s^{m'_s}\,dU_s .    \tag{23}
$$
In this expression $F_\tau$ acts on just these signs. It is a finite polynomial in inverse gamma variables. Each monomial of degree $j$ in a sign uses the moment $(m'_s-j)!$ in place of $m'_s!$, cancelling the falling factorial in the marked sum. This proves (23), as in [M (14)](../moving-center/Center.md#5-coefficient-integrals-and-their-ends).

On bounded singleton discs the total absolute coefficient sums in degree $j$ of (22) before the scaling are bounded by $a C^j$ for $j\ge2$, also on the full retained tori. Changing $f$ by $g$ costs $g C^j$. To see this in (15), a nonconstant residual term from cycle $l$ has total degree at least $l$. The elementary exponentials have exponentially bounded coefficients, with the singleton series bounded on every fixed disc. For $\kappa$ in a fixed real range the binary sum costs at most
$$
            (C a+|\alpha_-|+j)\exp(C l(1+|\alpha_-|/a+j/(la)))
$$
where here $\alpha_-$ is the retained ordinary exponent of (15). The increment uses at most $g$ terms instead of the length factor. The ordinary geometric tails absorb $\exp(C l|\alpha_-|/a)$ since the largest ordinary radius is bounded below one. The sums of the radii are bounded, so the products of the remaining ordinary series and exterior polynomials cost at most $C_3^l$. These estimates allow an absolute disc of fixed small radius in one or two retained letters and a fixed enlargement of the singleton discs. The pure product when needed separately has the even pole gap uniformly for large $a$, by the same tail bound and the endpoint condition of Section 4. Odd pure factors are used as polynomials away from the positive point.

For $U_s$ in middle intervals $c_1 m'_s/a\le U_s\le c_2 m'_s/a$ and $|y_s|\asymp m'_s/a$, (19) applies. The ends of (23) have the estimates of M, Section 5 without any strip factors. For clarity, if both variables are outside, or there is just one variable, put $m=\max m'_s$ over outside signs. At $aU_s=m'_s$ the majorant marking degree by $w$ is $\exp(a\sum_{j\ge2}(Cmw/a)^j)$ through degree $2m$. Above degree $m/4$ the cost can be made smaller than $e^{-Km}$ for any prescribed $K$. Use $w$ of order $\sqrt{a/m}$ if $m/a$ is small, and otherwise L (5) on at least $m/8$ fixed-point-free positions with $\beta$ sufficiently small. If one sign is inside, keep all blocks on it alone summed. After division by that scalar, the remaining positions in that sign are a closed marked sum M (12). This gives M (17),
$$
            \exp\left(a\sum_{i\ge2,j\ge0}
                      (Cmw/a)^i(C_4\sqrt{s_0})^j\right),
$$
where $s_0$ is arbitrarily small by decreasing $\beta$. Only $C_4$ needs the inside lower endpoint. Take $C_4\sqrt{s_0}<1/2$. The log cost of returning the outside sign to the scalar is at most $C_1\beta m$ by (19). For the inverse moments the normalized total cost in each outside sign of size $m'$ is $(m')^j/(m')_{\downarrow j}\le e^{m'}$. At low total degree the largest outside variable still has gamma shape at least $3m/4$, giving arbitrary exponential saving by taking $c_1$ small and $c_2$ large. This argument permits choosing endpoints before the small width and height threshold. It estimates the ends relative to the middle integrand at the same phases with outside variables returned to prescribed values comparable to $m'_s/a$, including an $e^{O(m)}$ cost for the returned densities. No comparability of the two masses is needed.

**Stationarity including zero masses.** In regular coordinates $y_s,\ell_s=\log(y_s/U_s)$ the limiting exponent per $a$ in (23) is
$$
 \Phi_\tau^0=A_R(e^{\sum y_s}-1)+W_\tau(y,\ell)
                 -\sum_s(\mu_s\ell_s+y_s e^{-\ell_s}),\qquad
 A_R=\int_0^{L_0}ze^{\kappa s}\,ds
            \prod_{\rm retained}(1-T_i)^{-1}\prod_{\rm retained}(1+X_i).         \tag{24}
$$
Here $W_\tau$ is the limit of $\log F_\tau/a$ with ratios $y_s/U_s=e^{\ell_s}$, including zero mass signs by continuity at $y_s=0$. More precisely keep the singleton coordinates independent and omit blocks using higher powers in a zero mass sign in the limit. The singleton term follows from $l=1$ in (15) by Riemann summation and the geometric bound above. The mixed crossing log costs $O(1)$ before division and disappears for either choice. Lemma 3 gives $W_\tau$ with fixed derivatives by integrating the marked derivative along the common block multiplier. By deleting boxes in (19), on bounded regular coordinate neighborhoods,
$$
 \|W_\tau\|\le C\beta\sum\mu_s,\quad
 \|\partial_{\ell_s}W_\tau\|\le C\beta\mu_s,\quad
                  \|W_\tau-W_\xi\|\le C\beta d'.                            \tag{25}
$$
For the middle bound delete all boxes of that sign. The other scalar is independent of $\ell_s$. All these bounds hold with fixed further derivatives. For the last one use identical limiting arrays, permissible since the sign of the mixed product does not affect the limit.

With $W=0$ the critical point satisfies $e^{-\ell_s}=A_R e^{\sum y_s}=A_{\ast}$ and $y_s=\mu_s/A_{\ast}$. The Hessian has diagonal blocks $A_{\ast}\mathbf1\mathbf1^t,-\operatorname{diag}(\mu_s)$ and mixed block $A_{\ast} I$. It is uniformly invertible even at zero masses by the rank-one formula, since $A_R$ stays in a compact positive interval. On the compact range of masses, (25) therefore gives a unique nearby stationary point at distance $O(\beta)$ from the unperturbed one. The $\ell_s$ equation gives $y_s e^{-\ell_s}=\mu_s(1+O(\beta))$. This sets $y_s=0$ at zero mass, with $\ell_s$ chosen by the $y_s$ equation.

The log rate of $Q^\pm_\tau$ is the value of (24) there. Here are details of the inversion. For positive mass signs the singleton linear modes alone give angular loss at least $c a\sum\mu_s\arg(y_s)^2$ on the middle intervals. At positive radii the other singleton terms have nonnegative coefficients up to the bounded mixed correction. In $\log U_s$ the negative diagonal is $-aU_s$. The log scalar costs $O(\beta)$ times these quadratic forms in second derivatives as in [M (20)](../moving-center/Center.md#6-recovering-the-two-remainders). For a $U_s$ derivative delete all labels of sign $s$ first. For a $y_s$ derivative do the same and use the absolute singleton disc for the part left over. Mixed indices use the smaller mass bound. Thus the real and angular blocks have strict opposite signs and the normalized gradient has a nearby exact zero. For a zero mass sign use [P (16)](../column-profile/Profile.md#5-recovering-the-parameters) locally before inversion. Its linear derivative in the exponent divided by $a$ is $A_R e^{\sum y_s}+O(\beta)$ at the limit, bounded away from zero. Two such extractions can be made successively. They change the exponent by $o(a)$ with derivatives and leave a positive limiting amplitude after removal of the shape factors. Off a local box the fixed small power sum discs in P give a cost $e^{o(a)+O(a r_0)}$ for disc radii $r_0^j$, so the strict losses persist by choosing $r_0$ small. With the ends already bounded, ordinary Gaussian integration as in M (21), here with just the $y_s,U_s$ pairs, gives a positive leading term. Its determinant is positive by the Schur complement. This proves the rate and eventual positivity, including when both masses are zero.

**Reconstruction at the full shapes.** For $\xi$ the point of (24) is exactly
$$
       y_{s,0}=D_n^s/A+\sum_{i>u_s}T_i^s+\sum_{j>k_s}X_j^s,\qquad
                         U_{s,0}=A y_{s,0},\qquad \ell_{s,0}=-\log A ,           \tag{26}
$$
where each sum uses the omitted lists of the indicated sign separately. Indeed the limiting site log per $a$ including the pure part is the integral over $[0,L_0]$, with $u=ze^{\kappa s}$, of
$$
\begin{aligned}
 &\sum_{\alpha,I\ {\rm retained}}\phi_{\epsilon_I}(u T^\alpha X_I)\\
 &\quad+\sum_{l\ge1}\frac{(-1)^{c(l-1)}u^l}{l}
       \frac{\prod_{\rm retained}(1+(-1)^{l-1}X_i^l)}
            {\prod_{\rm retained}(1-T_i^l)}
                   \left(\prod_{s=+,-} E_l(Y_s;1)-1\right).
\end{aligned}                                                               \tag{27}
$$
In the second line use $p_{s,1}=y_s,\ p_{s,l}=e^{l\ell_s}P_{s,l}$ for $l\ge2$. The bound following (23) justifies the series at the small higher powers in use. Write $\mathcal H_R$ for this integral as a function of the $p_{s,l}$. For omitted columns and rows respectively we claim
$$
          R_s(h_i^s)=A X_i^s,\qquad R_s(-t_i^s)=-A T_i^s .                     \tag{28}
$$
Indeed (18) would then give $p_{s,l}=\sum_{\rm omitted}(X_i^s)^l+(-1)^{l-1}\sum_{\rm omitted}(T_i^s)^l$ for $l\ge2$. This restores all terms of (12) in (27), since $\sum_s D_n^s/A=d$ and the omitted ordinary variables contribute the reciprocal products. At those powers $\partial_{p_{s,1}}\mathcal H_R=A$. Differentiation for an omitted row gives
$$
         t_i^s=A T_i^s-\sum_{l\ge2}l(-T_i^s)^l
                                           \partial_{p_{s,l}}\mathcal H_R .
$$
For a column the higher terms are $+\sum_{l\ge2}l(X_i^s)^l\partial_{p_{s,l}}\mathcal H_R$. These are precisely (18), using $\partial_{P_{s,l}} B_\infty=A^{-l}\partial_{p_{s,l}}\mathcal H_R$. The small solution is unique and (14) places (28) in its range. The marked derivative rule now gives the derivatives of (27) with $P$ fixed. In $\log y_s,\log U_s$ these are $\mu_s,U_{s,0}-\mu_s$ before adding the degree and gamma terms, since the higher terms sum to $\mu_s-Ay_{s,0}$. The regular equations hold also at zero mass. The retained derivatives give (13). This proves (26) since (14) gives $U_{s,0}=\mu_s(1+O(\beta))$ and (27) gives $A=A_R e^{\sum y_{s,0}}$.

Finally the distance between the stationary points for $\tau$ and $\xi$ is $O(d')$. For small $d'$ use (25) and the uniform inverse bound on the local neighborhoods, and for larger $d'$ use compactness. Taylor expansion of (24) for $\tau$ around the point for $\xi$ costs $O((d')^2)$ since the gradient there is $O(d')$. The direct change of the linear terms is $-d'\log A$ by (26). Together with (25) this proves (21).

## 8. Removing strips

Order all positive means in (3) together, calling them $r_1\ge r_2\ge\cdots$. In the infinite case there are arbitrarily late cutoffs $K$ with
$$
          (r_K-r_{K+1})/r_K^2\ \text{arbitrarily large},\qquad K r_K\to0 .     \tag{29}
$$
Otherwise the increments of $1/r_K$ would be bounded eventually, contradicting summability. The second assertion follows from summability and monotonicity. Retain through such a gap, putting $\beta=2r_K$. In the finite case retain everything and take $\beta$ arbitrarily small. All residual dimensions are bounded by $(r_{K+1}+o(1))a$ with $r_{K+1}=0$ in the finite case.

In (16), after the two residual alphabets are paired as in Section 7, the remaining factors involving them are products over $y\in Y_s$ of
$$
             1-C_i y\qquad\text{or}\qquad (1+C_i y)^{-1}.                      \tag{30}
$$
For the former, $C_i$ is a same-sign inverse exterior letter or an opposite exterior letter. For the latter it is a same-sign inverse ordinary letter or an opposite ordinary letter, including the two binary letters on the positive side. Expand by Pieri. Each factor in (30) taken over the alphabet removes a vertical or horizontal strip respectively, with weight $(-C_i)^j$ in size $j$. Write $N$ for the total number of factors over whole alphabets, so $N=O(1+K)$.

For any fixed large $D$ one can choose the cutoffs so that for the common bound $w$ on the residual dimensions,
$$
                    w\le\beta a,\qquad
                \frac{w|C_i|}{aA}\le e^{-D\beta}\quad(1\le i\le N).             \tag{31}
$$
Use (14) for the smallest retained radii. The required relative gap is a constant times $D r_K$, supplied by (29). Letters other than inverses stay bounded. This works also at all nearby radii in a sufficiently small fixed neighborhood, after fixing the cutoff. In particular $N\beta$ can be made as small as desired.

For a subshape $\chi$ with these bounds put $E_j(\chi)=\sum_{\chi/\psi\ {\rm vertical},\,|\chi/\psi|=j} d_\psi/d_\chi$. We need more than a geometric tail. The [single inverse factor recurrence](../short-suffix/Dual.md#2-a-single-inverse-factor) gives
$$
 E_j(\chi)\ \le\
     \exp\!\left(-\frac{j(j-1)}{2\beta a}\right)
                 [z^j]\,\prod_i(1-z\chi_i')^{-1}.                             \tag{32}
$$
Indeed build by columns of increasing heights $l$. The step from index $k$ to $j$ in the recurrence contributes $(l-k)_{\downarrow j-k}$. Bound each factor $l-p$ by $l\exp(-p/(\beta a))$ for $k\le p<j$. The intervals concatenate to $0,\ldots,j-1$ and the remaining monomials sum to the displayed coefficient. Transpose to remove horizontal strips.

For each Pieri path let $h$ denote the total number of boxes removed, and $\tau_s$ the final shapes. Weight it in absolute value by
$$
             \prod_s\frac{d_{\tau_s}}{d_{\xi_s}}
                             \prod_i\left(\frac{|C_i|}{aA}\right)^{j_i}.
$$
Summing at fixed $h$ gives at most
$$
             C_K\exp\left(-D\beta h/2-\frac{h^2}{2N\beta a}
                                            +\frac{h}{2\beta a}\right).        \tag{33}
$$
In fact after removing the Gaussian factors in (32), the generating functions at the indicated arguments multiplied by $e^{D\beta/2}$ stay uniformly bounded on all subshapes by (31) and $|\chi|=O(a)$. Iterate this bound and use $\sum j_i^2\ge h^2/N$.

**Macroscopic removals.** For any fixed $\eta>0$, all paths with $h\ge\eta a$ contribute exponentially little compared with $H^-_\xi$ at positive retained radii. This holds on the whole retained tori, using absolute values, and with either sign in the mixed product. Indeed apply (21) to the greatest normalized contribution $Q^+_\tau/Q^-_\xi$ for each $h$, taking a subsequence if necessary. The term $-d'\log A$ is already included in the path weight. Choose $D/2>C_2+1$ and $1/(2N\beta)>C_2+1$ in (33). Then for $d'\ge\eta$ the remaining rate is strictly negative, uniformly by compactness. Only $O(a)$ values of $h$ occur. For $h=o(a)$ the same estimates give an $e^{o(a)}$ upper factor. The pure product attains its absolute upper bound at positive radii. The retained crossings on separated circles cost at most a polynomial. These observations also give the upper rate with absolute strip weights and no restriction on $h$.
## 9. The local crossing factors

Use (23) for the full shapes with $\mu_s>0$, now including the pure product separately. Call these signs large. For a small sign, meaning $\mu_s=0$, keep the power sums formal and use P (16) locally. Incorporate the mixed residual crossing with the minus sign in (22). In this section we explain why the other crossings on the residual alphabets give a bounded analytic amplitude near the point of (26), with a strictly positive limit there.

Expand (30) for the large signs only and truncate to total degree $h\le\eta a$, with $\eta$ small after fixing the cutoff. The discarded terms are exponentially negligible at the positive retained radii by Section 8, expanding the small signs as well in the bound. Keep $\eta$ less than half the least positive limiting mass. For each remaining path take (23) for its final large shapes. Relative to the full integrand, before extracting any small sign, the multiplier apart from the strip weights is exactly
$$
        \frac{F_\tau}{F_\xi}
             \prod_{s\ {\rm large}}
                   \frac{d_{\tau_s}}{d_{\xi_s}}
                      \left(\frac{y_s}{a U_s}\right)^{m_s-|\tau_s|}.            \tag{34}
$$
Indeed the gamma density exponent and the coefficient index both decrease with the shape size. The block array at the same $y_s,U_s$ is unchanged. Thus (19) costs at most $e^{C_1\beta h}$ on the local box and the powers have $|y_s/U_s|\le A^{-1}e^\beta$ by shrinking that box. Choose $D$ in (31) larger also than $4(C_1+2)$, enlarging $C_1$ if needed on the indicated domains.

If a small sign is present its linear coefficient in P (16), normalized by $a$, changes by $O(\beta h/a)$ by Cauchy's estimate in (19). Its size $m'=o(a)$ therefore costs $O(\beta h m'/a)$ in the log. The analytic remainder changes by $O(\beta h (m')^2/a^2)$ by the interpolation proof of P (16). The amplitude, with (30) on that small sign, stays bounded for the fixed cutoff and tends to one after removing factors independent of this alphabet. If there are two small signs there are no large-sign paths to consider. Hence (33) gives an exponentially summable majorant in $h$ locally, with fixed derivatives on smaller boxes.

Outside this box the main integral has a fixed exponential saving as detailed in Section 10 below. On the middle intervals the extra cost in (34) and the strip weights is $e^{O_K(h+1)}$ after summing paths, by (19), (33) and the bounded ratios $y_s/U_s$. For the ends use the proof after (23) on the reduced shapes, with common middle intervals measured at $m_s/a$. The reduced sizes are between $m_s/2$ and $m_s$, so the endpoints can be selected for both ranges. At the returned middle values use (34) again. Small signs off the local box use the absolute disc estimate after (25), now with the disc made small enough also for (30). Choose $\eta$ sufficiently small compared with the resulting fixed losses. This order of choices is possible since the localization of the unstripped integral uses no $\eta$. The argument also works for the conditional inversion at retained radii alone. In particular the reference $H^-_\xi$ in Section 8 has the same rate as the unstripped integral at its stationary point with retained variables fixed.

**Limit of the amplitude.** At fixed degree, (34) summed with its signed strip weights inserts the corresponding symmetric function in $\mathcal P_\xi(e^{B_{\ast}}\,\cdot\,)/F_\xi$, with degree $j$ scaled by $(y_s/(a U_s))^j$. This follows directly from Pieri, before the gamma integration. For $l\ge2$ the marked limit on $p_{s,l}/a^l$ is $P_{s,l}$ in (18), with products for several marked cycles. A marked singleton $p_{s,1}/a$ has limit
$$
        D_n^s+\sum_{i>k_s}R_s(h_i^s)-\sum_{i>u_s}R_s(-t_i^s)=A y_{s,0}.         \tag{35}
$$
Indeed fix its label first and branch. This gives the mass times the integral of the deletion ratio against (20). The remaining marked limits are unchanged by any one preliminary deletion, so this also proves the product rule with arbitrary fixed singleton counts. A small sign changes the fixed-degree large-sign multipliers by $o(1)$ by the preceding bounds.

After the scaling we have precisely the power sums of the omitted exterior letters plus the transposed omitted ordinary letters, with $D_n^s/A$ added to the first power sum. For example a vertical factor in (30) gives
$$
       e^{-C_i D_n^s/A}
           \frac{\prod_{j>k_s}(1-C_i X_j^s)}
                {\prod_{j>u_s}(1+C_i T_j^s)} .
$$
A horizontal factor gives the same exponential times $\prod_{j>u_s}(1-C_i T_j^s)\prod_{j>k_s}(1+C_i X_j^s)^{-1}$. More explicitly its log is $\sum_{l\ge1}(-C_i)^l p_{s,l}/l$. The convergences follow from (31), (14) with its fixed gap margin and the summable bound just proved. All numerators are strictly positive at the prescribed point, by the within-kind gaps for same-sign inverses and the opposite-sign inequalities of Section 4. The retained crossing factors independent of $Y$ are also positive there after removing the alternating factors within each of the four lists and the pair of binary letters. Here one uses $T_i<1$ for the ordinary crossings with the binary pair and for $1-T_i^+T_j^-$. Thus the corrected amplitude has a finite strictly positive limit.

## 10. Relative inversion

Let $\widehat\Psi$ consist of the log of the pure product, $H_f^0+\log F_\xi$ in (23), and the exponential corrections of P (16) for the small signs, with their factors $d_{\xi_s}a^{m_s}$ outside. The other factors of Section 9 belong to the amplitude. Write $L$ for any one of the four lists $T_s,X_s$, $d_L$ for its length, $\varepsilon_L=1$ on the positive side and $-1$ on the deficit side, and $l_i^L$ for the exponents in (17). Use $\varepsilon_s$ with the same sign convention. Put
$$
 \begin{aligned}
 \Phi={}&\widehat\Psi-n\log z-(B-c)\kappa/a
       -\sum_{L,i}(l_i^L+d_L-i)\log L_i\\
       &-\sum_{s\ {\rm large}}\big(m_s\log(y_s/U_s)+a U_s\big)
       +\left(1+\sum_L\varepsilon_L\binom{d_L}2\right)\frac{\kappa}{2a}.
 \end{aligned}                                                               \tag{36}
$$
In centered coordinates take
$$
 \widetilde z=z x^{(f-c)/2},\quad
 \widetilde L_i=L_i x^{-\varepsilon_L/2},\quad
 \widetilde y_s=y_s x^{-\varepsilon_s/2},\quad
 \mathcal V=-2\sinh(\kappa/(2a))
                          \prod_L\prod_{i<j}(\widetilde L_i-\widetilde L_j).
$$
Let $l$ be the number of large signs, $h=2+\sum_L d_L+l$, $J=\operatorname{diag}(\mathrm i I_h,I_l)$. Use log variables except for $\kappa$, putting the real $\log U_s$ last. With $H$ the Hessian of $\Phi/a$ and $\mathcal L$ the amplitude from Section 9 times $\prod_{s\ {\rm large}}U_s$, the interior estimate is
$$
 \boxed{\displaystyle
 C_{n,f}=[s_\lambda]h_n[h_f]\ \sim\
     \frac{a^{l-1}\prod_s d_{\xi_s}a^{m_s}}{(2\pi)^h}
         \left(\frac{2\pi}{a}\right)^{(h+l)/2}
            \frac{e^\Phi\mathcal V\,\mathcal L}{\sqrt{\det(-J H J)}} .}         \tag{37}
$$
Evaluate at the nearby real stationary point. If all radii in the original chart are used for evaluation, the alternants still use the centered letters as displayed. This estimate is relative even when $B=\lambda_1$ or some retained limits coincide.

**Localization.** The normalized gradient tends to zero by (26)–(28). We verify the hypotheses of [P, Section 6](../column-profile/Profile.md#6-inversion-and-the-ratio) and M (20)–(21). In the original log coordinates, write
$$
    Q(h')=(h'_z)^2+(h'_\kappa)^2+
          \sum_{L,i} L_i(h'_{L_i})^2+\sum_{s\ {\rm large}}\mu_s(h'_{y_s})^2 .
$$
The pure and singleton part of the normalized angular Hessian before rotation dominates a fixed positive multiple of $Q$. Keep the empty monomial, each single retained letter and each $y_s$ alone, using consecutive binary indices through $L_0a/2$. The pure variances at parameter $u$ are $u/(1\pm u)^2$ and the singleton terms have nonnegative coefficients. The mixed correction is bounded before normalization. For phases in $[-\pi,\pi]$, with $\varphi=a\arg x$ replacing $h'_\kappa$, the log modulus drop dominates the same form times $c_0 a$ with $\varphi^2$ replaced by $\min(1,\varphi^2)$. This is the chord estimate of P, using the same consecutive indices. The unbounded ordinary exponents present no problem since only the empty and unit exponents are needed for the lower bound.

The second derivatives of $\log F_\xi/a$ are bounded in form by
$$
              C\beta\left(Q(h')+\sum_{s\ {\rm large}}\mu_s(h'_{U_s})^2\right).
$$
Use (19) as after (25), with the additional absolute discs in one or two retained variables from (23). A log derivative in a distinct retained coordinate gains its radius. Sum by Cauchy–Schwarz using $\sum L_i=O(1)$. These bounds hold uniformly on the middle region. Integrate along phase segments for $|\varphi|\le1$ and use the absolute log bound for larger phases. The negative diagonals $-U_s$ control the real block over the middle intervals, and the small extractions give vanishing normalized changes locally. The two blocks thus have strict opposite signs for small enough $\beta$. The Schur complement gives nonsingularity and positive determinant in (37), also after centering by the linear change with determinant one. Local analytic convergence gives the exact nearby stationary point by the inverse function theorem. The estimates of Sections 7–9 now exclude every fixed complement of a sufficiently small box about this point. For the large removals in Section 8 the real conditional rate agrees with (36) after including the pure part and the extraction powers, by (24) and (26). Polynomial perturbations of the radii in Section 5 cost $e^{o(a)}$ here. As in P, return to the exact radii inside the box, the connecting faces retaining the exponential saving.

**Alternation.** In centered coordinates the nonlinear part of (36) is even in $\kappa$ and symmetric in each list. Indeed use binary letters $x^{-1/2},x^{1/2}$ in (15) and the same homogeneous scaling in the small extractions. The mixed crossing is invariant. The linear coefficient of $\kappa$ is $(\lambda_1-B+1)/(2a)$ since $n(f-c)-|\rho^+|+|\rho^-|=ab-2c-p$. In (34) homogeneous strip weights cancel the centering powers, and truncation by total strip size preserves symmetry. Thus the remaining amplitude is invariant under the same permutations and binary reflection.

At a binary tie the stationary value of $-\kappa$ equals $(\lambda_1-B+1)/(2a^2 H_0)$, and at a tie of limiting radii in one list the stationary $\log(\widetilde L_i/\widetilde L_j)$ equals $(l_i^L-l_j^L+j-i)/(a H_{ij})$ for $i<j$. Here $H_0,H_{ij}$ are average normalized second derivatives on the reflected or transposed segments in the corresponding unit directions, as in P. They have positive limits. The remaining factors have the prescribed strict order. Hence $\mathcal V$ is positive with at most polynomial loss.

For the relative estimate take the ball of rescaled displacements $Jt/\sqrt a$ with $|t|\le a^{1/16}$. Subtract the linear Taylor polynomial of $\Phi$ at a variable complex center. The Gaussian error with amplitude $a\mathcal V\mathcal L$ is uniformly $O(a^{-1/2})$ after removing the volume scale, by the bounded analytic derivatives and uniform Gaussian domination. It is holomorphic and alternating within each tied group and odd at a binary tie. Division by the tied log differences and by $\kappa$ at a binary tie preserves the bound on a smaller neighborhood by the maximum principle as in P. At the stationary point their product is comparable in modulus to $a\mathcal V$. The remaining annulus is exponentially small in $a^{1/8}$. This proves the relative estimate. Each gamma integral contributes the factor $a$ in (23) and its $U_s$ in $\mathcal L$, while binary angular scaling contributes $1/a$. This finishes (37).
## 11. Comparing the two orientations in the interior

**Positive limiting width.** Suppose $r>0$. Lemma 2 supplies an interior target. Choose its cutoff so that all $g$ added deficit rows are retained, including the whole tied group at $r$. To represent the source delete the first $g$ ordinary deficit variables. The exponent lists on the other variables are identical. In particular both the column heights and the number of retained deficit rows have dropped by $g$, so the $b_i^-$ and $\xi_-$ are unchanged.

Bound the source by absolute values at the corresponding target stationary radii, perturbing by inverse powers of $a$ to separate the poles. After bounding the retained crossings by a polynomial and using positive strip weights, restore the $g$ ordinary variables at their positive target radii in the site product. This is an upper bound by the positivity argument of Section 7. The enlarged set of strip choices includes the original choices by taking the extra strips empty. Use the mixed plus product for this bound. Here the common binary cap is larger by $g$, since $f=b$ in the source. This has no effect on the limiting rate in (24) or (27), and the pole gaps still hold. Thus Sections 7–8 and (37) compare the enlarged upper estimate and the target up to $e^{o(a)}$ once the common powers and shape factors are removed. The missing extraction powers give
$$
          \limsup\frac{\log(S/T)}a
                  \ \le\ r\sum_{i=1}^g\log T_i^-<0 .                          \tag{38}
$$
The count power $z^g$ costs only a bounded factor. This excludes failure at every positive $r$, including when the source witness has saturated the cap in (5).

**Sublinear width with positive added mass.** Suppose $r=0,\theta>0$. Section 3 gives $v\ge E_a$, so $v>E_b$ by Section 2 and $v>0$ in the zero-minimum case. Formula (37) gives
$$
              \log T=\sum_s\log(d_{\rho_b^s}a^{|\rho_b^s|})+O(a).
$$
Indeed removing fixed rows and columns of linear length does not change hooks in the remaining diagram. The removed hook product is bounded above by $(Ca)^j$ for $j$ removed boxes and below by the product of the factorials of the successive removed lengths. Either costs $e^{O(a)}$ after division by $a^j$. The upper estimate for $S$ with the source shapes follows by [M, Section 3](../moving-center/Center.md#3-the-joint-character), taking no retained letters. Its absolute power sum estimate only uses $|\rho^+|+|\rho_a^-|=O(a)$. Also $d$ is unchanged by transposition.

The two deficit transposes differ by $(g^c)$. For any fixed $k$ retained deficit columns with no retained deficit rows put $m=c-k$ and $\chi_n=((\rho_n^-)'_i)_{i>k}$ padded to $m$ rows. As in M (7),
$$
  \frac{d_{\chi_a}a^{|\chi_a|}}{d_{\chi_b}a^{|\chi_b|}}
     =\prod_{l=1}^g\prod_{i=1}^m\frac{\chi_{a,i}+m-i+l}{a}
     \ \le\ \left(\frac{|\chi_a|/m+m+g}{a}\right)^{mg}\quad(m>0).               \tag{39}
$$
The shifted differences in the dimension formula cancel. With $k=0$ the base tends to zero since $c\to\infty$, and $cg\asymp a$. This absorbs the two $O(a)$ errors.

**Common interior.** Suppose $r=\theta=0$ and $v>E_b=E_a$. Choose the same cutoffs. There are no retained deficit rows, and the deficit columns each gain $g$ boxes. Write $q_0=(c+1)g=o(a)$. At identical uncentered variables the two exponents (36) differ by $O(q_0)$ with fixed derivatives. We detail the estimates needed at a gap of one.

* Increasing $f$ by $g$ costs $O(g)$ on a local complex neighborhood in the pure log and the singleton log, by the endpoint bounds after (23). For the block scalar use interpolation between the two scaled arrays on a disc of radius proportional to $a/g$. The coefficients remain bounded as in Lemma 3, so the change in $\log F_\xi$ is $O(g)$ by Cauchy's estimate.
* Changing a large deficit remainder costs $O(cg)$ by (19) at fixed $U_s$. Changing a small remainder costs $O(cg)$ by the one-box estimate of P (16), including its normalized linear term. Changes in the input exponents by $O(q_0)$ on the small discs cost $O(q_0 m'/a+q_0(m')^2/a^2)$ in each small correction by the interpolation estimate following (34).
* The powers in (36) cost $O(q_0)$. The stationary points therefore differ by $O(q_0/a)$, and replacing one stationary point by the other in the exponent costs $O(q_0^2/a)=o(q_0)$. The amplitudes and determinants have ratios tending to one. The same holds for the alternants by the exact tied differences in Section 10, since each within-list difference and the binary difference agree exactly on the two sides.

For $c>0$, use (39) with $k=k_-$. If $c\to\infty$ then $m\sim c$ and the base tends to zero. For bounded positive $c$ we have $k=0$ and $|\chi_a|=o(a)$ by the original choice of width. Again the base tends to zero. Thus in either case $\log(S/T)\to-\infty$.

For $c=0$ there is no change of shapes. At identical parameters, division of the site log increments by $g$ gives the endpoint $s=1$ in (27). Indeed for fixed residual degree and retained ordinary exponents the added binary exponents divided by $a$ tend to one. The geometric tail estimates after (23) permit summing the ordinary exponents. For the scalar interpolate along the segment and use the marked derivative rule, which restores (28) at every point in the limit. The small corrections contribute $o(g)$. Together with the count power this gives
$$
                \lim\frac1g\log(S/T)=\log z+G(ze^\kappa)<0 .                  \tag{40}
$$
For the sign put $q=e^\kappa$ and $e^{G(u)}=(1+uY(u))/(1-u)$. There is a positive ordinary row by the reduction. Its geometric factor ensures $Y$ has nonnegative coefficients and $Y'(u)>0$ at positive arguments in use. For $q<1$ integrate the count equation to get $G(z)-G(qz)=-\log q$. Then
$$
        (1-q)(1-qz)(1-ze^{G(qz)})
                         =qz(1-qz)(Y(z)-Y(qz))>0 .
$$
For $q=1$ the equation $zG'(z)=1$ gives $1-2z-z^2 Y(z)=z^2(1-z)Y'(z)>0$. This proves (40).

## 12. Equality at the least energy

Only $r=\theta=0$, $v=E_a=E_b>0$ remains. Here $\gamma_a=\gamma_b>0$. Take the odd width $j=c+O(1)$ in Section 3, common to both sides. We have $j=o(a)$ and $jg=o(a)$. Use (8) with this width. Since a positive row is present, $2v\le A_0\gamma_a<1$ by (6). In particular $\omega/a^2\to1-2v>0$ and the maximum $W$ of each relevant list gives a step index
$$
                  K=(W-\omega)/2=o(a^2)                                      \tag{41}
$$
by (11). This is uniform by the same subsequence argument. Unlike the short third row calculation, we will not require singletons to account for most sites.

**Restoring letters when $j\ge3$.** Call a list without prefactors a base. Let $s,l$ count the positive and deficit prefactor letters. Restore them as singleton sites of the corresponding colors, retaining all other occupied groups and reducing the unoccupied exterior count $G$ by $s+l$. Enlarge the two singleton color partitions one box at a time by Pieri, as in [P, Section 8](../column-profile/Profile.md#8-comparing-lists-at-the-boundary). Since $s+l=o(a)$, (11) holds with a possibly smaller fixed separation for every intermediate label. In particular all enlarged binary labels fit. Each restored box gains at least a fixed multiple of $a$ steps. Indeed taking one site from the exterior order $G$ releases the correction $2(G-1)$ in the maximum, whereas the new binary box at row $i$ costs $2(i-1)$, and the remaining degree and prefactor weight changes total $O(s+l)$. Thus the gain in steps is at least $c_0 a(s+l)$ for fixed $c_0>0$.

Convert a restored source base to a target base by adding $(g^j)$ to the deficit singleton binary label, padded to $j$ rows. The label has at most $j$ rows because the deficit color shape has width at most $j$. This operation preserves the color coefficient by transposing the deficit product and taking the determinant power $g$ in $j$ variables. It is injective on restored bases. The new exterior order is $G_T=G_S-(j-1)g$, still asymptotic to $A_0a$, and all groups fit by (11). In steps the exact gain is
$$
          \frac{(j-1)g}{2}\big(2G_T+(j-1)g-1-j\big)\ \ge\ c_0 a jg .            \tag{42}
$$
Indeed the correction at the deficit singleton increases by $g j(j-1)$ in weight, the exterior correction decreases by $(j-1)g(2G_T+(j-1)g-1)$, and the ordinary degree changes cancel. These gains require no restriction on the number of nonsingleton sites.

We record the real estimate used to sum signed terms. For a target base put $q=z^{-2}=e^{-t/a}$ with $t\ge0$ and use tilted mass $z^{-\omega}C(z)$ for a binary character $C$. Put $m=s+l+jg\,\mathbf1_{\rm source}$. Relative to this base, all older lists assigned to it with a given $m\ge1$ have total absolute mass at most
$$
                      \big[C(1+t)^C e^{-c_0t}\big]^m .                        \tag{43}
$$
Include color multiplicities. To check this use the hook-content factors $(1-q^{M+1+v'-i})/(1-q^{h_{iv'}})$ for a binary Schur label on $U(M)$ after its maximum is removed. All occupied numerator lengths are at least a constant times $a$ by (11), since $M=a+o(a)$. There are $O(a)$ boxes. Removing $s$ singleton boxes from the restored color shape $\psi$ to $\alpha$ costs at most $(C(1+t))^s f^\alpha/f^\psi$, by decreasing $(1-q^h)/h$ as in P (23). The prefactor color tensors cost at most the number $f^{\psi/\alpha}$ of paths, and $\sum_\alpha f^\alpha f^{\psi/\alpha}=f^\psi$ at fixed size. Use the same calculation for the other sign, before adding the rectangle. Prefactor choices and binary dimensions cost at most a constant to the power $s+l$.

For the rectangle removal the dimension ratios after cancellation of shifted differences cost at most $(Ca)^{jg}$ before the $1-q$ factors, since the deficit label has size $O(a)$ and at most $j$ rows. Changing the common numerator lengths by $g$ costs $e^{O(g)}$. The exterior rectangle has both sides comparable to $a$ by $0<A_0<1$, so order and alphabet changes cost $C^{O(m)}$ by the consecutive product formula. These bounds and the maximum gains prove (43). The sums of path counts used here apply separately for each target base, permitting its own tilt.

**Pairing at $j=1$.** Transpose the deficit alphabet and take its one-letter specialization as in [Column (4)–(6)](../column-fraction/Column.md#2-a-paired-product). This keeps exactly the deficit column coefficient. The sites of deficit degree zero remain exterior and those of deficit degree one become symmetric. Higher degrees vanish. The positive-index groups are now called occupied. The binary labels are among those of (8), since in the latter formula taking a deficit column permits only the sign representation on its deficit positions. Thus (11) applies. More explicitly in a group with one deficit per site the sign twists the color label into its transpose, preserving the binary label. The prefactor uses the same specialization.

Write $d$ for the occupied count and $G$ for the unoccupied exterior count. The symmetric occupied count is $o(a)$ since its sites use an unselected deficit together with another letter, by Section 3. Also $d\gtrsim a$, since the pure sites with a nonempty row exponent have limiting mass $\gamma_a-A_0>0$ and the deficit row list is empty. Put $D_1=a-G-d$. The unoccupied symmetric counts on the two sides are $D_1,D_1+g$, respectively. With $Q_i=\prod_{k=1}^i(1-q^k)$, their products with the normalized exterior rectangle are
$$
         T:\quad\frac{Q_{b+D_1}}{Q_G Q_{D_1+d}Q_{D_1+g}},\qquad
         S:\quad\frac{Q_{b+D_1}}{Q_G Q_{D_1}Q_{D_1+g+d}} .                     \tag{44}
$$
The source is absent if $D_1<0$ and the target requires $D_1+g\ge0$. The change in binary degrees cancels the change in the unoccupied maximum, so paired maxima agree. All occupied groups fit on both sides by (11). The occupied numerator lengths are $a+\delta_i,b+\delta_i$ for $1\le i\le d$. In place of the sublinear label bound of P we have
$$
         a+\delta_i\ge a-(A_0-\zeta_0)a-o(a)
                               \ge D_1+d+\zeta_0 a/2 .                        \tag{45}
$$
This is the separation needed in the paired estimate.

For $D_1\ge0$ the fractional gain $\Delta=1-C_S(z)/C_T(z)$ satisfies
$$
 \Delta=1-\prod_{i=1}^d\left(1-q^{D_1+i}
         \frac{1-q^g}{1-q^{D_1+i+g}}
         \frac{1-q^{a+\delta_i-D_1-i}}{1-q^{a+\delta_i}}\right).               \tag{46}
$$
Use $\Delta=1$ for a missing source. By (45) the last quotient is bounded above and below by positive constants at real tilt. As in P (25) this gives $\Delta\gtrsim a^{-1}e^{-2t}$ and relative variation $O(a|\xi|)$ at $q e^{\mathrm i\xi}$ for $a|\xi|=o(1)$. Restore $s$ positive prefactor letters as exterior singletons, remove the $l$ deficit prefactor letters and put these $l$ sites in the unoccupied symmetric group. Relative to the base the old parameters are $G+s+l,D_1-l,d-s$. Each step releases the same exterior correction as before, paying at most the cost in (11) for an added singleton and a bounded degree change per letter. The gain is at least $c_0a(s+l)$ steps. The target fits, and the bound (43) on target masses holds with $m=s+l$, since decreasing symmetric order can only decrease the normalized product. By P (26) the old fractional gain is at most $C(l+1)e^{tl/a}\Delta$. Its proof compares the first two fractions in the summands of (46) for $D_1\ge l$, uses the first summand alone for $0\le D_1<l$, and uses $\Delta=1$ for $D_1<0$.

**Individual indices.** We give the precise application of [P, Section 9](../column-profile/Profile.md#9-individual-coefficients), setting its scale $N=a$. Every target base used has the rectangle with both sides comparable to $a$, $O(a)$ hooks and (41). The older lists satisfy the same rectangle and length bounds. Binary prefactors can be kept as polynomials. For $j\ge3$ take $\Delta=1$.

* For $K\ge a^2/\log^3 a$ use the target tilt with mean step $K$. By (41) and the rectangle its parameter tends to infinity, and the hook bound gives $t=O(\log^3 a)$. Since $\omega\asymp a^2$, P (27) applies. The variance and Fourier bounds there require only the rectangle and the stated length and count bounds. The off-arc savings absorb $\Delta^{-1}$. By (43) and the bound on the old gain, the total absolute contribution at this index of all assigned terms, paired before taking absolute values at width one, is $o(1)$ times the positive base contribution. Indeed the additional polynomial in $1+t$ and $(l+1)e^{tl/a}$ from P is absorbed by the exponential in (43).
* For smaller $K$ let $\mathcal D$ be the occupied inverse hook product. At $j\ge3$ put $F_0=\mathcal D/Q_{a-j+1-G_T}$ and $h_0=0$. At $j=1$ put $F_0=\mathcal D/(Q_{D_1+d}Q_{D_1+g})$ and $h_0=\max(0,D_1+1)$. P (29) gives the leading lower series $q^{h_0}(1-q)F_0$ after dropping finite numerator corrections. At width one the common product $Q_{b+D_1}/Q_G$ acts on the paired difference. The remaining corrections start at least a fixed multiple of $a$ beyond $h_0$ by (45) and $d\gtrsim a$. In particular the source denominator correction starts at $D_1+d+1$ when present. The corresponding old $h_0$ drops by at most $l$. Thus for $K-h_0<c_1a$ with sufficiently small $c_1>0$ there are no assigned terms and the base coefficient is nonnegative.
* Otherwise $(1-q)F_0$ has the consecutive denominator run from two through a fixed multiple of $a$ and $O(a)$ lengths of order at most $a$. At the mean $K-h_0$ its tilt $q=e^{-s'}$ satisfies $c\log^{3/2}a/a\le s'\le C$. P (30)–(31) lower-bound the coefficient by the tilted value times $a^{-C}e^{-o(as')}$. The absolute numerator errors cost at most $a^C e^{-c as'}$ relative to $q^{h_0}F_0(q)$ by the preceding separation. P uses the paired partition difference first at width one, preserving $q^{h_0}$. The old terms cost at most $a^C\sum_{m\ge1}(C(1+as')^C e^{-c_0as'+s'})^m$ by (43) and the change in $h_0$. Both errors are negligible even after paying $(1-q)^{-1}$.

These estimates are uniform by selecting any violating sequence of bases. Every signed term with possible contribution has been assigned to a target base with nonnegative index. The determinant addition at $j\ge3$ and the pairing at $j=1$ preserve the indicated multiplicities. Summing proves $S\le T$ at equality, completing the proof of Theorem 1 subject to its earlier inputs.

The remaining asymptotic problem has $b-a=o(a)$ and $B=o(a^2)$. The consecutive binary intervals used in the interior localization here have a positive limiting fraction of $a$ at bounded tilt. That argument gives no uniform estimate as $B/a^2$ tends to zero.

## 13. A limiting ratio for a hook below the second row

Here is an example where the two kinds of retained letters occur together. Put $q=1/2$, $w=\log 2$, $z=1/3$ and set
$$
 \begin{aligned}
 F(u)&=\log((1+u)/(1-u)),\qquad G(u)=\sum_{j\ge0} F(u q^j),\\
 h&=\log(1+z)/w,\qquad t=G(qz)/w,\\
 v&=\left(\frac{2}{w}\sum_{l\ge1\ {\rm odd}}z^l/l^2-G(qz)\right)/w .
 \end{aligned}
$$
Take $b=a+1$, $p_0/a\to t$, $k/a\to h$, $B/a^2\to v$, and $\nu=(p_0,1^k)$. Then
$$
        \boxed{\displaystyle\lim S/T=\frac13\prod_{j\ge1}
                  \frac{1+2^{-j}/3}{1-2^{-j}/3}=0.65157411\ldots .}           \tag{47}
$$
The parameters are approximately $t=0.966964$, $h=0.415037$, $v=0.438473$. In particular the third row is linear and the height grows linearly as well.

Indeed take $c=0$, one ordinary letter of radius $q$ and one exterior letter of radius one. There are no residual letters or marks. The function in (12) is exactly the displayed $G$, evaluated at fixed radii. With $\kappa=-w$, integrating the count derivative telescopes to $F(z)/w=1$. The column derivative similarly integrates to $\log(1+z)/w$ and the row derivative uses the weights $j$, giving $G(qz)/w$. The mean binary step follows by integration by parts since $\int_0^1 G(z q^s)\,ds=2\sum_{l\ {\rm odd}}z^l/(w l^2)$. These are interior parameters, and (40) gives (47). Here (37) uses only the pure product and its four angular variables, so this example does not require the marked permutation estimates.

For a numerical check round $p_0,k,B$ to the nearest integers to $ta,ha,va^2$, respectively. At $a=20$ the partition is $(218,175,19,1^8)$ and the two exact multiplicities are
$$
                 3170013666191961404,\qquad 5268995477920229355 .
$$
Their ratio is about $0.60164$. The precise finite coefficients depend on rounding. Formula (47) asserts a limit and gives no error bound at this degree.
