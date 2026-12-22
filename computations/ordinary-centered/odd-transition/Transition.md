# The odd rectangle transition in ordinary Foulkes multiplicities

Research draft of 22 December 2026. The proof and the earlier arguments it uses await independent mathematical review. The unrestricted conjecture remains open.

## 1. The comparison through the transition

Work in characteristic zero. Write
$$
   \lambda=(ab-B-p,B,\nu)\vdash ab,\quad p=|\nu|,\quad h_i=\nu'_i,\quad
   M=\sqrt B,\quad H=\max\{M,a/\log a\},
$$
padding by zeros. We may assume $\ell(\lambda)\le a$, since otherwise the source vanishes. Set
$$
 \begin{gathered}
   S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\\
   D_c(n)=\sum_{i\le c}(n-2-h_i),\qquad t_s=\sum_{i>s}h_i,\qquad
   R_j(n)=n-D_j(n)-t_j .
 \end{gathered}                                                               \tag{1}
$$
Here $n-R_j(n)$ is the number of boxes in the symmetric difference of $\nu$ and the rectangle of height $n-2$ and width $j$.

**Theorem 1.** Fix $d\ge3$ and $A>0$, with $d$ integral. There are $C,a_0$ such that whenever $b\ge a\ge a_0$, the following conditions for some integer $c\ge0$ imply $S\le T$.
$$
 \begin{gathered}
       D_c(b)+t_{c+d}\le A H,\qquad \lambda_3\le H/C,\\
       \#\{i: CH\le h_i\le a-CH\}\ge3 .
 \end{gathered}                                                               \tag{2}
$$
There is no distance condition on the odd rectangles. In particular for $c=0$ the allowance after the first $d$ columns can be any fixed multiple of $H$ in this range. The number $c$ of nearly full columns may grow. The constants are implicit. [Corollary 9](Transition.md#12-two-intermediate-columns-on-one-side-of-the-transition) gives a version with two intermediate columns under an extra hypothesis.

[Two boundary diagrams](../two-boundaries/Boundaries.md), denoted D, left an interval $R_j(a+1)=O(M)$ around the transition. Here we cross this interval under the last two conditions of (2). The new method uses the groups on three intermediate letters in the course of summing the other groups. The two end diagrams can each have a row of length comparable with $M$ after transposition.

**Theorem 2.** Fix $d,A$ as above and positive $C_0,\xi$. Suppose along a sequence that $a\to\infty$, $0<b-a=o(a)$, $\ell(\lambda)\le a$, $p\ge\xi a$ and
$$
 \begin{gathered}
       a/(C_0\log a)\le M=o(a),\qquad D_c(b)+t_{c+d}\le AM,\qquad
                        \lambda_3=o(M),\\
       \text{the third largest of } \min\{h_i,a-h_i\}
                       \text{ divided by }M\text{ tends to infinity}.
 \end{gathered}                                                               \tag{3}
$$
Eventually $S\le T$. For a precise statement put $N(\theta)=\sum_i(i-1)\theta_i$. If no positive odd $j$ has $R_j(b)\ge M$, then $T>S$. Otherwise there is a unique such $j$. Define
$$
 \begin{aligned}
    \mu&=(h_{j+1},h_{j+2},\ldots),&
    \beta(n)&=(n-2-h_j,\ldots,n-2-h_1),\\
    H_j(n)&=j+N(\mu)+N(\beta(n))+\binom{R_j(n)}2
                         +{\bf1}_{j=1}(n-2-h_1),&
    n_0&=\begin{cases}a+1,&j=1,\\b,&j>1.\end{cases}
 \end{aligned}
$$
Then
$$
           T>S\ \Longleftrightarrow\ B\ge H_j(n_0),\qquad
                    T-S=1\ \text{if } B=H_j(n_0).                             \tag{4}
$$

**Example.** Take $4\mid a$, $b=a+1$, $M=\lfloor a/\log a\rfloor$ and $B=M^2$. Let the first three columns of $\nu$ have height $3a/4$, the fourth height $a/4$, and take any further diagram of size $\lfloor A M\rfloor$ in $o(M)$ columns, for any fixed $A>0$. Then $R_3(b)=-A M+O(1)$ and the other odd cuts are lower by order $a$. The gain is eventually strict.

**Deduction of Theorem 1.** Otherwise choose failures with both $C$ and $a$ tending to infinity. As in [D, Section 1](../two-boundaries/Boundaries.md#1-a-necessary-condition-for-a-failure), the earlier estimates on relative gap, quadratic second row, two boxes per factor and distributed shear imply $0<b-a=o(a)$, $M=o(a)$, $p\ge a$ and $M\ge a/(10^4\log a)$. Indeed $\lambda_3=o(H)=o(a)$. Now $H\le10^4 M$ so Theorem 2 applies after enlarging the allowance, a contradiction.

**Outline.** Work at an odd width attaining the largest $R_j$ in a single step. We combine the crossing terms at the full singleton diagrams before estimating any of them. The calculation gives a positive product when the empty count is large enough relative to the scalar radius. To prove that the remaining terms are negligible, use a second parameter conjugate to the empty count. For three or more intermediate columns a symmetric group on triples keeps this parameter strictly inside its range. We use a separate estimate at the first gain.

## 2. Choosing the odd width

Assume (3). Take one step from $n-1$ sites of degree $f+1$ to $n$ sites of degree $f=a+b-n$, $a<n\le b$, holding $B,\nu$ fixed and adjusting the first row. These differences sum to $T-S$. All first rows are legal since $p\le a\lambda_3=o(a^2)$ and $nf\ge ab$. Work along arbitrary sequences of steps, taking subsequences.

Among the $d$ columns after the first $c$, take limits of $h_i/M$ and $(n-2-h_i)/M$ in the extended reals. Adjoin the initial ones with bounded deficit ratio to the first $c$ and call the new width $l$. Put the final ones with bounded height ratio together with the tail. The $g$ positions between these sets are called intermediate. We have
$$
    g\ge3,\quad D_l(n)+t_{l+g}=O(M),\quad
     \min_{l<i\le l+g}\min(h_i,n-2-h_i)/M\to\infty.                             \tag{5}
$$
Here $g$ is fixed and $l\le\lambda_3=o(M)$ eventually. All three positions in (3) must be intermediate by the allowance and $n\ge a$.

Take an odd $j\ge1$ maximizing $R_j(n)$ and put $R=R_j(n)$. If $j<l$ or $j>l+g$, the sum of distances defining $n-R$ includes a term at least $n-O(M)$ and at least one intermediate distance much larger than $M$. Then $R/M\to-\infty$. Also two different odd cuts have sum divided by $M$ tending to $-\infty$ uniformly. Indeed at each position between the cuts the distances add to $n-2$. With four or more such positions this suffices, and with two positions at least one intermediate column outside contributes much more than $M$.

If $R/M\to-\infty$, the step is strictly positive by [D, Sections 2–8](../two-boundaries/Boundaries.md#2-the-letters-in-a-step). Only the step hypotheses there are needed. Equation D (6) follows from (5) and the negative bound at this $n$ since its test at each subset size uses $R_{l+|I|}(n)$. When $l=0$ the largest height is comparable with $a$ by $p\ge\xi a$. Thus the proof applies unchanged.

In the other cases take a limit of $R/M$ greater than $-\infty$. We have $l\le j\le l+g$, hence $j=o(M)$. Use $\mu,\beta=\beta(n)$ as in Section 1. They have a fixed number $g_+,g_-$ of intermediate entries first, with $g_+=l+g-j$, $g_-=j-l$. Denote the intermediate parts by $\alpha_+,\alpha_-$ and the remainders by $\tau_+,\tau_-$. Then
$$
   |\mu|+|\beta|=n-R,\qquad
   |\tau_+|+|\tau_-|\le C_1 M,\qquad
                     \ell(\mu)+\ell(\beta)=o(M).                               \tag{6}
$$
Here and below absent blocks are allowed.

**Exact input.** Take alphabets $U,W$ of lengths $\ell(\mu),j$, respectively. With $m=f-j+1$ and $A_F=(1,q,\ldots,q^{F-1})$, the group $(i,h)$ uses
$$
           \bigwedge^i U\otimes\bigwedge^h W,\qquad F=m-i+h .
$$
A diagram $\rho$ gives $|\rho|$ sites, its Schur functor on this space and scalar $s_\sigma[A_F]$, with $\sigma=\rho$ when $i+h$ is odd and $\sigma=\rho'$ when $i+h$ is even. Multiply the sum of these list products by
$$
   (1-q)\ \frac{\prod_{u\in U,w\in W}(1-uw)}
                {\prod_u(1+u)(1+u/q)\prod_w(1+w)(1+qw)} .                     \tag{7}
$$
Take the coefficient at $n$ sites, $q^{B-j}$, and characters $s_\mu(U),s_\beta(W)$. This is the new multiplicity by [Beyond two columns, Section 2](../deficit-strips/Strips.md#2-a-step-and-its-pure-factor), denoted E. The two alphabets before transposition together with the binary letters need at most $2+h_{j+1}+n-2-h_j\le n$ positions. The old side uses one fewer site, lengths increased by one and $\beta-(1^j)$. The pure group $(0,j)$ has character $(\det W)^r$ at count $r$. Pair $r$ with the old $r-1$. The transverse multiplicities agree and the old to new pure scalar ratio is
$$
                                \frac{1-q^r}{1-q^{f+1}} .                     \tag{8}
$$
This includes a missing old term at $r=0$, and all old terms occur. The empty group $(0,0)$ is exterior. At order $k$ its scalar is $e_k[A_m]$ with initial exponent $\binom k2$.

Expand the fraction in (7). A term is
$$
  (-1)^{a_0+a_1+b_0+b_1+|\pi|} q^{b_1-a_1}
      h_{a_0}(U)h_{a_1}(U)s_\pi(U)
      h_{b_0}(W)h_{b_1}(W)s_{\pi'}(W).
                                                                                \tag{9}
$$
Here $h_i,e_i$ on alphabets denote complete and elementary functions. Call $u=a_0+a_1+b_0+b_1+2|\pi|$ its degree. We will reserve $u$ for this integer below. The mixed factor has just one minus sign per pair.

With $n_{ih}$ the counts on groups of degree $i+h\ge2$, called multiple groups, the actual empty count is
$$
                 k+u,\qquad
                  k=R+\sum_{i+h\ge2}(i+h-1)n_{ih}.                            \tag{10}
$$
This follows by counting sites and letters, on the new side of the matching. In particular if $R/M$ tends to a limit greater than $\sqrt2$, both multiplicities vanish eventually. The crossing monomial can save only $O(a)=o(B)$ levels, so the empty cost alone forbids any term. This applies to the old side since its pure order is changed without changing the empty count.

## 3. Lists that receive the signed terms

Henceforth $R=O(M)$. Only terms with $k+u\le2M$ can contribute for large $a$, by the same cost bound. In particular
$$
                 |k|+u+\sum_{i+h\ge2}(i+h)n_{ih}=O(M).                         \tag{11}
$$
Every scalar length is $a+o(a)$, all scalar shapes have height $O(M)$ and fit, and the hook-content formula gives every numerator exponent at least $a-o(a)$. The pure count is $O(M)$ unless $j=1$. In that case $h_1=(p+R-2)/2\gtrsim a$ and $r\le n-2-h_1\le(1-\xi')a$ for some $\xi'>0$.

A receiving list keeps all the multiple groups fixed and multiplies (9) into the two singletons before transverse extraction. Write $\theta_+,\theta_-$ for the resulting singleton diagrams. Their scalar diagrams are the same since singletons are symmetric. For example on $U$, given the original $\rho_+$ the multiplicity factor is
$$
                  [s_{\theta_+}]s_{\rho_+} h_{a_0} h_{a_1}s_\pi .
$$
There is the corresponding factor on $W$. Each receiving list is counted with its full transverse multiplicity. This is an exact regrouping by multiplication of Schur characters. It includes lists with $k<0$ when $k+u\ge0$. These have no unsigned term.

The two diagrams have the form
$$
                      \theta_\pm=(\eta_\pm,\chi_\pm),                         \tag{12}
$$
where $\eta_\pm$ are their first $g_\pm$ rows. Indeed $\theta_+\subseteq\mu,\ \theta_-\subseteq\beta$ by the product rule and they omit only $O(M)$ boxes by (11). Thus all rows of $\eta_\pm$ divided by $M$ tend to infinity, and $\chi_\pm\subseteq\tau_\pm$. At least one singleton row has length comparable with $a$ by (6). These bounds hold also before inserting (9).

Write $E_1$ for the sum of $N(\sigma)$ over all nonempty groups on the receiving list and $r$ for its pure order. Set
$$
               E_0=E_1+\binom{k_+}2,\qquad K=B-j-E_0-r,\qquad
                            k_+=\max(k,0).                                    \tag{13}
$$
If $j=1$ the actual pure count is $r$ minus the number of $W$ letters in (9). Formula (8) and the content exponents show that the matched difference before $1-q$ begins at the new initial power shifted by the actual pure count, including the Laurent monomial. After this leading factor the multiplier is one up to degree $\xi'a-o(a)$, decreasing $\xi'$ if necessary. Since the heights of the singleton diagrams are $o(M)$, removal of $u$ boxes saves only $u\,o(M)$ in initial cost. Every potentially contributing list therefore satisfies
$$
                   E_0\le B+o(B).
                                                                                \tag{14}
$$
When $k\ge\kappa M$ for some fixed $\kappa>0$, a term of degree $u$ starts at least $u(k-o(M))$ levels later than the unsigned term by (10). In particular the contribution is zero for $K<0$.

## 4. Small remaining indices

**Lemma 3.** For any fixed $\kappa>0$, if $k\ge\kappa M$ and $K=o(B)$, a receiving list of positive transverse multiplicity eventually contributes positively for $K\ge0$, and contributes its transverse multiplicity for $K=0$.

**Proof.** For $0\le K<k/2$ only the unsigned term occurs. Up to this index the coefficient is that of the inverse hooks after $1-q$ cancels one hook of length one. The empty and long singleton groups together supply at least two hooks of length one, proving the claim.

For $K\ge k/2$ we give the details of applying [E, Sections 7–8](../deficit-strips/Strips.md#7-a-scalar-estimate-at-the-boundary). Put $q_0=e^{-1/L}$. Let $Q$ be the new unsigned scalar product and $Z=(1-q)q^{-E_0}Q$, and write $Z_\infty$ for $Z$ without the content numerators. For $1\ll L=o(M)$ the mean $m(L)=q\partial_q\log Z(q_0)$ and variance $V=(q\partial_q)^2\log Z(q_0)$ satisfy
$$
           c_2 L^2\le m(L)\le C_2(L^2+ML),\qquad
           c_2 L^3\le V\le C_2(L^3+ML^2).                                     \tag{15}
$$
The normalized empty rectangle has sides $k\asymp M$ and $m-k\sim a$. It provides the lower bounds and angular decay by its hooks in $[L,2L]$. Each of the first $g_\pm$ rows of a singleton has distinct hook lengths. There are only $O(M)$ more boxes, including all multiple groups, giving the other terms of the upper bounds. The $O(a)$ content factors have exponents at least $a-o(a)$ so their log derivatives in orders $i=1,2$ cost $o(L^{i+1})$.

If $m(M^{1/4})\le K$, choose $L\ge M^{1/4}$ with $m(L)=K$, so $L=o(M)$. The unsigned matched coefficient is asymptotic to $q_0^{-K}Z(q_0)/\sqrt{2\pi V}$ by E (32). In that proof the inverse hooks of length at most $L\log^2 a$ contribute at most $O(L\log^2 a)V$ to the third derivative, and the remaining tails are negligible. The empty rectangle supplies the angular bound. The matched multiplier after division by $q^r$ differs from one by $O((1+a/L)e^{-(a-r-o(a))/L})$ on the central arc by (8) and the change of alphabet lengths. This bound still tends to zero for $r\le(1-\xi')a$. The whole-circle bound for a crossing term uses the same estimate on absolute changes at the positive real point, keeping the complex empty factor for decay as in E (33).

If $m(M^{1/4})>K$, take $L<M^{1/4}$ with the mean of $Z_\infty$ equal to $K-\lfloor M^{7/8}\rfloor$. Its tilted variance is $O(aL^2)$, and the coefficients are nondecreasing by the surviving hook of length one. The concentration argument of E (34) gives a lower bound $q_0^{-K}Z_\infty(q_0)\exp(-o(M/L))$ for the unsigned matched coefficient. Indeed $M^{7/8}$ dominates the standard deviation and the log loss on shifting the index by $2M^{7/8}$ is $o(M/L)$. The numerator and matching errors cost $O(a e^{-(a-r-o(a))/L})$ in relative absolute bounds against the real inverse product.

In both cases a crossing term relative to the unsigned gain costs at most $\exp(o(M/L))$ times the ratio of its actual real scalar to the unsigned one, including the pure powers and Laurent shifts. In the first case this uses $\sqrt V/L^{3/2}=O(\sqrt{1+M/L})$ and the empty rectangle at $k+u$.

Each additional empty site costs at most $2e^{-k/L}$. The sum of singleton removal ratios per box is $\exp(o(M/L))$. To see this for a removal in an intermediate row, its last column meets only the bounded number of intermediate rows, and the distinct shortened hooks in its row telescope against the deleted hook. For a removal in the remaining shape $\chi$ of size $v=O(M)$, the hooks in the intermediate rows cost at most $2^g$. By the hook formula the remaining cost is at most
$$
                    2 e^{\ell(\chi)/L}(1-q_0)v\,f^{\chi^-}/f^\chi
$$
apart from the bounded row offset in the exponent, where $f^\chi$ counts standard tableaux. Indeed the shortened hook ratios are bounded by the ordinary hook ratios. Use branching, $\ell(\chi)=o(M)$, and $\log(1+M/L)=o(M/L)$. This works after any $O(M)$ deletions by (12). For an upper bound on (9) replace each Schur function by ordered powers, summing the resulting deletion paths. The number of degree and shape choices is at most exponential in $u$, and Laurent and pure changes cost at most $e^{2u/L}$. Consequently the total relative cost for $u\ge1$ is at most
$$
                  \exp(o(M/L))\sum_{u\ge1} \exp(-u(k-o(M))/L)=o(1).
$$
This proves the lemma.

**The first gain.** If $R/M\to\sqrt2$, then (10) and the empty cost force $k\sim R$ and $k-R+u=o(M)$ for contributing terms. Thus $K\le o(B)$, with negative $K$ excluded by Section 3. The receiving list with only the empty group and the two singletons has multiplicity one and starts at $H_j(n)$ after matching. For $k=R+v$ with $v>0$, at most $2v$ letters are in multiple groups, so the decrease of singleton initial cost and pure order is at most $v\,o(M)$. The empty cost increases by at least $vR$. Thus this first list is unique. Lemma 3 gives a nonnegative step, strict exactly for $B\ge H_j(n)$, with gain one at equality.

## 5. A signed specialization for two singletons

We give a uniform calculation for $L\asymp M$. In this section take $q=e^{-1/L}$. A diagram $\theta$ has at most a fixed number of initial rows of arbitrary lengths $O(a)$, followed by $O(M)$ boxes, and $\ell(\theta)=o(M)$. Let $F\sim a$. For a symmetric function $P$ put
$$
       \mathcal S_\theta(P)=\frac{(P^\perp s_\theta)[A_F]}{s_\theta[A_F]},
       \qquad
       a_i=1-q^{\theta_i-i+1},\qquad b_i=q^{i-\theta'_i}-1                     \tag{16}
$$
with $i$ running over diagonal boxes. Here $P^\perp$ is adjoint to multiplication in the Schur-orthonormal inner product. Let $\mathcal A_\theta$ denote the specialization on ordinary letters $a_i$ and odd letters $b_i$, so
$$
            \mathcal H_\theta(t)=
                    \sum_{v\ge0}h_v[\mathcal A_\theta]t^v
                         =\prod_i\frac{1+b_i t}{1-a_i t}.
$$
We have $0\le a_i\le1$, $\max b_i=o(1)$ and $\sum_i(a_i+b_i)=O(1)$, also for subdiagrams. The estimates follow by separating the fixed number of long rows and using the remaining size and the height bound.

**Lemma 4.** For each fixed homogeneous $P$,
$$
                      \mathcal S_\theta(P)=P[\mathcal A_\theta]+o(1).
                                                                                \tag{17}
$$
For every fixed $\epsilon>0$ there is a uniform $C_\epsilon$ such that
$$
                   \mathcal S_\theta(s_\pi)\le C_\epsilon(1+\epsilon)^{|\pi|}
                              \quad\text{for all }\pi.                        \tag{18}
$$

**Proof.** Use the exact rational identity (23) of [Pairing opposite symmetries, Section 7](../paired-alphabets/Paired.md#7-a-transform-for-strips-on-a-geometric-alphabet), called P below. For the infinite alphabet $A_\infty=(1,q,q^2,\ldots)$ and vertical removals $V_v=s_{\theta/(1^v)}[A_\infty]/s_\theta[A_\infty]$ it reads
$$
          \sum_v\frac{(-1)^v V_v y^v}
             {\prod_{j=0}^{v-1}(q^j+(1-q^j)y)}
                           =\prod_i\frac{1-a_i y}{1+b_i y}.
$$
For each fixed degree its triangular coefficient matrix tends to the corresponding diagonal sign matrix. Thus (17) follows for elementary functions. Passing to the finite alphabet costs a relative $1+o(1)$ by the content factors of the removed boxes. A bounded number of removals alters the two lists of parameters by $o(1)$ in total absolute difference, including loss of a diagonal box. Indeed each corner changes a row and a column by one, and $q^{-\ell(\theta)}=1+o(1)$. Iteration by Pieri gives (17) on products of elementary functions, hence in every fixed degree.

For horizontal strips the series $\mathcal H_\theta$ are uniformly bounded on every disk of radius below one. For vertical strips the transposed series $\prod_i(1+a_it)/(1-b_it)$ are uniformly bounded on every fixed disk eventually. By (17) and log concavity of strip ratios [P (15)](../paired-alphabets/Paired.md#5-uniform-bounds-for-the-paired-sums), the actual horizontal ratio at size $v$ is at most $C(1+\epsilon/2)^v$ and the vertical ratio at most $C$, including on all subdiagrams. For instance take a sufficiently large fixed index with coefficient below $(1+\epsilon/2)^v$ using a radius strictly between $(1+\epsilon/2)^{-1}$ and one. From constant coefficient one, log concavity gives the claim for every later index. Use a radius above one for the vertical assertion.

Choose a fixed integer $J$ with $C^{1/J}(1+\epsilon/2)\le1+\epsilon$, increasing $C$ to at least one if necessary. Split $\pi$ into its rows of length at least $J$ and the columns of the rest. Its Schur function occurs in the corresponding product of complete and elementary functions by Pieri. There are at most $|\pi|/J$ long rows and fewer than $J$ columns of the remainder. Since all ratios are nonnegative, multiplying the strip bounds proves (18).

**Corollary 5.** Take the two diagrams (12) and their respective scalar lengths. Write $\mathcal A_{\theta_+}=(a\mid b)$, $\mathcal A_{\theta_-}=(c\mid d)$ for the lists of parameters in (16), using local names for the four lists. For $0\le t\le t_0<1$, the sum over (9) of
$$
  (-1)^{u-|\pi|}t^u\,
       \mathcal S_{\theta_+}(h_{a_0}h_{a_1}s_\pi)
       \mathcal S_{\theta_-}(h_{b_0}h_{b_1}s_{\pi'})
$$
is $\mathcal J(t)+o(1)$, where
$$
   \mathcal J(t)=
     \mathcal H_{\theta_+}(-t)^2\mathcal H_{\theta_-}(-t)^2
     \frac{\prod_{i,j}(1-t^2 a_i c_j)\prod_{i,j}(1-t^2 b_i d_j)}
          {\prod_{i,j}(1+t^2 a_i d_j)\prod_{i,j}(1+t^2 b_i c_j)}.               \tag{19}
$$
It is uniformly bounded away from zero. Even after taking absolute values the tails in $u$ are uniformly geometric.

Indeed iterate (18) on remaining diagrams with $\epsilon$ small. The choices at degree $u$ grow subexponentially since $\prod_{i\ge1}(1-r^i)^{-1}<\infty$ for each fixed $0<r<1$. This gives the tail bound. In bounded degree apply (17). The two pairs of complete functions give the squared factors and dual Cauchy with variable $-t^2$ gives the quotient. For the limiting series the same tail bound follows by the strip estimates on the specialized alphabets, or by absolute convergence at a larger $t_0<1$ using dual Cauchy with positive argument. All logarithms of the positive factors in (19) have bounded total absolute value by the bounds after (16).

## 6. A positive range for individual lists

For $k\ge0$ use $Q$ for the new unsigned scalar product including the empty factor. When $K\ge\epsilon B$ for a fixed $\epsilon>0$, let $x_\ast=1/L_\ast$ minimize $e^{(B-j-r)x}Q(e^{-x})$. Put $q_\ast=e^{-x_\ast}$ and
$$
 V_\ast=(q\partial_q)^2\log Q(q_\ast),\qquad
            G=\frac{(1-q_\ast)q_\ast^{-(B-j-r)}Q(q_\ast)}
                              {\sqrt{2\pi V_\ast}} .                           \tag{20}
$$
Then $L_\ast\asymp M$ and $V_\ast\asymp M^3$. Indeed the long singleton row gives mean above its initial cost of order $L^2$ and variance of order $L^3$ at $L\asymp M$. There are boundedly many such rows and all remaining boxes number $O(M)$. They add at most $O(ML)$ and $O(ML^2)$ respectively. Bracket $K$ by small and large fixed multiples of $M$ for $L$. This also proves the estimates when $k=0$.

**Lemma 6.** If $K\ge\epsilon B$ and
$$
                 k/L_\ast\ge\log 2+\epsilon,\qquad
                      t_\ast=\frac{1}{e^{k/L_\ast}-1},                         \tag{21}
$$
the total matched contribution of the list including all (9) is
$$
                        G\big(\mathcal J(t_\ast)+o(1)\big)                     \tag{22}
$$
before the common transverse multiplicity, with (19) evaluated at $q_\ast$.

**Proof.** At $q_\ast$ the consecutive empty ratios starting at $k$ are
$$
                      \frac{q_\ast^{k+i}-q_\ast^m}{1-q_\ast^{k+i+1}}
                                     \le t_\ast,\qquad i\ge0.
$$
For bounded $i$ they differ from $t_\ast$ by $o(1)$. The monomial and pure shifts cost at most $e^{2u/L_\ast}$. The ratio of real products summed over the two original singleton labels at fixed (9) is therefore bounded by the absolute summand of Corollary 5 with $t=e^{2/L_\ast}t_\ast$, which has a fixed margin below one.

We record why coefficient extraction preserves these estimates. The unsigned matched coefficient is asymptotic to (20) by [Fixed columns, Section 3](../fixed-columns/Fixed.md#3-scalar-estimates), called F. The long singleton has all but boundedly many hooks in $[L_\ast,2L_\ast]$ in a row of length comparable with $a$, since the end of that row can meet only the bounded number of other long rows. The other boxes give third log derivative $O(M^4)$ in total by the hook-content formula. The numerator lengths are at least $a-o(a)$. On the central arc $|\arg q|\le L_\ast^{-7/5}$ the matching gives $q^r(1+o(1))$ as in Lemma 3. Off that arc the long row or the empty rectangle gives exponential decay in $M^{1/5}$, against at most the polynomial $q_\ast^{-r}$ and bounded changes in lengths. For the empty rectangle here $k$ may be less than $2L_\ast$ but it is bounded below by a positive multiple of $L_\ast$. Use a fixed shorter proportional interval inside $[1,k]$ in the proof of F (11). This applies also to $k+u\le2M$ and gives an absolute integral bound of constant times the real product times $(1-q_\ast)M^{-3/2}$ after the common scalar and pure powers. Thus Corollary 5 controls all large degrees.

For bounded $u$, the changes to the first two log derivatives are $O(a)$ and $O(a^2)$ by adjacent hook ratios. In detail only $O(a)$ hooks change by one per deletion, and the changes per hook are $O(1),O(L_\ast)$ respectively by differentiation in its length. Initial powers, content changes and empty ratios also satisfy these bounds. Since $a=o(M^{3/2})$, the same radius gives the relative Gaussian estimate for every such term. The real scalar ratios therefore sum as in Corollary 5. For this argument one may include terms with $k+u>2M$ at bounded $u$ only if $k$ is within bounded distance of $2M$, impossible by the cost in (13). The tail bound gives (22).

The rest of the proof shows that the remaining lists either have the sign of Lemma 3 or are negligible. The issue is that $k$ is determined separately on every list and (21) need not hold on all of them.

## 7. The second parameter and the paired reference

Assume now $R/M$ has a finite limit strictly below $\sqrt2$. We use a real parameter $s>0$, writing $z=e^s$, $t=e^{-s}$, as well as $x=1/L>0$ and $q=e^{-x}$. In the estimates the empty group has weight $z$ per site. A multiple group of total degree $p_0$ has weight $t^{p_0-1}$ per site. Together with $t^R$ these factors multiply to one on an unsigned list by (10). For a term (9) there is an extra $t^u$ on the bounding side, since the empty count is $k+u$.

**Separating the singleton rows.** Split $U=(X_+,Z_+)$, $W=(X_-,Z_-)$, with $X_\pm$ the intermediate blocks and $Z_\pm$ the remainder. Keep the full multiple group diagrams $\rho$. In the transverse multiplicity of a receiving list the singleton factors can be replaced by
$$
                      s_{\eta_\pm}(X_\pm)s_{\chi_\pm}(Z_\pm)
$$
when extracting the split targets $\alpha_\pm,\tau_\pm$. Indeed the alternating factors across each split multiply $s_{\theta_\pm}$ by $\prod_{x'\in X_\pm,z'\in Z_\pm}(1-z'/x')$. Expand the Weyl numerator in the first $g_\pm$ rows of variables. The principal term is the displayed product. Every other term puts an exponent from an intermediate row into the $Z_\pm$ block, giving total degree at least the last intermediate row there, much larger than $M$. The remaining characters have nonnegative $Z_\pm$ degrees. This proves exactness after the signed products have been received.

Project the product of the multiple group characters and $s_{\chi_\pm}(Z_\pm)$ to $\tau_\pm$, keeping the $X_\pm$ character $V$. By adjunction, summing the transverse multiplicities over $\eta_\pm$ with weights $\dim\mathbf S_{\eta_+}X_+\dim\mathbf S_{\eta_-}X_-$ gives
$$
                  \dim V\,\dim\mathbf S_{\alpha_+}X_+
                                \dim\mathbf S_{\alpha_-}X_- .                 \tag{23}
$$
Indeed all constituents after dualizing $V$ and tensoring by the $\alpha_\pm$ are polynomial with every row still much larger than $M$, since the total multiple degree is $O(M)$. These labels satisfy the site count automatically by total degree in each alphabet and (10). Outside $\dim V$ all dimensions in (23) are polynomially bounded. Thus the comparison with $X_\pm=1^{g_\pm}$ costs at most a polynomial in both directions.

**Scalar replacement.** For a projected list with multiple diagrams $\rho$ and singleton remainders $\chi_\pm$, write
$$
    Q_\rho(x)=\prod_{i+h\ge2}s_{\sigma_{ih}}[A_\infty]
                      \prod_{\pm} s_{\chi_\pm}[A_\infty],\qquad
       H_0(q)=\prod_{j\ge1}(1-q^j)^{-1}.
$$
The dependence on the two $\chi$ is understood. The actual nonempty scalar differs from $H_0(q)^g Q_\rho(x)$ by a factor $\exp(o(M))$ at $L\asymp M$, uniformly on compact ranges of $L/M$. The finite content factors of $O(a)$ boxes cost $o(M)$ in the log. On the singletons the first $g_\pm$ rows have hooks containing every positive integer through a length much larger than $M$ except for boundedly many omissions. Indeed below these rows the maximum row length is $O(M)$. Their initial powers and the shifts of the lower rows cost $O(a/L)=o(M)$ in the log. These facts prove the replacement and also show that the initial power of $Q_\rho$ differs from $E_1$ by $O(a)$.

**Pairing.** Put
$$
    H(v)=\prod_{j\ge0}(1-vq^j)^{-1},\qquad
    E(v)=\prod_{j\ge0}(1+vq^j).
$$
After evaluation at the dimensions in (23), for every nonempty subset of the $g$ intermediate positions alone of size $p_0\ge2$ we have a one-dimensional transverse space. Its scalar sum is $H(t^{p_0-1})$ for $p_0$ odd and $E(t^{p_0-1})$ for $p_0$ even.

For each pair of nonnegative degrees $r_+,r_-$ with $r_++r_->0$, there is one copy of
$$
                W_r=\bigwedge^{r_+}Z_+\otimes\bigwedge^{r_-}Z_-
$$
for each subset $I$ of the intermediate positions. These spaces are the direct sum expansion of the multiple group spaces and the two small singleton spaces from (12). A copy uses $p_0=|I|+r_++r_-$ letters per site. Pair the subsets by toggling the first intermediate position, indexing each pair by its member $I$ without that position. Branch Schur functors over the sums and multiply the two characters in a pair on $W_r$, giving an output label $\omega$. The pair contributes the power $t^{(p_0-1)|\omega|}$ with $p_0$ taken on $I$, and the scalar
$$
    J_\pi(q,t)=\sum_{\xi,\psi} c_{\xi\psi}^\pi
              s_\xi[A_\infty]s_{\psi'}[A_\infty]t^{|\psi|}
          =\prod_{(i,j')\in\pi}\frac{q^{i-1}+t q^{j'-1}}
                                      {1-q^{\operatorname{hook}(i,j')}} .       \tag{24}
$$
Here $\pi=\omega$ if $p_0$ is odd and $\pi=\omega'$ otherwise. Formula (24) is the polynomial specialization $q^F=-t$ of the hook-content formula. Transposing both input labels when $p_0$ is even makes the first member ordinary and the added position always carries the extra $t$.

Let $\Omega$ retain all the pair outputs, and let $m_\Omega$ be the multiplicity of $\tau_+,\tau_-$ in $\prod\mathbf S_\omega W_r$. Put
$$
 \begin{aligned}
    R_\Omega&=R+\sum_{\rm pairs}(p_0-1)|\omega|,\\
    P_\Omega(x,s)&= e^{Bx-sR_\Omega} H_0(q)^g E(z)
           \prod_{p_0=2}^g F_{p_0}(t^{p_0-1})^{\binom{g}{p_0}}
                                   \prod_{\rm pairs}J_\pi(q,t),\\
     F_{p_0}&=H\ \text{for odd }p_0,\qquad F_{p_0}=E\ \text{for even }p_0 .
 \end{aligned}                                                               \tag{25}
$$
The sum of $|\omega|$ over the pairs is $O(M)$ by (6), and $|R_\Omega|=O(M)$ since $\sum (r_++r_-)|\omega|=|\tau_+|+|\tau_-|$.

**Positive paths.** We spell out the identity underlying (25). At fixed original diagrams and $\chi_\pm$ the dimension in (23) expands by the direct sum branching and the two character products, retaining multiplicities through the final projection to $\tau_\pm$. A path remembers the diagrams and these branching labels, including the counts on the intermediate-only subsets. For fixed $\Omega$ sum over all paths with multiplicities, initially with no restriction on the intermediate-only counts, and a separate integer $h\ge0$ for the empty order. Then
$$
 \sum_{\text{paths},\,h\ge0} e^{Bx} H_0(q)^g Q_\rho(x)
                       e_h[A_\infty]\, e^{s(h-k)}
                             =m_\Omega P_\Omega(x,s).                         \tag{26}
$$
Here $k$ is still the integer in (10). The sum over the original diagram in a direct sum branching is exactly the product of the individual scalar Schur functions, transposed throughout in exterior parity. This follows from the Littlewood–Richardson rule, also at fixed sizes on the copies. All fitting labels on the copies give only fitting original diagrams by the length bound in that rule. The two singleton remainders each have only one copy before pairing. Combining the pairs now gives (24). In (26) $h=k$ imposes the actual unsigned empty count, whereas the free sum lets us estimate deviations. All weights are nonnegative. Only paths of total multiple degree $O(M)$ will be returned to (23).
## 8. Which paired labels need an estimate

For every numerator cell of (24) choose its first or second term. Let $D$ be the sum of chosen $q$ exponents and $v$ the number of second choices, over all pairs. Define
$$
                I_\Omega=\min_{\rm choices}
                          \left(D+\binom{(R_\Omega+v)_+}2\right).               \tag{27}
$$
For a fixed small $\delta>0$ call $\Omega$ regular if $I_\Omega\le(1-\delta)B$.

**Lemma 7.** There are fixed $\kappa,\delta_0>0$ such that for every path out of a potentially contributing receiving list,
$$
    I_\Omega\le E_0,\qquad
                  k\le\kappa M\ \Longrightarrow\ I_\Omega\le(1-\delta_0)B .    \tag{28}
$$
For sufficiently small $\delta$ there is at least one regular $\Omega$ with $m_\Omega>0$.

**Proof.** Fix the total $v$ of the counts on the second members of the pairs in that path. Then $R_\Omega+v\le k$ by (10), the difference being the cost $\sum(p_0-1)n_{p_0}$ on intermediate-only subsets. At this $v$ the least $D$ in (24) is at most the initial exponent of $Q_\rho$, hence at most $E_1$. To see this, the branching and multiplication proving (26) are positive identities in $q,t$ with sizes on each copy retained until pairing. The original scalar occurs in the product on the copies, and the latter occurs at this $t$ degree in the pair sum, omitting the intermediate-only factors of nonnegative initial order. This proves the first inequality.

Suppose $k\le\kappa M$. Use the choices just found, with $D\le B+o(B)$ by (14). If $D\le3B/4$ the result follows for small $\kappa$. Otherwise there are fixed $c_3,c_4>0$ with at least $c_3 M$ cells of chosen exponent at least $c_4 M$, since the number of cells and each exponent are $O(M)$. The other exponent in each such cell is at most $\sqrt{C_1 M}$ by containment of its northwest rectangle. Switch $\lfloor\gamma M\rfloor$ of them, for a sufficiently small fixed $0<\gamma<c_3$. The cost $D$ decreases by at least $\gamma c_4 B/2$, whereas the final binomial is at most $(\kappa+\gamma)^2 B/2$. Choose $\gamma$ and then $\kappa$ small enough for a fixed saving. This proves (28) even for negative $k$.

Put the two target remainders on the pairs with $I=\varnothing$ for $Z_+,Z_-$ and nothing elsewhere. Then $R_\Omega=R$ and the first choices have $D=N(\tau_+)+N(\tau_-)=o(B)$ by (6). As $R/M$ has limit below $\sqrt2$, this proves the last assertion.

Fix $\kappa$ as above. By Lemma 3 there exists a sufficiently small fixed $\epsilon_0>0$ such that lists with $k\ge\kappa M$, $0\le K\le\epsilon_0 B$ contribute positively for all large indices of the sequence. Otherwise take a subsequence with $K=o(B)$ contradicting that lemma. Fix $\delta$ smaller than $\epsilon_0,\delta_0$ and small enough for the last assertion of Lemma 7. For any list assigned to a nonregular $\Omega$, (28) implies $k>\kappa M$ and $K<\epsilon_0 B$. It therefore contributes nonnegatively. When a list has several paths, allocate its entire matched sum in proportion to their multiplicities in (23), that is, divide each path multiplicity by $\dim V$. This convention makes the conclusion valid separately on the allocated fractions.

## 9. Two minimizing parameters

**Lemma 8.** For regular $\Omega$, the minimum of $P_\Omega$ on $x,s>0$ occurs at a unique point $(x_0,s_0)$ with
$$
                     L_0=1/x_0\asymp M,\qquad 0<c_5\le s_0\le C_5 .            \tag{29}
$$
The bounds are uniform over these labels. Here the subscript zero will always refer to the current $\Omega$.

**Proof.** Let $W(x)$ be the product of the inverse hooks in (24). At $x=1/M,\ s=1$ the log objective is at most $\log W(1/M)+O(M)$, by (25) and the convergent geometric sums. Choose a minimizing assignment in (27) and take the term $h=(R_\Omega+v)_+$ in $E(z)$ at its initial exponent. Its net $s$ exponent is nonnegative. Hence
$$
             \log P_\Omega(x,s)\ge
                    \delta B x+g\log H_0(q)+\log W(x).
$$
For $x\ge1/M$ the log hook product decreases from its value at $1/M$ by at most $C_1 M\log(Mx)$, since each derivative has magnitude at most $1/x$. For $x\le1/M$ it increases and $\log H_0(q)\gtrsim 1/x$. Thus on the sublevel set of the test point $L\asymp M$. Replacing $h$ in this bound by $h+\lceil M\rceil$ costs $O(M)$ in the log and gains at least $sM$, giving the upper bound on $s$.

For $g\ge3$ a subset of size three contributes the symmetric factor $H(e^{-2s})$. Its negative log derivative in $s$ has magnitude
$$
               2\sum_{i\ge0}\frac{1}{e^{2s+ix}-1}
                         \ \ge\ -2L\log(1-e^{-2s}) .
$$
The positive part of the $s$ derivative of the whole log objective is $O(M)$ for $0<s\le1$, from $|R_\Omega|$ and the empty factor $E(z)$. All other varying factors have nonpositive log derivative. Therefore $\partial_s\log P_\Omega<0$ for sufficiently small fixed $s$ throughout the range of $L$. This proves existence and the lower bound. Strict convexity follows from log convexity of positive sums of exponentials, with $H_0$ strictly convex in the log as a function of $x$ and $E(z)$ supplying positive curvature in the $s$ direction. This proves the lemma.

On a fixed relative neighborhood of these parameters the second log derivatives in $x$ and $s$ are $O(M^3)$ and $O(M)$ respectively. The infinite products satisfy these bounds by geometric summation, using the strict lower bound on $s$ for the multiple groups. In (24) each denominator adds at most $O(M^2)$ to the $x$ variance and each numerator is the sum of two monomials of $q$ exponents $O(M)$ and $t$ exponents zero and one. There are $O(M)$ such cells.

**Concentration in the empty count.** Use (26) as a probability distribution after normalization at $(x_0,s_0)$. The empty variable $h$ is independent of the path. Its mean is
$$
                \bar h=\sum_{i\ge0}\frac{1}{1+e^{ix_0-s_0}}
                         =L_0\log(1+e^{s_0})+O(1)                             \tag{30}
$$
by integral comparison. The $s$ derivative gives $\mathbb E k=\bar h$. For each fixed tolerance $\eta>0$ both $|h-\bar h|>\eta M$ and $|k-\bar h|>\eta M$ have exponentially small probability, meaning at most $e^{-c_\eta M}$. Indeed the log second derivative for each variable is bounded by that of the sum of the independent log generating functions for $h$ and $-k$. Apply exponential Markov bounds with small fixed positive and negative changes of $s$. The bounds hold on a common neighborhood by (29).

Consequently a fraction $1-o(1)$ of the mass on paths has $k=\bar h+o(M)$. On each such path the probability of $h=k$ is at least $e^{-o(M)}$. Indeed the consecutive ratios of the empty probabilities are $e^{s_0}q^h/(1-q^{h+1})$ with $q=e^{-x_0}$, bounded above and away from zero near the mean. A window of width $o(M)$ holds at least half the probability by the variance estimate, giving a point of inverse polynomial probability there. Comparing over $o(M)$ steps proves the assertion.

## 10. Returning to the prescribed degree

Fix a regular $\Omega$ of positive multiplicity and write $\mathcal R_\Omega=m_\Omega P_\Omega(x_0,s_0)$. We prove that a positive mass at least $e^{-o(M)}\mathcal R_\Omega$ in (22) survives the two exact constraints, and that any remaining contributions of uncertain sign are exponentially small relative to $\mathcal R_\Omega$. No bound on the number of paired labels is required.

**The scalar constraint.** At $h=k\ge0$ the weight per path in (26), before its multiplicity, is
$$
            W_k(x)=e^{Bx}H_0(q)^g Q_\rho(x)e_k[A_\infty].
$$
When $k=O(M)$ and $|k-\bar h|$ is at most a small fixed multiple of $M$, the actual unsigned objective
$$
                        U(x)=e^{(B-j-r)x}Q(e^{-x})
$$
differs from $W_k(x)$ by a factor $\exp(o(M))$ by Section 7 and the finite empty content factors. Indeed $k=O(M)$ implies the total multiple degree is $O(M)$ by (10). Thus every projected path can be returned to actual labels by (23), with the same estimates on each such label. At fixed degrees the total transverse multiplicity allocated to a path is between inverse polynomial and polynomial multiples of its path multiplicity. This follows from (23) and the proportional convention of Section 8.

For any fixed $\eta>0$ the total allocated unsigned objective at $x_0$ where $|(\log U)'(x_0)|>\eta B$ has an exponential loss relative to $\mathcal R_\Omega$. For positive derivative evaluate those same objectives at $x_0+y/M$ for a sufficiently small fixed $y>0$. By convexity they gain at least $\eta y M$ in the log. Their total there is bounded by $e^{o(M)}m_\Omega P_\Omega(x_0+y/M,s_0)$ using (26) just at $h=k$. By the variance bound and stationarity this has log gain at most $O(y^2 M)+o(M)$ over $\mathcal R_\Omega$. Use $-y$ for the negative derivative. The comparison holds also when the derivative test is imposed on the individual returned labels because the upper bound uses all of (23).

By (30) and the estimate for $h=k$, on $|k-\bar h|=o(M)$ the total allocated unsigned objective at $x_0$ is at least $e^{-o(M)}\mathcal R_\Omega$. These claims initially include $k=O(M)$ without a $2M$ cut. The long singleton row contributes at least a fixed multiple of $B$ to the mean above the initial exponent, uniformly at $x_0$. Hence a sufficiently small fixed derivative tolerance implies $K\ge c_6 B$ and in particular $k<2M$ by the empty cost. The actual log variance is bounded above and below by fixed positive multiples of $M^3$ in a fixed relative neighborhood by Section 6. It follows that $|x_\ast-x_0|\le C_6\eta/M$ on the derivative test $|(\log U)'(x_0)|\le\eta B$. The log loss in moving to $x_\ast$ is $O(\eta^2 M)$. For sufficiently small fixed tolerances on both the derivative and the empty count we therefore have
$$
             K\ge c_6 B,\qquad k/L_\ast\ge\log 2+c_7                           \tag{31}
$$
for fixed $c_6,c_7>0$ by the margin in (29)–(30). On a subset of mass at least $e^{-o(M)}\mathcal R_\Omega$ we can let the derivative tolerance tend slowly to zero. To see this, first use the lower bound at $h=k$ and then the exponential loss for each fixed derivative tolerance. Along these lists replacement of $U(x_0)$ by (20) costs only $\exp(o(M))$, including the polynomial factors. By (19) and Lemma 6 all lists in (31) are positive with their signs summed, and this subset supplies the claimed lower bound.

**Accounting for all signed terms.** It remains to justify the exceptional estimates after including (9). At $x_0$ use the real scalar bound on each term, initially including the absolute values of both orientations. The old pure factor costs at most two by (8), and the other finite alphabet extensions have the same infinite upper bounds as on the new side. We may also compare at their own finite lengths with the new list, since increasing all lengths costs $\exp(o(M))$ by the uniform numerator estimates. The factor $1-q$ costs at most two for coefficient bounds. Thus at each fixed $u$, after allocating the transverse multiplicity, we may majorize the absolute coefficient by the path weight of (26) at $h=k+u$ times
$$
          \exp(o(M))\, t^u e^{u/L_0}
          \sum_{a_0+a_1+b_0+b_1+2|\pi|=u}
            \mathcal S_{\theta_+}(h_{a_0}h_{a_1}s_\pi)
            \mathcal S_{\theta_-}(h_{b_0}h_{b_1}s_{\pi'}),                     \tag{32}
$$
where $t=e^{-s_0}$ and $q=e^{-x_0}$. In fact the path weight contains $e^{s_0 u}$, which (32) cancels. The powers of $q$ include the possible Laurent cost, and (16) accounts for exactly the original singleton diagrams. All other factors are covered by (23) and the scalar comparison in Section 7. This bound uses $e_h[A_\infty]$ directly, so it remains valid for $k<0$ provided $h\ge0$.

By (29) and Corollary 5 the expression after $\exp(o(M))$ is bounded by $C_7 e^{-c_8 u}$. In particular summing (32) against (26) over paths with $|k-\bar h|>\eta M$ has an exponential loss for each fixed $\eta>0$. On the complementary paths with sufficiently small fixed tolerance, $k/L_0$ has a fixed margin above $\log 2$. There the ratios $e_{k+u}[A_m]/e_k[A_m]$ give a geometric bound directly, so the sum of absolute terms allocated to each label is bounded by $\exp(o(M))$ times its allocated unsigned objective $U(x_0)$. The derivative loss proved above thus applies also to the signed sum. Taking the tolerances in (31), every remaining possible negative contribution is exponentially smaller than the lower bound from that equation.

Summing over regular $\Omega$ proves strict positivity since at least one has positive multiplicity. Nonregular fractions were already nonnegative by Lemma 7. Together with Sections 2 and 4 this proves the step comparison in every limiting regime of $R/M$.

## 11. Endpoints

The separation of distinct odd cuts in Section 2 holds along every sequence of steps and hence uniformly by subsequences. If no odd cut at $b$ is at least $M$, the last step has strict gain. All steps are eventually nonnegative, for otherwise a sequence of offending steps would have a subsequence covered by the preceding proofs.

If $R_j(b)\ge M$, that $j$ is unique and $R_j(n)\ge M$ throughout since $R_j(n)$ has slope $1-j$. Thus $j$ remains the maximizing odd index. It is $o(M)$ and $N(\mu)+N(\beta(n))=o(B)$ uniformly. Indeed at a step with $R_j(n)>0$ the cut must lie among $l,\ldots,l+g$ by (5), and (6) gives $O_g(a)+o(M)O(M)=o(B)$ for the sum. Sections 2, 4 and 10 therefore give strict gain exactly at $B\ge H_j(n)$, with gain one at equality. In the limits strictly below or above $\sqrt2$ this follows from the empty binomial term alone in the threshold, and at equality of the limit it follows from Section 4.

For $j=1$, $H_j(n)$ increases by one per step. For $j>1$ the increase $\binom j2$ of $N(\beta(n))$ is strictly smaller than the decrease of the empty binomial, since $R_j(n+1)\ge M$ and $j=o(M)$. Thus the minimum is unique at the endpoint $n_0$ of (4). Summing the steps proves Theorem 2.

## 12. Two intermediate columns on one side of the transition

**Corollary 9.** Theorem 2 also holds with $d\ge2$ and the second largest in place of the third largest in (3) if for some fixed $\epsilon_1>0$
$$
                           \max_{j\ge1,\ j\ {\rm odd}} R_j(b)\ge\epsilon_1 M .
                                                                                \tag{33}
$$
Consequently Theorem 1 holds with $d\ge2$ and two in place of three in (2) under (33), with the constants allowed to depend on $\epsilon_1$.

**Proof.** At every step the maximizing $R$ is at least $\epsilon_1 M$ by monotonicity. Two different odd cuts have sum at most four, by the two positions between them. Thus the positive cut of order $M$ is unique and stays fixed throughout the steps. Also (5) holds with $g\ge2$, and the chosen cut must lie in $[l,l+g]$. Section 2 needs no comparison for negative $R$ in this application.

Only the lower bound on $s_0$ in Lemma 8 requires a change for $g=2$. The empty and intermediate pair factors in (25) are $E(e^s)E(e^{-s})$. Their combined log derivative vanishes at $s=0$ and is $O(Ms)$ for $0\le s\le1$ on the range of $x$ in that proof. The paired numerators have nonpositive log derivative, and $-R_\Omega\le-\epsilon_1 M$ by (33). This gives the same strict margin from zero. The other steps of the proof apply without change. The sequential deduction of Theorem 1 uses the modified Theorem 2 with (33) retained.

This argument does not cover two intermediate positions throughout the interval. For $g=2$ and no boundary boxes, the model at $R=0$ has its exact minimum in $s$ at zero on the closed half-line. On actual equal columns $h_1=h_2$ and no others, $j=1$ gives $R=2$. The minimizing $s$ still tends to zero since the positive log second derivative of the two factors is of order $M$ near zero. Thus the margin in (29) can fail. The fixed-width comparison is available separately in [Fixed columns](../fixed-columns/Fixed.md#1-results).

## 13. Finite checks

The [endpoint test](endpoints.txt) extracts both multiplicities by a finite character recurrence. For $a=16$, $b=18$ and $h=(14,13,12,1,1)$, the steps first gain at 44 and 32 in that order. The endpoint difference first gains at 32 with value one. The following are the first indices, computed directly in order of increasing $n$. The final column gives the source and target multiplicities at the first endpoint gain.
$$
 \begin{array}{rrc|c|c|r}
 a& b& j & (h_1,h_2,\ldots)& \text{first indices}&(S,T)\\ \hline
 12&13&1&(10,3,2,1)&21&(3,4)\\
 14&16&1&(11,3,2,1,1)&25,\ 26&(16,17)\\
 14&15&3&(12,11,10,2,1)&23&(0,1)\\
 16&18&3&(14,13,12,1,1)&44,\ 32&(0,1)\\
 16&17&3&(13,13,12,2,1)&31&(0,1)
 \end{array}
$$
The [sign test](signs.txt) compares ordinary alternating coefficients and skew determinants at 100 rational specializations. It also illustrates (19) on two diagrams with long rows, of shapes $(6m,6m,m/2)$ and $(7m,m/3,m/3)$ for $q=m/(m+1)$ in local notation. The sum uses the full two singleton diagrams with the empty ratios replaced by powers of $t$. At $t=0.96$ and $m=1536$ this gives about $3.588\cdot10^{-6}$ versus $3.623\cdot10^{-6}$ in (19). The small size of this positive factor illustrates the need for a relative error estimate.

The [projection test](project.txt) compares both sides of the paired expansion before specializing the exponent of the second parameter, with both tied and separated targets.

The [numerical test](saddle.txt) solves the two mean equations, then computes the probability that $h=k$ by a separate convolution. For $M=384$, $g=3$, $R_\Omega=-2M$ and no boundary boxes it gives $s_0$ about $0.0481$ and probability about $0.00544$. The proof only needs a subexponential lower bound. These tests do not verify the asymptotic estimates. See the [internal review](REVIEW.md) for the ranges, dependencies and limitations.
