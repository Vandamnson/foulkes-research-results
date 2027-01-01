# An excess occupation alternative for the ordinary comparison

Research draft, 1 January 2027. All multiplicities are in characteristic zero. Independent review and formal verification are pending.

## 1. Statement

Let $b=a+g>a$, $\Lambda\vdash ab$ padded to $a$ parts. Write
$$
          S=[s_\Lambda]h_a[h_b],\qquad T=[s_\Lambda]h_b[h_a].
$$
Suppose $a\to\infty$ and
$$
 g=a^{o(1)},\qquad \sum_{i\le a}|\Lambda_i-a|\le a^{1+o(1)},\qquad
                    \#\{i\le a:\Lambda_i=c\}\ge a^{1-o(1)}.           \tag{1}
$$
Let $\omega,\nu$ be the decreasing lists of strictly positive deficits below $c$ and excesses above $c$ respectively. Then $1+|c-a|\le a^{o(1)}$. Assume the following cuts, taking absent parts to be zero.
$$
 \begin{split}
 500\le h\le a^{o(1)},\quad \omega_h\ge .6a,\qquad&
                        \omega_h-\omega_{h+1}\ge a^{1-o(1)},\\
 1\le j\le a^{.003},\quad \nu_j\ge a^{.998},\qquad&
                        \nu_j-\nu_{j+1}\ge a^{.997}.
 \end{split}                                                         \tag{2}
$$
Use the [harmonic notation with ordered sites](../ordered-site-interpolation/Proof.md#1-the-comparison). The [determinant twist](../harmonic-restoration/Proof.md#6-what-remains-for-the-ordinary-comparison) gives
$$
         S=H_a^\epsilon(\omega,\nu;c-b),\qquad
         T=H_b^\epsilon(\alpha,\beta;c-a),\qquad
      \alpha=(c^g,\omega),\quad \beta=\nu,\quad \epsilon=(-1)^c.
$$
The two alphabets in the source are $X_1,\ldots,X_h,Z$ and $Y_1,\ldots,Y_{j-1},y,W$, with $y=Y_j$, where $Z,W$ comprise the remaining rows. Call $K_p$ the sum of both degrees at site $p$ and $t_p$ its $y$ exponent. Use the orthonormal monomials for the factorial inner product.

**Theorem.** Let $S>0$. Suppose there is a space $F$ counted by $H_{a;s}^\epsilon(\omega,\nu;c-b)$ with $0\le s\le a^{.47}$ and
$$
 \dim F\ge e^{-a^{.515}}S .
$$
Suppose on every unit vector in $F$ the squared norm in the union of the following two events is at most $a^{-100}$.
$$
             \max_p K_p>a^{.54},\qquad
                    \#\{p:t_p>a^{.437}\}>a^{.17}.                    \tag{3}
$$
Then eventually
$$
                             T\ge e^{a^{.52}} S.                      \tag{4}
$$

**Alternative on the original source.** Under (1) and (2), if $S>T$, there is a harmonic highest space of dimension at least $S/4$ with the original row types and signed degrees, the required character outside at most $a^{.47}$ ordered sites, and with the following two properties on every unit vector.
* The squared norm where $\max_p K_p>a^{.54}$ is at most $a^{-110}$.
* The squared norm where more than $a^{.17}$ sites have $t_p>a^{.437}$ is at least $a^{-101}$.

Indeed [the site occupation bound](../site-occupation-bounds/Proof.md#1-a-small-number-of-ordered-sites) applies with $\xi=.535,\ \eta=.005,\ C=110$, by the rank slack from (1). It gives the first condition on a space of dimension at least $S/2$ with $\lceil a^{.465}\rceil$ ordered sites. Compress the projection of the second event to that space. If the spectral subspace at most $a^{-101}$ had dimension at least $S/4$, the theorem would apply there. The complementary subspace gives the alternative.

This reduces the remaining question for the shapes in (1)–(2) to concentrated occupations on a space with some ordered sites. In particular the alternative does not assert concentration in the fully symmetric source. The unrestricted conjecture remains open here.

## 2. Changes of the leading letters

Add deficit letters $z_1,\ldots,z_g$, and set $A=(z_1,\ldots,z_g,X_1,\ldots,X_h)$. Put
$$
             r=a^{-.44},\qquad P=a^{-.45},\qquad
                   D=r\nu_j\ge a^{.558}.
$$
For disjoint subalphabets $U,V$ on one side let $M_{U,V}$ be the sum of squared row operators moving a letter from $V$ to $U$. Let $M_U$ sum the squares of all off-diagonal transfers internal to $U$. The square of an operator $E$ means $E^*E$.

Apply the following constructions successively.
1. [The three-power isometry](LongChannel.md) lowers the selected excess letter in expectation. Use [the extension for exceptional occupations](SparseY.md) for all exponents above its cutoff.
2. [The deficit isometry and the additional letters](XChannelSharp.md) reduce the old leading deficit degrees in expectation. The signed degree at each site has now increased by $g$ in total.
3. [The label construction](Labels.md) gives orthogonal copies indexed by sets of distinct labels. Eligibility there depends only on the total leading deficit degree. This last step accounts for the multiplicity gain.

For clarity, project the source first onto $t_p,\sum_i x_{ip}\le a^{.54}$ at every site and the complement of the second event in (3), where $x_{ip}$ are the old leading deficit exponents. This discards squared norm at most $a^{-100}$, retaining dimension, and depends only on $X,y$. The additional use of a bound on $K_p$ inside norm estimates is justified by the same tail bound and polynomial operator norms. No projection depending on $Z,W$ is needed.

The resulting space $G$ has dimension at least $\exp(a^{.525})\dim F$, identical permutation conditions and signed degree $c-a$. Total degrees are at most $a^{1+o(1)}$. The low highest types remain $\omega_{>h},\nu_{>j}$, all low-low contractions vanish, the first $j-1$ excess letters remain highest of their old weights and all raises from $W$ into those earlier letters vanish. On every unit vector the following windows on the letter weights hold except for squared norm $o(1)$.
$$
 \begin{split}
 .4aP\le\omega_i-w(X_i)&\le 2aP,\qquad
                        w(z_i)=a-D/g+o(D/g),\\
                         w(y)&=\nu_j-D+o(D/g).
 \end{split}                                                         \tag{5}
$$
The quadratic forms on those unit vectors satisfy
$$
 \begin{split}
    M_A&\le a^{1.098+o(1)},\qquad M_{A,Z}\le a^{1.54+o(1)},\\
    M_{\{y\},W}&\le a^{1.54+o(1)},\qquad
                  M_{Y_{<j},\{y\}}\le a^{.557+o(1)} .
 \end{split}                                                         \tag{6}
$$
These bounds are on the space before projecting to (5). The labels have increased each weight by at most $O(a^{.534})$, which is negligible at both scales in (5).

## 3. Projection with a power margin

Use the commuting decompositions and [row estimates of the occupation test](../diffuse-channel/Proof.md#3-fitting-the-upper-boundaries-exactly). Take the thresholds $a^{1.099},a^{1.541},a^{1.541},.2D$ respectively for (6), using the full sum $M_{Y_{<j},\{y\}\cup W}$ at the last cut. This full sum has the last expectation in (6) because raises from $W$ into earlier letters vanish. The thresholds and (5) hold jointly except for squared norm $o(1)$ by Markov's inequality.

On the leading deficit alphabet the type differs from its sorted weights in Euclidean norm by at most $a^{.5495}=o(aP)$. The gap to the first low part is at least $a^{1-o(1)}$ by (2), so the number of cells crossing into the leading alphabet is at most $a^{.541+o(1)}$. Pairing the weights with $(c^g,\omega_{\le h})$ and sorting, each leading part of the full deficit type is at least $.2aP$ below the corresponding part of $\alpha$. The tail lies inside $\omega_{>h}$ by interlacing.

For the subgroup on $y,W$, the gap $w(y)-\nu_{j+1}$ is at least $.5a^{.997}$ eventually. Hence the intermediate first part exceeds $w(y)$ by at most $2a^{.544}$, leaving at least $.6D$ room at row $j$. This gap to the preceding rows forces zero further crossing at the last threshold when $j>1$. The full excess type is inside $\beta$ with at least $.6D$ room at row $j$.

As in [the site projection argument](../diffuse-channel/Proof.md#4-projecting-to-site-types-then-removing-sites), retain whole rational site types with a good witness, preserving the low equations and at least half the rank. Fix both total degrees with polynomial cost. In applying [the arbitrary-loss bound](../harmonic-restoration/Cross.md#6-a-version-without-a-bound-on-the-total-loss), use the character on the last $a-s$ sites only. The argument there uses the chosen site conditions only for counting the multiplicity in the final harmonic site representation. It works without change for this subgroup, since all the contractions commute with the site action. The log cost there is at most
$$
  O\left((1+h+g+j)\sqrt{M+1}\log(M+2)
       +(1+h+g+j)^2\log(M+2)\right)\le a^{.503+o(1)}
$$
for total degree $M\le a^{1+o(1)}$, by counting the chains of partitions and the high coordinates in that proof. The first term counts also the possible site types. Thus for some $\rho\subseteq\alpha,\ \tau\subseteq\beta$,
$$
 \begin{split}
       H_{a;s}^\epsilon(\rho,\tau;c-a)&\ge e^{-a^{.51}}\dim G,\\
       \alpha_i-\rho_i&\ge .2aP\quad(i\le h+g),\qquad
                              \beta_j-\tau_j\ge .6D .
 \end{split}                                                         \tag{7}
$$
Indeed site types lie inside both full row types by dual Pieri, so the upper bounds pass to them. The two skew shapes $\alpha/\rho,\beta/\tau$ each have column heights at most $2(h+g+j)$, by the low height estimate and the number of leading letters. The slack in (1) suffices for the rank requirements, since the high alphabet added only $g$ rows.

## 4. Returning to ordinary multiplicities

If $s>0$, apply [ordered-site interpolation](../ordered-site-interpolation/Proof.md#1-the-comparison) to (7) with $\kappa=.47$, $\eta=.003$, $H=500$. The required margin $a^{.488}$ is available by (7). This costs at most $a^{.482}$ in the logarithm. Each diagram increases in size by $2s\lceil a^{.003}\rceil$, both stay inside their boundaries, and the sum of maximum column heights in the differences increases by at most $j+1$. The last assertion follows from the unchanged positive tail, positive containment of the old shape by Pieri, and the one-strip negative tail bound. If $s=0$ no operation is needed.

The resulting pair satisfies the hypotheses of [the smaller restoration estimate](Restoration.md#1-hypotheses). Indeed the combined heights are at most $a^{.005}$, the rank slack is still at least $a^{1-o(1)}$, and the excess size difference remains at least $.5D$. The deficit size difference differs from it by $g(c-a)$, of absolute value at most $a^{o(1)}$. Hence both exceed $a^{.55}$ eventually. Applying the estimate gives
$$
               T\ge \exp(a^{.525}-a^{.515}-2a^{.51}-a^{.482})S
                     \ge \exp(a^{.52}) S.
$$
This proves (4). $\square$
