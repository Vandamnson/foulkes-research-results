# Adjacent receivers identified by a rare degree interval

Research draft, 1 January 2027. We use the notation and assumptions (1), (2) of [the occupation alternative](../sparse-excess-channel/Proof.md#1-statement) with $g=1$. The one-site norm is factorial, $x_p=\sum_{i\le h}\deg X_{ip}$, $t_p=\deg y_p$, $d=c-b$, and $\epsilon=(-1)^c$. Use $n_p$ for total excess degree at site $p$ including $W$, distinct from $t_p$.

**Claim.** Suppose there is a source harmonic highest space of dimension at least $S/4$, with the required character outside at most $a^{.49}$ ordered sites. Assume that on each unit vector the squared norm on monomials with at least $k_0=\lfloor a^{.38}\rfloor$ sites satisfying $t_p\ge a^{.437}$ is at least $a^{-110}$. Then eventually $T\ge\exp(a^{.52})S$. There is no condition on $x_p$ or the combined site occupancies.

The cuts are chosen so that one may order every old site in a short interval of large excess degrees. A transfer puts many new receivers in this interval. After the roles are merged, their identification by excess degrees is used only on a test component. We do not impose this degree condition on the actual polynomials.

## 1. Joint activation

We adapt the [weighted derivative calculation](../two-unit-receivers/Donors.md) to a larger set of sites. We give the new bounds explicitly. Set
$$
 L=\lfloor a^{.174}\rfloor,\quad
 T'=\lfloor a^{.435}\rfloor,\quad T''=\lfloor a^{.433}\rfloor,\quad
 A_0=\lfloor a^{.432}\rfloor.
$$
For each $D\subseteq[a]$, $|D|\le k_0$ take
$$
 U_D=\prod_{p\in D}\frac{\partial_{y_p}^L}{\sqrt{L!\binom{T'}L}},
 \qquad Q(f)=\sum_D\|U_D f\|^2.
$$

For a qualifying site the binomial ratio is at least $a^{.002L}$, so $Q(f)\ge a^{.001 k_0 L}\|f\|^2$. Sets $|D|<.0001 k_0$ are negligible by the crude $a^{(1+o(1))L}$ per site and the number of choices. A term where a selected $t_p<T''$ before differentiation costs at most $a^{-.001L}$ times the smaller family at $D\setminus p$. This applies also to the squared coefficient of $L\partial_{y_p}^{L-1}$ in the commutator with $E_{y,W_l}$, by the same binomial ratio. Else the $L-1$ derivative has norm ratio to the $L$ derivative at most $2/\sqrt{T''}$. As in the weighted derivative calculation, Cauchy–Schwarz over $p\in D$ gives
$$
 \sum_{D,l}\|E_{y,W_l}U_Df\|^2
 \le (4k_0L^2|\nu|/T''+o(1))Q(f)\le a^{1.30}Q(f).
$$
Thus at $k=|D|\ge .0001 k_0$, $D_*=kL\asymp a^{.554}$, keep full excess types with first $j-1$ rows unchanged, row $j$ equal to $\nu_j-D_*+e$, $0\le e\le a^{-.005}D_*$, and later rows shortened by a horizontal strip. The retained squared norm, summed over $D$, is $(1-o(1))Q(f)$ by the gap $.5a^{.997}$ as in the weighted derivative calculation.

Also require a long polynomial donor type and large individual excess degrees. Write $y_{\beta i}$ for all excess letters at donors, including $W$, and consider a common auxiliary vector $u$. Use the operator
$$
   \mathcal D=\prod_{i\in D}\left(\sum_\beta u_\beta\partial_{y_{\beta i}}\right)^{A_0},
             \qquad \mathcal F=\mathcal D^*\mathcal D.
$$
The kernel is orthogonal to the monomials with at least $A_0$ of the chosen $y$ at each donor, by testing the pure $u_y$ coefficient. This covers the preceding retained $t_p\ge T''$ terms after differentiation. Before either projection, the negligible mass estimate for $t_p<T''$ gives the required orthogonality up to $o(Q(f))$ in squared norm. The filter commutes with full excess row actions by equivariance including $u$. Thus applying the orthogonal projector off its kernel together with the good row projections remains jointly injective by the norm bounds. In place of this additional projector apply $\mathcal F$ itself, with the same kernel.

By Taylor expansion it is a positive scalar multiple of the coefficient of $\prod_{i\in D}(v_iw_i)^{A_0}$ in the polynomial donor action $I+vw^\top$ on excess variables. Indeed both expressions differentiate $A_0$ times at each donor, polarize in a common row direction and substitute a common combination of the donor variables before taking the specified multidegree. It preserves individual site degrees and has output donor excess degrees at least $A_0$. All its polynomial $GL(k)$ types on those sites have first part at least $kA_0$, since on any type the degree of a rank-one change in its scalar parameter is at most the first part (diagonalize a generic change and use continuity). Here and below write $\mathsf L$ for the matrix of summed contractions. A vector has contraction rank at most $r$ if all minors of order $r+1$ in its commuting entries kill that vector.

A rank-one change on the excess sites increases this bound by at most one. In fact, after the substitution $y_{\beta i}\mapsto y_{\beta i}+v_i\sum_j w_j y_{\beta j}$ the chain rule replaces $\mathsf L$ on the old polynomial by
$$
  \mathsf L+
       \left(\sum_j w_j\partial_{x_{\alpha j}}\right)_\alpha
       \left(\sum_i v_i\partial_{y_{\beta i}}\right)_\beta^{\mathsf t},
$$
where $x$ includes all old deficit letters and the vectors of parameters are extended by zero. All entries commute. Expanding a minor of order $r+2$ gives the old minor plus terms containing a minor of order $r+1$ of the old matrix. Thus the same bound holds on coefficients in $v,w$. In particular $\mathcal F$ applied to a harmonic polynomial gives contraction rank at most one. Both this condition and the donor constraints survive the row projections and extraction of highest lines.

Pass to highest lines and fix one set and one type of largest rank as in the weighted derivative calculation. The logarithmic cost is at most $a^{.51}$. We have exact full highest vectors on both sides, of types $\omega,\nu'$ with $\nu'$ as above. Their signed degrees are $d+L$ on $D$, now ordered, and $d$ elsewhere. The donor excess conditions persist by row invariance.

## 2. Before transfer

Introduce a deficit letter $z$, initially absent, treated as a spectator by row operations for now. Put
$$
               B=a^{.53},\qquad P=a^{-.46},\qquad T_0=a^{.001}.
$$
The aim is to decrease the old high deficit weights by order $aP$ without using more than $o(D_*)$ of the signed surplus.

On $D^c$ use the two-state smooth flags and ordered-site dephasing of [the two-class construction](../two-unit-receivers/Merge.md#2-the-leading-deficit-bound), for the single signed degree $d$. The amplitudes are $(\cos\theta(x_p),\sin\theta(x_p))$ with $\theta$ rising linearly from 0 to $\pi/2$ between $B/4$ and $B/2$, constant elsewhere. Keep all records in direct sum and include flagged sites in the ordered set. There are at most $a^{.47+o(1)}$ such flags, hence at most $\exp(a^{.48})$ records. The commutator estimate there gives squared cost $a^{2+o(1)}/B^2=a^{.94+o(1)}$ on the global raises from $Z$ to $X$. The internal highest equations still hold, as do all excess equations, low contraction minors and donor conditions.

Pad the ordered sites outside $D$ to $\lceil a^{.491}\rceil$. On that class use the site dephasing of [the occupation bound](../site-occupation-bounds/Proof.md#4-a-two-site-calculation), §§4–5. The probability estimate for the normalized space projector in each record, with arbitrary spectators, is $O_p(1)s((1+M/s)/B)^p$ for any fixed moment $p$, where $s=\lceil a^{.491}\rceil$ and $M=a^{1+o(1)}$ bounds total degree. This permits taking a space of at least half dimension over all records, with squared tail at most $a^{-100}$ on $x_p>B$ anywhere off $D$. Cut off there, with negligible error in the global raise bound. No variable cap on donors is needed.

On $D^c$ apply the thinning in [the deficit construction](../sparse-excess-channel/XChannelSharp.md), §§2–3 with the above parameters, only baseline $s=0$, $g=1$, and no preceding $y$ isometry. At the unit branch use $z$-degrees $1000(i-1)+9$ and that number plus two, adding the new degree minus one to $y$, with the same two-phase law. At the Poisson branch use degree equal to the amount lowered and no other change or phase. Truncate a pair to zero if the larger exceeds $a^{.075}$. The added error in fixed moments decays faster than any inverse power since $hPB\le a^{.07+o(1)}$. At the unchanged branch $z$ remains absent. This preserves signed degree. As in [the label construction](../sparse-excess-channel/Labels.md) add the $\exp(a^{.525})$ copies on unordered sites using $q=\deg z$ and $x_p+q$ for eligibility. The total shifts cost $O(a^{.534})$ in each weight. All allowed $z$ degrees lie in $[0,a^{.075}]$, and no two distinct allowed degrees are adjacent. Indeed the unchanged power is zero, the unit powers have residues $9,11$, the Poisson powers have residues $92,108$ and the label powers have residues $45,55$ modulo $1000$. The new label powers are $O(a^{.002})$ by eligibility.

On every donor independently lower **each** high $X_i$ occupation $l$ binomially in the normalized basis, retaining an external record for every $i$ at every donor. The isometry is
$$
 |l\rangle\mapsto \sum_{u=0}^l
    \binom lu^{1/2}P^{u/2}(1-P)^{(l-u)/2}|l-u\rangle\otimes|u\rangle.
$$
Use no $z$ and no excess changes there. Record the total loss $b_i$ at donor site $i\in D$ and $b_*=\sum_{i\in D}b_i$. The number of all individual records is at most $(1+M)^{kh}$. The signed degree at donor $i$ is $d+L-b_i$. This donor isometry is the polynomial substitution by $\sqrt{1-P}\,X_i+\sqrt P\,X_i'$ in an independent auxiliary variable. Annihilation thus compresses exactly with factor $\sqrt{1-P}$ and distinct-coordinate transfer with factor $1-P$. The discarded squared cost of $X_l\to X_i$ is $P(1-P)x_l$, by subtracting the compressed square $(1-P)^2(x_i+1)x_l$ from the uncompressed $((1-P)x_i+1)(1-P)x_l$. The discarded cost of $Z_l\to X_i$ is $P$ times the $Z_l$ degree.

Thus the two parts of the isometry have matching compressed factors on global raises up to the errors of XChannelSharp. Every vector retains the long donor excess type and the donor excess lower bounds. All operations preserve the low contraction minors and internal low highest equations.

On every unit vector over the joint direct sum, the weight bounds below hold outside squared norm $o(1)$ and the quadratic form bounds hold in expectation.
$$
 \begin{split}
 .4aP\le\omega_i-w(X_i)&\le2aP,\qquad
 w(y)=\nu_j-D_*+o(D_*),\\
                b_*+\deg z&\le a^{.55},\\
 M_X&\le a^{1.078+o(1)},\quad M_{X,Z}\le a^{1.53+o(1)},\\
 M_{Y_{<j},\{y\}}&\le a^{.544+o(1)},\quad M_{\{y\},W}\le a^{.541+o(1)}.
 \end{split} \tag{1}
$$
Indeed before labels the expected high losses are $P\omega_i+o(1)$ with conditional variance at most $a^{.61+o(1)}$ by XChannelSharp (4) and the binomial estimate. The expected increases in $y,z$ and $b_*$ are $a^{.54+o(1)}$ or less. For internal roots the compressed multiplier error costs $a^{2+o(1)}(P/T_0)^2=a^{1.078+o(1)}$ and the discarded terms at most $a^{1+o(1)}(PB+P)$. The raises from low deficit letters cost at most $a^{1+o(1)}B$ in discarded terms. The excess derivative compresses exactly. The added local variances give $O(h^2PT_0)(|\nu|+ja)$ on earlier raises, omitting $ja$ for $W$. The unchanged earlier equations persist, and the estimates of Labels §§1–3 fit these bounds. In particular the positions are read without using donor records, and the marked-site commutator $a^{1.525+o(1)}$ fits the second bound.

## 3. Exact old highest rows

Use the nested commuting projections of [the occupation alternative, §3](../sparse-excess-channel/Proof.md#3-projection-with-a-power-margin) on the old row alphabets $X,Z$ and $Y,W$, excluding $z$. Use thresholds $a^{1.079},a^{1.531},.2D_*,a^{.6}$ in the order of the four bounds in (1), taking the full earlier cut $M_{Y_{<j},\{y\}\cup W}$ at the third bound. Keep full types with good witnesses, including the stated degree requirements. Markov's inequality gives joint injectivity. The deficit part errors from sorted weights are at most $a^{.5395}$ on $X$, then $a^{.531+o(1)}$ by the old gap. The last excess threshold allows no crossing from $W$ and the earlier threshold allows none since the gap to $y$ is at least $.5D_*$ below preceding parts. Hence the retained old full types $\gamma,\eta$ satisfy
$$
 \begin{gathered}
 \gamma\subseteq\omega,\qquad |\gamma_i-\omega_i|\le3aP,\quad
 \gamma_i\le\omega_i-.3aP\quad(i\le h),\\
 \eta\subseteq\nu,\quad \eta_{<j}=\nu_{<j},\qquad
                       \eta_j\le\nu_j-.8D_*.
 \end{gathered} \tag{2}
$$
The low deficit difference has column heights at most $h$, and the low excess difference is horizontal by the first selection and zero crossing out of $W$.

The low contraction minors imply contraction rank at most $1+h+j$ in the full old matrix by expansion along high indices. This is stable under old row operations, so persists through full type projections and passage to highest vectors. Likewise the donor conditions are stable, since full row actions commute with donor excess $GL(k)$, and the $z$ degree supports are unchanged. Fix the records, total $z$ degree, and the old full types, retaining a largest rank. Pass to old full highest vectors by extracting a basis coordinate on the low-highest subspace within each full type. These choices cost at most $a^{.51}$ in the logarithm, by the interlacing-chain count of Cross §6 with $h+j$ distinguished indices, the record counts above and the partition count. The resulting dimension is at least $\exp(a^{.525}-3a^{.51})S$.

There are $k$ ordered donors with signed degrees including $z$ still $d+L-b_i$, and the other sites have signed degree $d$. Set
$$
                       m=D_*-b_*\asymp a^{.554}.
$$
This is positive by (1). The $k-o(k)$ donors satisfying $b_i\le A_0/2$ have old positive degree at least $A_0/2$, using $n_i\ge A_0$, $z_i$ absent and $L+d>0$. We call them active for positive transfers only.

## 4. A refinement of the quadratic transfer bound

Use [the quadratic transfer](../two-unit-receivers/QuadraticTransfer.md), §§2–3 with $k'$ donors and a single receiver $p$. All positive site actions here are on the old deficit letters excluding $z$. Write $x_{\alpha i}$ for these letters, $E_i=E^+_{p,i}$, $F_i=E_i^*$, $H_{ij}=E^+_{i,j}$, $D_p=\sum_i E_i^2$. On a unit vector $f$ in one of the exterior orthogonal types there, let $n$ be the aggregate donor degree, $\ell$ the receiver degree, $v_i=F_i f$ and $U=\sum_i\|v_i\|^2$. Keep the positive contribution in the first sum of the commutator (3) there. It satisfies
$$
 \sum_{i,j}\langle v_j,H_{ji}v_i\rangle
       = \sum_\alpha\left\|\sum_i\partial_{x_{\alpha i}} v_i\right\|^2
       \ge U^2/\ell.
$$
Indeed the inner product with the column $(\partial_{x_{\alpha p}}f)_\alpha$ is $U$ and that column has squared norm $\ell$. For $\ell=0$ take the right side zero. As in QuadraticTransfer, replacing $H_{ji}$ by $H_{ij}$ costs at most $2k'U$.

In place of (4) there, minimizing $4U^2/\ell-4(2k'+\ell+1)U$ gives
$$
 \langle f,[D_p^*,D_p]f\rangle
   \ge 2(n-k'\ell)^2/k'-2k'^2-2n-\ell(2k'+\ell+1)^2.                 \tag{3}
$$
This is positive uniformly at
$$
              k'\asymp a^{.13},\quad n\gg a^{.562},\quad
              \ell=O(a^{.253}),                                      \tag{4}
$$
where $\gg$ means at least a fixed positive constant times. Indeed $n^2/k'\gg a^{.994}$, and the final error is $O(a^{.759})$. It follows exactly as in [the common-matrix argument](../two-unit-receivers/QuadraticTransfer.md#3-a-common-positive-donor-matrix-suffices) that all coefficients of the common symmetric matrix transfer are jointly injective on fixed aggregate donor degree and receiver degrees, provided (4) holds throughout. The joint kernel is $GL(k')$-stable. Any irreducible in it has an exterior orthogonal type, and specializing to the identity on that type gives successive injections by (3).

## 5. One interval for all receivers

Call the unordered sites ordinary. Take a nonzero highest vector from §3 and choose a nonzero component first maximizing the aggregate ordinary excess degree $\sum_{p\ \mathrm{ordinary}} n_p$, then minimizing
$$
                         \sum_{p\ \mathrm{ordinary}} n_p^2.             \tag{5}
$$
Use the individual $n_p$ on ordinary sites and the individual $z$ exponents to describe such a component. These conditions commute with donor excess $GL(k)$. Put $V=\lceil a^{.001}\rceil$. There are $\gg a^{.252}$ disjoint intervals
$$
                      [q,q+V],\qquad a^{.253}\le q\le 2a^{.253},
                       \qquad q\ \text{odd}.
$$

The total number of sites in these intervals is at most $a^{.747+o(1)}$ by the degree bound. Choose one with at most $a^{.495+o(1)}$ sites. Declare those sites $I$ ordered, without imposing any projection on them. In the same minimizing component choose $m$ remaining ordinary sites $R$ with $n_p\le V$ and $z$ exponent zero. There are $a-o(a)$ eligible since $\deg z\le a^{.55}$. By permutation symmetry we may take the first $m$ remaining sites, relabelling our component. Apply to the actual vector the projector to $z$ absent on $R$, which commutes with old rows and contractions and preserves our component. It preserves character separately on $R$ and on the remaining ordinary sites.

These choices describe a joint rank test. The family used on the whole space takes all $q$ and all $I$ of size at most $a^{.496}$, with $R$ fixed as above. Its logarithmic cost is at most $a^{.497}$. The minimizing component and its degrees are used only in proving detection of a nonzero input.

First use the simultaneous rank-one excess transfer, with a common direction $u\in\mathbb C^k$,
$$
 \mathcal B(u)=\prod_{p\in R}\left(\sum_{i\in D}u_i
               \sum_\beta y_{\beta p}\partial_{y_{\beta i}}\right)^q.
$$
In the excess substitution $y_{\beta i}\mapsto y_{\beta i}+u_i\sum_{p\in R}v_p y_{\beta p}$ for donors $i$, take the coefficient of $\prod_{p\in R}v_p^q$ and multiply by $(q!)^m$. This gives $\mathcal B(u)$ exactly. Thus §1 shows that it increases the full contraction rank by at most one. It preserves all old row conditions.

On our component this family is jointly injective by the donor long-type argument. Its coefficient kernel is stable under donor excess $GL(k)$ when each receiver degree and aggregate donor excess degree are prescribed. On a highest vector of a type with first part at least $kA_0\asymp a^{.812}$ use just the first donor. Each successive transfer is injective by polynomial site $\mathfrak{sl}_2$, as the first donor has at least $kA_0-mq\gg a^{.812}$ units throughout ($mq=O(a^{.807})$), while the current receiver has at most $V+q$. This also proves joint injectivity with distinct aggregate degrees by separation of those degrees.

Split the active positive donors into $J\asymp a^{.25}$ groups of sizes $k'\asymp a^{.13}$. Assign positive integers $u_g=O(a^{.003})$ to these groups, differing by at most one and summing to $(q+1)/2$. For every group $g$ use a separate symmetric indeterminate matrix $G_g$. The product on old letters is
$$
 \mathcal T(G)=\prod_g \prod_{p\in R}
       \left(\sum_{i,j\in g}(G_g)_{ij} E_{p,i}E_{p,j}\right)^{u_g}.
$$
Here $E_{p,i}=E^+_{p,i}-\sum_\beta y_{\beta i}\partial_{y_{\beta p}}$. They commute with old row actions and all old contractions. All groups act on the **same** receivers. The two large permutation classes retain their respective characters. Each resulting receiver has signed degree $d+1$.

On the chosen component follow a nonzero coefficient of $\mathcal B$ first by the positive-only version $\mathcal T^+$. The receiver positive degrees are initially $n_p+d=O(V)$, then $O(q+V)$. Each group starts with aggregate positive degree at least $k'A_0/2\gg a^{.562}$ and sends only $2mu_g=O(a^{.557})$. Thus (4) holds at every step. By (3) the coefficients are jointly injective, successively for all groups. This applies with the group donor totals fixed, or on their direct sum since each group loses a fixed number of cells. Choose a nonzero coefficient output.

Use these very coefficients of $\mathcal T\mathcal B$ on the actual vector. In the output test the prescribed original excess degrees on ordinary sites outside $R$, including $I$, and the original ones plus $q$ on $R$. Any term containing a negative-letter transfer of $\mathcal T$ would have come from a strictly larger original aggregate on the ordinary sites before ordering $I$, since $\mathcal B$ adds $mq$ there and each such negative transfer subtracts one. This contradicts the first extremal choice. Thus the test sees the positive-only output. The $z$ exponents are unchanged and can also be tested, so our nonzero component survives.

The coefficients fix the signed degree of each donor, and their sum is $kd+D_*-b_*-m=kd$. Restore degree $d$ at each donor by balancing with rational site roots on the old letters on $D$ alone, as in [the balancing argument](../two-unit-receivers/QuadraticTransfer.md#5-residual-charges-and-polar-normalization). This is injective, commutes with all ordinary tests and preserves the row and minor conditions. The logarithmic cost of all coefficient choices is
$$
 O\left(\left(k+\sum_g |g|^2\right)\log a\right)
      \le a^{.51+o(1)}.
$$

## 6. Joining the classes

Leave $z$ absent on $R$ and increase each other $z$ exponent by one in the normalized monomial basis. The signed degrees now all equal $d+1$. On the ordinary sites outside $I$ sum over placements of the receiver set, transporting variables and multiplying by the character of the permutation. The sum is well-defined by the separate characters. The actual images still have old full highest types $\gamma,\eta$ and contraction rank at most $h+j+3$ on the new full matrix. Indeed the transfer $\mathcal B$ added at most one to the old rank, $\mathcal T$ preserved it, and $z$ operations commute with old contractions. Including the $z$ row in the matrix adds at most one. The sum over placements preserves the same minor equations.

Now test the prescribed final excess degrees of §5 on all originally ordinary sites, including $I$. This test commutes with all deficit row operations. No term using a negative transfer in $\mathcal T$ contributes by the same aggregate maximum. Moreover only the original receiver placement can contribute. In that placement the output degrees in $[q,q+V]$ outside $I$ occur exactly on $R$. A competing placement must lose some of those positions and replace them by the same number of positions above $q+V$, because degrees below $q$ cannot have arisen by an increase of $q$. For final degree $v$, treating the site as a receiver alters the preimage sum of squares by $-2qv+q^2$. Thus the competing preimage would have strictly smaller (5) at the same aggregate maximum. This is impossible. Our test therefore sees a nonzero vector with unchanged old highest conditions, the original placement, and $z$ powers on each fixed site in a set having no adjacent integers. The separation of the powers is needed only on the test component. The actual sum over placements can contain adjacent powers.

Normalize the test vector and put $A=(z,X)$. We have
$$
      w(X_i)=\gamma_i,\qquad w(z)=a-m+\deg_{\rm old}z=a-D_*+o(D_*).
$$
For $E_{z,X_i}$ the single-site terms have orthogonal outputs, since the allowed $z$ exponents have no adjacencies. Their summed squared cost is at most $(2+a^{.075})\gamma_i$, and the reverse root follows by the commutator. The raises from $Z$ to $z$ cost at most $(2+a^{.075})|\gamma|$ in summed squares. Within $X$ the old internal roots have squared norm at most $a^{1+o(1)}$ each by highest and the old low-to-high raises vanish. Thus
$$
                      M_A+M_{A,Z}\le a^{1.075+o(1)}
$$
in expectation. By the nested row estimates at thresholds $a^{1.078}$ the type on $A$ differs from the sorted weights in Euclidean norm by at most $a^{.539}=o(aP)$. The gap to the low rows is at least $a^{1-o(1)}$, so crossing adds at most $a^{.078+o(1)}$ cells. In view of (2) the full deficit types on a nonzero part obey
$$
 \Gamma_i\le\alpha_i-.2aP\quad(i\le h+1),\qquad
                     \Gamma_{>h+1}\subseteq\gamma_{>h}.
$$
Indeed, pair the weights to $(c,\omega_{\le h})$ and sort. The low statement follows by interlacing. The low difference $\gamma_{>h}/\Gamma_{>h+1}$ has height at most one by branching off $z$.

Project the actual images only to the sum of these good full deficit types. This is jointly injective over the choices of §5, by commutation with the test just used. No excess degree profile test or minimizing projection is applied to these images. They retain the full contraction rank bound, the old highest equations, the signed degrees and the permutation character away from at most $a^{.50}$ ordered sites. Taking a largest rank component and one full deficit type costs at most $a^{.515}$ in the logarithm. Its dimension is at least
$$
                       \exp(a^{.525}-2a^{.515})S.
$$

## 7. Counting and restoration

One may extract full highest vectors for $\Gamma$ with no additional cost. The restriction of a full type to the old deficit rows and the $z$ row has multiplicity one at the prescribed old type and $z$ weight by branching, and the other conditions are full row invariant. Keep the excess highest condition of type $\eta$.

Here is the full-minor version of [the site projection bound](../harmonic-restoration/Cross.md#6-a-version-without-a-bound-on-the-total-loss) needed now. Set $r=h+j+3$. On a fixed rational site type $(\rho;\tau)$ use all products of $\delta$ contractions, the common loss, as in Cross §4. Their joint map is injective and has harmonic output. The slot factor $\operatorname{Sym}^\delta(U\otimes V)$ on the two full alphabets has only Cauchy summands indexed by partitions $\xi$ of length at most $r$. Indeed the slot tensor annihilates the ideal generated by $(r+1)$-minors by commutation of contractions and the rank bound. The ideal contains every longer Cauchy summand by its highest vector, a product of leading minors including one of size at least $r+1$ (use Laplace expansion).

Each $\mathbf S_\xi$ embeds in the product of $r$ symmetric powers of its row lengths. By Pieri $\Gamma/\rho$ and $\eta/\tau$ both have column heights at most $r$, and multiplicities are bounded by recording $r$ successive partitions per side. Counting also the choices of site types and $\xi$ costs at most $O((r+1)\sqrt{M+1}\log(M+2))\le a^{.51}$ in the logarithm. This argument uses whole site type projections, preserving the minor equations. Thus for some $\rho,\tau$ and $s\le a^{.50}$ we have
$$
 H_{a;s}^\epsilon(\rho,\tau;d+1)
      \ge\exp(a^{.525}-3a^{.515})S,\qquad
 \rho_i\le\alpha_i-.2aP\quad(i\le h+1),\quad
 \tau_j\le\nu_j-.8D_*.
$$
Both diagrams are contained in their target boundaries, with skew heights $O(1+h+j)$ by (2) and §6.

Use [ordered-site interpolation](../ordered-site-interpolation/Proof.md#1-the-comparison) with $\kappa=.50,\eta=.003,H=500$ if $s>0$. The required margin $a^{.518}$ holds, and the logarithmic cost is at most $a^{.512}$. Both size differences still exceed $a^{.55}$ by the negative margin and the signed-degree identity. Combined heights are at most $a^{.005}$, and the rank slack persists. Hence [the smaller restoration estimate](../sparse-excess-channel/Restoration.md#1-hypotheses) applies at further logarithmic cost $a^{.51}$. This gives $T\ge\exp(a^{.52})S$, proving the claim.

## Finite checks

The script uniform_receiver_check.py checks (3) and the strengthened Cauchy–Schwarz calculation on integer polynomials. It also computes the joint coefficient ranks for two donor groups acting on the same receivers, and verifies the donor binomial identities over the rationals. These examples test the maps, not the onset. See also activation_check.py for the common auxiliary filter and rare_interval_check.py for the two extremal choices in the test.
