# A short third row in ordinary Foulkes multiplicities

Research draft of 21 December 2026. This argument uses earlier research drafts. The proofs and dependencies await independent mathematical review. No effective threshold or formal verification is claimed.

## 1. Statement

In characteristic zero put
$$
 \begin{gathered}
      b>a,\qquad g=b-a,\qquad\lambda=(ab-B-p,B,\nu)\vdash ab,\quad p=|\nu|,\\
               S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
 \end{gathered}
$$
Use zero padding. We may assume $\ell(\lambda)\le a$, since otherwise $S=0$ by Pieri.

**Theorem 1.** For each $\delta>0$ there exist $\epsilon>0$ and $a_0$ such that
$$
        \boxed{\quad a\ge a_0,\quad B\ge\delta a^2,\quad
                           \lambda_3\le\epsilon a\quad\Longrightarrow\quad S\le T.\quad}  \tag{1}
$$
There is no condition on the total area below the first two rows, the height or the gap. Together with the [height bound](../cycle-sums/Cycles.md#1-the-comparison), (1) would force a violation with $B\ge\delta a^2$ in large degree to have **both** a third row and a column of length at least a fixed positive multiple of $a$. The general conjecture remains open here.

We refer to [Column heights](../column-profile/Profile.md) as P and to the [cycle calculation](../cycle-sums/Cycles.md) as L. Theorem 1 of P requires $p\le Ca$ for some fixed $C$, with constants depending on $C$. To remove this condition consider a sequence of failures of (1) with $a\to\infty$ and $\nu_1=o(a)$. Such a sequence would exist if no uniform constants worked. By the [fixed relative gap argument](../relative-gap/Ratio.md#1-main-assertion-and-inputs) assume $g=o(a)$. By [linear deviation](../thin-classes/Thin.md#1-the-comparison) we can take integers $c$ with
$$
                        \sum_{i=1}^{b-2}|\nu_i-c|=O(a).                        \tag{2}
$$
A bounded subsequence of $c$ gives $p=O(a)$, excluded by P. Thus $c\to\infty$ and $c=o(a)$ by (2) and the third row hypothesis. In particular $p=o(a^2)$. Pass to subsequences with
$$
             B/a^2\to v\in(0,1/2],\qquad cg/a\to\theta\ge0 .
$$
The last $g$ padded zeros in (2) give $cg=O(a)$.

The new step is to use the two diagrams of changes from $c$ at the same time. After transposition the target has $g$ extra boxes in **each** of the $c$ deficit rows. On the bulk of these rows the dimension gain per box tends to infinity. It will be enough to control the rest of the logarithm to order $cg$ at sublinear total change, or to order $a$ if $\theta>0$.

## 2. A choice of center

By changing $c$ by $O(1)$ we can require that $\nu_i=c$ for at least $\zeta a$ indices for a fixed $\zeta>0$. Indeed at least half the entries are within a bounded interval about the old $c$ by (2). Choose a most frequent length in this interval. The new center still satisfies (2) and has the same $\theta$. Fix its parity on a subsequence.

Write $(n,f)=(a,b)$ for $S$ and $(b,a)$ for $T$. Form partitions of positive changes and reversed deficits, then transpose both. The resulting row lengths are
$$
     \sigma_i^+=\#\{r\le n-2:\nu_r\ge c+i\},\qquad
     \sigma_{n,i}^-=\#\{r\le n-2:\nu_r\le c-i\}\quad(1\le i\le c)
                                                                                \tag{3}
$$
with the first formula used for all $i\ge1$ and the second padded by zeros thereafter. In particular
$$
     \sigma_b^-=\sigma_a^-+(g^c),\qquad
       \ell(\sigma^+),\ell(\sigma_n^-)=o(a),\qquad
          \sigma_1^++\sigma_{n,1}^-\le n-2-\zeta a .
$$
Write $r=+,-$ for the two alphabets, suppress the site index when unambiguous and pass to limits
$$
       t_i^r=\lim\sigma_i^r/a,\qquad
       D_n^r=\lim|\sigma^r|/a-\sum_i t_i^r,\qquad D_n=D_n^++D_n^- .
$$
The subscript $n$ on a limit specifies the choice $a$ or $b$ throughout the sequence. The $t_i^r$ agree for both choices, $D_b^-=D_a^-+\theta$ and $D_b^+=D_a^+$. In particular $t_1^++t_1^-<1$.

Use odd positive integers $j$ and define
$$
        \gamma_n=\lim\max_j
                  \left(1-\frac1a\sum_{i=1}^{n-2}|\nu_i-j|\right)_+ .
                                                                                \tag{4}
$$
Only $j=c+O(1)$ can matter by (2). Changing $c$ by $h$ in either direction turns the corresponding first $|h|$ rows of (3) into their complements, for the purpose of computing distance. Thus the limit exists, and $\gamma_b=(\gamma_a-\theta)_+$. In the cube on the positive coordinates $t_i^r$, the formula for $\gamma_n$ is exactly P (6) with $D_n$ subtracted before taking the positive part and parity $c+|I|$ for a vertex $I$. Indeed a vertex involving both signs has distance at least $2-t_1^+-t_1^->1$. For a single sign the best choice at fixed size is an initial segment. Choosing any zero coordinate already costs one.

**Interior assertion.** Suppose $v>\gamma_n^2/2$ for an orientation. Its multiplicity $C_{n,f}$ is eventually positive and
$$
       \log C_{n,f}=\sum_{r=+,-}\log\!\left(d_{\sigma^r}a^{|\sigma^r|}\right)
                                    +O(a),\qquad d_\tau=f^\tau/|\tau|!,        \tag{5}
$$
where $f^\tau$ denotes Specht dimension. The upper bound for the multiplicity holds without the interior assumption. If $\theta=0$ and $v>\gamma_b^2/2$, a common fixed $k_-$ can be used on the two sides with
$$
  \log(S/T)=\log\frac{d_{\xi_a^-}a^{|\xi_a^-|}}{d_{\xi_b^-}a^{|\xi_b^-|}}+O(cg),
       \qquad \xi_n^-=(\sigma^-_{n,i})_{i>k_-}.                                \tag{6}
$$
We prove these assertions in Sections 3–6. Here is the implication. For any $k=k_-$ as in (6), or $k=0$ in (5), put $L_0=c-k$ and pad $\xi_a^-$ to $L_0$ rows. The shift by $(g^{L_0})$ preserves all differences of the shifted row lengths in the dimension formula. Hence
$$
 \frac{d_{\xi_a^-}a^{|\xi_a^-|}}{d_{\xi_b^-}a^{|\xi_b^-|}}
       =\prod_{l=1}^g\prod_{i=1}^{L_0}\frac{\xi^-_{a,i}+L_0-i+l}{a}
       \le\left(\frac{|\xi_a^-|/L_0+L_0+g}{a}\right)^{g L_0}.                 \tag{7}
$$
The base tends to zero since $L_0\to\infty$, $L_0,g=o(a)$ and $|\xi_a^-|=O(a)$. Thus $S=o(T)$ when $v>\gamma_b^2/2$. For $\theta>0$ use the target lower bound and the source upper bound in (5), since $O(a)=O(cg)$. For $\theta=0$ use (6), even when $cg$ grows arbitrarily slowly. Section 7 treats $v\le\gamma_b^2/2$.

## 3. The joint character

For the interior solution use all positive $t_i^r$ in one list, indexed by pairs $(r,i)$. Use the corresponding letters $X_i^r$ and take $D=D_n$ in P (4)–(5). In detail, with $I$ running over finite subsets of this list, $X_I$ their product and $\epsilon_I=(c+|I|)\bmod 2$, use
$$
 \begin{gathered}
 \phi_0(u)=-\log(1-u),\qquad \phi_1(u)=\log(1+u),\\
 G(u)=\sum_I\phi_{\epsilon_I}(u X_I)
               +u(e^d-1)\prod_{r,i}(1+X_i^r),\qquad
      \mathcal H=\int_0^1G(ze^{\kappa s})\,ds .
 \end{gathered}
$$
The derivatives in $\log z,\kappa,\log X_i^r,\log d$ are $1,v,t_i^r,D$ respectively. Omit $d$ and put it equal to zero when $D=0$. The countable list can be sorted to use [P, Section 2](../column-profile/Profile.md#2-the-parameters-and-the-boundary). Its convex support proof only needs the parity and the cube distance just checked. Thus the solution exists in the interior, with a uniform even pole gap, $\sum X_i^r<\infty$ and $X_i^r\asymp t_i^r$. Write
$$
        A=\int_0^1 ze^{\kappa s} e^d\prod_{r,i}(1+X_i^r)\,ds,\qquad
                     d_r=D_n^r/A .
$$
The derivative in $\log d$ gives $d_++d_-=d$. In particular one could have used two independent extra variables $d_r$ from the start, with $e^d=e^{d_++d_-}$.

We have $X_i^+X_j^-<1$ for every pair. Indeed the sum of their two logarithmic derivatives minus the count equals $t_i^++t_j^--1<0$. In the pressure this is mass at subsets containing both minus mass at subsets containing neither. Pair these subsets by insertion of the two indices. The parity agrees and $u\phi_\epsilon'(u)$ is increasing. The extra linear term gives the same comparison. Thus the sign of this difference is the sign of $X_i^+X_j^--1$. This also gives a uniform gap by using the largest two letters.

**Finite alphabets and remainders.** For each side keep $k_r$ positive limiting coordinates, through the last positive one in a finite list. In an infinite list take sufficiently many ending at a gap. Write $\xi_r$ for the remaining shape and $Y_r$ for its alphabet. Set
$$
        m_r=|\xi_r|,\qquad
        \mu_r=\lim m_r/a=D_n^r+\sum_{i>k_r}t_i^r .
$$
We distinguish $\mu_r>0$ from $\mu_r=0$. Both can occur. Let $X_r$ now denote the retained letters and $Z_r=X_r+Y_r$ their union with the remainder. Use $x=e^{\kappa/a}$ and put $p_{r,j}=p_j(Y_r)$. Write $I_r$ for the part of $I$ of sign $r$ in the retained list. Define
$$
              E_l(Y;t)=\exp\left(\sum_{i\ge1}(-1)^{li-1}p_{li}(Y)t^i/i\right).
$$
The site series $\mathcal F_f$ has formal logarithm
$$
\begin{aligned}
  \sum_{l\ge1}\frac{z^l}{l}
  \sum_{I}(-1)^{(c+|I|)(l-1)}X_I^l\!
  \sum_{u,v'\ge0}
   &h_{f-c-|I_+|+|I_-|-u+v'}(1,x^l)\\
   &{}\cdot[t^u]E_l(Y_+;t)\,[t^{v'}]E_l(Y_-;t).
\end{aligned}                                                              \tag{8}
$$
Put $\varepsilon_+=1,\varepsilon_-=-1$. Take the coefficient
$$
 \begin{aligned}
   \left[z^n x^{B-c}\prod_r\left(s_{\xi_r}(Y_r)
                 \prod_{i\le k_r}(X_i^r)^{\sigma_i^r}\right)\right]\,
       &(1-x)\prod_r\prod_{i<j\le k_r}(1-X_j^r/X_i^r)\,\mathcal C\,\mathcal F_f ,\\
   \mathcal C={}&\prod_{u\in Z_+,v'\in Z_-}(1-uv')\\
            &{}\cdot\prod_r\left(
        \prod_{u\in Z_r}\frac1{(1+u)(1+u x^{-\varepsilon_r})}
                \prod_{i\le k_r,y\in Y_r}(1-y/X_i^r)\right).
 \end{aligned}                                                               \tag{9}
$$
This is the [mixed character identity](../mixed-center/Mixed.md) followed by the two transpositions of P (7)–(9), now retaining deficit letters too. The formal identity applies since the positive and negative changes concern disjoint rows, and $B\ge c$. When $Y_+=Y_-=0$ the product factors are those of P (8), with the binary exponent cap $f-c-|I_+|+|I_-|$.

**Contours.** The proof for positive letters in [P, Section 3](../column-profile/Profile.md#3-transposition-and-moving-the-circles) applies with any retained deficit letters. For a deficit letter at $-1/x$, writing $M$ for the binary index before using that letter, the change is
$$
             h_M(1,x^l)-x^{-l}h_{M+1}(1,x^l)
                 =-x^{-l}{\bf1}_{M\ge-1}.
$$
Consequently after fixing $z^n$ the site term on the pole has only the power $x^{-n}$. The interaction product in (9) cancels the positive crossing factors involving $x$, and the deficit alternant and remaining-letter factors cancel the deficit ones up to powers of $x$. Including the extracted exponent, the residue has binary exponent $-n+\sigma_i^-+O(1+k_-)$, which cannot give $B-c$. At $-1$ use interchange of the leading letters. Both required exponents are quadratic. This proves the same contour freedom and polynomial off-center costs as in P.

For later use we prove the general upper estimate in (5). Take $k_r=0$, $|x|=1$, $|z|$ a small fixed constant and $|p_{r,j}|\le r_0^j$ for $r_0$ sufficiently small. The site log in (8) costs $O(a)$ in modulus by absolute summation, since the binary string has length at most $f+1+v'$. The crosses are bounded. A bidegree $(h_+,h_-)$ coefficient in the two Schur bases costs at most $e^{O(a)} C^{h_++h_-} f^{\sigma^+}f^{\sigma^-}$ at $h_r=|\sigma^r|$ by Cauchy, the partition count and the ordinary character bound by dimension. The $z$ extraction adds $e^{O(a)}$. Since $h_r!a^{-h_r}\le e^{O(a)}$, this gives the upper bound.


## 4. Two sets of labels

We give the variant of L used for the two remainders. There can be one or two nonempty sets. Use shapes $\xi_r$ with $\sum m_r\le C_0 a$ and with largest row and largest column at most $\delta_1 a$ in each. Let $\alpha=(\alpha_r)$ be a list of partitions with parts at least two and total size $|\alpha|=\sum|\alpha_r|\ge2$, allowing empty components. Use
$$
 \begin{aligned}
 B_*&=\sum_\alpha a^{1-|\alpha|} b_\alpha \prod_r p_{\alpha_r}(Y_r),
                    \qquad \sum_{|\alpha|=j}|b_\alpha|\le C^j,\\
 F_\xi&=\mathcal P_\xi(e^{B_*}),\qquad
  \mathcal P_\xi(H)=
     \left(\prod_r d_{\xi_r}^{-1}\right)
       \left[\prod_r s_{\xi_r}(Y_r)\right]\exp\!\left(\sum_r p_{r,1}\right)H .
 \end{aligned}                                                               \tag{10}
$$

**Lemma 2.** For each small $\epsilon_1>0$ and sufficiently small $\delta_1$, all $F$ for subshapes are nonzero and every one-box deletion ratio differs from one by at most $\epsilon_1$. In the limit, suppose $m_r/a\to\mu_r>0$, $\ell(\xi_r)=o(a)$ and $\xi_{r,i}/a\to u_i^r$, and that the coefficients converge as in L (11) to give $B_\infty(P)=\sum b_\alpha^\infty\prod_r P_{r,\alpha_r}$. Then the limiting marked cycles use the small solution
$$
        R_r(x)=\frac{x}{1+\sum_{l\ge2}l R_r(x)^{l-1}\partial_{P_{r,l}}B_\infty},
          \qquad P_{r,l}=\sum_i R_r(u_i^r)^l.                                  \tag{11}
$$
In particular $a^{-1}\partial\log F_\xi$ tends to $\partial B_\infty(P)$ with the $P_{r,l}$ held fixed for locally bounded analytic coefficient families with locally uniform convergence in each degree. As in L this derivative rule also holds for a linear variation whose differentiated coefficients satisfy the same bounds and convergence.

**Proof.** Use the tensor product of the Specht representations and injections respecting the two sets of labels. We detail the changes to [L, Sections 3–5](../cycle-sums/Cycles.md#3-a-sum-of-permutations-with-no-marked-fixed-points). In the disjoint expansion a block of type $\alpha$ on prescribed subsets has weight
$$
        a^{1-|\alpha|} b_\alpha\prod_r |\alpha_r|!\operatorname{Av}(\alpha_r)
$$
with the averages in the separate symmetric groups. This follows by applying the subset multiplication identity separately. The operators on subsets are central in their product groups. A marked pattern $\pi$ consists of permutations preserving the two sets, with at most one distinguished label of a specified sign. Use the sum $M_\pi$ in L (6) with injections in each sign and with $F$ on the pair of complements divided on the right by $F$ on the original pair.

For $j$ ordinary positions and transposition length $e(\pi)$ the bound
$$
                \|M_\pi\|\le (U a)^j s^{e(\pi)}                               \tag{12}
$$
holds for fixed $U>4(C_0+1)$ and arbitrarily small fixed $s$ after decreasing $\delta_1$. Indeed apply the same simultaneous induction on total set size while inverse deletion ratios have norm at most two. A singleton or the first ordinary position of a closed pattern is fixed using at most $C_0a$ choices. For $j\ge\alpha_0a$ with $\alpha_0>0$ small, and without ordinary singletons, condition on the image sets and the ordinary labels of the distinguished cycle. There are now at most three class averages, that cycle and the remaining cycles in each sign. At least one uses at least $j/3$ letters. The fixed-point-free estimate L (5) bounds this factor by $(6e\delta_1/\alpha_0)^{j/9}$ for small $\delta_1$. The remaining inverse factors cost at most $2^j$. This gives (12) in the large range.

For fewer positions the transposition sum at the distinguished label uses only its own sign $r$. In L (9) retain only collisions of this sign and select only parts $l$ of $\alpha_r$. The factor is still $l$. Indeed the hit label and the other labels of that sign in the new block give $|\alpha_r|!/(|\alpha_r|-1)!$ times $l/|\alpha_r|$, while the other sign contributes its factorial divided by the same factorial. The cost relative to the maximum normalized bound is at most
$$
        \frac{\delta_1}{U s}+\frac{\alpha_0}{U s^2}
                 +\sum_{h\ge2} h C^h U^{h-1} s^{h/2}.
$$
The Jucys–Murphy sum has norm at most $\delta_1 a$ and the inserted block raises transposition length by at least half its total size. Choose $s,\alpha_0,\delta_1$ in that order. This excludes a maximum above one. Inserting a new label now uses the last sum alone, which proves the one-box estimates and closes the induction. These estimates include complex parameters. Log branches are continued from $B_*=0$.

For the limits, mark a single cycle of sign $r$ and branch only in that sign. At content divided by $a$ tending to $x$, the proposed limit of $a^{-j}M_\pi$ with $h$ other positions on the distinguished cycle and closed list $\beta$ is
$$
             R_r(x)^h\prod_t\prod_{l\in\beta_t}P_{t,l},
$$
where the product includes all parts in both signs. The deletion ratio tends to $R_r(x)/x$ with continuous value at zero. In the normalized recurrence the collisions vanish and the transposition sum gives $x$ as in L (15). Insertion gives the denominator in (11), using only selected parts of sign $r$. Closing a cycle of length $l$ averages this deletion ratio times $R_r(x)^{l-1}$ against the content measure L (13) for that sign, with multiplier $\mu_r$. This gives exactly $P_{r,l}$.

These equations determine the limits by the same induction as in L. Insert a common multiplier $\zeta$ on blocks. At each degree in $\zeta$ first obtain the deletion ratio from smaller degrees, then induct on total ordinary positions using the branching average for a closed pattern and the transposition identity otherwise. The empty pattern is one. Branching in a single factor remains multiplicity free. The argument permits bounded preliminary deletions in either shape. Estimates (12) on $|\zeta|\le2$ justify convergence at one and summation of the marked terms. The contraction for $R_r(x)/x$ on the ball of radius $1/2$ about one uses $\sum_{r,i}u_i^r\le C_0$ and exactly the bound on total degree in (10). Every nontrivial part has size at least two, giving Lipschitz constant $O(\delta_1)$ as in L. Differentiating by marking one block gives the asserted derivative rule. This proves the lemma.


## 5. Coefficient integrals and their ends

Let $I_0$ be the signs for which $\mu_r>0$. Treat the power sums of all other remainders as formal variables on small polydiscs $|p_{r,j}|\le r_0^j$. For $r\in I_0$ substitute $p_{r,1}=y_r$ and use one gamma variable $t_r=a u_r$ for each such sign. Use the centers
$$
      y_{r,0}=d_r+\sum_{i>k_r}X_i^r,\qquad u_{r,0}=A y_{r,0}.
$$
Both are comparable to $\mu_r$, with constants independent of the cutoffs. For a sign outside $I_0$ the corresponding limiting values are zero.

**Allocation of the crossings.** Include the factor $\prod_{u\in Y_+,v'\in Y_-}(1-uv')$ in the site expression. Its log is $-\sum_{l\ge1}p_{+,l}p_{-,l}/l$. Write the resulting log after singleton substitution as
$$
        H^0_f+\sum_{\alpha} h_{\alpha,f}\prod_{r\in I_0}p_{r,\alpha_r},
             \qquad B_*=\sum_\alpha h_{\alpha,f}
             \prod_{r\in I_0}(y_r/t_r)^{|\alpha_r|}p_{r,\alpha_r}.             \tag{13}
$$
The lists $\alpha$ on $I_0$ have all parts at least two. As usual $H^0_f$ includes the pure factors kept in product form on the full tori. The crossing log allocated here changes the exponent by order one at bounded power sums. Other crossings on $Y_r$ now separate, each being an exponential of linear combinations of the $p_{r,l}$. For $r\in I_0$ their log is $\sum_{l\ge1}C_{r,l}p_{r,l}/l$ with
$$
       C_{r,l}=(-1)^l(1+x^{-l\varepsilon_r})
                   -\sum_{i\le k_r}(X_i^r)^{-l}
                   -\sum_{i\le k_{-r}}(X_i^{-r})^l ,
$$
where $-r$ denotes the opposite sign. Let $\mathcal C_0$ be the product of the remaining crossings, independent of the $Y_r$ with $r\in I_0$. The exact extraction in these remainders is
$$
 \begin{aligned}
  &\prod_{r\in I_0}\left(f^{\xi_r}[y_r^{m_r}]\right)
    \int e^{H^0_f} F_\xi\,\mathcal A_f
                         \prod_{r\in I_0}d\Gamma_{m_r}(t_r),\\
  &\mathcal A_f=\mathcal C_0\, e^{\sum_{r\in I_0}y_r C_{r,1}}
    \frac{\mathcal P_\xi\left(
             e^{B_*}\exp\!\left(\sum_{r\in I_0,l\ge2}
                        (y_r/t_r)^l C_{r,l}p_{r,l}/l\right)\right)}{F_\xi}.
 \end{aligned}                                                               \tag{14}
$$
Here $d\Gamma_m(t)=e^{-t}t^m dt/m!$. Multiply out any quotient before integration. This is P (11) independently for each sign. The inverse moment cancels the corresponding falling factorial, for mixed monomials as well. Empty integrals and products mean no operation and one respectively.

On the middle intervals $c_1 m_r\le t_r\le c_2 m_r$ the bounds of P (10) hold in total degree. Indeed (8) uses the product of the two elementary series with each binary cap differing from $f-c$ by at most the total number of selected letters. The absolute coefficient sums are at most $a C^j$ in degree $j$ and at most $g C^j$ for the difference of the two site logs, since exactly one end of each binary string changes. One may use bounded absolute singleton discs, and absolute discs in one or two retained coordinates as in P, Section 4. The mixed crossing log in (13) satisfies the same bounds. Constants before treating the remaining crossing amplitude can be chosen independently of the cutoffs. Thus (10) applies with $|y_r|/u_r$ bounded, also when varying a coefficient array by linear interpolation as in P.

Let $F_{\widehat r}$ denote the scalar with all blocks touching sign $r$ removed, equivalently deleting its labels. Its coefficients may still depend on $y_r$ but they are independent of $u_r$. By Lemma 2, decreasing the allowed width after choosing $c_1,c_2$,
$$
          |\log F_\xi|\le\epsilon_2\sum m_r,\qquad
          |\log F_\xi-\log F_{\widehat r}|\le\epsilon_2 m_r                    \tag{15}
$$
on the whole middle region for arbitrarily small fixed $\epsilon_2>0$. Near the prescribed radii and on all phases the amplitude of (14) is bounded up to the polynomial cost of retained crossings. Use the vertical and horizontal strip estimates of [P, Section 4](../column-profile/Profile.md#4-the-remaining-positive-letters) for each sign. The new last sum in $C_{r,l}$ uses only vertical strips with bounded letters. For a pair of subshapes the cost of the deletion ratios is at most two per box.

**One or both gamma variables outside.** We give details since $\mu_+$ and $\mu_-$ need not be comparable as the cutoffs are increased. The desired saving for the set $J$ of outside variables is $e^{-K m_{\max}}$, with $m_{\max}=\max_{r\in J}m_r$ and $K$ an arbitrarily large fixed constant. Measure this against the absolute value of the middle expression $e^{H_f^0} F_\xi$ at the same angles and inside variables, returning the outside $u_r$ to their prescribed middle values. Treat any pure zeros by factoring them out. Constants may depend on retained inverse letters once the cutoffs are fixed.

At first set $t_r=m_r$ for $r\in J$. If both are outside or there is only one variable, use the absolute block count of L (21), now with total selected degree. More explicitly a variable $v$ marking the total degree gives the majorant
$$
               \exp\left(a\sum_{j\ge2}
                         (C(m_{\max}/a)v)^j\right).                           \tag{16}
$$
A selected position uses at most $m_{\max}$ choices and a factor $C/a$. Through degree $2m_{\max}$ the cost is $e^{O(m_{\max})}$. Above $m_{\max}/4$ it gains any prescribed exponential by taking $v$ proportional to $(m_{\max}/a)^{-1/2}$ if the ratio is sufficiently small. Otherwise at least $m_{\max}/8$ positions of a single sign are selected. For each sign the product of disjoint blocks averaged on the selected labels is a fixed-point-free class average, independently of the other sign for fixed cycle lists. Apply L (5) on the larger set, taking the width sufficiently small. The crossing degree tails are estimated separately with any fixed exponential weight by the strip bounds. These apply before the block sum, on every subshape that remains. The log cost of restoring $F_\xi$ in the normalization is bounded by (15).

Suppose just $r$ is outside and $s$ is inside. In the numerator of (14) first treat the two crossing factors by strips, restoring their linear power sums with compensating exponentials as in P. It suffices to bound (13) on any resulting pair of subshapes. Changing $F_{\widehat r}$ for the deletions on sign $s$ costs at most two per deleted box. Split the blocks into those touching $r$ and those involving $s$ alone. Keep the latter summed exactly. For a term of the former with $i$ total positions on $r$ and $j$ total positions on $s$, its injections on $s$ after division by $F_{\widehat r}$ are precisely a closed marked sum (12) for the pure $s$ array. This follows by selecting all its disjoint positions first in the exponential expansion. Its bound is $(U a)^j s_0^{j/2}$, where $s_0$ is the small constant of (12). On $r$ use at most $m_r^i$ choices with the normalized fixed-point-free class average. All blocks touching $r$ contain at least two of its positions. Therefore the majorant marking outside degree is bounded by
$$
    \exp\left(a\sum_{i\ge2,\,j\ge0}
                   (C m_r v/a)^i (C U\sqrt{s_0})^j\right).                     \tag{17}
$$
Here $i,j$ inside the sum refer to one block. The homogeneous evaluation on the inside variable uses $|y_s|/t_s\le C/a$ on the middle interval. Take $s_0$ small enough to sum $j$. **The constants in the remaining bound can be chosen independently of $c_1,c_2$.** Indeed use the bound $C_3/a$ on the outside ratio at $t_r=m_r$, and $C_4/(c_1 a)$ on the inside ratio. Only the latter enters the choice $C_4 U\sqrt{s_0}/c_1\le1/2$, after increasing $C_4$ for the site array. The coefficient of degree $i$ then costs at most $2a(C_3m_r/a)^i$. This avoids circular choices. The high-degree saving now follows exactly as for (16), applying L (5) on $r$ if necessary. Restoring the full scalar in the normalization costs $e^{\epsilon_2 m_r}$ by the second bound in (15), regardless of $m_s$. One can take $s_0$ arbitrarily small by decreasing the allowed width, without changing the pure total coefficient bounds.

Finally each outside homogeneous degree $j_r$ replaces the evaluation at $m_r$ by a factor at most $e^{m_r}$ times the outside probability of $\Gamma_{m_r-j_r}$, as in L, Section 7. If the total outside degree including crossings is at least $m_{\max}/2$ use one of the preceding high-degree savings. Otherwise the variable with $m_{\max}$ has remaining shape parameter at least $m_{\max}/2$ and the gamma probability supplies any required exponential by choosing the two endpoints. In this argument high crossing degree is bounded by applying the strip bounds with sufficiently large fixed exponential weight in the outside letters. Inside crossings need only their ordinary bound, which may depend on the final cutoffs. Thus we may first prescribe $K$, then choose $c_1,c_2$, then the small constants of Lemma 2 and the allowed widths, and finally the cutoffs. Any remaining formal polydiscs can be made smaller at the end. This proves the desired saving. In comparing with the full exponential at the stationary point the extra cost of the returned gamma densities is $e^{O(m_{\max})}$ up to polynomial factors, since the returned $u_r$ are comparable with $m_r/a$ uniformly. The choice of $K$ can absorb this.

## 6. Recovering the two remainders

In the limiting site function the binary cap divided by $a$ still tends to one, since $c=o(a)$. For the retained letters and $U=ze^{\kappa s}$ the counterpart of P (13) is the integral over $0\le s\le1$ of
$$
 \begin{aligned}
       &\sum_I\phi_{\epsilon_I}(U X_I)\\
       &\quad+\sum_{l\ge1}\frac{(-1)^{c(l-1)}U^l}{l}
           \prod_{r,i\le k_r}(1+(-1)^{l-1}(X_i^r)^l)
                       \left(\prod_r E_l(p_r;1)-1\right).
 \end{aligned}                                                               \tag{18}
$$
Denote the integral by $\mathcal H_k$. The coefficientwise limit with derivatives follows by the same Riemann sums as in P. Terms involving a remaining power sum carry that degree, so the second line converges on sufficiently small discs in powers of degree at least two even if some pure odd parameters exceed one. The mixed crossing log in (13) disappears after division by $a$.

First set the formal variables of signs outside $I_0$ to zero. In (11) the limiting $B_\infty$ is (18) integrated with
$$
          p_{r,1}=y_r,\qquad p_{r,l}=(y_r/u_r)^lP_{r,l}\quad(l\ge2)
$$
and the constant term in the $P$ removed. At the prescribed parameters we have
$$
           R_r(t_i^r)=A X_i^r\quad(i>k_r),\qquad
                       P_{r,l}=\sum_{i>k_r}(A X_i^r)^l .                      \tag{19}
$$
Indeed $y_{r,0}/u_{r,0}=1/A$, so this substitution restores all missing factors in (18), with $d_++d_-$ in the first cycle. Both linear derivatives $\partial_{p_{r,1}}\mathcal H_k$ equal $A$, including the derivative taken before setting a formal variable to zero. For each omitted letter of sign $r$,
$$
 t_i^r=A X_i^r+\sum_{l\ge2} l(X_i^r)^l\partial_{p_{r,l}}\mathcal H_k .
$$
This gives (11) on that list, and the error relative to $A X_i^r$ is $O(X_i^r)$, proving (19) by uniqueness. The marked derivative rule gives the required limiting gradients in retained coordinates and the pair $\mu_r,u_{r,0}-\mu_r$ in $\log y_r,\log u_r$ before the gamma and degree terms, exactly as in P (14). The amplitude of (14) has a positive finite limit. In its linear factors substitute $p_{r,1}=y_{r,0}$ and higher powers $\sum_{i>k_r}(X_i^r)^l$ by the marked sums and the strip tails. The binary inverse factors give products of positive inverses. Within a sign the crossings with retained letters give positive factors by the strict gap at its cutoff. Between signs all paired products are strictly below one by Section 3. The singleton exponentials are positive. The crossing between the two remaining alphabets already belongs to the exponent.

For signs with $\mu_r=0$, extract the small shapes successively by [P (16)](../column-profile/Profile.md#5-recovering-the-parameters) after the gamma substitutions. Each linear derivative divided by $a$ tends to $A>0$. The correction to the exponent after extracting $d_{\xi_r}a^{m_r}$ is $o(a)$ with fixed derivatives. The amplitude limit stays positive. Off a fixed neighborhood the same small-polydisc absolute bounds as in P preserve the exponential savings.


**Curvature and inversion.** We record the details needed to apply [P, Section 6](../column-profile/Profile.md#6-inversion-and-the-ratio). In the chart with leading letter one, the exponent before alternant shifts is the corrected $H_f^0+\log F_\xi$ minus
$$
 n\log z+(B-c)\kappa/a+\sum_{r,i\le k_r}\sigma_i^r\log X_i^r
              +\sum_{r\in I_0}(m_r\log y_r-m_r\log u_r+a u_r).
$$
The bounded mixed singleton cross included in $H_f^0$ is treated as a perturbation. We give the quadratic estimate for the log correction since both $\mu_r$ may be small. In real log directions its modulus after two derivatives and division by $a$ is at most
$$
        C\epsilon_2\left(h_z^2+h_\kappa^2+\sum_{r,i\le k_r}X_i^r h_{r,i}^2
                    +\sum_{r\in I_0}\mu_r(h_{y_r}^2+h_{u_r}^2)\right).         \tag{20}
$$
For indices other than the last pairs use (15) and absolute discs for one or two retained letters as in P. Each derivative involving $\log u_r$ uses the second bound in (15) because $F_{\widehat r}$ is independent of $u_r$. For $\log y_r$ the same applies to the log difference, while $\log F_{\widehat r}$ has an absolute disc in $y_r$ of fixed size since all powers of $y_r/u_r$ are absent. Hence differentiation of this last term in $\log y_r$ gains a factor $O(\mu_r)$. For a mixed derivative involving both signs take the smaller of the two bounds, which is at most the geometric mean. Mixed retained indices have their factors $X_i^r$ by the absolute discs. Summing uses $\sum X_i^r=O(1)$. This proves (20) with constants independent of the cutoffs.

The pure empty and singleton subsets and single $y_r$ terms supply the positive angular curvature on the variables other than $u_r$, with the weights in (20). The gamma diagonals $-a u_r$ give a negative definite real integration block after (20). Choosing $\epsilon_2$ small gives a nonsingular limiting Hessian by the Schur complement. The phase drop as in P uses the same quadratic form with $\varphi^2$ replaced by $\min(1,\varphi^2)$ for $\varphi=a\arg x$. For $|\varphi|>1$ the absolute log bound suffices, and otherwise integrate (20). On the middle intervals the negative real block controls the drop at zero phase. The estimates at the ends of Section 5 now give localization, since each $\mu_r>0$ in use is fixed after the cutoffs. Thus the normalized limiting gradient and Hessian give a nearby stationary point as in P.

To incorporate the alternants add to the exponent
$$
       \left(1+\sum_r\varepsilon_r\binom{k_r}{2}\right)\frac{\kappa}{2a}
              -\sum_{r,i\le k_r}(k_r-i)\log X_i^r .
$$
Use $\widetilde z=zx^{(f-c)/2}$, $\widetilde X_i^r=X_i^r x^{-\varepsilon_r/2}$ and $\widetilde y_r=y_r x^{-\varepsilon_r/2}$. The exponent up to linear terms is even in $\kappa$ by (8) and the allocation of the mixed cross. Its linear coefficient is $(\lambda_1-B+1)/(2a)$ by $n(f-c)-|\sigma^+|+|\sigma^-|=ab-2c-p$. There is a Vandermonde in each set of centered letters and the usual $-2\sinh(\kappa/(2a))$. There is no division at ties between different signs. The amplitude is invariant under the two groups of permutations and the binary reflection. Hence the holomorphic Gaussian division in P applies to both sets of ties at once. Its complex displacement matrix is $\operatorname{diag}(\mathrm i I_h,I_l)$, $h=2+k_++k_-+l$ and $l=|I_0|$. The proof there uses only positivity of the angular and negative real blocks for the Gaussian bound and determinant sign, which hold also at $l=2$.

Explicitly, with $\Phi$ the shifted exponent, $H$ its normalized Hessian, $J$ the displacement matrix and $\mathcal V$ the stated alternant, the analogue of P (18) is
$$
 C_{n,f}\sim
 \frac{a^{l-1}\prod_r d_{\xi_r} a^{m_r}}{(2\pi)^h}
       \left(\frac{2\pi}{a}\right)^{(h+l)/2}
          \frac{e^\Phi\mathcal V\,\mathcal L}{\sqrt{\det(-J H J)}} .           \tag{21}
$$
Evaluate at the stationary point. The corrected amplitude $\mathcal L$ includes $\prod_{r\in I_0}u_r$. Each gamma substitution supplies one factor $a$ beyond its $d_{\xi_r}a^{m_r}$ and the scaled binary angle supplies $1/a$. The determinant and amplitude have positive limits. At ties the exact alternating factors are bounded below by inverse powers of $a$ using the integer differences in P. Consequently (21) gives a log of order $O(a)$ after removing the shape factors. One may replace each $\xi_r$ by $\sigma^r$ at this precision, since the hooks in the remaining rows are unchanged and the product over the removed rows lies between $\prod_{i\le k_r}\sigma_i^r!$ and $(Ca)^{\sum_{i\le k_r}\sigma_i^r}$. This proves (5).


**Comparison when $\theta=0$.** We can take identical cutoffs, centers and coordinate sets in the two orientations. The deficit shapes after the cutoff differ by $(g^{c-k_-})$. At identical parameters changing $f$ changes (13) and its log correction by $O(g)$ with fixed derivatives, using the coefficient increments and interpolation on a disc of radius proportional to $a/g$ as in P (12). With the array now fixed, changing the deficit shape costs $O(cg)$ in $\log F_\xi$ by (15) applied one deletion at a time. In this comparison the variables $u_r$ are fixed, so no dependence on the shape size enters the array through $t_r=a u_r$. The same bounds hold on a fixed complex neighborhood and hence for derivatives. If the deficit remainder is small instead, P (16) gives the bound by $O(cg)$ individual deletions. Changes of the linear coefficient of any subsequent small extraction are $O(cg/a)$ after normalization, since the preceding exponents differ by $O(cg)$ on the formal polydiscs. The proof of P (16) by interpolation applies with $cg$ as the change bound. Thus these extractions together still cost $O(cg)$. The linear terms from $m_r$ change by $O(cg)$, and the retained row parameters change by at most $g$ each.

The total change of the exponent at identical parameters is therefore $O(cg)$ with fixed derivatives. As $cg=o(a)$, the displacement of the stationary point is $O(cg/a)$ and the additional cost is $O((cg)^2/a)$. The tied differences for the two orientations are identical because every retained deficit length is raised by the same $g$. Thus the alternant ratio tends to one by P's curvature formulas. The amplitudes and normalized Hessians have common positive amplitude and determinant limits. All power factors in (21) outside the shape factors cancel. This proves (6).

## 7. The boundary with increasing width

Suppose $v\le\gamma_b^2/2$. Then $\gamma_b>0$. The unique relevant odd width $j=c+O(1)$ tends to infinity, $j=o(a)$ and $jg/a\to\theta$. Following [P, Section 7](../column-profile/Profile.md#7-an-odd-rectangle), put
$$
 \begin{gathered}
    P_0=\sum_{i=1}^{a-2}(\nu_i-j)_+,\qquad
   U_n=\sum_{i=1}^{n-2}(j-\nu_i)_+,\qquad N=P_0+U_b,\\
   F=f-j,\qquad R_n=n-P_0-U_n,\qquad H_n=F+1-R_n,\qquad
                  \omega=\lambda_1-B .
 \end{gathered}
$$
We have $R_n/a\to\gamma_n$, $N=O(a)$ and $N\ge jg$. The leading maximum in P (19) is
$$
          W_n=nF-R_n(R_n-1)-P_0+U_n
                       -2\sum_{i=1}^{n-2}\binom{|\nu_i-j|}{2}.
$$
The last sum is $o(a^2)$ by (2) and $\nu_1+j=o(a)$. A list with loss $k$ has maximum at most $W_n-2k(R_n-o(a))$ as in P (20). Indeed the cost in singleton corrections is at most $4k\max(j,\nu_1)$, still $o(ak)$. Thus $(W_a-\omega)/a^2\to 2v-\gamma_a^2$. If $v<\gamma_b^2/2$ or $\theta>0$, the source vanishes.

It remains to treat $\theta=0$, $v=\gamma_a^2/2=\gamma_b^2/2$ with $S>0$. Then $H_a\ge0$. For $N<\sqrt a$ the [odd width bound](../growing-odd/Comparison.md#1-statement) allows increasing $j$ and applies since its change parameter is at most $2N$. Otherwise $N\ge\sqrt a$. All contributing lists have $k=o(a)$, and
$$
      R_a-R_b=(j-1)g,\qquad H_b-H_a=(j-2)g,\qquad
                   N=H_b+g+j-1 .
$$
In particular $H_b\asymp N$, since $H_b\ge (j-2)g$. The source can have very few holes. We detail the adjustments to P to avoid any lower bound on $H_a$.

**Restoration.** Restore prefactor letters separately in the two colors as in [P, Section 8](../column-profile/Profile.md#8-comparing-lists-at-the-boundary). On a restored source add $(g^j)$ to the transposed deficit singleton label. This is the same determinant identity in $j$ variables for every $j$. All occupied labels still fit because the singleton binary labels have at most $\max(\nu_1,j)=o(a)$ rows and nonsingleton groups have size $O(k)=o(a)$. The maximum gain in steps due just to the determinant and degree change is
$$
            \frac{(j-1)g}{2}\big(2(R_b+k)+(j-1)g-1-j\big)
                            \ \gtrsim\ a jg .                                  \tag{22}
$$
This follows from P (21) for the base loss $k$. If the prefactor supplied $s,r$ letters of the two colors set $m=s+r+jg\,{\bf1}_{\rm source}$. The total step gain is at least $c_0 a m$.

The tilted mass estimate P (23) holds with this stronger $m$, with constants independent of $j$. In the determinant comparison the common hook differences on the deficit label cancel, so the removed $jg$ boxes cost at most
$$
                 \big(C(1+t)N/a\big)^{jg}
$$
by the product of shifted factorials, using $j,g\le N$ and binary numerator lengths $\gtrsim a$. A change of the hole order by $(j-2)g$ costs $C^{jg}$ since the complementary count is at least a fixed multiple of $a$. A degree increase on the remaining factors costs $\exp(O(g))$ at $O(N)$ paired lengths. Prefactor charges use the same tableau path sum P (22), and the constants in counting these shapes and binary dimensions do not depend on $j$. Together with (22) this gives, per restored target list and $m\ge1$,
$$
                  \left[C(1+t)^C (N/a)e^{-c_0t}\right]^m                       \tag{23}
$$
relative to the target tilted mass. The tilt uses $q=e^{-t/a}$.

**Extraction.** If $\gamma_b<1$, $H_a\sim H_b\sim N\asymp a$ since $jg=o(a)$. All relevant lists have the rectangle required in [P, Section 9](../column-profile/Profile.md#9-individual-coefficients). The same estimates prove the comparison by (23), since $t\to\infty$ in the main index range. At small indices only the target base needs a long run of reciprocal lengths for P (31). All finite numerator lengths outside the prefactors are $\gtrsim a$ and the old mass bound uses only real evaluation. These are exactly the other hypotheses of that argument.

If $\gamma_b=1$, take $k\le\eta N$ first with $\eta>0$ small and $H_b\ge4\eta N$. The target lists have the required rectangle. For $H_a\ge2\eta N$ the source lists do also. Otherwise $jg\ge H_b-H_a\ge2\eta N$. In this case at base indices $K\ge aN/\log^3 a$ bound each source coefficient simply by its tilted mass. By P (27)–(28) this loses at most a polynomial in $a$ compared with the relative estimate, since the base variance is at most $CNa^2$, the tilt is $O(\log^3 a)$, and in P (27) the product $(1-q)\sigma_T$ diverges. The factor in brackets in (23) is $O(N/a)=o(1)$ uniformly in $t$. The sum for $m\ge 2\eta N$ beats the polynomial loss since $N\ge\sqrt a$. At the smaller indices use the same real evaluation as above, which requires no long source rectangle.

For $k>\eta N$ use [P, Section 10](../column-profile/Profile.md#10-summation). Its dimension estimate uses $O(N)$ boxes, the top loss $k(R_n-o(a))$ and Schur numerators $\gtrsim a$. These bounds persist since $j\le N=o(a)$ and the bound for removed holes requires only $H_n=O(N)$ with complementary count $\gtrsim a$. The source leading dimension is at most $e^{O(N)}$ times the target's by (23) at zero tilt. If any discarded term contributes then $(W_b-\omega)/2\gtrsim aN$, so the leading target coefficient is at least $a^{-C}e^{-CN}$ times its dimension. The total discarded mass relative to the same dimension is at most $e^{O(N)}(N/a)^{2\eta N}$, still negligible. This finishes the boundary comparison and proves (1) subject to the stated inputs.

The proof uses $\nu_1=o(a)$ both for the widths after transposition and to make the loss in singleton corrections negligible. It also uses the positive lower bound on $B/a^2$ in the localization and the linear deviation input. Neither condition can simply be deleted from the present estimates.

## 8. A growth rate in the interior

The comparison of logarithms gives additional information independent of the reduction to hypothetical failures. Assume (2) with $c\to\infty$, $c=o(a)$ chosen as in Section 2, $\nu_1=o(a)$, $g=o(a)$, and take the stated limits with $v>\gamma_a^2/2$. Thus both orientations are interior. Then
$$
         \log(T/S)=
             \sum_{l=1}^g\sum_{i=1}^c
                    \log\frac{a}{\sigma_{a,i}^-+c-i+l}+O(cg).                \tag{24}
$$
Indeed when $\theta>0$ use (5) twice. When $\theta=0$ use (6) and restore the fixed number of omitted rows in (7). These rows have positive limiting heights, hence their cost is $O(g)$ in the logarithm. In either case (7) shows the main term divided by $cg$ tends to infinity. The sign and leading order of (24) are therefore determined even when the common width grows very slowly.

If $c\gtrsim\sqrt a$, the bound $|\sigma_a^-|=O(a)$ and $g=O(a/c)$ give the lower estimate $cg\log(a/c)-O(cg)$ in (24). Bounding the denominator product below by $(c!)^g$ gives the reverse estimate up to $O(cg)$. Thus
$$
                  \log(T/S)=cg\log(a/c)+O(cg).                                \tag{25}
$$

**Example.** Let $a=m^2$, $g=1$, $h=\lfloor a/4\rfloor$ and
$$
       \nu=((m+1)^h,m^{a-2-2h},(m-1)^h),\qquad B=\lfloor a^2/4\rfloor .
$$
The area $m(a-2)$ exceeds any fixed multiple of $a$ eventually. The choice $c=m$ gives $\sigma^+=(h)$ and $\sigma_a^-=(h)$, with $\sigma_b^-=(h+1,1^{m-1})$. For even $m$ the boundary parameter $\gamma_a$ is zero, for odd $m$ it is $1/2$. Both give $v=1/4>\gamma_a^2/2$. Applying (25) to the two parities gives
$$
                           \log(T/S)=m\log m+O(m).
$$
The same conclusion holds at the largest permitted $B$. The [finite computations](hook.txt) use a specialization of the deficit hook. With power sums $p_l=V^l+(-1)^{l-1}W^l$, the Schur function for $(d,1^k)$ becomes $(V+W)V^{d-1}W^k$ and nonempty shapes containing a two-by-two square vanish. This follows by separating the horizontal and vertical strips. Thus multiplying by $V/(V+W)$ and taking $V^dW^k$ recovers the hook coefficient at positive total degree. This gives a finite calculation without solving the limiting equations.
