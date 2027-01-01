# Audit of the positive first-row argument

I reviewed the December 24 draft in `corner-response`, in particular the use of a fixed threshold for the median of the rows. The review prompted a correction in the estimate at the end of `Tail.md`. The local argument appears to give the required implication with that correction, conditional on the cited earlier results. This review is a mathematical check of the proof and its interfaces. It gives neither a numerical onset nor formal verification.

## 1. The shorter entry to the argument

Take a sequence of failures with $a\to\infty$. Equality at $a=b$ and Pieri allow $a<b$ and $\ell(\lambda)\le a$. Pad through $b$. The relative-gap and quadratic second-row results give $b\sim a$ and $\lambda_2=o(a^2)$. Let $\mu=\lambda_{\lfloor a/2\rfloor+1}$. If $\mu<a/2$ infinitely often, pass to those terms. By Corollary 2 of the absolute-row estimate with index three there exists $u$ such that
$$
                 \sum_{i=3}^b|\lambda_i-u|=O(a^{3/2}).
$$
At least $a/2$ terms have $\lambda_i\le\mu$, so $u\le a/2+O(\sqrt a)$. Consequently $\lambda_1\ge(1/2-o(1))a^2$. It suffices to apply the positive first-row argument at $\lambda_1\ge a^2/3$. This avoids the varying-power gap result and the transition ratio in this directory.

If one already knows
$$
 J_a=\sum_{i=1}^{\lfloor a/2\rfloor}
          \log(1+(\lambda_i-\lambda_{a+1-i})/a)=O(\log a),
$$
the absolute-row input at this step can be omitted. Only $O(1)$ opposite differences exceed $a^{3/2}$. Omitting the first, their sum is $o(a^2)$ by the second-row bound. All the others sum to $O(a^{3/2})$ by the chord bound on the logarithm between $0$ and $\sqrt a$. For indices $2\le i\le \lfloor a/2\rfloor$, the excess over $\mu$ is at most the corresponding opposite difference. Thus $ab-\lambda_1\le(a-1)\mu+o(a^2)$, giving the same conclusion. This variant is conditional on the displayed bound in precisely this form.

## 2. Correction now applied in the large-removal estimate

In the final paragraph of [the high-degree estimate](../corner-response/Tail.md#4-larger-removals) the bound
$$
 a^{-1000dl}D_i^l/(D_i-h_i)_l\le\exp(D_i a^{-1000d})
$$
is correct. But $D_i\le a(\log a)^{10}$ allows a logarithmic cost $a^{1-1000d}(\log a)^{10}$, larger than $O(a^{1-5000d})$. Here $d>0$ is fixed on each of three possible subsequences. Include this cost by replacing $1-5000d$ in the sentence and final display of that paragraph by $1-999d$.

This lost exponent cannot be recovered from the stated numerical restrictions on $l_i,h_i,D_i$ alone. For example take $D_i=a$ and $l_i=D_i-h_i=\lfloor a^{1-1000d}\rfloor$. The product to be bounded is then at least $l_i^{l_i}/l_i!\ge2^{\lfloor l_i/2\rfloor}$, by considering its first half of factors. Its logarithm divided by $a^{1-5000d}$ tends to infinity. This example concerns only the displayed majorant and is independent of any possible cancellations.

The corrected estimate reads
$$
      -\delta h/2 + O(a^{1-999d}+a^{.8}+N^6)+a^{1+10d}\delta^2.
$$
Since $\delta=a^{-100d}$ and $h>a^{1-50d}$, the negative term exceeds $a^{1-150d}/2$ in absolute value, and the last term is $a^{1-190d}$. Every positive cost is $o(\delta h)$, as required. The earlier estimates of order $a^{1-5000d}$ for the scalar alone need no change.

## 3. The reduction and its inputs

Starting with $\lambda_1\ge a^2/3$, I checked the stated earlier theorem hypotheses against this use.

* The first-row bound in `binary-minors/Minors.md` gives area $P\le a^{9/5}(\log a)^5$ below row two. Thus $\lambda_1\sim a^2$ and a median $r_*$ of rows $3,\dots,b$ is at most $2P/(b-2)\le a^{.81}$. Redistribution forces $\lambda_2+P>a^2/(10^7\log a)^2$, so $R=a^2/\lambda_2\to\infty$ and $R=O((\log a)^2)$.
* Theorem 2 in the third-row estimate gives $q=\lambda_3\gtrsim a/(1+\log R)$ since $\max(a,P)\ge a$. Theorem 2 in the thin-classes estimate applies at $r=2,p=2/3$, for instance with $\eta=1/2$, since $\lambda_2\gtrsim a^2/\log^2 a$. Its padding ends at $b$ and $Z^2=O(R^3)$.

* Pairing through a median gives $\sum_{i=3}^b|\lambda_i-r_*|\lesssim aR^3$ and hence the same bound on $gr_*$. The quadratic term gives $q\lesssim r_*+R^3+aR^{3/2}$. No hypothesis on the number of distinct long rows enters. Taking $\lceil g/R^2\rceil=o(a/R)$ steps is legitimate also for $g=1$. A final pure outer increase multiplies highest vectors injectively by a pure-power site. In a decreasing step the older list lacks exactly the last padded row, so the negative diagram loses the first row of length $c$ when $c>0$.
* The exterior margin is Theorem 4 in `unrestricted-interval/Proof.md`, applied at odd $j=c+|I|$ and then with all prices after $t$ set to one. Subtracting $j$ from the positive budgets cannot increase the cost. The lower absolute deviations through $n$ are $D_++D_-+\sum b_i-t|I|$ for an initial segment. Extending from $a$ to $n$ contributes $(n-a)j$, leaving $(n-a)(1-j)\le0$ after solving for the proposed count. Losses $tj+\sum_{\rm small}D_i$ are $o(a\log^{-60}a)$. At fixed cardinality an initial segment minimizes $\sum b_i$. The supporting masses fit the cap since $B+tq=o(a^2)$. The proportional reduction $O((c+t)/H)$ suffices for staircase and width corrections.

The occupied-singleton proof of the odd-width estimate treats $j=1$ separately. In its notation $h'-h=q_R+J_I-s_I+s_0-l_V$ follows by eliminating the auxiliary counts also at $j=1$, where the $y$ target is the outer degree minus the length. The $x^{-k_0}$ shift in the high error is applied only when a high letter is present. Positivity of $A(h,P)$ is needed on the enlarged admissible weight sets, which satisfy the same distinct-letter price bound. In (15) the partial trace is scalar by equivariance before specializing to $x$. Its diagonal entries on tensor weights are nonnegative, allowing application of (14) to every inserted scalar weight. Paths through impossible predecessor types contribute zero. The $\Lambda^{25}D_0$ savings dominate the number of records since $\epsilon=\Lambda^{-4}$.

## 4. Cut, first- and second-degree corrections

At a fixed $H=a^{1-\sigma}$ the number of row, height, and deficit entries in the test windows is $O(a^\sigma R^3)$. This uses the full padded variation even when the step has fewer rows. The exclusion of intervals of radius $40\tau H$ costs $O(a^{-\eta}R^3H)=o(H)$. All three threshold transformations are increasing there. The new default bits on the deficit side preserve $F-|I|$ and $(-1)^{c+|I|}$ simultaneously.

For a new hit, $t_j=m_j/L_i^o$ implies $e^{W^o} t_j\lesssim a^{-\sigma}\mathfrak p$. The first-power log mismatch in (5) includes the cost of dropping a small mark. All higher coefficient errors are bounded by $O(\sum t_j^2)$, leaving the desired $e^{-W^o}$ gain. Absolute coefficient estimates remain valid after the finite cap because retention only discards monomials.

It is important here to use the weighted sums in `strip-moments/Proof.md` §3. A bare sup-norm estimate multiplied by $N$ would lose control because $2\sigma>d$. For $W>0$ the base and single-hit progressions are disjoint and fit the cap by $(1+W)X=o(a)$. For $W=0$ the same cap follows with probability $1-o(1)$ under one prescribed hit by the geometric memoryless property. The independent exponential moment controls perturbations without a factor of $N$. In the minimization argument the mixed losses are $O(a^{1+4d-69000d}s_i^*)$ on a weak face, smaller than $a^{1-306d}s_i^*$ from the diagonal. At the corrected minimum no crossing factors are needed for either the derivative bounds or the angular estimate. The finite cap change and deletion of a row of length $c\le a^{.81}$ also fit the scale margin.

For the letters, a bit added by default changes count by $zy_j$ and lowers capacity by one. Taking a derivative in $y_j^{-1}$ at fixed $zy_j$ corresponds to $D_z-D_{y_j}$. The sign in the second-order term is negative for both bit lists, positive for scalars. On a large color, writing $U_i$ for the derivative in its formal scale as in the letter calculation, stationarity gives $U_i=D_i(1-u_i)$ and $p_i\langle\widehat{\partial_{q_{i1}}\mathcal L}\rangle=D_i u_i$. The integrated error $O(a^d)$ becomes $O(a^{-1+2d})$ after division by the size. On small colors homogeneity cancels the derivative of the prefactor. Therefore the same transform occurs in the letter and character calculations.

## 5. Character estimate

I checked the distinguished-cycle recurrence against multiplication by the transposition sum, including a struck singleton. An inserted set of $l$ labels is ordered with the distinguished one specified. Averaging its possible images in the full class gives the factor $D_i f^{\nu_i-\square}/f^{\nu_i}$ in (7). Splicing a block member in a $k$-cycle gives $k\partial_{q_{ik}}$ even when there are other parts of that length. Differentiating the normalized insertion therefore yields (10) on the full shape, with the derivative of $\log Z$ and the derivative of $J$ both present. Omitting the former term would alter the coefficient of the content.

The large-pattern bound used without crossings follows from the diagonal-hook estimate in `fixed-sites/Marks.md` §1. The original diagonal hook sizes have entropy $E$. Splitting into arms with the diagonal and legs raises it by at most $t\log 2$, and reordering and recombining cannot increase it further. Giambelli and the induced character count then bound the normalized trace by $\exp(O(t)-E/2)$. For shorter patterns $\rho=a^{-10000d}$ controls every additional moving label. The reweighted argument at $H_0=1.3H$ uses a genuine fixed gap at root radius $1/2$.

For the short Taylor recurrence, truncating in the site parameter at $L=\lceil a^{.04}\rceil$ gives ordinary polynomial degree at most $L$ in the array. The Cauchy cost $e L a^{10\sigma}$ is less than $a^{.10}$. In (8) and (9) a root of degree $k$ requires $k$ of the available series degrees and raises the pattern index by $k-1$, so the penalty cannot amplify that term. An ordinary block of degree $h$ can cost $2^{h-1}$, absorbed by the geometric bounds.

Using (9) once more at the next length introduces a relative loss of order $|B_i^*|^2 H^2=O(a^{-2\sigma+1000d})$. The resulting $a^{-1.7\sigma}$ error is $o(\tau)$, hence the maximum cannot reach two by continuity. Repeating for the difference from the value at zero gives $O(a^{-.8}/\tau)=o(a^{-.7})$. At zero degree the wider auxiliary scale $1.2H$ handles all subshapes independently of the root separation.

## 6. Strips, tails and residue cancellation

In the long horizontal pieces the falling row factorial in the hook product must keep the actual positions $j$. The content is $j-v$ in row $v$, with $v\le3D/H$. The resulting logarithmic error per box is $O(a^{-1+500d}D/H)=o(\tau)$. For a vertical strip use $v-j$ after transposing. In the short pieces the coefficientwise inverse-factor bound in `short-suffix/Dual.md` §2 applies since the maximum length is $H/3<.6H$. Summing across both orientations, no bin repeats a removed position. The sum of the distances yields $h_L^2/(24D)-h_L/(4H)$, enough together with $.1h_S$ for the combined $h^2/(48D)$ bound. When $Z$ changes along the chain, the mixed quadratic costs in (21) have the factor $a^{-1+23000d}\sqrt{D_iD_j}=o(1)$ for a small color. For large colors the factor is improved by $H/a$.

At a pole $y_j=-v$ the terms $-v^{\mp l}$ and $(-1)^l y_j^{\mp l}$ in the crossing log cancel in each color, with the same power $z_0^l$. In each homogeneous site sum the scalar geometric series and the bit factor cancel by the same substitution. The remaining scalar powers after the alternating factors are bounded by $-h_j+O(t+m)$, too small to give the requested coefficient. This argument applies after extracting the count and marks at fixed crossing degree, before separating individual strips. Assigning unrelated markers to row and bit crossings would invalidate it.

At fixed endpoints the density change after $h_i$ strip removals includes $(D_i-h_i)!/D_i!$, converting the normalized dimension ratio to the precise one in (3). For intermediate removals the linear term in the stationary expansion is
$$
 -h_i(u_i^\star-1)-h_i(\log u_i^\star-u_i^\star+1)=-h_i\log u_i^\star.
$$
The new saddle lies near one since the large sizes stay above $\tfrac12 a^{1-d}$. The second-order cost $O(a^{-4000d}h^2/a)$ is $o(\delta h)$ for $\delta=a^{-100d}h/a$. Long row and column bins overcount the original size by at most $(3D/H)^2$. Retaining $(n_v)_{l_v}/n_v^{l_v}$ to the power $1-\kappa$ and applying convexity of $I$ cancels the inverse moment up to $O(\kappa h_i^2/D_i)=o(\delta h)$. The remaining real displacement costs $a^{-90d}\delta h$. For near-total removals the separate falling factorial estimate of `strip-moments/Strips.md` §1 applies including $h_i=D_i$. Here the correction in §2 above is needed.

## 7. Local integral, equalities and sign

The gamma localization uses separation only in the ball of radius $2a^{-5\sigma}$ about the stationary point. On the larger box about one the crude finite insertion bound suffices. At most $K$ extra inverse powers occur in the discarded gamma tails and $K^2/D_i=o(1)$ for each large sign. The joining sides and the tails of the local Gaussian have much larger log losses than $a^{22\sigma}$. Interpolating the two residual caps on the smaller disk in (3) of `Local.md` gives $e a^{-1+70\sigma}\exp(-\alpha'(F-m))$ by Cauchy, uniformly at unchanged shapes. In particular the old-to-new quotient error is $o(|x|^{r_0})$ when $c=0$. This precision is needed when the factor from the empty subset is small. If $r_0=0$ the old term vanishes exactly. For $c>0$ the extra $|z|\le2 e^W$ is absorbed by $(e^{-W}a^{-\sigma/2})^c\exp(o(c))$.

The retained sum through crossing degree $K$ preserves all within-group symmetries. Centering the integrand removes the linear targets, so on an equality hyperplane the centered integral vanishes by permuting the two angles. Distinct linear factors defining the hyperplanes divide the analytic numerator simultaneously, also at intersections. In the nested rectangles the boundary separation is at least $a^{-60\sigma_1}/(10(b_0+1))$. Thus the stated Vandermonde variation is $O(a^{-2/5+60\sigma_1}N^4)=o(1)$ and the quotient estimate extends to the real point by the maximum principle. The relative Hessian error times dimension tends to zero since $\sigma_1=100\sigma$.

For the lower bound the selected means are $O(a)$, $\alpha L_0\to\infty$, and the number of selected subsets is at most a power of $\log a$. The nearest-integer mass bound follows from the monotone successive probability ratios and the geometric second moments. The resulting exterior basis flag is stable because a smaller index is earlier in the ordering, including ties. Sorting the residual column weight is permitted by the tensor product extremal-weight theorem after determinant shifts. Hence a contribution at least $H_*\exp(-a^{16.5\sigma})$ survives, dominating the two discarded tails bounded by $H_*\exp(-a^{17\sigma})$ each.

## 8. Computational checks and scope

The nine scripts listed in `corner-response/README.md` reproduced their saved outputs, and the directory's SHA-256 manifest verified. They include character insertions, marked letter derivatives, opposite pole expansions, mixed strip chains and cancellations, gamma moments and exponent inequalities. The exponent script compares $1000d$ directly to $150d$ and therefore supports the corrected inequality, without checking the erroneous intermediate simplification.

I checked the argument of this directory, the linked exact extraction and sign mechanism, strip estimates, real radii, and odd-width boundary argument. The preliminary global shape bounds in §3 are used as theorems and their full dependency trees are outside this review. The optional $J_a$ input is separate. These checks establish neither the external reduction's hypotheses nor an unconditional conclusion about all degrees.
