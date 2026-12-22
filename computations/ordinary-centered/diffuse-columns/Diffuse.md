# A positive factor for many extra boxes in ordinary Foulkes multiplicities

Research draft of 22 December 2026, in characteristic zero. This proof and its earlier inputs await independent mathematical review. The unrestricted conjecture remains open.

## 1. A comparison in the interior

Let $\lambda=(ab-B-p,B,\nu)\vdash ab$, $\ell(\lambda)\le a$, $p=|\nu|$, $M=\sqrt B$ and $h_i=\nu'_i$ with zero padding. Put
$$
                  S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Fix a positive integer $d$. The diagram of the extra columns is $\tau=(h_{d+1},h_{d+2},\ldots)$ of size $t$. Write
$$
                 R_j(n)=n-\sum_{i\le j}(n-2-h_i)-\sum_{i>j}h_i .
$$

**Theorem 1.** Fix positive constants $C,\xi$. Along a sequence with $a\to\infty$ suppose
$$
 \begin{gathered}
  0<b-a=o(a),\qquad a/(C\log a)\le M=o(a),\qquad p\ge\xi a,\\
           t\le CM,\qquad \tau_1+\ell(\tau)=o(M),\qquad h_d/M\to\infty,\\
          \max_{1\le j\le d,\ j\ {\rm odd}} R_j(a+1)/M\longrightarrow-\infty .
 \end{gathered}                                                               \tag{1}
$$
For some $0\le c\le d$ assume
$$
      b-2-h_i=o(M)\ (i\le c),\qquad (a-2-h_i)/M\to\infty\ (c<i\le d).           \tag{2}
$$
Then eventually $T>S$. In fact every step from $n-1$ sites of degree $a+b-n+1$ to $n$ sites of degree $a+b-n$, $a<n\le b$, has strict gain at the fixed second row and tail, adjusting the first row to total size.

**Example.** Take $4\mid a$, $b=a+1$, $M=\lfloor a/\log a\rfloor$, $B=M^2$, $d=4$, and for any fixed constant $A>0$ let $l=\lfloor\sqrt{AM}\rfloor$. Take
$$
                    \nu'=\big((3a/4)^4,l^l\big).
$$
Then $t/M\to A$ and both the number and the heights of the extra columns grow. The first four columns each miss approximately $a/4$ boxes. The theorem gives a strict gain for every such $A$. There is no effective onset.

**Why a new estimate is needed.** In [Extra boxes](../extra-columns/Extra.md), called E, the sum of absolute costs of moving letters was bounded by a geometric series in a constant times $t/M$. Here this ratio need not be small. Instead we compute the limiting signed sum on each regular diagram. It contributes a positive exponential factor bounded below even at large fixed $C$. The same proof needs an estimate for scalar shapes with a long column and a bound on paths of unbounded degree.

## 2. The signed character

Use the notation and [exact extraction of E](../extra-columns/Extra.md#2-separating-the-columns) with $s=d$. To make the grouping precise, take one step with $f=a+b-n$, $m=f-c+1$, $e=c\bmod2$, and use letters $X,Y,Z$ of ranks $g=d-c,c,\ell(\tau)$ and target diagrams
$$
       \alpha=(h_{c+1},\ldots,h_d),\qquad
       \beta=(n-2-h_c,\ldots,n-2-h_1),\qquad \tau .
$$
At a group $ilh$ take the transverse Schur character $\mathbf S_\rho V_{ilh}$ and scalar $s_\sigma[A_{m-i+l-h}]$ where
$$
 \begin{gathered}
 V_{ilh}=\bigwedge^i X\otimes\bigwedge^l Y\otimes\bigwedge^h Z,\qquad
 A_F=1+q+\cdots+q^{F-1},\\
      \sigma=\rho\ \text{if }c+i+l+h\text{ is even},\qquad
      \sigma=\rho'\ \text{otherwise}.
 \end{gathered}                                                               \tag{3}
$$
These diagrams contribute $|\rho|$ sites. In particular the empty count is $k=|\rho_{000}|$ and the pure count is $r=|\rho_{0c0}|$, equal to $k$ for $c=0$. Multiply by
$$
 (1-q)\frac{\prod_{x,y}(1-xy)}
                  {\prod_x(1+x)(1+x/q)\prod_y(1+y)(1+qy)}
          \prod_{z\in Z}\frac{\prod_x(1-z/x)\prod_y(1-zy)}
                                  {(1+z)(1+z/q)} .                              \tag{4}
$$
Here $x,y$ range over $X,Y$. Extract the three target shapes, $n$ sites and $q^{B-c}$. For the old orientation reduce $n$ and every entry of $\beta$ by one and increase all lengths by one. The two pure factors match at counts $r,r-1$ with old to new ratio $(1-q^r)/(1-q^{f+1})$, zero if $r=0$.

Expand only the last product of (4). Its terms have factor $(-1)^u q^{-u_1}$ and characters
$$
 \begin{gathered}
   h_{u_0}(Z)h_{u_1}(Z)\,
        s_\gamma(X^\vee)s_{\gamma'}(Z)e_w(Y\otimes Z),\\
        |\gamma|=v,\qquad \ell(\gamma)\le g,\qquad u=u_0+u_1+v+w .
 \end{gathered}                                                               \tag{5}
$$
The letters $h_i$ with an alphabet argument and $e_i$ denote complete and elementary functions. Call a list unsigned if $u=0$. We always keep the first fraction of (4) for the fixed-letter estimate. The mixed exterior factor on $X^\vee,Z$ in (5) uses the dual Cauchy identity.

Every contributing term has
$$
        u_0,u_1\le\tau_1,\qquad \gamma_1\le\ell(\tau),\qquad w\le|\beta| .
$$
Indeed we may project to the $Z$ label first, and the entire $Y$ degree is nonnegative. Hence uniformly $u=o(M)$. The sum of group sizes at $h>0$ is at most $t$, which may be comparable to $M$.

We use two kinds of diagrams. The scalar diagrams in (3) are on the finite geometric alphabets. The transverse diagrams are on the spaces $V_{ilh}$. Their distinction matters even for a group using just one letter. Write $f^\theta$ for the number of standard tableaux of $\theta$, and $d(\theta)=f^\theta/|\theta|!$. The letter $d$ without a diagram argument continues to denote the fixed number of columns.


## 3. Excluding long scalar columns

Choose a sufficiently small fixed $\delta>0$ with $C\delta<1/8$. Discard all lists in which some scalar shape at $h>0$ has height at least $\delta M$. We claim that in both orientations the absolute cost of the discarded lists is at most
$$
                                f^\tau\exp(-\omega(M)),                        \tag{6}
$$
where the positive quantity in the negative exponent divided by $M$ tends to infinity. Real absolute bounds in this section use $q_0=e^{-1/M}$.

**The loss from a single column.** Mark one offending group and let the first scalar column have height $v\ge\delta M$. Removing this column gives a smaller scalar shape $\xi$. By Pieri bound its original scalar by
$$
                           e_v[A_F]\,s_\xi[A_F]
$$
at the real point. Here $F$ is its alphabet length. On the transverse side use the corresponding inclusion in the tensor product of the smaller character and either $\bigwedge^v V_{ilh}$ or $\operatorname{Sym}^v V_{ilh}$ according to (3). This correspondence is one-to-one for fixed group, $v$ and smaller shape.

When extracting $\tau$ in $Z$, put $U=\bigwedge^i X\otimes\bigwedge^l Y$. We can bound the extra transverse factor by
$$
               \left(\frac{e_{\rm nat}(\tau_1+\ell(\tau))}{v}\right)^{2v}
                               (U\otimes Z^{\otimes h})^{\otimes v},                            \tag{7}
$$
in multiplicities, where $e_{\rm nat}=\exp(1)$. Here we have enlarged the single-site space by the exterior power inclusion.

To prove this version, put one $Z$ from each site into a separate block of $v$ slots. Use Schur–Weyl duality on this block. Its Specht label $\pi$ must be contained in $\tau$ by the Littlewood–Richardson rule, since all remaining $Z$ factors are polynomial. The hook formula gives
$$
               f^\pi\ge v!/(\tau_1+\ell(\tau))^v
                         \ge (v/(e_{\rm nat}(\tau_1+\ell(\tau))))^v .
$$
The symmetric or exterior power projects to trivial or sign under simultaneous permutations of the $v$ copies. On $[\pi]\otimes W$ for any remaining multiplicity space $W$, either projection has rank at most $\dim W/f^\pi$. This follows by counting copies in $W$ of the dual module or its sign twist. It holds on each isotypic multiplicity space for the remaining general linear actions. Dividing by $f^\pi\dim W$ proves the enlarged bound. Its factor is $\exp(-\omega(M))$ by (1), uniformly in the allowed $v$.

**Summation after enlargement.** We detail an absolute upper bound $f^\tau\exp(O(M))$ for the rest. Fix the powers in (5) and the first fraction of (4). The latter involves only boundedly many letters, and in a contributing term the degrees of its inverse factors are $O_d(a)$ by total block degree. Expanding them gives polynomial cost including $q_0^{-O_d(a)}$, since $a/M=O(\log a)$. The scalar extraction costs $\exp(O(M))$ from $q_0^{-B}$. The factor $e_v[A_F]$ costs at most $\prod_{i\ge0}(1+q_0^i)=\exp(O(M))$. For fixed letter groups $h=0$ use the polynomial number and dimensions of their diagrams at site counts at most $n$. Their normalized scalar products cost $\exp(O_d(M))$ by the inverse hook sums in [F, Section 3](../fixed-columns/Fixed.md#3-scalar-estimates), since each has bounded width or height. This bound includes the initial powers, which can only decrease the real value.

For the remaining groups with $h>0$, including the smaller group of the marked choice, sum all transverse and scalar characters by Cauchy. At each scalar level $j\ge0$ of a group, bound its symmetric or exterior power of order $l'$ by $l'$ ordered copies of the space. Each uses $h$ tensor factors of $Z$ and bounded dimension in the other letters. The total number of ordered sites is at most $t$, counting also the removed column. The sum of the scalar weights of the possible color counts is bounded by
$$
                 2^t\prod_{h\ge1,j\ge0}(1-2^{-h}q_0^j)^{-C_d}
                                           =\exp(O_d(M+t)).
$$
Take logarithms and sum the geometric series to see the bound. The factors of (5) cost at most another $\exp(O_d(t))$ in the fixed letters by ordered tensors, and their $Z$ factors can also be replaced by ordered copies. After keeping total $Z$ degree $t$, the multiplicity in $Z^{\otimes t}$ is $f^\tau$. Marked groups, column lengths and degrees in (5) have polynomially many choices since $\gamma$ has bounded length. Together with (7) this proves (6).

## 4. The fixed letters at the larger scale

Fix the diagrams at $h>0$ and the term (5). Extract the remaining polynomial labels on $X,Y$ as in [E (28)](../extra-columns/Extra.md#7-returning-the-extra-letters). In other words, sum over polynomial labels of the fixed part, weighted by the multiplicity of the three targets after tensoring with the chosen characters. Ignore the sign in (5) for now. Call these remaining labels $\lambda^0,\eta$ and the number of remaining new sites $N_0$.

All hypotheses of E (11) hold, with the last left side at most zero. Indeed $n-N_0\le t$, each entry of $\lambda^0$ differs from its initial value by $O(t)$, and $\eta\subseteq\beta$. By (1)–(2) both distances of every $X$ entry from the endpoints are much larger than $M$. When $c=0$ the largest entry is bounded below by a positive multiple of $a$. After flipping the deficit coordinates as in E, the worst odd distance test is bounded by
$$
                        \max_{j\le d,\ j\ {\rm odd}} R_j(n)+O_d(t+1).
$$
Use $R_j(n)\le R_j(a+1)$ and (1). This gives feasibility of the symmetric parity vertices alone in the real optimization of E (15).

The scalar factor supplied by the chosen data, with its initial power removed on the right, is
$$
                 D_0=q^{-u_1}\prod_{h>0}s_\sigma[A_F]
                            =q^{E_D}\widehat D,\qquad
          -o(M)\le E_D\le C\delta B,\qquad \sum_{h>0}|\sigma|\le CM.             \tag{8}
$$
The products here and below run over groups, not over the possible label choices. On the old side all lengths increase by one.

**The regular terms.** For the positive lists used after fixing the extra groups, omit the two letter corrections in (4) and the factor $1-q$. Let $Q$ be the new scalar product with (8) included and let $E_0$ denote its initial exponent. Use a small fixed $\epsilon>0$. Put $\zeta=\rho_{100}$, padded to $g$ rows. The tests at $\epsilon$ are
$$
          k\ge\epsilon M,\qquad \zeta_g\ge\epsilon M\ (g>0),\qquad
                             K=B-c-E_0-r\ge\epsilon B.                         \tag{9}
$$
Let $q_0=e^{-1/L}$ minimize $q_0^{-(B-c-r)}Q(q_0)$ on $(0,1)$ for a retained list. Write $V$ for the second log derivative $(q\partial_q)^2\log Q$ there. Define
$$
               G=\mathcal C_0\,
                    \frac{(1-q_0)q_0^{-(B-c-r)} Q(q_0)}{\sqrt{2\pi V}},        \tag{10}
$$
where $\mathcal C_0$ is [E (23)](../extra-columns/Extra.md#5-inverting-the-crossing-factors-on-the-fixed-letters) on this list. It is bounded above and away from zero.

**Lemma 2.** For the retained small-height data (8) the conditional difference is $(1+o(1))$ times the sum of (10) with its fixed part multiplicities over (9). This holds uniformly for the cutoffs $\epsilon,2\epsilon,3\epsilon$ when $\epsilon$ is sufficiently small. All these sums are positive. On the retained lists $L\asymp M$ and $V\asymp M^3$.

We give the changes to [E, Sections 3 through 6](../extra-columns/Extra.md#3-the-fixed-number-of-letters-with-extra-scalar-factors). In particular the logarithm of $\widehat D$ need no longer have variation $o(M)$ on the scale in use.

**Proof.** Write $x=-\log q_0$ temporarily and let $\mathcal H$ be the minimum in E (15), now with (8). By principal specialization, at $x\asymp 1/M$ the first three log derivatives of $\widehat D(e^{-x})$ are $O(M^{i+1})$ in orders $i=1,2,3$ on the disk of radius $x/2$. Each hook and content factor costs $O(x^{-i})$. Also, for $x\ge1/M$,
$$
              \log\widehat D(e^{-x})\ge
                     \log\widehat D(e^{-1/M})-CM\log(Mx).
$$
Indeed each inverse hook has negative log derivative of magnitude at most $1/x$ and each content numerator increases. For $x\le 1/M$ use monotonicity of the normalized polynomial in $q$.

The real array supported on symmetric types alone has a count comparable to $a$. Its long rectangle supplies log gain at least a constant times $\min(1/x,a)$ for small $x$. At $x=1/M$ the normalized fixed-letter products have log at most $O_d(M)$. Since $B-c-E_D\ge 3B/4$ eventually, the linear term in $x$ dominates the logarithmic loss for large $Mx$. This proves $x_\circ=1/L_\circ\asymp1/M$ for the minimum, and at that minimum
$$
           \mathcal H\ge (B-c-E_D)x_\circ+
                      \log\widehat D(e^{-x_\circ})+\kappa M                     \tag{11}
$$
for some fixed $\kappa>0$. The common factor (8) cancels in comparing fixed-letter arrays. In particular the maximizing exterior counts are $O(M)$.

The dual radii, singleton lower bounds, cuts and rounding of E, Section 4 now apply without change. The scalar derivatives in the mean comparison of two arrays have exactly the same additional term. For rounded lists the long symmetric row still gives normalized mean $\gtrsim B$ and variance $\gtrsim M^3$ at $x_\circ$. The extra normalized factors have nonnegative mean and variance. For any list passing (9) the exterior counts of fixed groups are $O(M)$, and a fixed symmetric count is comparable to $a$ since $N_0\sim a$. The normalized mean at $x=1/L$ for $L\asymp M$ lies between $c_1 L^2$ and $C_1(L^2+ML)$ by the long row and the hook sums. The constants work at any fixed multiple of $M$ for sufficiently large $a$. Thus $K$ is bracketed at small and large fixed multiples. The same upper derivative bounds and long row give $V\asymp M^3$ and third derivative $O(M^4)$. As in E (20) rounding provides a retained list with $G\ge a^{-C_2}e^{\mathcal H}$.

For the inverse on fixed letters retain E (21)–(24). The residual bound uses the real modulus of (8) at $L_\circ$. The residues after fixed-letter extraction, apart from (8), have only polynomially many Laurent terms with lowest exponent $-O_d(a)$. Evaluate them at $L_\circ$ itself. Their bound is
$$
             a^{O_d(1)}\exp((B-c-E_D)x_\circ)\widehat D(e^{-x_\circ}),
$$
giving the required saving by (11). For $K<3\epsilon B$ use $L=\sqrt{3\epsilon} M<L_\circ$ and bound the normalized product by $\widehat D(e^{-x_\circ})$. As in E, Section 6, the total cost is at most
$$
                    a^{O(1)} \widehat D(e^{-x_\circ})
                                   \exp(C_3\sqrt\epsilon M).
$$
The constants in the exponential are independent of $\epsilon$, so this too is negligible by (11). On both circles increasing the lengths in (8) costs a factor $1+o(1)$ since the lowest content exponent is $a-O(M)-o(a)$ and there are $O(M)$ boxes.

On the remaining lists the normal estimate E (25) has the same proof by the preceding derivative bounds and long row decay. On the central arc each increased length in (8) costs $O(L^{-1} e^{-(a-o(a))/L})$ per box in the relative change, thus $o(q_0^r)$ in total since $a-r\gtrsim a$. On the rest of the circle use the real bounds and the angular decay on a long fixed row. The derivative estimate for the multiplier in the case $r=k$ in E, Section 6 therefore still suffices. Each mixed strip from the first fraction in (4) costs $o(1)$ since $|\eta|\le|\beta|=o(M)$. This gives the equivalent with (10), proving the lemma.

In particular, subtracting the estimates at $\epsilon$ and $3\epsilon$ shows that the mass of the intervening lists is a vanishing fraction of the retained mass, uniformly in all data (8). The leading expression (10) does not depend on the cutoff.

**A reference contribution.** Put all $t$ boxes of $\tau$ on $001$ and use $u=0$. This is allowed since both dimensions of $\tau$ are $o(M)$. The corresponding sum of (10) is at least $f^\tau\exp(-O(M))$. In fact at $L_\circ$ the normalized Schur factor in (11) is bounded below by
$$
                 2^{-t} L_\circ^t f^\tau/t!\ \ge\ f^\tau\exp(-O(M)).
$$
Each content numerator is at least $1/2$, each hook denominator is at most the hook length divided by $L_\circ$, and transposition preserves $f^\tau$. Use the rounded list and (11). In particular (6) will be negligible on the scale of the unsigned sum.

## 5. Exact regrouping

Apply Lemma 2 and sum over intermediate labels as in E, Section 7. For each list all scalar weights and tests are independent of those labels. After this summation the transverse multiplicity is that of the prescribed triple in the tensor product including (5). We work initially with the leading terms (10), keeping their signs. Section 7 bounds the total absolute mass as well, so summation of the uniform relative errors will be justified.

Use the three groups $100,001,011$. Write their transverse diagrams on an unsigned list as $\zeta,\theta,\psi$ respectively. The last one is empty when $c=0$. We describe all lists that give this unsigned list after inserting (5). Use $c^\rho_{\xi\gamma}$ for a Littlewood–Richardson coefficient. In reverse, the original diagrams $\rho,\sigma,\pi$ of the three groups, in the same order, have multiplicity factor
$$
     c^\rho_{\zeta\gamma}\,
        [s_\theta]s_\sigma s_{\gamma'} h_{u_0}h_{u_1}\,
                       {\bf1}_{\psi/\pi\ {\rm vertical\ of\ size}\ w}.          \tag{12}
$$
Here $\ell(\rho)\le g$. The original empty count is $k+u_0+u_1+w$ and all other groups are unchanged. Thus for $c=0$ the pure count changes with $k$.

Indeed the factor $s_\gamma(X^\vee)$ acts by the adjoint tensor rule on $X$. There are no nonpolynomial labels in this operation on the retained lists since the last row is at least $\epsilon M$ and $v=o(M)$. In $Z$ use the ordinary product. On $Y\otimes Z$ use vertical Pieri before specializing. This gives **equality** of multiplicities after summing the receiving multiplicities with (12), including any repeated paths. All changed small groups have both scalar dimensions $o(M)$ on both sides since $\theta\subseteq\tau$ and $|\psi|\le|\beta|$. The long-column exclusions are therefore identical.

For the moment start each signed list at cutoff $\epsilon$. Its receiving lists pass (9) at $\epsilon/2$. Conversely every unsigned list at $2\epsilon$ takes all reverse terms (12) at cutoff $\epsilon$. To see this use $u=o(M)$ and a change of $O(M)$ in initial exponent per box. The exterior counts on the affected fixed groups are $O(M)$ when needed, and when the empty group is symmetric its initial power is zero. Thus $K$ changes by $o(B)$. All shapes in (12) fit, and the domain restrictions follow from the indicated sizes. Also, an unsigned list meeting the weaker cutoff but missing $2\epsilon$ can receive retained terms only from lists missing $3\epsilon$.

For unbounded degrees use the weight
$$
              M^{-5/2}\inf_{x>0} e^{(B-c-r)x}Q(e^{-x}),
$$
comparable to (10) by Lemma 2. Evaluating at the receiving minimizer bounds the ratio of signed to unsigned weights by a fixed constant times the corresponding real ratio of $q_0^r Q(q_0)$. For bounded degrees the ratio in (10) is in fact this real ratio times $1+o(1)$. We give details after the necessary scalar estimates.


## 6. Two scalar calculations

Fix an unsigned list at a regular cutoff and its $q_0=e^{-1/L}$ from (10). In this section scalar values are taken there. For a singleton on $X$ or $Z$ write $\omega^\natural=\omega$ for $e=1$ and $\omega^\natural=\omega'$ for $e=0$. The common scalar alphabet has length $F=m-1$.

**Small diagrams.** If $\theta\subseteq\tau$ and $\sigma$ is obtained by a corner deletion, then
$$
       \frac{s_{\sigma^\natural}[A_F]}{s_{\theta^\natural}[A_F]}
                 =\frac{1+o(1)}{L}\frac{d(\sigma)}{d(\theta)} .                 \tag{13}
$$
Indeed the change of initial exponent is $o(M)$ and the missing content numerator has exponent $a-o(a)$. For changed hooks compare $1-q_0^h$ with $h/L$. The log of their ratio has derivative $O(1/L)$ in $h$. There are $o(M)$ changed hooks, each changing by one. Use also $1-q_0\sim1/L$. This proves (13) uniformly, and the upper bound by twice its main term iterates along arbitrary paths. It holds with the corresponding alphabet and parity on $\psi$ as well.

For fixed $v,u_0,u_1$ put $l=v+u_0+u_1$, $N=|\theta|$. Then uniformly
$$
  \sum_\sigma [s_\theta]s_\sigma s_{\gamma'}h_{u_0}h_{u_1}\,
          \frac{s_{\sigma^\natural}[A_F]}{s_{\theta^\natural}[A_F]}
        =\left(\frac NL\right)^l\frac{f^\gamma}{v!\,u_0!\,u_1!}+o(1).            \tag{14}
$$
At $l=0$ both sides have leading value one. For $l>0$ and $N=o(M)$, bound the product of size $l$ by ordered copies, then apply (13) and branching. This gives at most $(2N/L)^l$.

Otherwise along a subsequence $N\gtrsim M$ and the two dimensions of $\theta$ are $o(N)$. For each fixed $\chi\vdash l$, restriction of the Specht module $[\theta]$ to the symmetric group on $l$ letters gives
$$
       \sum_{\sigma} c^\theta_{\sigma\chi}\frac{f^\sigma}{f^\theta}
                                      =\frac{f^\chi}{l!}+o(1).                 \tag{15}
$$
Here is a direct verification. Every nonidentity permutation on $l$ letters has normalized character tending to zero. Separate a cycle of length $s\ge2$ and write the other cycles as $\pi$, away from the point $N$. Use $J_N=\sum_{i<N}(i\,N)$. Its operator norm on $[\theta]$ is at most $\theta_1+\ell(\theta)$ by the content formula. To recall this formula, the sum of all transpositions acts by the sum of contents. This follows by comparing the next-to-leading coefficient of $s_\theta[1^z]$ from the hook-content and symmetric group character formulas. Subtract the same central sum in degree $N-1$ and use branching. The resulting eigenvalues are precisely the contents of removable corners.

Expand the normalized trace of $\pi J_N^{s-1}/N^{s-1}$. It tends to zero by the norm estimate. Except for $O_l(N^{s-2})$ words, the $s-1$ indices are distinct and avoid $\pi$, giving the prescribed cycle and remaining permutation. The exceptional words have absolute normalized trace at most one. This proves the assertion, hence (15) by character orthogonality and restriction.

Now expand $s_{\gamma'}h_{u_0}h_{u_1}$ in Schur functions and apply (13), (15). The factors from $d$ supply $(N)_{\downarrow l}/L^l$. The dimension of the induced symmetric group representation is $l!f^\gamma/(v!u_0!u_1!)$. This proves (14) by passage to subsequences.


**The positive singleton of fixed rank.** Set $H_i=\zeta_i+g-i$ and
$$
              A=\sum_{i=1}^g \frac{q_0^{(1-e)H_i}}{1-q_0^{H_i}},
                       \qquad P=\frac{q_0^{ek}}{1-q_0^k}.                      \tag{16}
$$
Both are bounded by the lower cutoffs. For fixed $v$,
$$
   \sum_{\gamma\vdash v} f^\gamma
          \sum_{\ell(\rho)\le g}c^\rho_{\zeta\gamma}
                           \frac{s_{\rho^\natural}[A_F]}{s_{\zeta^\natural}[A_F]}
                                     = A^v+o(1).                               \tag{17}
$$
For $g=0$ interpret the left side as zero for $v>0$, one at $v=0$. Indeed the sum counts ordered paths adding $v$ boxes at rank $g$, since $p_1^v=\sum f^\gamma s_\gamma$. We check a single step including collisions.

By the bounded-row hook formula [F (12)](../fixed-columns/Fixed.md#3-scalar-estimates), or its transpose, addition to row $i$ costs
$$
 \frac{q_0^{(1-e)H_i}}{1-q_0^{H_i}}
      \prod_{j\ne i}\frac{1-q_0^{|H_i+1-H_j|}}{1-q_0^{|H_i-H_j|}}+o(1).          \tag{18}
$$
For a forbidden addition the product vanishes. For a legal one the new inverse hook denominator is $1-q_0^{H_i+1}$ before approximation. Its initial power changes by $i-1$ or $\zeta_i$ in the two respective parities. The new content numerator tends to one, since in transposed parity the exterior size is $O(M)$. Each difference ratio is at most two. These bounds also give a uniform constant per addition on the paths of (12) including unbounded lengths, since $v=o(M)$.

On a subsequence group the indices by bounded differences of $H_i$, with every other difference divergent. Between groups the factors in (18) tend to one, and within each group $I$ the leading fractions are equal up to $o(1)$. The product there is asymptotic in additive error to the ordinary dimension ratio with increments one. In particular
$$
             \sum_{i\in I}\prod_{j\in I,\ j\ne i}
                       \frac{H_i+1-H_j}{H_i-H_j}=|I|.
$$
Indeed these are the residues of $\prod_{j\in I}(z+1-H_j)/(z-H_j)$, whose coefficient of $1/z$ at infinity is $|I|$. This proves (17) for one step. Bounded changes of the shape alter $A$ by $o(1)$, proving (17) by iteration. Each empty addition likewise costs $P+o(1)$ by E (18), and has bounded cost for the longer paths. When $c=0$ the change of the pure monomial per empty addition is $q_0=1+o(1)$.

**Changing the minimizing radius.** For bounded degrees in (12), logarithmic derivatives in $x$ of orders one and two of the changed scalar ratios are $O(a)$ and $O(a^2)$ at $x\asymp1/M$. For (18) and the empty count this follows directly from the finite factor ratios. In (13) each pair of adjacent hook factors has log derivative difference $O(1)$ and second log derivative difference $O(M)$, by differentiating $h/(\exp(hx)-1)$ and its $x$ derivative in $h$ for $h=o(M)$. The removed hook contributes $O(M)$ and $O(M^2)$. The initial and content terms obey the claimed bounds as well. Thus the minimizing arguments differ by $O(a/M^3)$ by the variance lower bound. The log cost of using the receiving argument is $O(a^2/M^3)=o(1)$. The variances differ by $o(M^3)$ by the same estimates and the third derivative bound. Finally the changes to the arguments of $\mathcal C_0$ tend to zero by the bounded shifts and $a^2/M^3=o(1)$. The prefactors in (10) have ratio $1+o(1)$, as claimed.

## 7. Summing the signs

For a receiving list passing (9) at $\epsilon/2$ consider the scalar ratios in (12), including the multiplicity factors and ignoring the signs. We need a uniform bound with an arbitrarily small tail in $u$.

For a diagram $\theta$ inside $\tau$, each fixed $D>0$ gives
$$
         \sum_{\theta/\sigma\ {\rm horizontal}}
            (D/L)^{|\theta|-|\sigma|}\frac{d(\sigma)}{d(\theta)}
           \le\prod_i(1-D\theta_i/L)^{-1}
           \le\exp(2D|\theta|/L) .                                             \tag{19}
$$
This is the [single inverse factor inequality](../short-suffix/Dual.md#2-a-single-inverse-factor), valid eventually since $\tau_1=o(M)$. Transpose for vertical strips using $\ell(\tau)=o(M)$. For $s_{\gamma'}$ use the coefficientwise Schur bound by $\prod_{i=1}^g e_{\gamma_i}$, by successive vertical Pieri. Consequently all the $Z$ removals in (12) are bounded by two horizontal and $g$ vertical strip sums. Apply (13), (19) successively, summing the lengths and dropping any ordering restrictions. All $X$ additions together cost at most a constant to the power $v$ since each choice costs a bounded amount and each $c^\rho_{\zeta\gamma}$ is bounded by the number of paths. The empty additions and monomial shifts cost at most a constant per letter. The vertical strip of size $w$ on $\psi$ can be bounded by ordered deletions at cost $(2|\psi|/L)^w$ by (13) and branching. It thus gives $o(1)$ in total for $w>0$.

Increasing $D$ to include another factor two per letter in all these bounds proves a uniform bound even after weighting by $2^u$. The infimum comparison after (12) transfers the bound to (10). In particular the unsigned leading mass controls the sum of absolute leading masses. The cost of $u>U$ relative to a given receiving list is $O(2^{-U})$.

**The exponential.** Take a receiving unsigned list at cutoff $2\epsilon$. For bounded $u$ first omit $w>0$ as justified above. Apply (14), (17) and the radius comparison. For fixed $u_0,u_1,v$ the signed contribution divided by the receiving weight is
$$
              \frac{(-NP/L)^{u_0+u_1}}{u_0!\,u_1!}
                  \frac{(-NA/L)^v}{v!}+o(1),\qquad N=|\theta|.
$$
This includes $q_0^{-u_1}=1+o(1)$. The limiting expression uses the current list parameters, which need not converge. By the uniform tail estimate the full signed multiplier is
$$
                         \boxed{\quad \exp\big(-N(2P+A)/L\big)+o(1).\quad}       \tag{20}
$$
It has a positive uniform lower bound since $N\le CM$ and $L\asymp M$. In particular the terms of positive degree need not be individually negligible.

By Lemma 2 the unsigned mass between cutoffs $\epsilon/2$ and $2\epsilon$ is negligible, taking the original $\epsilon$ small enough for both. The absolute bound applies also to the subset of paths actually reaching this range. Hence the endpoint of a cutoff makes no contribution to the leading equivalent. The total error from the conditional equivalents in Lemma 2 is negligible by the very same absolute bound, since (12) gives equality of the transverse multiplicities after summation. Finally (6) is negligible by the reference contribution of Section 4.

We have obtained a positive equivalent for the step difference. Sum (10) times (20) without its error over the unsigned lists at cutoff $2\epsilon$ with scalar heights as in Section 3, including their transverse multiplicities. This sum is strictly positive. The estimates hold on arbitrary sequences of steps satisfying (1)–(2), proving Theorem 1.

## 8. A numerical illustration

In a local scalar test take $g=1$, $\theta=(m_0^{m_0})$, $N=m_0^2$, $q_0=N/(N+1)$, $k=\zeta_1=N$, and use alphabet lengths $F=N(m_0+4)$ for the two singleton groups and $F+1$ for the empty group. Use $c=0,1$ in turn, and put $\psi=0$. These are parameters for the scalar ratios at a chosen evaluation point. We impose no target partition or saddle equation in this test.

The [calculation](exponential.txt) sums the signed real ratios in (12) through degree 24, or all available degrees if smaller. For $m_0=512$ the results are
$$
 \begin{array}{c|r|r|r}
        c &\text{absolute sum}&\text{signed sum}&\text{formula (20)}\\ \hline
        0&42.3451662&0.0236134&0.0236137\\
        1&15.5785254&0.0641880&0.0641886 .
 \end{array}
$$
The large cancellation is the reason for keeping the skew multiplicities in (14). The [grouping](grouping.txt), [hook ratios](ratios.txt) and [character checks](specht.txt) use exact arithmetic. See the [review](REVIEW.md) for the scope and limitations of the tests.

The proof requires both dimensions of the extra diagram to be $o(M)$ and its total size to be $O(M)$. A single extra row of order $M$, for instance, need not give (15). Nor does the lower bound in (20) stay uniform when $N/L$ is unbounded. These are restrictions of the argument.
