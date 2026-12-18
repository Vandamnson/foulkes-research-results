# Traces on the fully balanced space

Work at rank $n$ with a label $\lambda\vdash nd$ of length at most $n$, $n,d\le b$, $H=\log b$. Write $K$ for the dimension of the weight space of content $(d^n)$ and $\chi$ for the character of site permutations on it. Our application uses the following estimate.

**Proposition.** For absolute constants $A,C>0$ and $\kappa>0$, suppose
\[
    A H^2\le m\le d^\kappa,\qquad
    m\le M\le m^2/(A H^2),\qquad n\ge C M,\qquad
                               \lambda_m\ge nd/M .                 \tag{1}
\]
Then for sufficiently large $b$ and every permutation of support $k\ge2$,
\[
                            |\chi(\pi)|/K\le b^{-3k}.             \tag{2}
\]
In particular $[s_\lambda]h_n[h_d]=(1+o(1))K/n!>0$.

## 1. Small supports at a terminal rank

Fix $\beta$ from [Separation](Separation.md). There are small absolute constants $\eta>0,\kappa_0>0$, a large constant $C_0$ and $c_0>0$ so that the following holds. At rank $r$ with $C_0 H^2\le r\le d^{\kappa_0}$ take a label $\mu$ of size $rd$ satisfying
\[
             \mu_{\lceil\beta r\rceil}
                    -\mu_{r+1-\lceil\beta r\rceil}\ge d^{1-\eta}.
\]
If $k\ge2$ and $k=o(r)$ then
\[
                |\chi_\mu(\pi)|/K_r(\mu)\le e^{-c_0 r\log d}.       \tag{3}
\]
Here and throughout, the small-support application has $k/r=O(1/H)$.

To prove (3), let $g=ZP_\pi$ for a diagonal unitary $Z$ and a permutation matrix. The normalized full Schur character $\phi_\mu(g)$ satisfies
\[
                         |\phi_\mu(g)|\le e^{-c_1 r\log d}.        \tag{4}
\]
Indeed the spectrum has diameter at least one, since a moved cycle gives rotated roots of unity. Project onto the line through a pair realizing the diameter and split at a gap of size at least $1/r$. For any split of the row indices into groups of sizes $l,r-l$, clip and linearly rescale the parts to the unit interval between the two quantiles. The variance of the resulting list is at least a positive constant depending only on $\beta$, by the two groups at zero and one. The cross average of squared differences is at least the variance, by writing it as the two within-group variances plus the squared difference of means. Thus a fixed positive fraction of the cross pairs have original differences at least $c_\beta d^{1-\eta}$. The staircase shift only increases all absolute differences and makes every one at least one. The Weyl split [Terminal, (2)](../logarithmic-traces/Terminal.md) gives
\[
   \log|\phi_\mu(g)|\le l(r-l)
                    \big(C\log(2r)-c_\beta(1-\eta)\log d\big).
\]
Here each cross phase denominator costs at most $r$, the factorial ratio costs at most $r^{l(r-l)}$, and the number of terms is at most $4^{l(r-l)}$. For $\eta\le1/8$, small enough $\kappa_0$ yields (4) with $c_1>0$ independent of $\eta$.

For Fourier projection we must pay $D_r/K_r\le(Cd)^r$ by maximality of balanced weight and the number of weak compositions. Take small fixed $\epsilon,\eta<c_1/20$ with $\eta<1/8$. Consider arcs of angular radius $L=4r/d^{1-\eta}$. If one contains $(1-\epsilon)r$ eigenvalues, it contains at least $(1-\epsilon)r-k$ fixed phases. Under independent uniform phases on the diagonal the measure of this event is at most
\[
                  r2^r(C L)^{(1-\epsilon)r-k-1}.
\]
Choose the subset of fixed phases in the arc and a reference member. After fixing that member the others lie within angular distance $2L$. Combine this bound with (4) and the normalization. The log contribution is at most
\[
  -c_1 r\log d+((\epsilon+\eta)r+k+1)\log d+C r\log(2r).
\]
Decrease $\kappa_0$ so that this is at most $-c_1r\log d/2$ eventually.

Otherwise we use [Compression, (1)](../tail-compression/Compression.md) with a choice of deleted rows depending on $\mu$. Choose a median of its parts. At least $\beta r$ parts are at absolute distance at least $d^{1-\eta}/2$ from it. Take the $\lfloor\zeta r\rfloor$ largest absolute distances for a fixed small $\zeta<\beta/2$. Among these distances, some dyadic bin $[P,2P)$ contains at least $c\zeta r/\log d$ entries, since all distances are at most $rd$. We can take $P\ge d^{1-\eta}/4$. Delete all parts at distance at least $2P$ from the median, a total $t\le\zeta r$ from the two ends. In the remaining list of size $s=r-t$, each entry in the bin has at least $r/3$ partners across the median. Thus the variance parameter
\[
      x=\frac{\sum_i(\rho_i-\bar\rho)^2+
                         \sum_{i<j}(\rho_i-\rho_j)}{s^2-1}
                 \ge c\zeta P^2/(r\log d)
\]
by the pairwise square identity, with $\rho$ the retained list. We may use $F=4P/s\ge1$ and $w=x/F^2\ge c\zeta r/\log d$. Every eigenvalue has at least $\epsilon r$ partners farther than $L$ in angular distance. Since $FL\ge 4$, the statistic
\[
             J_r(g)=r^{-1}\sum_{i,j}
                     \frac{F^2|z_i-z_j|^2}{1+F^2|z_i-z_j|^2}
\]
is at least $c\epsilon r$. Choose $\zeta$ sufficiently small depending on $\epsilon$ and the absolute constants in Compression. Its two-sided deletion estimate gives
\[
       \log|\phi_\mu(g)|\le C t w-c w J_r(g)\le -c_2 r^2/\log d .
\]
The same $w$ multiplies the cost and gain. Choose $C_0$ large enough to absorb $(Cd)^r$, since $\log d\le H$. Integrating on the two regions proves (3), using
$\chi_\mu(\pi)/D_r=\int(\det Z)^{-d}\phi_\mu(ZP_\pi)\,dZ$.

## 2. The first restriction

Choose $C$ in (1) sufficiently large for [Threshold](Threshold.md), including the lower bound $4d$ there. Choose $0<c_3<1$ below. For each support size take
\[
                 R=\min\big(n,\lceil\max(CM,c_3km/H)\rceil\big).
\]
All moved sites fit since $m/H\to\infty$. Restrict by deleting only fixed sites. The normalized balanced trace is the expectation of the normalized trace in the resulting child since branching on a fixed site preserves the permutation action on the rest. This can be repeated at a second rank.

Take $\kappa$ small enough that $d/M\ge C M H/m$ in (1), using $M\le m^2$, $m\ge H^2$. Except with probability $e^{-c mR/M}$ the rank $R$ label $\nu$ has at least $c_4 m$ parts at least $c_4 R d/M\ge4d$ by Threshold. Here $c_4>0$ is absolute and $C$ can ensure the final inequality. When $R=n$ use the deterministic hypothesis directly. Otherwise $m R/M\ge c_3 A k H$, so choosing $A$ large enough makes the failure probability at most $b^{-6k}$. At least $R/2$ parts are at most $2d$ by the total size.

For any such good child we have for all $g=ZP_\pi$ at this rank
\[
                          |\phi_\nu(g)|\le e^{-c_5 k m}.           \tag{5}
\]
Indeed clip the parts above $\lceil c_4 Rd/M\rceil$ to that threshold. This decreases exponents of absolute principal determinants in the Haar flag integral. They have modulus at most one. The absolute integral for the clipped label is bounded by $\exp(-c v E(g)/W^2)$ from [Relative, Section 1](../balanced-flags/Relative.md). Here $W=1+\mathrm{spread}/R\le C' d/M$, $E(g)=R-|\operatorname{tr}g|^2/R\ge k$ and $v\ge c m(d/M)^2$ by the two separated groups and the pairwise square identity as in [the preceding trace argument](../balanced-compression/Traces.md). This proves (5) with absolute $c_5$ independent of $c_3,A$.

If $c_3km/H\ge CM$ then $R\le2c_3km/H$, including when $R=n$. Projection costs $D_R/K_R\le e^{3 R H}$. Choose $c_3<c_5/12$. This makes the normalized trace at most $e^{-c_5 k m/2}\le b^{-6k}$ for all sufficiently large $b$.

## 3. The second restriction

Otherwise $R=\lceil CM\rceil$ and
\[
                       kH\le C M H^2/(c_3 m)\le C m/(c_3 A).       \tag{6}
\]
Choose $r=2\lfloor c_4 m/4\rfloor$ (decreasing $c_4\le1$ if needed). Then $r\asymp m$, $R\ge 2r$, $k/r=O(1/H)$, so all moved sites again fit. The two groups at rank $R$ have at least $r$ parts each and their gap is at least $d$. Use $\eta$ from Section 1. By decreasing $\kappa$ after fixing $\eta,\kappa_0$, we have $R\le d^{\eta/100}$, $r\le d^{\kappa_0}$ since $R=O(m^2)$. Increase $A$ so $r\ge C_0 H^2$.

Apply [Separation, (2)](Separation.md) under fully balanced branching from $R$ down to $r$. The probability of failing (1) of that note is at most
\[
          (Cd)^R e^{-c\eta r^2\log d}\le e^{-c'\eta m^2\log d},
\]
where constants in the prefactor are absolute, since $R/r^2=O(1/(A H^2))$. This is at most $b^{-6k}$ for large $b$ by (6). On success, (3) is also at most $b^{-6k}$ by (6) and $\log d\to\infty$. Bound each exceptional normalized trace by one. Summing the at most three contributions proves (2).

Finally there are at most $b^k$ permutations of support $k$. The total normalized contribution off the identity is $o(1)$ uniformly. Averaging on the balanced weight space, whose invariant dimension is $[s_\lambda]h_n[h_d]$ by Schur–Weyl duality, proves the last assertion.

