# Asymptotics in the algebra with both bounds removed

Local research draft, 15 December 2026. Use [the notation for the slice](Slice.md). Both alphabet lengths are fixed. The list $p=(\mu,\eta)$ is the concatenation of two partitions. Define $N\ge1$ by
\[
                N=\prod_i R_i,\qquad R_i=1+p_i/N.                    \tag{1}
\]
Existence and uniqueness follow by monotonicity. Write $R_*=\max_i R_i$. Assume $N\to\infty$, so some part grows. One can also use a common scale $N$ with $\prod R_i\sim N$ throughout this note. Thus $R_*=O(N)$.

## 1. The product and critical point

Pass to subsequences with all $1/R_i\to h_i$, all ratios of scales convergent in the extended sense, and all bounded parts fixed. The main letters have $h_i<1$, and at least one has $h_i=0$. Use radii $e^{w_i/R_i}$ for main letters with $w_i<0$. All other letters have exponents $o(N)$ and are denoted by $Z$. The raw product is
\[
            \mathcal P(V)=\prod_{m\in\mathbb N^{\dim V}\setminus\{0\}}
                             (1-V^m)^{-1},\qquad V=(U,Y).
\]
Use $\nu=\bigotimes_{i\ {\rm main}}\nu_{h_i}$ with $\nu_h=h\sum_{k\ge0}\delta_{kh}$ at $h>0$, and Lebesgue measure at $h=0$. Define
\[
     \Psi(w)=\int -\log(1-e^{w\cdot t})\,d\nu(t),\quad
     z_i=1-h_i,\quad A(w)=\int e^{w\cdot t}\,d\nu(t)>0 .
\]
Then $N^{-1}\log\mathcal P$ at $Z=0$ converges locally analytically to $\Psi$. Its ordinary first derivatives in each $Z$ at zero tend to $A(w)$. The limiting equations $\nabla\Psi(w)=z$ have a unique interior solution.

Here are details for the integrable logarithmic singularity. On compact complex neighborhoods with all $\Re w_i$ strictly negative, for the modes using only main letters put $v=\sum_i m_i/R_i$. Modes with $v>1$ have exponentially decreasing logarithms, with the normalized sum over $v>L$ bounded by $C e^{-cL}$. For $v\le\delta\le1$, the number of nonzero modes is $O(\delta N)$. To see this choose a positive coordinate and bound its choices by $\delta R_i$ and the other counts by $1+\delta R_j\le2R_j$. On dyadic shells the log series has modulus at most $C+|\log v|$. Summing gives $O(\delta(1+|\log\delta|))$ after normalization. The same bounds hold for the limiting integral. Thus Riemann summation off the origin proves the convergence. For nonzero extra exponents every log series converges absolutely on a fixed small polydisc in $Z$, with a geometric majorant there and exponential decay in $v$. The linear terms choose one extra letter and allow every main exponent, including zero. These observations give local analytic convergence also in $Z$, hence convergence of derivatives.

The Hessian is positive definite by the integral of positive multiples of $(u\cdot t)^2$ for nonzero directions $u$. The support spans all main coordinates. The function $\Psi-w\cdot z$ tends to infinity at infinity in the negative orthant since every $z_i>0$. At a finite boundary point it also diverges, by the lower bound $A(w)$, a product of factors diverging individually as $w_i\uparrow0$ with the other parameters bounded. Strict convexity now gives the critical point.

## 2. Extraction with two Weyl factors

We claim eventual positivity and
\[
              \log R(\mu,\eta)=N(\Psi(w)-w\cdot z)+o(N).           \tag{2}
\]
We need also the following stronger lower bound at the actual finite radii $V_0$ described below, for some fixed $C$ along the subsequence,
\[
                 R(\mu,\eta)\ \ge\
                    N^{-C}\mathcal P(V_0)V_0^{-p}.                  \tag{3}
\]
Multiply $\mathcal P$ by $D(U,Y)$ from [the finite formula](Slice.md) to obtain the character of $R$. Then extract using the two normalized Weyl factors. We verify the hypotheses and prefactor estimates of the [sublinear extraction argument](../unequal-deficits/Rare.md). Here all exponents are prescribed independently. There is no site equation and there are no extra periods.

Within each alphabet group main indices by comparable $R_i$. Use a common scale $R$ per group, one for bounded scales and the largest scale otherwise. This replaces $w_i$ by $R w_i/R_i$, a change having bounded invertible limit. Use centered shifts $\rho_i=(m+1-2i)/2$ with positions restarted within each group of $m$ letters. Normalize each pair in that alternant by $R$. Across consecutive scales use the ordinary factors $1-V_j/V_i$ for $i$ earlier than $j$, multiplied by $R_j$ if $j$ is main. Their limits are strictly positive, since $R_j/R_i\to0$ and $w_j<0$. In $D$ multiply each main singleton factor by $R_i$ and each main mixed factor by $\min(R_i,R_j)$. These too have nonzero positive limits, including when both indices grow. All these normalizations cost only powers of $N$, are permutation invariant within the requisite groups when taken as products, and give bounded holomorphic amplitudes locally. For a mixed factor the chosen scalar does not depend on the tilt variables. At coincident limiting tilts use the alternating division in [Extraction, Section 3](../harmonic-products/Extraction.md). The finite shifted slope differences in common coordinates are at least $1/(NR)$, with the sign giving positive alternating factors. This uses transposition symmetry and the positive Hessian exactly as there.

For the main exterior take the integer box $0\le m_i\le\lceil R_i\rceil$ in the main exponents, with the all-zero point excluded and no extra letters. It has order $N$ points. Their radii are bounded below by a positive constant. For $0<t<1$ bounded below, the ratio $(1-t)/|1-te^{i\phi}|$ is bounded above by $\exp[-c(1-\cos\phi)]$ for a uniform $c>0$, also as $t\uparrow1$. On bounded scaled angle boxes away from zero the average of $1-\cos$ of the phases is bounded below, by consecutive integers on bounded axes and the limiting intervals on growing axes. More explicitly a zero would force the linear phase to vanish modulo $2\pi$ on the full product support, hence all principal angles to be zero. Pass to fixed interval lengths on the bounded axes by subsequences. At a large scaled angle the normalized geometric sum on that axis is $O(1/|\theta_i|)$ for $\theta_i$ the angle times $R_i$. Omitting one point costs $O(1/N)$. This gives the exponential gap required in Rare.

For extra indices use separate groups in each alphabet as in [Rare, Sections 2–5](../unequal-deficits/Rare.md), using radii $(B_g/N)e^{t_i}$ for comparable growing exponents of order $B_g$, and $1/N$ for the bounded parts on their coefficient circles. Take the finite solution of the main and growing equations for the raw product with bounded letters zero, and use its main and growing radii together with those bounded circles for $V_0$. The solution exists by Section 1 and the triangular limiting Jacobian of Rare. The derivative $A$ is common to both kinds of extra letters. Mixed derivatives with two distinct extra indices cost both radii in logarithmic coordinates. Cross factors between main and extra letters in the same alphabet tend to one, as do factors of $D$ involving extra letters. Thus the bounded extraction gives separate positive tableau factors in the two alphabets. The exterior estimates and analytic division for the growing groups apply independently in each alphabet, since their alternating factors are separate. Every radius lies between a constant times $1/N$ and one.

It follows that the local Gaussian term is relatively accurate also for arbitrarily slow growing extra parts. It is at least an inverse power of $N$ times $\mathcal P(V_0)V_0^{-p}$. Indeed all angle measures and normalized determinants cost at most polynomial factors, the shifted tie differences in growing groups are bounded below by constants times $1/B_g$, and the bounded letters change the raw logarithm by $O(1)$. This proves (3). The reverse bound up to a polynomial follows by the coefficient integral. Since the extra parts cost $o(N)$ in the logarithm this proves (2).

## 3. Relative extraction when all deficits are small

Suppose $|\eta|=m=o(N)$ and take $N$ common to the positive-only data and the full data, with $\prod_i(1+\mu_i/N)\sim N$. Along fixed limiting scales as above,
\[
   R(\mu,\eta)
        = R(\mu,\varnothing)\,(NA(w))^m
                \frac{f^\eta}{m!}\exp(o(1+m)).                      \tag{4}
\]
Here $f^\eta$ counts standard tableaux and $f^\varnothing=1$. For bounded $m$ the exponential factor tends to one.

For precision, the relative argument in [Factor](../small-base-rate/Factor.md) simplifies as follows. There is no change in site degree. The positive-only reference is an actual coefficient by (2). The logarithm divided by $N$ is analytic uniformly in ordinary deficit variables by Section 1. The growing deficit radii at the solution are $\eta_j/(NA)(1+o(1))$, bounded ones being set to zero in the equations. After dividing the main gradient rows by $N$ and each growing positive row by $B_g$, the perturbation is $O(m/N)$ by the analytic Taylor bound and the radius supplied by each growing positive derivative. The averaged Jacobian tends to an invertible matrix, so the positive tilts change by $O(m/N)$. The cost in their reference objective is $O(m^2/N)$ by stationarity. The new linear terms of the log product and the inverse deficit radii contribute
\[
             \sum_{j\ {\rm growing}}\eta_j(1+\log(NA/\eta_j))
                               +o(1+m).
\]
Within-group shifts have zero sum and cost $O(1)$ in each growing group, absent when $m$ stays bounded.

The positive prefactors have ratio tending to one. In particular the factors of $D$ involving only positive letters retain the same nonzero normalized limits. For any pair at a positive tie, subtract the two finite gradient equations and divide by the difference of their tilts. The normalized quotient tends to the same positive Hessian factor for both calculations, and the right sides before division are identical, including the centered shifts. Thus even the small differences have ratio tending to one. The growing deficit block decouples in the scaled Hessian and costs at most $O(\log(m+1))$ in the log prefactors when present. Each bounded deficit partition $\omega$ gives $(NA)^{|\omega|} f^\omega/|\omega|!$ to relative error $o(1)$ by the fixed coefficient calculation. The fixed length hook formula gives $\log(f^\eta/m!)=-\sum\log(\eta_j!)+O(\log(m+1))$ when $m\to\infty$. This proves (4) in both ranges.

