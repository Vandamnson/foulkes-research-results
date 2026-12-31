# A uniform marker reduction with several determinant insertions

Research draft of 31 December 2026, developed with OpenAI Codex. Over $\mathbb C$. Independent mathematical review and formal verification are pending. See the [main comparison](Proof.md). This note uses [the complemented model](../one-over/Proof.md), §§A–C (OE), [the two-excess calculation](../two-excess-all-gaps/Proof.md), §2 (P), and [the insertion theorem](../exterior-promotion/Proof.md), §§1–3 (IT).

## 1. Parameters and the two characters

Take $s\ge2$, $q=a+s$, $1\le g\le s$, $b=a+g$, $\lambda\vdash ab$ with $\lambda_2=q$, padded to $a$ rows. Longer labels have zero source by Pieri. Write
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
 N=\lambda_1-q,\qquad E=\#\{2\le i\le a:\lambda_i=q\},
$$
$$
 \sigma=(q-\lambda_a,\ldots,q-\lambda_2),\qquad
 \theta=(q^g,\sigma),\qquad A=|\theta|=sb+N.
$$
Then $|\sigma|=(s-g)a+N$, $\ell(\sigma)=a-1-E$ and $\ell(\theta)=b-1-E$. A larger initial gap can first be reduced to $s$ keeping the tail fixed by [fixed-tail stability](../singleton-angles/Proof.md), §1. The new first row is at least $q$ since the tail has at most $a-1$ rows of size at most $q$.

Use ordinary letters $V$ of sufficiently large dimension. Write $V_d=\operatorname{Sym}^d V$ and let $F^n$ be the symmetric power for even $q$, the exterior power for odd $q$. Its opposite is $F_*^n$. For integers $t,C$ let
$$
   L_{v,t,C}=H^0\left(F^v\left(\bigoplus_{t\le d\le C} V_d\right)\right).
$$
Here the cochain differential applies the simultaneous letter derivatives and wedges by the corresponding letter. The derivatives are projected to zero on generators at the minimum degree $t$. Cochains include their exterior letters in the total degree and type. The notation $C=\infty$ is allowed, since the degree in question is fixed. By OE §§A–B,
$$
                  S=[L_{a,s-g,\infty}]_\sigma,\qquad
                  T=[L_{b,s,\infty}]_\theta.                         \tag{1}
$$
Indeed the two complementary labels have length less than the number of sites and degrees exceeding the minimum by the same $N\ge0$. For a zero source minimum the ordinary simultaneous derivative kernel is already the centered model.

Fix $s\le C<q$ and abbreviate $L_v=L_{v,s,C}$. For a multiset $\beta$ of degrees $C<i\le q$, let $\ell(\beta)$ count entries, $|\beta|$ sum them, and set $W_\beta=\bigotimes_i F^{n_i(\beta)}V_i$, using the multiplicity $n_i(\beta)$ of $i$. Empty tensor products and $L_0$ are trivial lines. The cutoff hypothesis is
$$
                           (E+2)C\ge A+q .                            \tag{2}
$$
For fixed $s$, any failure of the comparison has $\lambda_1=O_s(a\log a)$ by [the all-height estimate](../all-height-excess/Proof.md), §5 (10), so $A=O_s(a\log a)$. Consequently for every fixed $\delta>0$ and $E\ge\delta a$, (2) holds eventually at $C=\lceil a^{1/10}\rceil$. It also holds there when $E/(a^{9/10}\log a)\to\infty$.

## 2. Target equality and source upper bound

For $d=s-g,\ldots,s-1$ use $n_d$ markers of degree $d$. Put
$$
                j=\sum_{d=s-g}^{s-1}n_d,\qquad k=a-j.
$$
Under (2) one has
$$
 \begin{aligned}
 T&=\sum_{\ell(\beta)\le b}[W_\beta L_{b-\ell(\beta)}]_\theta,\\
 S&\le\sum_{(n_d),\,\ell(\alpha)\le k}
  \left[\left(\bigotimes_{d=s-g}^{s-1} F^{n_d}V_d\right)W_\alpha
                      L_{k-\ell(\alpha)}\right]_\sigma .
 \end{aligned}                                                       \tag{3}
$$
Only $j\le a$ is allowed. The second line requires no cutoff hypothesis.

To verify the equality, filter by the sum of site degrees strictly above $C$, using subcomplexes where the sum is at most a specified integer. A derivative on any such site strictly lowers the sum. In the associated graded every high profile therefore gives its own complex with zero derivative on $W_\beta$. A site of degree greater than $q$ cannot contribute to type $\theta$ by Pieri, also with cochain letters present.

We recall the vanishing needed to lift all the terms, since the floor $s$ is arbitrary here. Let $v=b-\ell(\beta)$, and take a relevant low label $\eta\subseteq\theta$ of size $A-|\beta|$. For $P=\bigoplus_{i=0}^C V_i$ and $U=\bigoplus_{i=0}^{s-1}V_i$ the degree-$v$ quotient $F^v(P/U)$ has the resolution at index $l=0,\ldots,v$ with terms
$$
                       F_*^l U\otimes F^{v-l} P .
$$
The map transfers one generator of $U$ into $P$. Splitting the vector space $P$ along $U$ verifies exactness by the reverse transfer divided by the total positive $U$ count. Its anticommutator with the differential is the $U$ count before division. This works with either power convention. Since $U$ is derivative stable the maps commute with the simultaneous derivatives.

For each $p>0$ it suffices by long exact sequences to kill the type-$\eta$ cohomology in degree $p+l$ of each such term. This holds by vertical Pieri if $p+l>\ell(\theta)$. Otherwise
$$
   (v-l)C\ge(E+2-\ell(\beta))C
                \ge A+q-|\beta|=|\eta|+q.
$$
Filter the first factor by its letter degree to leave the simultaneous derivatives only on the second in the associated graded. Its relevant types $\xi$ satisfy $\xi\subseteq\eta$. As in P §2, the [capped Laplacian bound](../singleton-angles/Proof.md), §2.1, applies in both permutation characters. They are orthogonal summands of the full tensor power of the homogenized degree-$C$ sites, respected by the diagonal letter operators and their adjoints. In cochain degree $i=p+l$ the bound is
$$
                i((v-l)C-|\xi|+i)-i(\xi_1-1)>0.
$$
Thus every associated graded complex has zero positive cohomology in the required types. Successive long exact sequences of the finite filtrations now give the first line of (3).

For the source use the same high filtration. On its associated graded filter further by the ordered counts $(n_{s-g},\ldots,n_{s-1})$, keeping count lists lexicographically at least a specified list. This is derivative stable because every nonzero derivative landing below degree $s$ strictly increases that list. The surviving differential acts exactly on the low sites of degrees $s,\ldots,C$, with derivative out of degree $s$ discarded. Taking the graded pieces of the kernel only gives subspaces of those kernels, which proves the upper bound. This reasoning includes degree-zero markers. The factors on each profile in (3) follow from the ordinary direct sum rule, with no binomial coefficient.

## 3. Retaining a prescribed number of markers

Fix an integer $M\ge\sum_{d=s-g}^{s-1}d$, for example any $M\ge s(s-1)/2$. For every single input of (3) put $m=\min(j,M)$. There exist $m$ numbers $t_1,\ldots,t_m$ in $[s-g,s-1]$ and $g$ numbers $D_d$ in $[s+k,q]$, $s-g\le d<s$, depending only on the original marker counts, such that
$$
 \begin{aligned}
 &\left[\left(\bigotimes_{d=s-g}^{s-1} F^{n_d}V_d\right)
                 W_\alpha L_{k-\ell(\alpha)}\right]_\sigma\\
 &\hspace{6mm}\le
  \left[\left(\bigotimes_{i=1}^m V_{t_i}\right)
             \left(\bigotimes_{d=s-g}^{s-1}V_{D_d}\right)
                      W_\alpha L_{a-m-\ell(\alpha)}\right]_\theta .
 \end{aligned}                                                       \tag{4}
$$
All factors in the first two products on the right are **labelled**. They remain separate even if some degrees coincide with one another or with old degrees. The comparison holds in each low total degree with its prescribed shift.

To see this, start with $r_{s-g-1}=0$. If $j\le M$ set every $r_d=0$. Otherwise use
$$
 \begin{aligned}
  J_d&=n_d+r_{d-1},\\
  r_d&=(J_d-d)_+ \qquad(s-g\le d<s-1),\\
  r_{s-1}&=j-M .
 \end{aligned}
$$
In both cases use $J_d=n_d+r_{d-1}$. Each stage has $0\le r_d\le(J_d-d)_+$. Indeed, when $j>M$ the earlier stages have left $\sum_{d<s-1}(J_d-r_d)\le\sum_{d<s-1}d$, giving $J_{s-1}-(s-1)\ge j-M$. Take $J_d-r_d$ occurrences of degree $d$ for the $t_i$ and put $D_d=q-r_d$. Telescoping gives $\sum (J_d-r_d)=j-r_{s-1}=m$. Since $r_d\le j$, every $D_d$ is at least $s+k$. In particular
$$
 \sum_i t_i+\sum_d D_d
                =gq+\sum_d d n_d-s(j-m).                             \tag{5}
$$

Evaluate in the purely odd alphabet of dimension $q$ as in OE §C. Then $V_d$ becomes $\Lambda^d B$ for $B=\mathbb C^q$. Equal sites have symbol parity $q+d$ modulo two, so the two adjacent symbol degrees have opposite parities. The exact transposition takes $\sigma$ to $\sigma'$ and $\theta$ to $\theta'=\sigma'+(g^q)$. These labels survive. The cochain differential is the collected odd directional contractions, so taking the joint kernels commutes with transposition.

Use one $\det B$ at each stage. Apply IT with threshold $d+1$, with $J_d$ positions of degree $d$ and the old degree-$(d+1)$ positions, and take $r_d$ derivatives in the insertion map. The two groups together have size at most $a\le q$, since this count excludes earlier retained markers and all earlier residual determinant factors. The basic form of IT therefore makes this injective. On twisting the coefficient $\Lambda^{r_d}B^*$ by the new determinant it becomes $\Lambda^{D_d}B$. Keep this separate, and also set aside the remaining $J_d-r_d$ markers. A zero insertion just keeps the determinant as it is. A marker group can be split into labelled factors injectively by the ordinary or alternating polarization, with multiplication back giving a nonzero scalar.

Only the last stage meets the active low-site algebra. On the ambient space, distinguish the old degree-$s$ count $p$ just to check the injection. Each such component maps injectively by IT, and the resulting counts $p+r_{s-1}$ are still distinct. For preservation of the kernel work on the entire algebra, since individual $p$ components need not be in the joint kernel. Extend the active projected contractions to kill every marker. The anticommutator of an active contraction with the odd insertion derivation vanishes on each generator. Insertion sends a marker to a symbol of degree $s$, killed by a projected contraction. Contracting an active symbol never gives a marker. The anticommutator therefore vanishes everywhere by the derivation rule. The product of the $r_{s-1}$ insertion derivations thus preserves the joint kernel. The new low count is
$$
              k-\ell(\alpha)+r_{s-1}=a-m-\ell(\alpha).
$$
This proves (4) by returning to ordinary letters at the indicated labels. No injectivity claim on other labels lost in the odd evaluation is necessary.

For $j=0$, one can strengthen (4) to an additive bound by precisely the part of the first line of (3) with at least $g$ entries equal to $q$. In odd letters the top symbol has parity $2q$, hence is polynomial, and spans $\det B$. Multiplication by its $g$th power carries $W_\alpha$ injectively into $W_{\alpha\sqcup\{q^g\}}$ with the indicated twist. This is in the inert high factors of (3). Different inputs here have different outputs by removing $g$ full entries. These terms may therefore be reserved exclusively for $j=0$.

For $j>0$ the right-hand multiplicities of (4) must still be compared to actual target summands of (3). In particular the labelled factors in (4) have not yet been grouped into any new degrees, and the separate choices of the initial $(n_d),\alpha$ need not have disjoint images. There are at most $(a+1)^g$ initial count lists $(n_d)$ and at most $(M+1)^g$ when $j\le M$. The explicit formulas above fix every intermediate count given that list.
