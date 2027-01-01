# Two modes on the sites of large excess occupation

Use the notation and hypotheses (1), (2) of [the occupation alternative](../sparse-excess-channel/Proof.md#1-statement), with $g=1$. Write $T_y=a^{.437}, B=a^{.525}, m=a^{.43}$. Suppose the source highest harmonic space, with the required permutation character outside at most $a^{.49}$ ordered sites, contains a space $F$ of dimension at least $e^{-a^{.515}}S$ on whose unit vectors the squared norm in the following union is at most $a^{-100}$. The two events are
$$
       \max_l K_l>B,\qquad \#\{l:t_l>T_y\}>m .                       \tag{1}
$$
Here $K_l$ counts both degrees and $t_l$ is the degree in $y=Y_j$. We claim that eventually $T\ge e^{a^{.52}}S$. As in the alternative there, the occupation lemma with $\xi=.52,\eta=.005,C=110$ and a spectral split at $a^{-101}$ therefore leave only the case of more than $m$ heavy sites on a space of dimension at least $S/4$.

Set $r=a^{-.44},P=a^{-.45},D=r\nu_j\ge a^{.558}$. As before project first just to $x_l,t_l\le B$ everywhere and the complement of the second event of (1). Here $x_l$ counts all old high letters $X$. This retains dimension, preserves all equations on untouched letters, and permits using the old vanishing equations in norm estimates up to negligible errors. We may also use $K_l\le B$ **in estimates only**, adding back the omitted tail with polynomial operator bounds. Use the normalized monomial basis for the factorial norm.

## 1. A second isometry

Let $z$ be the single new deficit variable and set
$$
 u=\sqrt r,\quad v=\sqrt{1+r},\qquad
 C=v\partial_y-u z,\qquad Q=v\partial_z-u y,\qquad
 \Omega=v^{-1}\sum_{k\ge0}(u/v)^k|k,k\rangle ,
$$
in the order $y,z$. The series and all polynomial ladder operations on it converge in norm by the geometric factor.

The unit vector $\Omega$ is killed by $C,Q$. Their commutators are
$[C,C^*]=[Q,Q^*]=1,\ [C,Q]=[C,Q^*]=0$. Thus the vectors
$(C^*)^t(Q^*)^k\Omega/\sqrt{t!k!}$, denoted $[t,k]$, are orthonormal by moving annihilators to the right. In particular
$$
             V_1|t\rangle=[t,1]
$$
is an isometry adding one to the signed degree. Indeed each term has $z$-degree minus $y$-degree $1-t$. Since
$\partial_y=vC+uQ^*,\ z=uC+vQ^*$,
$$
 \begin{split}
   V_1^*\partial_y V_1&=v\partial_y,\qquad
                V_1^* z V_1=u\partial_y,\\
   V_1^* \partial_z\partial_y V_1|t\rangle
                            &=uv(t+2)|t\rangle .                      \tag{2}
 \end{split}
$$
The last identity follows by taking the inner product of $z V_1|t\rangle$ with $\partial_y V_1|t\rangle$. The mean occupations are $t+r(t+2), 1+r(t+2)$. The squared derivative lost on compressing $\partial_y$ is $2r$, and that for multiplication by $y$ is $r$.

We truncate to $z$-degree at most $\lfloor a^{.10}\rfloor$ and normalize each output on the range $0\le t\le B+2$, retaining orthogonality by signed degree. Indeed
$$
 [t,0]=v^{-t-1}\sum_{k\ge0}\binom{t+k}k^{1/2}(u/v)^k|t+k,k\rangle
$$
by applying $C^*$ successively. For $k\ge a^{.10}/2$ the squared coefficient is bounded by
$(e r(1+t/k))^k\le (O(a^{-.015}))^k$.

Applying $Q^*$, then any fixed number of ladder operations, costs only polynomial factors in $a+k$. Consequently truncation and normalization cause errors smaller than every inverse power of $a$ in all local estimates. Continue arbitrarily by using $z^1$ above $B+2$. All maps used henceforth have finite output on polynomials.

## 2. The combined map

Write $U_0$ for the entire one-site map of [the deficit construction](../sparse-excess-channel/XChannelSharp.md), §§1–3, including the primary [three-power isometry](../sparse-excess-channel/LongChannel.md) with cutoff $\lceil2T_y\rceil+3$. This cutoff is allowed since $rT_y=o(1)$. Let $U_1=V_1$ with no thinning on $X$. Take a real angle $\theta(t)$ equal to zero through $T_y+2$, equal to $\pi/2$ from $2T_y$, and linear between. Apply at each site the isometry
$$
      U|x,t\rangle=\cos\theta(t)\, U_0|x,t\rangle\otimes|0\rangle+
                 \sin\theta(t)\, U_1|x,t\rangle\otimes|1\rangle ,
$$
where $x$ now denotes the list of old high deficit exponents at this site. Both outputs add one to the signed degree. In each record the product of the maps has disjoint monomial supports on distinct inputs, by the decoding in XChannelSharp and the signed-degree property of $V_1$. Keep all records initially. There are at most $m$ ones in any nonzero record, hence at most $\exp(a^{.44})$ records. In each record include the marked sites carrying a one in the ordered set. The character on the other previously unordered sites is unchanged.

The $X$-weight losses have means $P\omega_i+O(PmB)+o(1)$ and variance at most $a^{.64+o(1)}$ conditional on each monomial and record, by XChannelSharp (4). The new error $PmB\le a^{.505}$ is negligible. At the first step of $U_0$ or in $U_1$ the expected total $y$ change is

$$
                    -D+O(ar^2+rm(B+2))=-D+O(a^{.515}) .
$$
The new $z$-degree is $a$ plus the $y$ change at this stage. The variance of the sum is $O(a+ma^{.20})$ by the local ranges. The thinning in $U_0$ adds a further expected total at most $a^{.55+o(1)}$ to either letter. Condition first on the input monomial and the record. Chebyshev and Markov apply by independence. Averaging the bounds gives the following windows before labels.
$$
 .4aP\le\omega_i-w(X_i)\le2aP,\qquad
        w(z)=a-D+o(D),\qquad w(y)=\nu_j-D+o(D),                       \tag{3}
$$
except for squared norm $o(1)$, with slack in the first bounds.

## 3. Compressed operators

We give details because the heavy orders are too numerous for a direct bound on the error of the first $z$ multiplier alone. We use the one-site compression identity of [the compression estimate](../diffuse-channel/Operators.md#1-compression-and-a-useful-norm-identity) on the joint map **including the records**. All displayed multipliers on ladder operators below refer to individual normalized transitions on the old basis. There is no physical projection onto an individual record until after the estimates.

Write $a_i=\partial_{X_i}$, $T_0=a^{.001}$. Up to subpower factors in errors, the local compressions are
$$
\begin{split}
 U^*a_i U&=(1+O(P))a_i,\\
 U^*a_i^*a_l U&=(1-P+O(P/T_0)+O(P)\mathbf1_{t>T_y})a_i^*a_l
                                                     \quad(i\ne l),\\
 U^*\partial_y U&=(\gamma+O(r)\mathbf1_{t>T_y})\partial_y,\\
 U^*zU&=\sqrt r\,(1+O(PT_0+T_y^{-2}))\partial_y,\\
 U^*z a_iU&=\sqrt r\,(1+O(PT_0+T_y^{-2}))a_i\partial_y.              \tag{4}
\end{split}
$$

Indeed $U_0$ has exactly the stated main terms by XChannelSharp (7), including the scalar $\gamma$ of LongChannel. For $U_1$ use (2) and the identity on $X$. When $t$ decreases by one the two record multipliers are $\cos\theta(t)\cos\theta(t-1)$ and $\sin\theta(t)\sin\theta(t-1)$. Their sum is $1+O(T_y^{-2})$, exactly one at $t\le T_y$, and $v-\gamma=O(r)$. For unchanged $t$ the two multipliers are the squared amplitudes. The negligible truncation errors are absorbed in the marked terms.

For later use, $U^*a_i\partial_y U$ equals $(\gamma+O(P+r))a_i\partial_y$. For $U_0$ the thinning compresses the joint operation as its single $a_i$ multiplier times $\partial_y$. The unit-branch phases compress the shifted derivative exactly after averaging the two equal probabilities, and the $X$ factors agree on that phase pair. Then apply the primary compression. For $U_1$ it follows from (2). Also $U^*\partial_z\partial_y U$ is diagonal of modulus at most
$$
                              O(\sqrt r(t+2)).                        \tag{5}
$$
For $U_0$, adjacent final $z$ degrees are possible only on the $0,1$ pair of primary degrees in the unchanged and Poisson branches. Neither changes the primary $y$ further. Thus the extra derivative in $y$ passes through those branches as it stands, and the multiplier of $z$ or $\partial_z$ from (7) of XChannelSharp is bounded and independent of $y$. The primary compression is bounded by LongChannel (1) and the estimate following (2) there. For $U_1$ use (2).

## 4. Error estimates

Write $A=(z,X)$. We claim
$$
 \begin{split}
   M_A&\le a^{1.098+o(1)},\qquad M_{A,Z}\le a^{1.54+o(1)},\\

   M_{\{y\},W}&\le a^{1.54+o(1)},\qquad
          M_{Y_{<j},\{y\}}\le a^{1.042+o(1)},\\
   \mathcal L&\le a^{1.60}
 \end{split}                                                         \tag{6}
$$
in expectation, with $\mathcal L$ the sum of squares of all contractions.

For the internal $X$ roots and the earlier negative raises in (4), the terms supported on $t>T_y$ have norm on each root at most
$$
                a^{o(1)} Pm(B+1),\qquad O(rm(B+1))
$$
respectively. Indeed on the good inputs each matrix element is bounded by the local multiplier times $B+1$. Each column has at most $m$ nonzero entries. For $X$ roots the high set remains unchanged in the output. For an earlier raise, the zero interval of $\theta$ through $T_y+2$ ensures both ends of any altered transition have $t>T_y$. Thus every relevant row also has at most $m$ entries. Apply the row-column norm bound. Summing the squares over $j-1$ earlier raises costs at most $a^{.003+2(.43+.525-.44)+o(1)}=a^{1.033+o(1)}$.

For the remaining compressed errors use the derivative-column and operator-row estimate of [the compression estimate](../diffuse-channel/Operators.md#1-compression-and-a-useful-norm-identity), costing at most $a^{1+o(1)}$ times the multiplier in norm, also for the low indices summed in squares. The $P/T_0$ term on $X$ thus contributes $a^{1.098+o(1)}$ in squares. The main old roots use the highest equations and commutation. The $z$-raises from either $X$ or $Z$ have zero main term by the old contractions, and the last two multipliers of (4) give negligible errors at this scale.

The raises to $X,y$ from their low letters have compressed squared costs at most $a^{2+o(1)}(P+r)^2$.

For the one-site terms discarded on compression, the internal $X$ estimate of XChannelSharp §6 is unchanged since occupations never increase and the multiplier is $1-O(P)$. For $z$-raises from $X$, at an unmarked site the expected new degree is $O(a^{o(1)}(1+PB))$, and at a marked site it is $1+r(t+2)$ up to truncation. Thus the total discarded cost is at most $a^{1+o(1)}(1+rB)$. The reverse roots follow by commutation. For any low-to-high raises the crude one-site bound $a^{o(1)}B$ times total low degree suffices.

On $t\le T_y$ the discarded earlier-raise cost is unchanged from XChannelSharp §6. Above $T_y$ the local squared derivative loss is $O(a^{o(1)}(1+rt))$. Indeed the expected $y$-degree is at most $t+O(a^{o(1)}(1+rt))$ by the two maps, and the compressed squared norm is $t(1+O(r))$. Both forms are diagonal. Sum after multiplying by the earlier occupations plus $j$, giving cost at most
$$
                       a^{o(1)}m(1+rB)(B+j)\le a^{1.04+o(1)}.
$$
These one-site estimates include all effects of the two-state records.

For $\mathcal L$, contractions on untouched letters are still zero. The compressed terms involving $X$ or $y$ and no $z$ have zero main term and residual squared cost at most $a^{2+o(1)}(P+r)^2 j$, by (4), the joint multiplier below it and the derivative-column bound. For $z$ paired with an earlier or low negative letter, (4) gives a squared cost at most $a^{2+o(1)}rj$, without needing a zero main term. For $z,y$, summing (5) costs $a^{2+o(1)}r$ in squares.

All local squared costs of contractions involving a changed letter sum to at most $a^{1+o(1)}B$, since every changed letter is locally capped by $O(B)$ on the output and the other degrees sum to $a^{1+o(1)}$. This proves (6).

## 5. Labels

Apply [the label construction](../sparse-excess-channel/Labels.md) in each record, using only the unordered sites, where the first map was $U_0$. For common site conditions one can first permute all ordered sites to the front and pad their count to a fixed value $\le 2a^{.49}$ in all records. All norm estimates still refer to the direct sum. In particular the unrestricted $z$ residues at previously marked sites do not matter. The label sets give a dimension factor at least $\exp(a^{.525})$, preserving (3) and (6).

For the last line of (6), here are the details in addition to Labels. The placement isometry has commutator squared cost at most $a^{1.525+o(1)}$ for contractions using $A$, because the loss of one leading letter changes the placement vector by $O(\sqrt{s_1/a})$ for $s_1=\lfloor a^{.525}\rfloor$. Factor through the derivative column and the annihilation row as in the proof there, one leading index at a time and summing over the opposite indices. Other contractions commute. After placement, compare sums on unlabelled sites with the preceding full sums by subtracting all labelled terms. For contractions with a leading letter, both before and after shifts, Cauchy–Schwarz bounds the sum of squared labelled terms by
$$
          O(s_1 a^{.009})\left(2s_1 M/a+O(s_1 a^{.009})\right)
                  \le a^{1.068+o(1)}
$$
with $M\le a^{1+o(1)}$ the total degree bound. Here leading occupations are $O(a^{.009})$ on labelled sites and the expected opposite degree uses the uniform marginal bound. For contractions from $Z$ and $y$ the $y$-derivative compresses exactly at fixed placement, and its discarded cost uses the $O(a^{.009})$ shift times total low degree.

Other low contractions are unaffected. Separation of placements and labels after a contraction uses only the possible loss of a single positive letter, already covered by the separation in Labels. Thus the direct-sum bound follows, with slack from $a^{1.563+o(1)}$ in §4. All low highest conditions, low-low contractions, earlier highest conditions and $W$-to-earlier raises stay exact.

## 6. Excesses over the boundary

Use the nested commuting projections of [the occupation alternative, §3](../sparse-excess-channel/Proof.md#3-projection-with-a-power-margin), taking thresholds $a^{1.099},a^{1.541},a^{1.541}$ for the first three operators, and now $a^{1.044}$ for the full earlier cut $M_{Y_{<j},\{y\}\cup W}$. The latter has the same expectation as the cut just to $y$. Include $\mathcal L\le a^{1.61}$, which commutes by the contraction Casimir. Together with (3) these hold on a part of squared norm $1-o(1)$.

Let $A',B'$ be the full row types on a good component. The same deficit argument gives
$$
 A'_i\le\alpha_i-.2aP\quad(i\le h+1),\qquad
 A'_{>h+1}\subseteq\omega_{>h},\qquad
 A'_{h+1}-A'_{h+2}\ge a^{1-o(1)}.
$$
Indeed the last gap follows from the two-sided leading estimates and the old gap after $h$. For the excess side, the type $\gamma'$ on $y,W$ has first part at most $\nu_j-.6D$ and tail inside $\nu_{>j}$. Thus at the last cut at most
$$
               a^{1.044}/(.6D)\le a^{.487}
$$
boxes enter the first $j-1$ rows (none when $j=1$). In particular $B'_j\le\nu_j-.6D$ and the total positive overshoot of $B'$ above $\beta$ occurs only before row $j$ and does not exceed $a^{.487}$.

Every rational site type $(\rho;\tau)$ with such a witness lies inside its full row types by dual Pieri. By [the contraction Casimir](../harmonic-restoration/Cross.md#2-site-types-and-the-contraction-casimir) the loss on either side is at most $a^{1.61}/a^{1-o(1)}\le a^{.62}$, using the row rank slack. In particular $\rho_{h+1}-\rho_{h+2}\ge a^{1-o(1)}$. Keep the whole site types with a witness, then project to a largest record and fix total degrees. This costs at most $\exp(2a^{.44})$ including the fixed rank factor. The low equations persist at these steps. By the arbitrary-loss bound of [the counting argument](../harmonic-restoration/Cross.md#6-a-version-without-a-bound-on-the-total-loss), at logarithmic cost at most $a^{.51}$ there is a pair with corresponding ordered harmonic multiplicity, with low skew heights at most $1+h+j$. This argument only needs containment at the low tails, already available. In full it gives
$$
 \begin{split}
      H_{a;s}^\epsilon(\rho,\tau;c-a)&\ge
                   \exp(a^{.525}-2a^{.44}-a^{.51})\dim F,\\
      \rho_i&\le\alpha_i-.2aP\quad(i\le h+1),\qquad
                    \tau_j\le\beta_j-.6D,\qquad
      e&=|\tau|-|\tau\cap\beta|\le a^{.487},
 \end{split}
$$
where $s\le 2a^{.49}$. Apply [the prescribed removal inequality](Trim.md#2-harmonic-multiplicities-with-ordered-sites) to replace $\tau$ by $\tau\cap\beta$ and shorten row $h+1$ of $\rho$ by the same $e$, allowed by its gap. This costs at most $a^{.49}$ in the logarithm, keeps the low skew height bounds, and leaves at most $a^{.50}$ ordered sites.

Finish as in [the occupation alternative, §4](../sparse-excess-channel/Proof.md#4-returning-to-ordinary-multiplicities) with $\kappa=.50,\eta=.003,H=500$. The required margin $a^{.518}$ holds and the logarithmic cost is at most $a^{.512}$. Combined heights are at most $a^{.005}$, both size differences still exceed $a^{.55}$, and the rank slack persists. The smaller restoration estimate applies. Its $a^{.51}$ logarithmic cost and all earlier losses including $a^{.515}$ from the starting dimension are absorbed by the gain. Hence $T\ge \exp(a^{.52})S$.
