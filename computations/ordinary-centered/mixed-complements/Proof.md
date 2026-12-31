# An exponential gain for complements with large tails

Research draft of 31 December 2026, developed with OpenAI Codex. Proposed argument in characteristic zero. Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open.

## 1. The comparison

For $\lambda\vdash ab$ with $\ell(\lambda)\le a<b$ put
$$
 \begin{gathered}
 g=b-a,\qquad q=\lambda_1=a+s,\qquad t=s-g,\qquad
 \sigma=(q-\lambda_a,\ldots,q-\lambda_1),\qquad \theta=(q^g,\sigma),\\
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
 \end{gathered}
$$
We complement at the **first** row. Then $|\sigma|=at$, $|\theta|=bs$, and
$$
        S=[F^a(\operatorname{Sym}^t)]_\sigma,\qquad
        T=[F^b(\operatorname{Sym}^s)]_\theta,
$$
where $F$ denotes symmetric power at even $q$ and exterior power at odd $q$. Indeed the coefficient in the original multiplicity is the invariant dimension at constant weight on the slot side of matrix Cauchy. Dualizing that slot representation and twisting by $\det^q$ gives the complement and the permutation character $\operatorname{sgn}^q$. Applying Cauchy again gives these formulas.

Choose integers $n\ge g+1$ and $k\ge0$ and cut $\theta$ along the first $n$ rows and first $k$ columns. Put
$$
 \tau=(\theta_i)_{i\le n},\quad
 \nu=((\theta'_j-n)_+)_{j\le k},\quad
 \zeta=((\theta_{n+i}-k)_+)_{i\ge1},\qquad B=|\zeta|.
$$
Thus the first $n$ rows have lengths $\tau$, the part of the next $k$-column strip below these rows has column heights $\nu$, and $\zeta$ is the southeast remainder. Pad missing entries by zero. Set
$$
 \begin{gathered}
 m=n+k,\qquad C=m^2\log(2b),\qquad
 \eta=\min(1,\tau_n/b,\nu_k/b),\qquad d=1-\nu_1/b,
 \end{gathered}
$$
omitting $\nu_k/b$ when $k=0$, in which case $d=1$. Logarithms are natural.

**Theorem (proposed).** Suppose $1\le g<s\le b/100$. Assume
$$
 b\eta d\ \ge\ 10^{18}m^2 C(C+B)^2,\qquad
 32\prod_{j=1}^s\max\{.51,\nu_j/b\}\ \le\ 10^{-4}b^{-2}.                 \tag{1}
$$
Then
$$
                       T>0,\qquad T\ge \exp(2ag/3)\,S .                         \tag{2}
$$

The bounds force many copies of the first row. Indeed for $k>0$ the complement length is $n+\nu_1$, with $b-\nu_1\ge b\eta d>n+2$, while for $k=0$ the length is at most $n+B<b-2$ by (1). The zeros of $\theta$ padded to length $b$ count the copies of $q$ in $\lambda$. Thus $\lambda_1=\lambda_2$ and this is a **first legal order** at its fixed tail. Reducing $b$ by one and shortening just the first row by $a$ would give an illegal label. The parameter $B$ measures only the part outside a chosen hook. The sum $\sum_{i>s}\theta_i$ can be of order $as$, the full order of magnitude of the area of the complement. The case $k=0$ is useful too. In it one can cut after any $n\ge g+1$ large rows. No assumption that those rows have nearly equal lengths is needed.

This treats a different cut from [the minimum-height comparison](../first-order-torus/Proof.md). The sum of the deficits below row $s$ there is replaced here by the area outside a hook. For qualitative overlap with asymptotic results see [the discussion of Liu's preprints](../growing-excess/Proof.md), §7. We make no priority claim. The proof here supplies an explicit test and a factor depending exponentially on $ag$.

Two ideas are important. First, use even letters for the rows and odd letters for the columns. This describes a large part of the complement in low dimension even when its height is proportional to $a$. Second, extract the desired shape by integrating a highest **matrix coefficient** against a character at a positive diagonal tilt. The tilt cancels all linear phases, even at nonconstant row and column densities. Typical summands have a common explicit factor. Away from the center of integration that factor can vanish, so we bound the polynomial quotient by a small complex circle. Section 8 gives families with both signs and growing gaps.

## 2. A character identity for an arbitrary cut

We first work more generally with $[F^b(\operatorname{Sym}^s)]_\theta$, either choice of $F$, $|\theta|=bs$, $n\ge1$, $k\ge0$, $b/2\le\theta_1\le1.01b$, $s\le b/100$, $\nu_1<b$ and (1). The parameters $m,C,\eta,d,\tau,\nu,\zeta,B$ are as above. Here $0<\eta,d\le1$. In §1 the condition $\nu_1<b$ follows at once from $\ell(\theta)\le b$ and $n\ge1$. Useful immediate bounds are
$$
 b\ge10^{18}m^8,\qquad B\le10^{-9}\sqrt{b\eta d}/m,\qquad
 \tau_n>k+B,\qquad \nu_k>B\ (k>0),\qquad s\le2m.                    \tag{3}
$$
Indeed $C\ge m^2$, and the last bound follows by summing $\tau,\nu$ and $B$ and dividing by $b$. We may take $m\ge2$, since (1) forces $s\ge6$.

Let $U,V$ have dimensions $n,k$ and take $Z$ of dimension at least $\max(1,\ell\zeta)$. Use $U,Z$ even and $V$ odd, with the sign rule for permutations. Write $P_j(U|V)$ for super symmetric power, the direct sum of $\operatorname{Sym}^{j-r}U\otimes\bigwedge^r V$ over $0\le r\le j$ with parity $r\bmod 2$. All traces are ordinary traces, including on the odd part. Define
$$
 W=P_s(U|V),\qquad A=\bigoplus_{l=1}^s P_{s-l}(U|V)\otimes\operatorname{Sym}^l Z .
$$
On these spaces $F$ uses the sign rule as well. Splitting according to factors involving $Z$ gives
$$
          F^b(W\oplus A)=\bigoplus_p F^{b-p}W\otimes F^p A .
$$

Here are elementary facts justifying use of this alphabet. For a partition $\xi$, its Schur functor on $U|V$ has character
$$
   HS_\xi(x,y)=\sum_{\alpha\subseteq\xi} s_\alpha(x)s_{\xi'/\alpha'}(y).
$$
This follows by restricting the Specht module to permutations on the two alphabets and twisting the odd one by sign. On each Specht factor the symmetrizers defining $F^b(\operatorname{Sym}^s)$ have the same rank as in a large ordinary alphabet. They are fixed permutation algebra elements acting here by graded permutations. The displayed formula also follows by the substitution $p_j\mapsto p_j(x)+(-1)^{j-1}p_j(y)$ on power sums, by the trace of a cycle. Splitting off $Z$ additionally gives $\sum_{\xi\subseteq\gamma}HS_\xi\,s_{\gamma/\xi}(Z)$ for the character at $\gamma$.

The character $HS_\xi$ vanishes unless $\xi_{n+1}\le k$ by the skew formula. Call a surviving $\xi$ typical if $\xi_n\ge k$. On such a shape write $\rho=(\xi_1,\ldots,\xi_n)$ and $\omega=(\xi_{n+1},\ldots)'$. Then
$$
 HS_\xi(x,y)=P(x,y)s_\rho(x)s_\omega(y),\qquad
          P(x,y)=\prod_{i\le n,j\le k}(1+y_j/x_i).                  \tag{4}
$$
Indeed the power sum substitution cancels $x_i$ against $y_j=-x_i$, giving zero in the smaller alphabet, so $\prod(x_i+y_j)$ divides the character. The largest total $x$ degree is $|\rho|$ and the smallest is at least $|\rho|-nk$, by $\xi_i-\alpha_i\le k$ in the skew formula. Thus the quotient is homogeneous in $x$. The term of largest $x$ degree gives (4). This includes $k=0$.

By the typical part we mean keeping only typical $HS_\xi$ in the Schur expansion of the $U|V$ alphabet, before multiplying by any correction factors. This is a positive sum. Even each fixed $p$ gives such a sum at every Schur type of $Z$, by separating out the number of $Z$ letters in each site and using the same permutation algebra argument.

For $p,i,j\ge0$ define a rational $GL(U)\times GL(V)$ representation
$$
 Y_{pij}=\operatorname{Hom}_{GL(Z)}
 \left(S_\zeta Z,\,
 F^p A\otimes\bigwedge^i(U^*\otimes Z)
                 \otimes\operatorname{Sym}^j(V^*\otimes Z)\right).
$$
In the correction factors the powers and tensor products are ordinary. Let $R_{pij}$ be the character of $F^{b-p}W\otimes Y_{pij}$, and $R_{pij}^+$ the same expression keeping only the typical part of $F^{b-p}W\otimes F^p A$ **before** inserting the correction factors and taking $\operatorname{Hom}$. Then
$$
 [F^b(\operatorname{Sym}^s)]_\theta
     =\sum_{p+i+j\le B}(-1)^{i+j}
            [s_\tau(x)s_\nu(y)]\,R_{pij}^+(x,y)/P(x,y).             \tag{5}
$$
The quotient is a rational representation character by (4), meaning a finite linear combination of Laurent monomials. Brackets denote decomposition into irreducible characters.

To verify (5), test a single original Schur type $\gamma$ of size $bs$ and branch off $Z$. After (4), extracting $\tau,\nu$ against the two correction factors gives
$$
 (-1)^{|\rho|-|\tau|+|\omega|-|\nu|}
              s_{(\rho/\tau)'}(Z)s_{\omega/\nu}(Z).
$$
This is exterior and ordinary Cauchy, using the adjunction of tensoring by a dual. Zero is understood unless $\rho\supseteq\tau,\ \omega\supseteq\nu$. Put $\xi_0=(\tau,\nu')$ and let $\gamma_H$ be the intersection of $\gamma$ with the union of the first $n$ rows and first $k$ columns. Necessarily $\gamma_H\supseteq\xi_0$. The two skew additions in $\xi/\xi_0$ occupy disjoint sets of rows and columns. Consequently the full expression before extracting $S_\zeta Z$ is
$$
 \sum_{\xi_0\subseteq\xi\subseteq\gamma_H}
       (-1)^{|\xi|-|\xi_0|}s_{(\xi/\xi_0)'}(Z)s_{\gamma/\xi}(Z).
$$
The southeast part outside $\gamma_H$ has at most $B$ boxes. When $k>0$, it is disjoint in both rows and columns from $\gamma_H/\xi$ by $\tau_n>k+B$ and $\nu_k>B$. When $k=0$ disjointness follows from $\tau_n>B$. Thus its Schur factor comes out of the sum. What remains is $1$ if $\gamma_H=\xi_0$ and zero otherwise, by skew branching on two alphabets with opposite power sums. The southeast factor then contributes to $S_\zeta Z$ exactly for $\gamma=\theta$. All terms used have $p+i+j\le B$ by $Z$ degree. This proves (5).

## 3. The tilt and the largest monomial

Write $H_l(x,y)$ for the character of $P_l(U|V)$ and $H=H_s$. Give its monomials their normalized positive weights $x^\alpha y^\beta/H$, with $\alpha_i\ge0$, $\beta_j\in\{0,1\}$ and total $s$. Choose positive $x,y$ so the means are
$$
        \mathbb E\alpha_i=\tau_i/b+B/(nb),\qquad
        \mathbb E\beta_j=\nu_j/b.                                    \tag{6}
$$
Such a choice exists and is unique up to common scale. The convex hull is given by $\alpha\ge0$, $0\le\beta\le1$ and total $s$, since its vertices have at most one entry away from endpoint constraints and are integral. The prescribed point is in the relative interior. In logarithmic coordinates of sum zero subtract its linear functional from $\log H$. The result grows to infinity by the positive minimum support gap on the unit sphere and is strictly convex by the covariance Hessian. Its minimum gives (6). By swapping coordinates the parameters in each alphabet are decreasing with their means, with ties preserved. Normalize $x_1=1$.

The coefficients $H_l$ are positive and log concave in $l$, being convolutions of geometric sequences and two-term sequences. For instance the lower triangular Toeplitz matrices of these sequences have nonnegative two by two minors and so does their product by Cauchy–Binet. This also applies after deleting odd letters. Hence
$$
 r=H_{s-1}/H=\Pr(\alpha_1\ge1)\ge
             \frac{\mathbb E\alpha_1}{1+\mathbb E\alpha_1}\ge 1/3 ,
$$
because $\tau_1\ge b/2$. Indeed $\Pr(\alpha_1\ge l)=H_{s-l}/H\le r^l$. Also
$$
 x_n\ge\eta/2,\qquad \eta\le y_j\le3/d                                \tag{7}
$$
for every odd coordinate. The first follows from $\mathbb E\alpha_n\le x_n\mathbb E\alpha_1$, using the same tail formulas and $\mathbb E\alpha_1\le1.02$. For $y_j$ the lower bound follows from $\mathbb E\beta_j=y_j H_{s-1}^{(-j)}/H\le y_j$, where the superscript deletes letter $j$. The odds of presence are $y_j H_{s-1}^{(-j)}/H_s^{(-j)}\ge y_j r$ by log concavity, giving the upper bound.

Let $p_*$ be the largest normalized monomial weight. We have
$$
                 p_*\le32\prod_{j=1}^s\max(.51,\nu_j/b)\le 10^{-4}b^{-2}.   \tag{8}
$$
A maximizing monomial uses $l=\min(s,\#\{j:y_j>1\})$ of the largest odd parameters and $s-l$ copies of the first even letter. Conditioning an odd letter to be present does not increase the presence probability of another odd letter or the tail probability $\Pr(\alpha_1\ge u)$ for any $u$. Indeed conditioning on absence or presence gives total $s$ or $s-1$ in the remaining alphabet. Both probabilities are increasing in this total by the odds formula and the tail formulas using log concavity. The argument repeats after fixing other presences. For $u\ge6$, the unconditional tail is at most $.51^u$. Otherwise log concavity between $0,u$ gives $\mathbb E\alpha_1>\sum_{j=1}^6 .51^j>1.02$. For $u\le5$ use the bound $32\cdot .51^u$. This proves (8).

## 4. A common integral on two unitary groups

Let $D,E$ be positive diagonal matrices with entries $x,y$, and $L,M$ independent Haar matrices in $U(n),U(k)$, omitting the second group if $k=0$. Use the highest matrix coefficient
$$
 c(L,M)=\prod_{i\le n}\det(L_{[i]})^{\tau_i-\tau_{i+1}}
        \prod_{j\le k}\det(M_{[j]})^{\nu_j-\nu_{j+1}},
$$
where the blocks are leading principal and the next part at each end is zero. It has this form by realizing the unit highest vector in a product of exterior powers. Put $D_*=\dim S_\tau U\dim S_\nu V$. For any rational representation character $Q$,
$$
 [s_\tau s_\nu]Q=\frac{D_*}{x^\tau y^\nu}
                 \int Q(DL,EM)\overline{c(L,M)}\,dL\,dM .            \tag{9}
$$
This follows by matrix coefficient orthogonality, since the highest vector has the indicated diagonal eigenvalue. We use the same notation for the class function and the character on diagonal entries.

Put
$$
 f=\frac{\operatorname{tr} W(DL,EM)}H,\qquad
 d_{pij}=\operatorname{tr}Y_{pij}(D,E),\qquad
 w_{pij}=\frac{H^{b-p}}{(b-p)!}d_{pij}.
$$
For all $p+i+j\le B$ we will obtain a **common** $J\ge e^{-12C}$ with
$$
 \tfrac12 J w_{pij}\le
   \int\frac{R^+_{pij}(DL,EM)}{P(DL,EM)}\overline c\,dL\,dM
                         \le2J w_{pij}.                             \tag{10}
$$
Here and below $P(DL,EM)=\det(I+(DL)^{-1}\otimes EM)$, and a quotient at a zero is evaluated by cancellation. Terms with $d_{pij}=0$ are zero. Fix the other terms and put $u=b-p$.

### Traces of powers and atypical terms

Cycle expansion gives, with $F_0=\max(|f|,1/2)$,
$$
 \left|\frac{u!}{H^u}\operatorname{tr}F^u W(DL,EM)-f^u\right|
                    \le F_0^u\big(\exp(2 b^2 p_*)-1\big).            \tag{11}
$$
In fact the normalized one-site matrix has trace norm $1$ and operator norm $p_*$. A cycle of length $l$ has absolute trace at most $p_*^{l-1}$, including the optional parity operator on an even cycle. The sign of $F$ also costs nothing. A permutation with $u-j$ cycles moves at most $2j$ positions. Summing with $\sum_\pi z^{u-\#\mathrm{cycles}(\pi)}=\prod_{i=0}^{u-1}(1+iz)$ gives (11).

The contribution removed in $R^+$ obeys
$$
       |R_{pij}(DL,EM)-R^+_{pij}(DL,EM)|
                     \le w_{pij}\exp(4C-b\eta/32).                  \tag{12}
$$
To see this, first separate the Schur types of $Z$ in $F^p A$. For each type take the corresponding representation $Y_0$ on $U,V$. In the atypical part of $F^u W\otimes Y_0$, every ordinary $U$-type $\alpha$ satisfies $\alpha_n<k$ by the skew formula. Since $x$ is decreasing, $s_\alpha(x)\le(\dim S_\alpha U)x^\alpha$, by dominance of the weights. The dimension is at most $(bs+1)^{n^2}\le e^{2C}$ by interlacing. Thus the positive trace of that part is at most $e^{2C}$ times the sum of monomials of the full trace with exponent of $x_n$ below $k$. Bound this sum by $2^k$ times the full trace with $x_n$ replaced by $x_n/2$.

The ratio of the one-site trace after this change to $H$ is at most $1-x_n r/2\le1-\eta/12$. The maximum monomial relative to the original $H$ is still at most $p_*$. The proof of (11) with $F_0=1-\eta/12$ gives a normalized bound $\exp(2b^2p_*-u\eta/12)$ for that power, and $u\ge b/2$. The trace of $Y_0$ cannot increase on decreasing $x_n$. Now restore the correction factors and take the $Z$ multiplicity. For each $Z$ type these operations simply tensor with the associated multiplicity space in the correction. This proves (12) on the positive diagonal. It holds on $DL,EM$ as well since traces of a positive matrix times a unitary are bounded by the positive trace.

### Decay away from a scalar

Let $D_{\rm ang}$ be the greatest chord distance between eigenvalues of $L,M$ taken together. Then
$$
                1-|f|\ \ge\ \eta d\,D_{\rm ang}^2/512 .               \tag{13}
$$
In an eigenbasis of $L,M$, $f$ is the weighted mean of unit phases attached to the monomials of $W$, with weights the corresponding diagonal entries of $W(D,E)/H$ in this basis. We compare phases obtained by adding one of two letters to any monomial of degree $s-1$.

For an even letter the diagonal entry after addition is at least $x_n$ times the old diagonal entry before division by $H$. Here is a direct justification in any unitary basis. With $A_0$ the matrix of $D$ in that basis, the diagonal entry of its symmetric power at $\alpha$ is
$$
            \mathbb E\prod_i |z_i|^{2\alpha_i}/\alpha!
$$
for a centered complex Gaussian vector of covariance $A_0$ obtained by a linear image of independent rotationally invariant standard complex Gaussians. For identity covariance the symmetric tensor moment is scalar by unitary invariance, with normalization given by $\mathbb E|z_1|^{2l}=l!$, proving the formula by applying $A_0^{1/2}$. Split off $x_n e_i e_i^*$ as an independent covariance. Expanding the normalized moment gives the sum over $h\le\alpha_i$ of $\binom{\alpha_i}h x_n^h$ times the remaining moment at $\alpha-he_i$. After increasing $\alpha_i$ by one use terms $h+1$ and $\binom{\alpha_i+1}{h+1}\ge\binom{\alpha_i}h$. For an absent odd letter the corresponding lower factor is $y_k$, by the ratio of the two principal minors of the positive conjugate of $E$, whose Schur complement is at least $y_k$.

For two even letters the sum of the smaller weights over the pairs is therefore at least $x_n H_{s-1}/H\ge\eta/6$. For one even and one odd letter restrict to monomials without that odd letter. The total before adding a letter, divided by $H$, is at least $rd$. Indeed compressing $E$ away from one unit vector gives eigenvalues at least $y_2,\ldots,y_k$ by interlacing. With the largest parameter deleted the ratio is $H_{s-1}^{(-1)}/H\ge r(1-\mathbb E\beta_1)$ as in (7). Thus the smaller weights sum to at least $\eta d/6$ in either kind of pair.

Choose an even-even or even-odd pair at chord distance at least $D_{\rm ang}/2$ by the triangle inequality through any even letter. The corresponding phases have the same distance. The sum of their two squared distances from any common unit phase is at least half their squared separation. Each monomial occurs at most twice among these pairs. The mean squared distance from the direction of $f$ is $2(1-|f|)$, using any direction if $f=0$. This proves (13).

### The quotient off the central region

Set
$$
                   R=\frac{1}{10^5 m(C+B)} .
$$
Off $D_{\rm ang}\le R$, (13) gives $b(1-|f|)\ge10^5 C$. By (11), (12), the bound $|\operatorname{tr}Y_{pij}(DL,EM)|\le d_{pij}$ and $u\ge b/2$, the absolute value of $R^+_{pij}$ there is at most $e^{-1000C}w_{pij}$. For division we use the same estimate with $EM$ replaced by $zEM$ for $|z-1|\le2/b^2$. Indeed the one-site trace divided by $H$ changes by at most $4s/b^2$, and the trace norm and operator norm bounds in (11) grow by at most $\exp(2s/b^2)$. One can use (11) with $F_0$ increased by $4s/b^2$ and $p_*$ replaced by $2p_*$, since a cycle of length at least two then costs at most $(2p_*)^{l-1}$. The absolute trace bound for $Y_{pij}$ and the bound on the atypical trace grow at most by $\exp(4(bs+B)/b^2)$ by their degrees, allowing the negative exponents from the duals. These estimates leave the stated margin.

With $h=nk>0$, the polynomial $P(DL,zEM)$ is a product of $h$ factors $1-z/z_i$. Choose a radius in $[b^{-2},2b^{-2}]$ at distance at least $1/(4hb^2)$ from every $|1-z_i|$ by excluding intervals. On this circle about $1$, each factor is at least $1/(16hb^2)$ in modulus, by separating $|z_i|\le4$ and $|z_i|>4$. Thus the reciprocal is at most $e^{6C}$. The quotient by $P$ is regular near the disk by (4), so the maximum principle gives
$$
          |R^+_{pij}/P|\le e^{-900C}w_{pij}\qquad(D_{\rm ang}>R).    \tag{14}
$$
For $k=0$ the division is unnecessary.

## 5. The common central mass

On $D_{\rm ang}\le R$ rotate both matrices by the same unit scalar so $L=e^{iX}$, $M=e^{iY}$ for Hermitian $X,Y$ of operator norm at most $2R$. The integrand in (10) is unchanged since $F^u W\otimes Y_{pij}$ has total scalar degree $sb-B=|\tau|+|\nu|$. Put
$$
        A_0=|f|^b|c|,\qquad
        J=P(D,E)^{-1}\int_{D_{\rm ang}\le R} A_0\,dL\,dM .
$$
We have $1\le P(D,E)\le e^{3C}$ by (7), since $1+6/(\eta d)\le(2b)^3$. Moreover,
$$
 \frac{P(DL,EM)}{P(D,E)}
    =\det\big(I+K(I+K)^{-1}(L^{-1}\otimes M-I)\big),\qquad K=D^{-1}\otimes E,
$$
by cyclic permutation in the determinant. Thus the logarithm of this ratio from the identity has modulus at most $8nkR$ by the norm series.

We give details of phase cancellation. Each of $f$ and the principal minors in $c$ is an expectation of $e^{iZ_0}$ for some real variable with $|Z_0|\le4mR$. This follows by spectral resolution on $W$ or an exterior power of either alphabet. Their means are respectively
$$
  \sum_{i\le n}(\tau_i/b+B/(nb)) X_{ii}+\sum_{j\le k}(\nu_j/b) Y_{jj}
$$
and the traces of the corresponding leading blocks of $X,Y$. For the first formula the diagonal of the derived action in the monomial basis pairs the diagonal variables with their occupancies. Thus $b$ copies of the first mean cancel the mean in $c$ up to an error of at most $2BR$.

For $|Z_0|\le l\le1/10$, $F_1=\mathbb E e^{iZ_0}$ has a choice of argument satisfying
$$
           |\arg F_1-\mathbb E Z_0|\le 4l(-\log|F_1|).
$$
In fact after centering, the absolute imaginary part is at most $l\,\operatorname{Var}(Z_0)/3$ by the cubic sine bound, and the real part exceeds $1/2$. For two independent copies, $1-|F_1|^2$ is the mean of one minus the cosine of the difference, at least $2\operatorname{Var}(Z_0)/3$. This proves the bound. Hence on $A_0\ge e^{-100 C}$,
$$
          |\arg(f^b\overline c)|\le2BR+1600mRC<.017
$$
for a suitable argument. Since $|f-1|\le 2sR$, $|f^{-p}-1|\le e^{4sBR}-1$. The normalized trace of $Y_{pij}(DL,EM)$ divided by $d_{pij}$ differs from $1$ by at most $2(sp+i+j)R$ by the unitary action on its containing tensor space. Here $sp+i+j\le2mB$. The power trace differs relatively from $f^u H^u/u!$ by at most $\exp(2b^2p_*)-1$ by (11). The bound (12) is at most $e^{-900C}w_{pij}$. Combining these inequalities shows that on this part of the center the real part of the integrand in (10) lies between $.9$ and $1.1$ times $A_0 w_{pij}/P(D,E)$. On the rest of the center its modulus is at most $3e^{-100C}w_{pij}$ by the same absolute bounds.

For completeness, the Haar probability that both matrices have operator norm distance at most $b^{-2}$ from the identity is at least $(1+2b^2)^{-2m^2}\ge e^{-6C}$. Indeed a maximal separated set in the product group in the maximum of the two operator norms gives a covering, and the disjoint balls of half radius in the ambient normed space give the cardinality bound by volume. On this set $D_{\rm ang}\le 2b^{-2}\le R$ and $A_0\ge1/2$. The latter follows by the spectral bound $2\max(s,m)b^{-2}$ on every angle in each factor and by $b+\tau_1+\nu_1\le4b$ on the number of factors. Thus $J\ge e^{-12C}$. Using (14) on the remaining region proves (10).

## 6. Inserting the correction factors

For $l=i+j>0$ we have
$$
  d_{pij}\le\left(\frac{8m B}{\eta H}\right)^l d_{p+l,0,0},
       \qquad w_{pij}\le10^{-l} w_{p+l,0,0}.                         \tag{15}
$$
Indeed the one-$Z$ component of $A$ is a direct sum of copies of $Z$, indexed by monomials of $P_{s-1}(U|V)$, with total weight $H_{s-1}\ge H/3$. Decompose $F^p A$ by occupancies of those copies, with the remaining summands kept together. Each label weight is at most $p_*H$ by completing with the first even letter. For an ordered selection of $l$ different empty labels in succession the available weight is at least $(1/3-Bp_*)H\ge H/4$ at each step. Replace the two correction factors by their containing ordinary tensor powers. Their dual letters cost at most $(2m/\eta)^l$ in positive trace by (7). Insert the resulting $l$ ordered copies of $Z$ at the selected empty labels, with occupancy one, valid in either parity and either choice of $F$. Each resulting occupancy summand can be marked in at most $B^l$ ways to recover the insertions.

This gives the first inequality of (15). The ratio of the factorial terms in $w_{pij}$ and $w_{p+l,0,0}$ costs at most $(2H/b)^l$ as $B\le b/2$. This gives $(16mB/(b\eta))^l\le 10^{-l}$ by (1). All inequalities follow on the indicated $Z$ multiplicity by counting the same $GL(Z)$-summands with their positive diagonal weights.

For $D_0=\sum_p w_{p,0,0}$, equations (5), (9), (10), (15) give
$$
 [F^b(\operatorname{Sym}^s)]_\theta
   \ge \frac{D_*J}{x^\tau y^\nu}
       \left(\tfrac12-2\sum_{l\ge1}(l+1)10^{-l}\right)D_0
   \ge \frac{e^{-13 C}}{x^\tau y^\nu}D_0 .                            \tag{16}
$$
Here the parenthesis exceeds $.03$ and $C\ge4$. In fact
$$
             D_0\ge \frac{H^b}{b!}\binom bB \frac{f^\zeta}{4^B}>0,
$$
where $f^\zeta$ is the Specht dimension. In the term $p=B$ take $B$ different labels from the one-$Z$ component. The same weight estimate gives total weight at least $(H/4)^B/B!$ and on each choice we have $Z^{\otimes B}$ with the stated multiplicity. These conclusions hold for both signs under the general hypotheses of §2.

## 7. Comparison with the old alphabet

Return to the setting of §1. Since $\tau_1=q=b+t\ge b$, all the general hypotheses hold. The first $g$ even parameters equal $1$ by (6). Let $x'$ omit these and put $H'=H_t(x',y)$. Primed versions of $W,A$ use $t$ and the smaller even alphabet. The source type $\sigma$ contributes a term of even weight $\tau_0=(\tau_{g+1},\ldots,\tau_n)$ and odd weight $\nu$ on $S_\zeta Z$. This follows by taking the maximal hook inside $\sigma$ in the skew branching formula of §2, then using (4). Moreover $A'$ embeds as a parity preserving, weight preserving space in $A$, equivariant for $GL(Z)$, by multiplying by one copy of each fresh even letter. This gives the upper bound
$$
 S\le \frac1{x^\tau y^\nu}
       \sum_{p\le B}\operatorname{tr}F^{a-p}W'(x',y)\ d_{p,0,0}.     \tag{17}
$$

Put $A_l=H_l(x',y)$, $r=A_t/H=H'/H$ and let $w$ be the largest monomial weight of $W'$ divided by $H$. Then
$$
       w\le\min(r,p_*),\qquad
       H=\sum_{j=0}^s N_j A_{s-j},\qquad N_j=\binom{g+j-1}j.
$$
Indeed every monomial of $W'$ can be completed with the $g$ fresh letters. Thus $r\le 1/N_g$. For the two smallest gaps we also need
$$
                A_{t-1}A_{t+1}\ \ge\ (A_t^2-wH A_t)/2 .             \tag{18}
$$
Group ordered pairs of old monomials by their combined exponent vector of total $2t$. Their product is fixed within each group. The polynomial counting splits by the degree of the first monomial is a product of $1+z+\cdots+z^L$ for each even coordinate with sum $L$, of $1+z$ for each odd coordinate with sum one and of $z$ for each odd coordinate with sum two. Remove the monomial shift $z^h$. The remaining polynomial is palindromic of degree $2d_0=2(t-h)$.

When it is nonconstant, write it as $(1+\cdots+z^L)G(z)$, $L>0$. Its middle coefficient contains both $G_{d_0}$ and $G_{d_0-L}$, which are equal by palindromy of $G$, using zero outside its range. The middle coefficient minus the preceding one is $G_{d_0}-G_{d_0-L-1}$. Thus the preceding coefficient is at least half the middle one. The constant cases occur only for two identical monomials supported on odd letters. Their total contribution to $A_t^2$ is at most $wH A_t$. This proves (18).

Retaining $j=g-1,g,g+1$ in $H$ and using the arithmetic and geometric means gives
$$
        1\ge N_g r+\sqrt{2N_{g-1}N_{g+1}r(r-w)} .
$$
Since $w\le 10^{-4}$, this gives $r<.42$ at $g=1$ and $r<.20$ at $g=2$. At $g=3$ the direct bound is $r\le.10$. For all $g$,
$$
                  r+a w\le r+.01\sqrt r\le e^{-.68g}.              \tag{19}
$$
The first inequality uses $w^2\le rp_*$ and (8). The second follows at $g\le3$ from the bounds just obtained. At $g\ge4$, $N_g\ge 4^g/(2g)$ by checking four and taking successive ratios. So the second expression multiplied by $e^{.68g}$ is at most
$$
       2g(e^{.68}/4)^g+.01\sqrt{2g}\,e^{-.013g}<.48+.054<1
$$
by monotonicity of the first term and maximization of the second.

On the positive diagonal, cycle expansion as in (11) gives
$$
       \operatorname{tr}F^v W'\le
                \frac{(H'+v wH)^v}{v!}.
$$
Indeed the trace of a cycle of length $l$ is bounded in modulus by $H'(wH)^{l-1}$. Compare (17) termwise with (16), using $v=a-p$, $(b-p)!/(a-p)!\le b^g$, $H\ge1$ and (19). The comparison factor has logarithm bounded above by
$$
                 13C+g\log b-.68(a-B)g\le -2ag/3 .
$$
Here $a\ge.99b$, $B\le.001b$ and $13C+\log b\le.001b$ by (1). This proves (2) without dividing by a multiplicity. $\square$

## 8. Families with many boxes below row $s$

Take $t=2u$, $1\le g\le u$, $s=t+g$, $a>s$, $b=a+g$ and $q=a+s$. Write $a-s=2v+e$, $e\in\{0,1\}$. Set
$$
               \sigma=(q^u,t^v,u^e),\qquad \theta=(q^g,\sigma).
$$
Pad by zeros and take the inverse complement for $\lambda$. Its area is $ab$ since $|\sigma|=at$. There are $u$ missing rows in $\lambda$ and, when $a$ is sufficiently large relative to $u$, repeated first rows of length $q$. This is a first legal order. For $v\ge u$ the excess below the minimal cut is
$$
              \sum_{i>s}\theta_i=t(v-u)+ue,
$$
which is of order $as$ if $a/u\to\infty$. Take $n=g+u$, $k=t$. The new column heights are $\nu=((v+1)^{ue},v^{t-ue})$, with $B=0$. In particular $\eta,d$ are bounded away from zero.

For instance let $u$ grow and choose $a$ in $[u^{10},2u^{10}]$ with either parity of $a-s$. Both tests (1) hold eventually uniformly for $1\le g\le u$. Moreover the source is positive. Apply (16) to the old shape $\sigma$ itself with $b,s,n$ there replaced by $a,t,u$ and $k=t$ unchanged. Here $\sigma_1=q\le1.01a$ eventually and $B=0$, so this works for both choices of $F$. These examples have a linearly large complement height, growing width parameter $s$, and a nonzero source in both signs.

These families also allow **every** southeast partition of size $B\le u^2$ for large $u$. Add its successive parts to the first $\ell(\zeta)$ rows of the block $t^v$ and shorten the last $B$ rows of the same block by one each. The two sets are disjoint and the result is a partition. This preserves total area and gives exactly the prescribed remainder, with only $\nu_k$ changing in the column list, from $v$ to $v-B$. The tests persist uniformly since $B\le C$, and (16) again gives a positive source.

The argument requires a sufficiently sparse one-site distribution in (8), and a cut with the scale separation in (1). It supplies neither a uniform proof for all possible cuts nor injectivity of a specified equivariant map.

## 9. Finite checks

Run `python3 -B characters.py`, `python3 -B peaks.py` and `python3 -B pairs.py` with assertions enabled.

* The character calculation expands the signed site powers in mixed letters, removes atypical summands and checks (4) and (5) against independent ordinary weight counts and the Weyl formula. It compares 374 labels, 140 with nonempty southeast remainder, including both signs. A further 2,464 checks test the weighted one-letter insertion estimate before the parameter simplifications of (15).
* The estimates in `peaks.py` use exact rational arithmetic to check 65 tilted laws, 1,119 conditioned tails, 1,178 two-block tests of (13) that include noncommuting matrices and 24,357 instances of the highest matrix integral in rank two. The example sizes are tested at three large parameter values with three gaps and both parities, on the source and the target. The bound uses the maximum allowed size of the additional southeast partition.
* The pair calculation checks 10,672 split polynomials including 78 pure odd exceptions, 75 weighted comparisons in (18), numerical bounds in (19) and 207 uniform examples satisfying the atom cap.

The saved outputs are [characters.txt](characters.txt), [peaks.txt](peaks.txt) and [pairs.txt](pairs.txt). The checks test finite identities and parts of the estimates. Their validity over the full parameter range depends on the proof.
