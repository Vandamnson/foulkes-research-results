# Pairing opposite symmetries in ordinary Foulkes multiplicities

Research draft of 22 December 2026. This argument and the earlier inputs await independent mathematical review. The unrestricted ordinary conjecture remains open.

## 1. Arbitrary extra diagrams in the interior

Work in characteristic zero. Write $\lambda=(ab-B-p,B,\nu)\vdash ab$, $p=|\nu|$, $M=\sqrt B$, $h_i=\nu'_i$, padding by zeros. Put
$$
            S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a] .
$$
Fix integers $0\le c<d$. Write $\tau=(h_{d+1},h_{d+2},\ldots)$, $t=|\tau|$ and
$$
                 R_j(n)=n-\sum_{i\le j}(n-2-h_i)-\sum_{i>j}h_i.
$$

**Theorem 1.** Fix positive constants $C,\xi$. Suppose along a sequence with $a\to\infty$ that
$$
 \begin{gathered}
    0<b-a=o(a),\qquad \ell(\lambda)\le a,\qquad p\ge\xi a,\qquad
                             a/(C\log a)\le M=o(a),\\
    h_d/M\to\infty,\qquad t\le CM,\qquad
           \max_{1\le j\le d,\ j\ {\rm odd}} R_j(a+1)/M\to-\infty,\\
   b-2-h_i=o(M)\quad(i\le c),\qquad
                  (a-2-h_i)/M\to\infty\quad(c<i\le d).
 \end{gathered}                                                               \tag{1}
$$
Then eventually $T>S$. Every step from $n-1$ sites of degree $a+b-n+1$ to $n$ sites of degree $a+b-n$, $a<n\le b$, has strictly positive difference at this second row and tail, adjusting the first row to total size.

There is no condition on either dimension of $\tau$. This removes the two small dimension requirements of [A positive factor](../diffuse-columns/Diffuse.md), denoted D, when at least one of the first $d$ columns has intermediate height. The case $c=d$ is outside this argument. The smaller allowance in [Extra boxes](../extra-columns/Extra.md), denoted E, needs no interior hypothesis for its weak comparison. Neither result gives a numerical onset.

**Example.** Let $4\mid a$, $b=a+1$, $M=\lfloor a/\log a\rfloor$, $B=M^2$ and fix any $A>0$. Take the first four columns of $\nu$ to have height $3a/4$. The remaining diagram can be any partition of $\lfloor AM\rfloor$. For large $a$ it fits, and (1) holds with $c=0,d=4$ since $R_1(a+1)=-3a/2+O(M)$ and $R_3(a+1)=-a/2+O(M)$. This includes a single long row, a single tall column and a hook with both dimensions proportional to $M$.

**Corollary.** Fix a positive integer $d$ and any constants $A,\kappa>0$. For all sufficiently large $a$ and every $b\ge a$, the ordinary comparison $S\le T$ holds under the following conditions.
$$
  \begin{gathered}
        \kappa a\le h_d\le h_1\le(1-\kappa)a,\qquad
                   t\le A\max\{M,a/\log a\},\\
            \left|\max_{j\le d,\ j\ {\rm odd}}R_j(a+1)\right|\ge\kappa a .
  \end{gathered}
$$
Thus for these column profiles the constant in the allowance can be arbitrarily large but fixed.

Indeed on a sequence of failures the [relative gap](../relative-gap/Ratio.md#1-main-assertion-and-inputs) and [quadratic second row](../quadratic-second/Second.md#1-result-and-outline) estimates would give $0<b-a=o(a)$ and $M=o(a)$. Consequently $\lambda_3\le d+t=o(a)$. By the [distributed shear estimate](../distributed-shear/Comparison.md#1-the-result), $M\ge a/(10^4\log a)$ eventually. This gives $t=O(M)$ and $p=O_d(a)$. If the maximum is negative, use Theorem 1 at $c=0$. If positive, take an odd $j$ attaining it. At the source $R_j(a)\ge R_j(a+1)\ge\kappa a$. In the [odd-width expansion](../extra-columns/Extra.md#8-the-first-strict-gain) at least $R_j(a)$ sites must be empty and in exterior parity. Their initial exponent is quadratic in $a$, and crossings can save at most $O_d(a)$. Thus $S=0$, again impossible. This corollary alone uses the three earlier asymptotic comparisons.

**Method.** Temporarily evaluate the intermediate letters at one. Each of their subsets can be paired with one of opposite parity. After summing diagrams, a pair gives a Schur function evaluated on an ordinary and an odd copy of the same geometric alphabet. A column that is expensive in one copy can also use the other. We prove concentration estimates with these pairs and then return to the exact multiplicities. The signed correction on a typical list has a positive product formula, given in Section 9.

## 2. The comparison and its lists

Use [D, Section 2](../diffuse-columns/Diffuse.md#2-the-signed-character) and the extraction in [E, Section 2](../extra-columns/Extra.md#2-separating-the-columns). Take one step with $a<n\le b$ and $f=a+b-n$. Thus $n,f\sim a$. Put $m=f-c+1$, $e=c\bmod2$, $g=d-c>0$. The three alphabets $X,Y,Z$ have ranks $g,c,\ell(\tau)$ with target shapes
$$
          \alpha=(h_{c+1},\ldots,h_d),\qquad
          \beta=(n-2-h_c,\ldots,n-2-h_1),\qquad \tau .
$$
In particular $|\beta|=o(M)$. A group $ilh$ has
$$
 \begin{aligned}
  V_{ilh}&=\bigwedge^i X\otimes\bigwedge^l Y\otimes\bigwedge^h Z,
             & F_{ilh}&=m-i+l-h,\\
  \text{character}&=\mathbf S_{\rho_{ilh}}V_{ilh},
             &\text{scalar}&=s_{\sigma_{ilh}}[A_{F_{ilh}}],
                             \qquad A_F=\sum_{j=0}^{F-1}q^j,
 \end{aligned}                                                                \tag{2}
$$
using $|\rho_{ilh}|$ sites. The scalar shape $\sigma$ equals $\rho$ in symmetric parity $c+i+l+h$ even, and $\rho'$ in exterior parity. We work with products over groups. At fixed $Z$ degree the relevant $F_{ilh}$ are $a+o(a)$.

Take the coefficient at the three target labels, $n$ sites and $q^{B-c}$ after multiplying by
$$
      (1-q)\frac{\prod_{x,y}(1-xy)}{\prod_x(1+x)(1+x/q)\prod_y(1+y)(1+qy)}
                  \prod_{z\in Z}\frac{\prod_x(1-z/x)\prod_y(1-zy)}
                                            {(1+z)(1+z/q)}.                    \tag{3}
$$
Here $x,y$ range over $X,Y$. The old coefficient has one fewer site, each $\beta_i$ one smaller and all lengths one larger. The difference of these multiplicities sums to $T-S$ over the steps.

Expand just the last product into terms of sign $(-1)^u$, scalar shift $q^{-u_1}$ and character
$$
 \begin{gathered}
       h_{u_0}(Z)h_{u_1}(Z)s_\gamma(X^\vee)s_{\gamma'}(Z)e_w(Y\otimes Z),\\
          \ell(\gamma)\le g,\quad v=|\gamma|,\qquad u=u_0+u_1+v+w\le t.          \tag{4}
 \end{gathered}
$$
Here $h_j,e_j$ with arguments denote complete and elementary functions. Call $u=0$ unsigned. We permit $u$ of order $M$ initially.

**Conditioning.** Call $h>0$ groups extra and $h=0$ groups fixed. Fix the extra diagrams, (4) and polynomial labels $\lambda^0,\eta$ of the fixed part on $X,Y$. The transverse coefficient multiplying the conditional difference is the multiplicity of the targets in the product of the extra characters, (4) and $\mathbf S_{\lambda^0}X\otimes\mathbf S_\eta Y$. This is [E (28)](../extra-columns/Extra.md#7-returning-the-extra-letters). The old fixed label on $Y$ is $\eta-(1^c)$, absent if any entry would be negative. Every old term lifts by this determinant shift. We have $\eta\subseteq\beta$, and the new fixed site count $N_0$ and $X$ label differ from $n,\alpha$ by $O(M)$, by the total number of sites using $Z$ and the dual factors in (4).

For the conditional fixed groups the margins on $X$ and their distances from $N_0$ divided by $M$ tend to infinity. When $c=0$ the largest margin is $\gtrsim a$ since $p\ge\xi a$. In the odd distance test of E (11) the maximum left hand side divided by $M$ tends to $-\infty$. Indeed after flipping the first $c$ columns the largest value is at most $\max_{j\le d,\ j\ {\rm odd}} R_j(n)+O_d(M)$, and $R_j(n)\le R_j(a+1)$. These facts hold uniformly over the labels. We use them for the fixed-letter estimate.

## 3. The size of a conditional coefficient

Write $q=e^{-x}$ for a real scalar value and $L=1/x$. Denote the infinite alphabet by $A=(1,q,q^2,\ldots)$. For an extra list $\rho$ put
$$
 \begin{gathered}
      D_\rho=\sum_{h>0} N(\sigma_{ilh}),\qquad
      N(\sigma)=\sum_{j\ge1}(j-1)\sigma_j,\qquad
      Q_\rho(x)=\prod_{h>0}s_{\sigma_{ilh}}[A],\\
      F(x)=\left(\prod_{j\ge1}(1-q^j)^{-1}\prod_{j\ge0}(1+q^j)\right)^{2^{g-1}},
        \qquad U_\rho(x)=e^{Bx} F(x)Q_\rho(x).                                 \tag{5}
 \end{gathered}
$$
The total extra size is at most $CM$. For $L\asymp M$, replacing finite extra lengths with $A$ increases the real product by a factor $\exp(o(M))$, by the hook-content formula. Each missing numerator exponent is at least $a-o(a)$. The same applies to old lengths. No shift from (4) is included in $Q_\rho$.

A base uses all the groups but omits (3). Write $k=|\rho_{000}|$, $r=|\rho_{0c0}|$, $\zeta=\rho_{100}$ padded to $g$ rows and $Q$ for its actual new scalar including $q^{-u_1}$. Let $E_0$ be its initial exponent. Use two positive parameters $\delta,\epsilon$ and impose
$$
        D_\rho\le(1-\delta)B,\quad
        k,\zeta_g\ge\epsilon M,\qquad K=B-c-E_0-r\ge\epsilon B .                \tag{6}
$$
On such lists choose $x_\ast=1/L_\ast$ minimizing $e^{(B-c-r)x} Q(e^{-x})$ for $x>0$, put $q_\ast=e^{-x_\ast}$, $V_\ast=(q\partial_q)^2\log Q(q_\ast)$ and set
$$
                G=\mathcal C_0\frac{(1-q_\ast)q_\ast^{-(B-c-r)}Q(q_\ast)}
                                           {\sqrt{2\pi V_\ast}},                 \tag{7}
$$
where $\mathcal C_0$ is the leading multiplier [E (23)](../extra-columns/Extra.md#5-inverting-the-crossing-factors-on-the-fixed-letters). It is positive and bounded above and away from zero at these cutoffs.

**Lemma 2.** The following bounds hold for the conditional difference in Section 2 with its external sign and transverse coefficient set aside.

* Its absolute value is at most $\exp(o(M))U_\rho(x)$ at any $L\asymp M$.
* Under the first test of (6), for sufficiently small $\epsilon$ depending on $\delta$ and the fixed bounds, the difference is $(1+o(1))$ times the sum of (7) over bases passing (6), counted with their fixed transverse multiplicities. Here $L_\ast\asymp M$ and $V_\ast\asymp M^3$. The sum is at least $\exp(-o(M))\inf_{x>0}U_\rho(x)$.

The errors are uniform on sequences satisfying (1). The notation $\exp(o(M))$ allows polynomial factors since $\log a=o(M)$.

**Proof of the upper bound.** Expand the fixed part of (3) at zero. Total degrees and alternant shifts are $O_d(a)$, so its cost at these radii is polynomial including $q^{-O_d(a)}$. The shift $q^{-u_1}$ costs a bounded factor. There are polynomially many fixed lists with polynomial dimensions. The groups using $Y$ have total count $o(M)$. At bounded rank they cost $\exp(o(M))$ by the inverse hooks, since for $s=o(M)$,
$$
                           \sum_{i=1}^s -\log(1-e^{-i/L})=o(M).
$$
On the $X$ subsets the scalar of each fixed diagram is bounded by the product of the individual row scalars in symmetric parity or column scalars in exterior parity, by Pieri. These are bounded respectively by $\prod_{j\ge1}(1-q^j)^{-1}$ and $\prod_{j\ge0}(1+q^j)$. Each parity has $2^{g-1}$ subsets. This proves the first bound. The same estimate applies to the sum of (7) on regular lists, by evaluating the infimum at the specified radius.


**The relative estimate.** Use [D, Lemma 2](../diffuse-columns/Diffuse.md#4-the-fixed-letters-at-the-larger-scale). We explain the required changes. There the first test of (6) was ensured by discarding all long scalar columns, and $u=o(M)$. Here $D_\rho-u_1\ge-CM$ and $B-c-D_\rho+u_1\ge \delta B/2$. Each extra shape has size $O(M)$, hence all fit with all content exponents at least $a-o(a)$. The normalized product has log derivatives $O(M^{j+1})$ in orders one through three at $L\asymp M$, by summing over $O(M)$ boxes. These estimates are uniform in $u\le CM$.

For precision let $\mathcal H$ be the minimum in [E (15)](../extra-columns/Extra.md#3-the-fixed-number-of-letters-with-extra-scalar-factors), using the present extra scalar $D_0=q^{-u_1}\prod_{h>0}s_\sigma[A_F]$. At each real $L\asymp M$ its objective equals
$$
                                  \log U_\rho(x)+o(M).                         \tag{8}
$$
The upper bound was just proved, with the same calculation for linearly interpolated logs of the individual scalar counts. To attain it within $o(M)$, give the $Y$ coordinates their singleton counts. For each exterior subset of $X$ use the integer nearest $L\log 2$. The remaining site count and margins can be met by the symmetric vertices with **every** symmetric count much larger than $M$. Indeed the coordinate distances and all distances beyond the opposite parity cuts are much larger than $M$ by Section 2. Prescribing these exterior counts changes them by only $O_d(M)$. These tests on the $X$ cube are exactly the corresponding fixed-part cuts with no $Y$ selected, up to $o(M)$ from the $Y$ margins. Set aside a common count $M l$ at every symmetric vertex with $l\to\infty$ sufficiently slowly, then apply the [parity hull description](../fixed-columns/Fixed.md#5-choosing-coordinates-in-the-interior). Real counts suffice in this optimization.

For symmetric count $s$ the infinite scalar is $\prod_{i=1}^s(1-q^i)^{-1}$, within $\exp(o(M))$ of its bound for $s/M\to\infty$. For exterior count $s$ multiply this product by $q^{\binom s2}$. Its consecutive ratio $q^s/(1-q^{s+1})$ puts its maximum within a bounded distance of $L\log2$. The maximum is within a polynomial factor of the sum since beyond $2L$ the ratios are bounded away from one. The finite alphabet changes all these estimates by $\exp(o(M))$ at the stated counts, by telescoping the geometric product. This proves (8).

The minimizing $L$ in $\mathcal H$ is comparable to $M$ by the proof of D (11). The normalized extra product loses at most $CM\log(Mx)$ in its log for $x\ge1/M$, offset by the positive linear coefficient at least $\delta B/2$. For $x\le1/M$ it increases, and the feasible array using only symmetric vertices from Section 2 has a long rectangle. Thus the same proof gives the positive margin in D (11). It controls both the residues and the small remaining indices there. All bounded shifts of alphabet lengths satisfy the same bounds since the lengths are $a+o(a)$. In the central comparison the extra lengths cost $O(e^{-(a-o(a))/L})$ by the sum over $O(M)$ boxes, negligible relative to $q^r$ because $a-r\gtrsim a$. The shift $q^{-u_1}$ occurs in both orientations and is included in the initial exponent. These are all the places in the proof where the changed extra data enter. The rounding of [E, Section 4](../extra-columns/Extra.md#4-occupation-of-the-singleton-groups) gives a retained term at least $a^{-C_1}\exp(\mathcal H)$. By (8) this proves the lower bound, and the finite inverse and list comparison give (7) with the relative error as in D.

**Strict losses in the upper bound.** At $L\asymp M$ an exterior count with $|s/L-\log 2|\ge\eta_0$ for fixed $\eta_0>0$ loses $\exp(-\Omega(M))$ from its bound, by the consecutive ratios. A symmetric count $s\le C_2 L$ for fixed $C_2$ has the same loss from its missing tail. We use these statements for $k$ and for every row of $\zeta$ separately. In the latter case bound the scalar by the product over these rows as in the proof of the upper bound.

## 4. Pairing the extra groups

We now give a common scale on which to estimate all conditional errors. We use positive expansions only. For a diagram $\omega$ define
$$
           J_\omega(x)=s_\omega[A\mid A]
                  =\sum_{\xi,\pi}c^\omega_{\xi\pi}s_\xi[A]s_{\pi'}[A],          \tag{9}
$$
with $c^\omega_{\xi\pi}$ a Littlewood–Richardson coefficient. The second copy of the alphabet is odd, meaning that Schur functions on it are transposed. Thus $J_\omega=J_{\omega'}$. Principal specialization gives
$$
                    J_\omega(x)=\prod_{(i,j)\in\omega}
                            \frac{q^{i-1}+q^{j-1}}{1-q^{h(i,j)}} ,              \tag{10}
$$
where $h(i,j)$ denotes hook length. Indeed the finite hook-content formula at $q^F=z$ gives a polynomial identity in $z$ by substituting $p_l=(1-z^l)/(1-q^l)$ for the power sums. Put $z=-1$.

**Discarding the $X$ labels for estimates.** Fix the extra diagrams, (4) and $\eta$. Project the extra characters times (4) times $\mathbf S_\eta Y$ to $\beta,\tau$ on $Y,Z$, keeping the $X$ character $U$. For the signed factors in this sentence use just the positive character in (4). We have the identity
$$
       \sum_{\lambda^0}
             [\mathbf S_\alpha X:U\otimes\mathbf S_{\lambda^0}X]\,
                    \dim\mathbf S_{\lambda^0}X
                       =\dim\mathbf S_\alpha X\cdot\dim U.                    \tag{11}
$$
The bracket is the multiplicity of the first argument in the second. This is adjunction. All constituents of $U^\vee\otimes\mathbf S_\alpha X$ are polynomial by the lower margin on $\alpha$ and the $O(M)$ degree shifts. All dimensions of $\mathbf S_{\lambda^0}X$ are bounded by a fixed polynomial in $a$, as is that of $\mathbf S_\alpha X$. Hence when the bound depends only on the extra diagrams and (4), summing the external multiplicities over $\lambda^0$ is comparable to using $X=1^g$ up to polynomial factors, in both directions.

**A positive refinement.** First take $u=0$. At $X=1^g$ keep every diagram in groups with $l,h>0$ unchanged. In $i0h$, $h>0$, the space is a sum of copies of $\bigwedge^h Z$ indexed by $i$-subsets of the $g$ positions. Branching $\mathbf S_\rho$ over the sum gives labels $\xi_I$ with coefficients $c^\rho_{(\xi_I)}$. Summing the scalar over $\rho$ with these coefficients gives the product of the individual scalars on the copies, since
$$
      \sum_\rho c^\rho_{(\xi_I)}s_\rho[A]=\prod_I s_{\xi_I}[A],\qquad
      \sum_\rho c^\rho_{(\xi_I)}s_{\rho'}[A]=\prod_I s_{\xi_I'}[A].
$$
The labels on the copies fit their dimensions. Conversely any product of fitting labels on the copies gives only fitting $\rho$ on their sum by the length bound in the product rule.

Pair the subsets by toggling the first position. In each pair the scalar parities are opposite. Multiply their two transverse characters on $\bigwedge^h Z$ and sum over their labels at prescribed product label $\omega$. This yields $\mathbf S_\omega(\bigwedge^h Z)$ times (9). For $h=1$ distinguish the pair containing the empty subset. Its first member is group $001$. We call this the marked pair.

Let $\Omega$ specify $\eta$, the unchanged diagrams with $l,h>0$ and all the pair labels. Write $m_\Omega$ for the multiplicity of $\beta,\tau$ in the new transverse product including $\mathbf S_\eta Y$, still at $X=1^g$. Let
$$
 \begin{aligned}
 Q_\Omega(x)&=\prod_{l,h>0}s_{\sigma_{ilh}}[A]\prod_{\rm pairs} J_\omega(x),\\
 U_\Omega(x)&=e^{Bx}F(x)Q_\Omega(x),\qquad
                 \mathcal R=\sum_\Omega m_\Omega\inf_{x>0}U_\Omega(x).
 \end{aligned}                                                               \tag{12}
$$
We have $\mathcal R>0$ by taking $\eta=\beta$ and putting $\tau$ on the marked pair. There are finitely many terms at each parameter. We need no bound on their number.

More explicitly, expanding the two products of characters first by the direct sum rule and then by the tensor product rule gives nonnegative path multiplicities. A path remembers both the original extra diagrams and the labels on the copies and pairs. At fixed $\Omega$ its sum weighted by $Q_\rho(x)$ is $m_\Omega Q_\Omega(x)$. At fixed original diagrams and $\eta$ the sum of its multiplicities is the dimension in (11) denoted by $\dim U$. The first assertion uses the two scalar identities above. This refinement will allow us to use a different radius for each $\Omega$ without identifying an infimum of a sum with a sum of infima.

## 5. Uniform bounds for the paired sums

**The paired radius.** The initial exponent of a pair in (10) is $\sum_{(i,j)\in\omega}\min(i-1,j-1)$, at most $|\omega|^{3/2}$ by containment of the $i$ by $j$ rectangle. The sum of pair sizes is at most $CM$. The other diagrams in (12) have total size at most $|\beta|=o(M)$. Thus the total initial exponent of $Q_\Omega$ is $o(B)$.

At $L\asymp M$ the mean of the product $F Q_\Omega$, meaning minus its log derivative in $x$, is between $c_1 L^2$ and $o(B)+C_2(L^2+ML)$. Indeed each inverse hook contributes at most $L$, and after factoring out its initial power each numerator in (10) costs $O(L)$ as well. The factor $F$ alone gives the lower bound by its levels between $L$ and $2L$. Its infinite sums give the stated upper bound by geometric decay. Likewise the variance is between $c_1 L^3$ and $C_2(L^3+ML^2)$. Thus $U_\Omega$ has a unique minimizer $x_\Omega=1/L_\Omega$, $L_\Omega\asymp M$, with constants independent of $\Omega$. The variance bounds hold on an enlarged fixed range around all these radii. They hold for $F Q_\rho$ as well, regardless of the initial exponent.

At fixed $\Omega$ use the positive weights of the paths of Section 4 at $x_\Omega$. Except for a fraction $\exp(-\Omega_0(M))$, for any fixed $\eta_0>0$,
$$
               |(\log U_\rho)'(x_\Omega)|\le\eta_0 B.                          \tag{13}
$$
Here and below $\exp(-\Omega_0(M))$ denotes a bound $\exp(-\kappa M)$ for some positive constant, which can depend on fixed tolerances. Indeed if the derivative exceeds $\eta_0 B$, evaluate the sum of these same paths at $x_\Omega+l/M$ for a sufficiently small fixed $l>0$. Convexity gains at least $\eta_0 l M$ in their logs. The full sum increases by at most $C_3 l^2 M$ in the log, by the variance bound at the minimum. Use $-l$ for the opposite inequality.

The mean of $F$ at $x_\Omega$ is at least a fixed positive multiple of $B$. Hence for some fixed $\delta>0$ and all small enough $\eta_0$, (13) implies $D_\rho\le(1-4\delta)B$. By taking $\eta_0\to0$ sufficiently slowly, a fraction $1-o(1)$ also satisfies
$$
                         \inf_x U_\rho(x)\ge e^{-o(M)}U_\rho(x_\Omega).
$$
Indeed the lower variance bound puts the minimum within $O(\eta_0/M)$ and the log loss is $O(\eta_0^2 M)$. Apply Lemma 2 to these unsigned lists, using (11) and the path identities in both directions. We conclude that the sum $\mathcal B$ of (7) on unsigned lists at thresholds $2\delta,2\epsilon$, with full transverse multiplicities, satisfies
$$
                              \mathcal B\ge e^{-o(M)}\mathcal R .              \tag{14}
$$
Choose $\epsilon$ sufficiently small for Lemma 2 at both pairs of thresholds. In using (11) for this lower bound the estimate of the conditional sum holds for every contributing $\lambda^0$ with the same lower bound up to $\exp(o(M))$. Thus summing only the good path weights is legitimate.

**A strip bound.** For ordinary or paired alphabets we will use log concavity of
$$
     j\longmapsto s_{\omega/(j)}[D],\qquad
                      j\longmapsto s_{\omega/(1^j)}[D]                         \tag{15}
$$
at nonnegative letters. Here $D$ can include odd letters. We give an injection proof to include both cases. Use finite alphabets first. The first sum is over chains from $(j)$ to $\omega$ with one horizontal strip for each ordinary letter and one vertical strip for each odd letter. Transposition gives the second statement by exchanging ordinary and odd letters. Pad all intermediate partitions to a common length. Their constraints, including the interlacings and unit bounds for vertical strips, are differences of entries bounded below by integers.

Take chains starting at $(j+1)$ and $(j-1)$, and add one to every entry of the second padded chain. Call the two arrays $A_1,A_2$. For each constraint $a_p\ge a_q+b$ join positions $p,q$ by an edge if
$$
              \min_i A_i(p)<\max_i A_i(q)+b .
$$
At an edge the two differences $A_1-A_2$ at its ends have the same strict sign, by feasibility. Exchange the two arrays on the component containing the first entry of the starting partition. This component has positive difference, so it avoids all other starting entries and every terminal entry. A constraint between the component and its complement gives no edge, so it holds for either assignment. Subtract the added one from the new second array. Both chains now start at $(j)$ and end at $\omega$ and satisfy all strip constraints, including nonnegativity by growth from their starts. Their product weight is unchanged. The graph is recovered from the unordered pairs of entries after adding one again, so the operation is injective. Passing to increasing finite subalphabets proves (15). For the geometric alphabets here the positive coefficients have no internal zeros.

For $D=A\mid A$ the normalized sums of both sequences at weight one are bounded by $q^{-|\omega|}$. Indeed adjoining an ordinary or an odd letter of value one is dominated by adjoining $q^{-1}$ of both kinds, giving the alphabet scaled by $q^{-1}$. These normalized sequences start at one. For $|\omega|\le CM$ and $L\asymp M$ there is therefore a common $r_0>1$ such that both generating functions at $r_0$ are bounded. To see this, choose a fixed index through which a succession of ratios all at least $1-\eta$ would violate the sum bound, for small fixed $\eta>0$. Log concavity gives the geometric tail. We may iterate over a fixed number of strips by applying the bound to the remaining diagram.

**Signs of large degree and large initial exponents.** We extend the positive path calculation to (4), still using absolute values. At $X=1^g$ the dual character costs $\dim\mathbf S_\gamma X$, polynomial in $v+1$. Insert $s_{\gamma'}h_{u_0}h_{u_1}$ into the marked pair after combining its two labels. Insert $e_w(Y\otimes Z)$ into group $011$ by vertical Pieri. Denote the resulting labels again by $\Omega$. These are exactly the kinds of labels in (12), with the same transverse multiplicities after insertion.

For the marked pair, the sum over its original label $\pi$ is
$$
       \sum_\pi [s_\omega]s_\pi s_{\gamma'}h_{u_0}h_{u_1}\ J_\pi(x).
$$
By successive Pieri this is bounded using $g$ vertical strips of lengths $\gamma_i$ and two horizontal strips, since $s_{\gamma'}$ is a constituent of $\prod_i e_{\gamma_i}$. The preceding estimate applies. For $011$ the final size is at most $|\beta|=o(M)$. The scalar sum of reverse strips of length $w$ divided by the final scalar is bounded by $(C_4|\beta|/L)^w$ by the one-box hook ratio and branching [D (13)](../diffuse-columns/Diffuse.md#6-two-scalar-calculations). This also holds at the infinite alphabet by the same hook calculation. In the absence of $Y$ only $w=0$ is allowed.

Consequently, for some $r_1>1$, the sum of all paths ending at $\Omega$, weighted by $r_1^u U_\rho(x)$ and including the dual dimension, is at most
$$
                             C_5 m_\Omega U_\Omega(x) .                         \tag{16}
$$
Use $r_1<r_0$ to absorb the polynomial dimension and degree choices. The bound holds for $x=x_\Omega$ and the nearby radii used in (13). The scalar shift $q^{-u_1}$ was omitted and costs at most a constant. The combinatorial paths here precede the tests on site count in the fixed part, so a failure of these tests can only decrease the majorant.

It follows that the absolute contributions for $u>\eta_1 M$ at any fixed $\eta_1>0$ are at most $\exp(-\Omega_0(M))\mathcal R$ by Lemma 2 and (11). The same holds when $D_\rho>(1-\delta)B$. In this case the derivative of $\log U_\rho$ at $x_\Omega$ is negative by at least a fixed multiple of $B$ from the mean of $F$. Use the negative displacement in the proof of (13), with (16) bounding the sum at the displaced radius. The factors $\exp(o(M))$ of Lemma 2 and (11) are harmless. This argument also bounds absolute sums of regular leading weights with these restrictions whenever they are used.


## 6. Where the unsigned mass lies

We use (7) for unsigned lists at the weaker thresholds $\delta/2,\epsilon/2$, and sum with their full multiplicities. Their total is $(1+o(1))\mathcal B$. Here and below take $\delta$ and then $\epsilon$ small enough for Lemma 2 at all three choices of thresholds. Indeed the terms added by the weaker first threshold are exponentially negligible by (13) and the margin in the mean of $F$. On the common first threshold apply Lemma 2 twice to the same conditional difference and subtract. All weights are nonnegative. By (14) an exponentially small fraction of $\mathcal R$ is also negligible relative to $\mathcal B$.

**Changing radii.** We can use the path estimates at $x_\Omega$ to localize a statistic at the individual $x_\ast$ of (7). To justify this, allocate the weights at fixed extra diagrams and fixed $\eta$ across the paths in proportion to their multiplicities in (11) at $X=1^g$. Concretely use the path counts divided by $\dim U$ when that dimension is positive. Sum over the fixed labels and fixed bases when applying the upper bound. Equation (11) costs only polynomial factors and the scalar $Q_\rho$ is the same on every path out of those diagrams. We may discard the portion with $|x_\ast-x_\Omega|\ge\eta_2/M$ for any fixed $\eta_2>0$ at cost $\exp(-\Omega_0(M))\mathcal R$. Indeed the infimum in each $G$ is then exponentially smaller than the upper bound obtained by evaluation at $x_\Omega$. Along the interval between these two points the second log derivative is at least a constant times $M^3$, from the long symmetric row in the fixed groups, as in Lemma 2. All radii are in a common compact subinterval after multiplication by $M$.

By the strict losses of Section 3, the following quantities therefore have the indicated limits outside a set of arbitrarily small relative mass. For every fixed tolerance the cost of violating them is exponentially small relative to $\mathcal R$.
$$
 \begin{array}{c|cc}
    & k/L_\ast & \zeta_i/L_\ast\ (1\le i\le g)\\ \hline
      e=0&+\infty&\log 2\\
      e=1&\log 2&+\infty .
 \end{array}                                                                  \tag{17}
$$
For an infinite limit a tolerance means a fixed finite lower bound.

**Height of the marked scalar diagram.** Put $\theta=\rho_{001}$ and let $\chi$ be its scalar shape, so $\chi=\theta'$ for $e=0$ and $\chi=\theta$ for $e=1$. There exists a fixed $\Delta>0$ such that
$$
                        \ell(\chi)\le(\log 2-\Delta)L_\ast                     \tag{18}
$$
apart from exponentially small mass. We prove this first at $L_\Omega$. In the marked pair take $\pi$ to be its output $\omega$ for $e=1$ and $\omega'$ for $e=0$. By transposing the two labels in the latter case, $\chi$ is always the ordinary label in (9) for $\pi$. At fixed $\Omega$, after summing the other path labels as in Section 4, the weights of $\chi$ are proportional to
$$
                           s_\chi[A]\,s_{\pi'/\chi'}[A].
$$
Set $R=\ell(\pi)$, $\bar\pi_i=(\pi_i-1)_+$. For $H=\ell(\chi)$ the sum of these weights with this height is bounded above by
$$
                          b_H\,J_{\bar\pi},\qquad
                        b_H=e_H[A]h_{R-H}[A].                                  \tag{19}
$$
Indeed take the ordinary letters before the odd ones in the tableaux of (9), and separate the first column, dropping the inequalities between it and the rest. The top $H$ entries in this column are ordinary and strictly increasing. The rest are odd and weakly increasing. Also $\sum b_H=J_{(1^R)}$.

If $R\gtrsim L_\Omega$, formula (10) gives
$$
 \frac{J_\pi}{J_{\bar\pi}J_{(1^R)}}\ \ge\
             q^{|\pi|}\prod_{i=1}^R
                \frac{1-q^{R-i+1}}{1-q^{R-i+\pi_i}}
                                     \ \ge\ \exp(-o(M)).                      \tag{20}
$$
The numerator on each box beyond the first column changes by a factor at least $q$. To bound the product use the ratio of the indices as a lower bound. Its log loss is at most $\sum_i\pi_i/(R-i+1)=O(\log M)$ by $\pi_i\le CM/i$.

Since $R\le CM$ and $L_\Omega\asymp M$, we have $1-q^R$ bounded strictly below one. The ratio
$$
                     \frac{b_{H+1}}{b_H}=
                \frac{q^H}{1-q^{H+1}}(1-q^{R-H})
$$
is bounded away from one on the low side for $H\ge(\log 2-3\Delta)L_\Omega$ if $\Delta>0$ is sufficiently small. Comparing with the term at this lower cutoff gives exponential loss above $(\log 2-2\Delta)L_\Omega$. When $R$ is below that cutoff the event is empty. Equations (19)–(20) prove the assertion at the paired radius. The marked group has just one copy before pairing, so the height test uses exactly the original $\chi$ on each path. The change of radii gives (18).

## 7. A transform for strips on a geometric alphabet

We need a signed sum that works also for long rows and columns. The next result is independent of plethysm. Put $q=e^{-1/L}$ with $L\to\infty$, and suppose for fixed $C_6,\Delta>0$ that
$$
                   |\chi|\le C_6 L,\qquad \ell(\chi)\le(\log2-\Delta)L.
$$
For $1\le i\le r$, the diagonal length of $\chi$, let
$$
                a_i=1-q^{\chi_i-i+1},\qquad b_i=q^{-(\chi'_i-i)}-1 .
$$
Define $V_j=s_{\chi/(1^j)}[A]/s_\chi[A]$ and $H_j=s_{\chi/(j)}[A]/s_\chi[A]$, where $A$ is infinite. Include $j=0$.

**Lemma 3.** Uniformly on these diagrams, for some fixed $r_2>1$,
$$
   \begin{aligned}
     \sum_j V_j z^j&=\prod_{i=1}^r\frac{1+a_i z}{1-b_i z}+o(1),\\
     \sum_j H_j z^j&=\prod_{i=1}^r\frac{1+b_i z}{1-a_i z}+o(1)
   \end{aligned}\qquad (|z|\le r_2).                                          \tag{21}
$$
The same holds with finite $A_F$ whenever $F/L\to\infty$. At $z=-1$ the two main terms are
$$
                          q^{|\chi|},\qquad
                     \prod_i\frac{1-b_i}{1+a_i},                              \tag{22}
$$
both bounded away from zero. For a fixed number of successive horizontal or vertical removals the corresponding generating function is the product of the main terms of (21) at the chosen arguments, up to $o(1)$ on a slightly smaller disc.

**Proof.** Write $s=\ell(\chi)$, $D_i=\chi_i+s-i$ and $p_k(X)=\prod_{j=0}^{k-1}(1-q^{-j}X)$. We first establish the exact identity of rational functions
$$
 \sum_{j=0}^s \frac{(-1)^j V_j y^j}{\prod_{l=0}^{j-1}(q^l+(1-q^l)y)}
                             =\prod_{i=1}^r\frac{1-a_i y}{1+b_i y}.             \tag{23}
$$
In the Jacobi–Trudi determinant for $s_\chi[A]$, multiply row $i$ by $\prod_{k=1}^{D_i}(1-q^k)$. The columns now evaluate $p_{s-1},\ldots,p_0$ at $X=q^{D_i}$. For the skew inner shape $(1^j)$ the first $j$ degrees increase by one. Expansion in this basis, or Cramer's rule with the columns reordered, therefore gives
$$
                 q^{|\chi|}\prod_{i=1}^s(1-X/q^{D_i})
                          =\sum_{j=0}^s(-1)^j V_j p_{s-j}(X).
$$
The leading coefficient agrees with that of $p_s$. Divide by $p_s$, put $X=q^{s-1}(1-1/y)$ and cancel. The resulting left side before cancelling common factors is
$$
                   \prod_{i=1}^s
                    \frac{1+(q^{\chi_i-i+1}-1)y}{1+(q^{1-i}-1)y}.
$$
Among the integers $i-1$ from $0$ to $s-1$, the ones missing from $\{i-1-\chi_i:i>r\}$ are exactly $\chi'_j-j$ for $1\le j\le r$. Indeed the two sets are disjoint by testing whether $(i,j)$ belongs to $\chi$, and the counts add up. This proves (23).

For bounded degrees the left side of (23) is triangular with diagonal tending to $(-1)^j$ and lower terms tending to zero. On the right $\sum(a_i+b_i)=O(1)$ by the total size, and the parameters are bounded. Thus coefficient comparison gives the first assertion of (21) in each fixed degree. For the second use the rational specialization $q\mapsto1/q$, $\chi\mapsto\chi'$ in (23). Power sums at $A(1/q)$ are $-q^l/(1-q^l)$, which is transposition followed by scaling by $-q$. Hence $H_j(\chi,q)=(-q)^j V_j(\chi',1/q)$. The resulting parameters for the second product differ from $b_i,a_i$ by $O(1/L)$ each. Since $r\le\sqrt{|\chi|}$ this costs $o(1)$ in fixed degrees.

Both $a_i,b_i$ are bounded away from one on the low side. Thus the two products have nonnegative coefficients and are bounded at some fixed real $r_3>1$. By (15), so are the two strip series on a slightly smaller disc. More explicitly, take $1<r_2<r_4<r_3$. A sufficiently large fixed index $J$ has coefficient less than $r_4^{-J}$ by the fixed-degree comparison and the bound at $r_3$. Log concavity from constant term one then bounds every coefficient past $J$ by $r_4^{-j}$. This gives uniform convergence in the sense of (21) by truncating. For finite alphabets the ratios in each fixed degree change by $1+o(1)$ by the content factors of the removed boxes, and the same log concavity applies.

At $-1$ the first product telescopes in the diagonal coordinates since $\sum_i(\chi_i-i+1+\chi'_i-i)=|\chi|$. The second is positive with log bounded below since $b_i$ stay below one with a margin. Finally removing a bounded number of boxes changes the two lists of parameters in total by $O(1/L)$ per box, padding by zeros if necessary. Iterate the fixed-degree assertions by Pieri, using the uniform geometric bound at every stage on every subshape. This proves the last statement.


## 8. Returning to exact multiplicities

Work at the original finite alphabets. By Section 5 it suffices to sum terms with $u\le\eta_1 M$ and $D_\rho\le(1-\delta)B$ for a sufficiently small fixed $\eta_1>0$ to be specified. Apply Lemma 2 at $\delta,\epsilon$ to each. For now sum only the leading weights (7), retaining signs. We bound their absolute sum as well to control the uniform relative errors. After expanding over fixed bases the tests and scalar weights are independent of the intermediate labels. Thus the sum over these labels gives the exact multiplicity of $\alpha,\beta,\tau$ in the product of all transverse characters and (4).

**The paths.** Use the equality [D (12)](../diffuse-columns/Diffuse.md#5-exact-regrouping), which we describe here at the present cutoffs. A receiving unsigned list has diagrams $\zeta,\theta,\psi$ at $100,001,011$ and empty count $k$. Use the empty diagram for a missing group. In reverse the original diagrams $\rho_X,\rho_Z,\rho_P$ at these groups have multiplicity factor
$$
       c^{\rho_X}_{\zeta\gamma}
          [s_\theta]s_{\rho_Z}s_{\gamma'} h_{u_0}h_{u_1}\,
                    {\bf1}_{\psi/\rho_P\ {\rm vertical\ of\ size}\ w},
                \qquad \ell(\rho_X)\le g.                                     \tag{24}
$$
The original empty count is $k+u_0+u_1+w$. All other groups agree. The original pure count increases by that same amount if $c=0$. Indeed tensoring by $s_\gamma(X^\vee)$ uses the adjoint rule. Every resulting label is polynomial because $\eta_1<\epsilon/2$ and the original last singleton row is at least $\epsilon M$. The other two products use ordinary multiplication on $Z$ and vertical Pieri on $Y\otimes Z$. They are taken before decomposing into the final labels. Thus (24) multiplies the full transverse multiplicity of the receiving list, without any use of $X=1^g$.

Every retained term gives only receiving lists passing the weak thresholds $\delta/2,\epsilon/2$. Conversely a receiving list at the strong thresholds $2\delta,2\epsilon$ admits all reverse paths of degree $u\le\eta_1 M$ with (24) positive. To see this, $k$ and every singleton row change by at most $u$. The change in $K$ and in $D_\rho$ is $O(uM)$, including the monomial and pure shifts. Each changed extra scalar has size $O(M)$, the fixed exterior shapes have height $O(M)$ by the initial cost, and the other changed fixed shapes have bounded height. All fit. Decrease $\eta_1$ accordingly.

**The real ratios.** Use the receiving $q=q_\ast$ and $L=L_\ast$. Up to a fixed factor, the ratio of (7) on a reverse path to its receiving value is bounded above by the real ratio of $q^r Q(q)$ there, including all monomial shifts. This follows by using the receiving minimizer in the original infimum and the uniform bounds of Lemma 2. For bounded $u$ the ratio is this real ratio times $1+o(1)$. Indeed changing one box affects the first two log derivatives in $x$ by $O(a)$ and $O(a^2)$. For the small groups, at most $O(M)$ hooks change by one. The differences of the first and second log derivatives on an adjacent hook pair of lengths $O(M)$ are $O(1)$ and $O(M)$, by differentiating $h/(\exp(hx)-1)$ and its $x$ derivative in $h$. The deleted hook, initial power and content factor satisfy the bounds. For fixed groups use the consecutive ratios and bounded-row formula as in [D, Section 6](../diffuse-columns/Diffuse.md#6-two-scalar-calculations). Thus the two minimizers differ by $O(a/M^3)$ and the loss in the log is $O(a^2/M^3)=o(1)$. The variance ratio tends to one by the third derivative bound $O(M^4)$. The same holds for the other prefactors in (7), by continuity with fixed margins and $a^2/M^3=o(1)$.

We give a uniform bound on the sum of these real ratios including (24). First, a crude bound on any weak list is $C_7^{u+1}$ at total degree $u$. For deletion of a single box from a scalar shape $\sigma$ of size $v_0\le CM$ use
$$
          \frac{s_{\sigma^-}[A_F]}{s_\sigma[A_F]}
                 \le C_8\frac{v_0}{L}\frac{f^{\sigma^-}}{f^\sigma},             \tag{25}
$$
where $f^\sigma$ counts standard tableaux. This follows from the hook-content formula. The initial power costs at most $\exp(v_0/L)$, the content at most two, and the ratios of shortened hooks are bounded by the ordinary hook ratios. Each ordered deletion summed over choices costs a constant by branching. Bound the Schur factors on $Z$ by ordered powers and use transposition when needed. On $X$ and the empty group each addition costs at most a constant by the lower cuts. There are boundedly many choices per addition and we may again use ordered powers. This proves the crude bound. On $011$ the bound for $w$ deletions is $(C_8|\beta|/L)^w$.

**A bound near the limits (17).** We say that a list is typical for this estimate if (18) holds and the limits in (17) hold to a sufficiently small fixed tolerance, with a sufficiently large fixed lower bound in the infinite cases. Consider the $X$ additions in (24). An exact change by a box in row $i$ has the factor
$$
         \frac{q^{p_i}(1-q^{F+\operatorname{ct}})}{1-q^{H_i+1}}
                \prod_{j\ne i}\frac{1-q^{|H_i+1-H_j|}}{1-q^{|H_i-H_j|}},
                  \qquad H_i=\zeta_i+g-i,                                     \tag{26}
$$
where $F=m-1$, $\operatorname{ct}$ is the new scalar content, and $p_i=\zeta_i$ for $e=0$, $i-1$ for $e=1$. Update the row lengths at each step. The first fraction is bounded by $1+\eta_3$ for arbitrarily small fixed $\eta_3>0$ by choosing the tolerance in (17) sufficiently small. Indeed at the limiting counts it tends to one, and the bound with the numerator content factor omitted decreases as the row grows. For each legal addition the remaining product divided by the ordinary Weyl dimension ratio is $\exp(O_g(1/L))$. This follows from the log derivative of $(1-e^{-t})/t$ on $t\ge0$ and is uniform even at adjacent shifted lengths. Thus at fixed $\gamma$ the total ratio on $X$ in (24) is at most
$$
               (1+2\eta_3)^v\,s_\gamma(1^g).                                  \tag{27}
$$
Indeed the dimension ratios telescope on any one path to each $\rho_X$, and summing with $c^{\rho_X}_{\zeta\gamma}$ gives the dimension identity. For bounded $v$ along the limits (17), this sum is $s_\gamma(1^g)(1+o(1))$.

The corresponding empty ratios are
$$
                  \frac{1-q^{m+k}}{1-q^{k+1}},\qquad
                  \frac{q^k-q^m}{1-q^{k+1}}
$$
for $e=0,1$, respectively. They are bounded by $1+\eta_3$ on increasing $k$, and tend to one for bounded additions along (17). The pure and Laurent shifts cost at most $e^{2u/L}$.

The scalar removal ratios for $001$ now sum by Lemma 3. Indeed after (27) use
$$
       \sum_{\gamma\vdash v} s_\gamma(1^g)s_{\gamma'}(Z)
                            =[z^v]\prod_{z'\in Z}(1+zz')^g .                   \tag{28}
$$
Thus we have $g$ vertical and two horizontal strips on $\theta$, interchanged on the scalar shape $\chi$ when $e=0$. The terms on $011$ tend to zero in total for $w>0$ by (25). Choose $\eta_3$ so that $1+2\eta_3<r_2$, allowing slack for $e^{2/L}$ and a further fixed factor $r_5>1$ per box. The sum of absolute ratios including (24) weighted by $r_5^u$ is bounded by a fixed constant on every typical list, also for any subset of reverse paths. The same is true for the ratios of (7). This proves the required absolute bound at unbounded degrees.


## 9. The positive product

Choose the typical tolerances of Section 8. The exceptional weak lists have total weight at most $\exp(-\kappa M)\mathcal R$ for some $\kappa>0$ by Section 6. Now choose $\eta_1$ small enough for the cutoff implications of Section 8 and for
$$
                          \eta_1\log(2+C_7)<\kappa/2.
$$
The crude bound after (25) then makes all paths back from these exceptional lists negligible relative to $\mathcal B$ by (14). The estimates of Section 5 discard $u>\eta_1 M$ with a possibly smaller but still fixed exponential margin. On typical weak lists the absolute bound of Section 8 applies, so the total absolute leading mass is $O(\mathcal B)$. This justifies summing the uniform relative errors of Lemma 2. Also the weak lists missing the strong thresholds contribute $o(\mathcal B)$ because their unsigned mass is $o(\mathcal B)$ and the same absolute bound applies. We are left with typical strong lists with all reverse terms of degree at most $\eta_1 M$.

For these lists set
$$
             (v_0,h_0)=
                  \begin{cases}(2,g),& e=0,\\(g,2),& e=1.\end{cases}
$$
Let $a_i,b_i$ be as in Section 7 for their $\chi,q_\ast$. The multiplier of the unsigned weight is, up to an error tending to zero in the weighted average,
$$
             \boxed{\quad
                  q_\ast^{v_0|\chi|}
                          \left(\prod_i\frac{1-b_i}{1+a_i}\right)^{h_0}.
                   \quad}                                                     \tag{29}
$$
To see this first truncate to bounded degree. For $w>0$ the contribution tends to zero. Along any sequence realizing (17), the other real ratios from $X$, the empty group and the monomial shifts give $s_\gamma(1^g)$ after summing the $X$ additions, by (26)–(27). The same holds at the level of (7). Equation (28) then gives precisely the successive strip operations on the scalar shape with sign $-1$ per box. Apply Lemma 3 and then remove the degree truncation using the uniform tail of Section 8. This gives (29) along these sequences. To justify the average, the tolerances in (17) can shrink sufficiently slowly to zero on a set of relative mass tending to one by Section 6. On the remaining typical lists the ratios are uniformly bounded with the original fixed tolerance.

The product in (29) is uniformly bounded above and strictly away from zero by (18) and (22). We have proved that the actual step difference is equivalent to the sum of (7) times (29) over typical strong unsigned lists with their transverse multiplicities. This sum is comparable to $\mathcal B>0$. Since the argument holds on arbitrary sequences of steps, every step is positive eventually. Summing proves Theorem 1.

When both dimensions of $\chi$ are $o(M)$, the product in parentheses in (29) is $\exp(-|\chi|/L_\ast+o(1))$ by expansion of the logarithm. In that case (29) recovers the exponential in [D (20)](../diffuse-columns/Diffuse.md#7-summing-the-signs) at the limits (17). For a single row of length $l$ the product in parentheses is $1/(2-q_\ast^l)$. For a column of height $l$ it is $(2-q_\ast^{1-l})/(2-q_\ast)$. This last expression exhibits the importance of the height cutoff.

## 10. Checks and scope

The [projection check](projection.txt) computes the extra-group characters directly on one to four $X$ letters and two $Z$ letters, retaining varying site counts and signed degrees. Straightening the labels and applying (11) gives the same results as combining the pairs first. The [first column check](paired.txt) compares (9), (10) and (19)–(20) with sums of skew determinants.

The [chain check](chains.txt) tests the injection for (15) including mixtures of horizontal and vertical steps. The [strip check](strips.txt) compares (23) with direct Pieri enumeration coefficient by coefficient after clearing denominators. These checks use exact arithmetic.

The [hook calculation](hooks.txt) uses (21) with $g=4$ and all the strip arguments equal to $-1$. It retains all strip sizes and fixes the other limiting factors of Section 9 at one. The output compares this local calculation with (29) and with the exponential obtained when both dimensions are small. For $q=1024/1025$ and $e=0$, a row of length 1025 gives approximately $0.01894$, compared with $0.01905$ from (29) and $0.00247$ from the exponential. A column of height 513 gives approximately $0.00519$, compared with $0.00560$ and $0.04957$ respectively.

There can be finite sign changes. For $e=0$, $q=32/33$ and a column of height 17 the local signed sum is strictly between $-0.0048804$ and $-0.0048803$ by rational evaluation. This example concerns the local strip polynomial. It is neither a negative plethysm difference nor an exception to eventual positivity. The [review](REVIEW.md) gives the reproduction details and limitations.

The proof requires at least one intermediate letter for the pairs, a fixed number of large columns, and distance from the odd cuts on a scale larger than $M$. The positive margin of the product in (29) depends on the fixed bound for $t/M$. Removing these hypotheses remains open here.
