# Comparison with active deficit letters

Use [the main notation](Theorem.md), [Prices](Prices.md), [Moments](Moments.md) and the averaged point of [Inversion](Inversion.md). Write $U$ for all active positive letters and $Y$ for all active deficit letters. Thus the main letters belong to $U$. Use $Z,W$ for the bounded positive and deficit tails, respectively. When needed distinguish the combined spatial exponent list $A=(\mu,p)$ from its two alphabet orderings, and let $\bar P=(\bar w,\bar v)$ be the averaged prices on that list. Take
\[
 G=\prod_{i\le d}(1-e^{-\bar w_i})^{-1},\qquad
 g=\prod_i(1-e^{-\bar P_i})^{-1},\qquad P_*=\max_i\bar P_i .
\]
Then $g\sim G\to\infty$, also $G$ is asymptotic to its value before averaging, and
\[
                          e^{P_*-\tau}/G=o(1).                     \tag{1}
\]
Indeed each small price tends to infinity. For the last estimate use (3) of Moments and the main price separation in Prices. The perturbations preserve all these conclusions.

## 1. Marked sites

Let $E_F$ denote the full active one-site character with positive degree minus deficit degree at most $F$, including zero. Its exterior generating series is $P_F$. Write
\[
 \mathcal D(U,Y)=\prod_i(1-U_i)\prod_j(1-Y_j)\prod_{i,j}(1-U_iY_j)
                    \prod_{i<j}(1-U_j/U_i)\prod_{i<j}(1-Y_j/Y_i).
\]
Use a bounded deficit tail $\xi$ and the bounded positive tail $\sigma$, and set $m_0=|\sigma|+|\xi|$. With $n_0$ sites and cap $F$ the exact formula is the sum over $r=0,\ldots,m_0$ of
\[
         [z^{n_0-m_0+r}(U,Y)^A]\,P_F\,\mathcal D\,B_{F,\xi,r}.     \tag{2}
\]
Here $A$ is restricted to the active entries present on that side. The target data are $n_0=b$, $F=f$, $\xi=\eta$. On the source $n_0=a$, $F=f+q$ and the $q$ new deficits have been deleted from either the bounded or the active list.

More explicitly, $B_{F,\xi,r}$ is the coefficient of $s_\sigma(Z)s_\xi(W)$ in
\[
 \begin{split}
  &\prod(1-Z_i)\prod(1-W_j)\prod(1-Z_iW_j)
        \prod(1-U_iW_j)\prod(1-Z_iY_j)
        \prod(1-Z_j/U_i)\prod(1-W_j/Y_i)\\
  &\hspace{8mm}\times\bigwedge^{m_0-r}
       \left(\bigoplus_{i+j>0} E_{F-i+j}
                \otimes\operatorname{Sym}^i Z\otimes\operatorname{Sym}^j W\right).
 \end{split}
\]
Products range over all indicated pairs. This follows by [the mixed identity](../mixed-center/Mixed.md) after specializing the first positive letter to one and factoring off the sites carrying any bounded letter, as in [the earlier expansion](../exterior-boundary/Theorem.md). Within each alphabet the active letters precede the bounded ones. At the fixed bounded degrees all sums can be evaluated absolutely at the real active radii. Each $B$ is symmetric within each active alphabet. We have
\[
 B_{F,\xi,0}=s_{\sigma'}[E_{F-1}]s_{\xi'}[E_{F+1}],\qquad
 |B_{F,\xi,r}|\le C g^{m_0-r} e^{rP_*}.                           \tag{3}
\]
The first identity is exterior Cauchy on the two types of singly marked sites. The second follows by summing each marked site at positive active radii, then observing that each inverse active letter consumes one bounded degree of the $r$ left after assigning a letter to every marked site. There are boundedly many assignments and bounded Weyl shifts. These upper bounds apply also after deleting active deficits.

## 2. The target and the source at fixed $c$

Keep all active entries for now. Write $\mathcal D_{\rm out}$ for $\mathcal D$ with pairs internal to the groups of Inversion omitted. Define
\[
 K=e^{\mathcal F(\tau,\bar w,\bar v)}
 \frac{J\,\mathcal D_{\rm out}(e^{-\bar P})}
             {(2\pi)^{(1+d+e)/2}\sqrt{\det\Sigma}}\,
                 \mathcal A ,
\]
where $\mathcal A$ is (4) of Inversion. All factors after the exponential together are between $a^{-C}$ and $a^C$. This follows from the polynomial bounds on the scales and their reciprocals, the gaps within (4) of Inversion, and the separation of outside pairs. In particular $K>0$.

For a summand (2) put $h=n_0-m_0+r-n$. We claim the uniform upper bound
\[
                        C K e^{-h\tau} G^{m_0-r}e^{rP_*}.           \tag{4}
\]
For $r=0$ and $h=0$, or $r=0$ and bounded $h$ with $L\le\log^2 a$, the summand has asymptotic
\[
                   (1+o(1))K e^{-h\tau}G^{m_0}D_\sigma D_\xi .     \tag{5}
\]

To verify these estimates, integrate after symmetrizing in the groups at averaged prices, using (1) of Inversion for the domain. Each outside pair divided by its value at the center is bounded by a polynomial in $\|t\|$ and tends to one on compact sets. Indeed for two indices of the same alphabet with positive price difference $\bar P_j-\bar P_i$, the angular error relative to the real factor is bounded by
\[
 C\|t\|\left(N^{-1/2}+
       \frac{1}{\min(\ell_i,\ell_j)(\bar P_j-\bar P_i)}\right)
\]
using the explicit shear. The second term tends to zero by the group separation, since each price changed by $O(1/\ell_i)$ at its own index. For singletons use $|\theta_i|/\bar P_i$ as in [the preceding extraction](../exterior-boundary/Extraction.md). All active contractions tend uniformly to one since each uses a deficit letter with diverging price.

The extra cap factors in passing from $f$ to $f+q$ tend uniformly to one by Prices. Section 3 of Inversion now gives (4) by absolute integration of the symmetrized factors using (3). The linear phase left by centering has modulus one, with no smallness condition on $h\phi_0$ for this upper bound.

On compact phase sets $E_{F\pm1}/G\to1$. The unrestricted product has this property by the singleton estimates and $g\sim G$, and the omitted tail is at most $C g\exp(-\kappa L a/R)$ by reserving half the exponential decay. Each higher power sum is bounded by $g$ on the torus. Hence $B_{F,\xi,0}/G^{m_0}\to D_\sigma D_\xi$ by the fixed Schur expansion in power sums. Under the hypotheses for (5), $h\phi_0=o(1)$ on compact sets. The remaining centered phase tends to one by (3) of Inversion. Gaussian integration as in Section 3 there gives (5), since the tails have the uniform polynomial domination in (2) of Inversion.

For the target $h=r$, and (1), (4), (5) show that
\[
                         T\sim K G^m D_\sigma D_\eta .              \tag{6}
\]
For constant $c$ take $\xi=\beta$ in the source, so $h=(c-1)q+r$. Comparing (4) with (6) proves $S/T\to0$ since $G\to\infty$ and $\tau$ is bounded below. Under the conditions for (5) at $r=0$, (1) makes all remaining terms negligible relative to the leading term on that side too. This proves (4) of the main theorem.

## 3. Growing $c$

When $c\to\infty$ the source deletes the $q$ active deficit coordinates of weight $c$. Denote their indices by $J_0$. Use (2) directly at the real target radii restricted to the retained coordinates. The pure product at these radii is bounded by the full target product times $1+o(1)$ by positivity and the cap estimate. All the factors of $\mathcal D$ are bounded on the torus because prices are nondecreasing within each alphabet. Restoring the exponent factors now gains $\exp(-c\sum_{j\in J_0}\bar v_j)$. The count factor and the bounded extractions in (3) cost at most $\exp(C(L+\log a))$, since $P_*\le C(L+\log a)$ by Prices. Thus
\[
       S\le \exp\left(\mathcal F(\tau,\bar w,\bar v)
                        -c\sum_{j\in J_0}\bar v_j+C(L+\log a)\right).
\]
This estimate uses no source saddle or source prefactor lower bound. Equations (4) of Prices and (6) above give $S/T\to0$ as required.
