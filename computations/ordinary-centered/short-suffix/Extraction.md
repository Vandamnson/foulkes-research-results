# Estimating one Schur coefficient before integration

Use [the differential formula](Dual.md) and its hypotheses (3). Work in symmetric functions in the last alphabet, specializing to finite lists only after multiplication. For $G=\sum_\rho g_\rho p_\rho$ and $t\ge0$ put
\[
                    \|G\|_t=\sum_\rho |g_\rho|t^{|\rho|}.
\]
It suffices everywhere to work modulo degrees $>p=|\nu|$. This norm is submultiplicative. In particular $\|h_j(L^l)\|_t=t^{jl}$, by the nonnegative power-sum expansion with coefficients summing to one.

## 1. Relative and absolute estimates

For $\xi\subseteq\nu$ let $f^{\nu/\xi}$ count standard skew tableaux. If $G_j$ is the part of degree $j=|\nu/\xi|$ then
\[
 |\langle s_{\nu/\xi},G_j\rangle|\le f^{\nu/\xi}\|G_j\|_1,
 \qquad
 \sum_{|\nu/\xi|=j}f^{\nu/\xi}D_\xi/D_\nu=(p)_{\downarrow j}.          \tag{1}
\]
The first follows by the character formula, since a permutation has finite order and the skew character has dimension $f^{\nu/\xi}$. Equivalently expand in Schur functions by Littlewood–Richardson and apply the usual character bound term by term. The second counts standard tableaux by their first $p-j$ entries.

Expand a product against $s_\nu$ by the intermediate shapes $\xi$. By (4) and (5) in Dual, the ratios $\mathcal P_\xi(R_c)/\mathcal P_\nu(R_c)$ have modulus at most $2\cdot 2^j$ eventually. Thus
\[
 \left|\frac{\mathcal P_\nu(R_c G)}{\mathcal P_\nu(R_c)}-1\right|
                  \le 2\|G-1\|_{2p}.                                \tag{2}
\]
This gives a relative estimate even at zeros of the ordinary Vandermonde in the main variables. We use the symmetric quotient there.

For a global bound let $|\gamma|\le1$. At positive $C$ with $C\ge U a^{-o(1)}$ and $1-\nu_1/C\ge a^{-o(1)}$ one may include the optional factor $I_C=\prod_i(1-L_i/C)^{-1}$. Then
\[
 \big|[s_\nu] e^{\gamma p_1} R_c I_C G\big|
                 \le D_\nu\exp(a^{o(1)})\|G\|_p .                    \tag{3}
\]
To prove it, first omit $G$. The unsigned Schur coefficients of $R_c$ are bounded by those of $R_{-|c|}$ by the dual Cauchy identity. The latter is Schur positive. Take $\gamma=1$ and replace $R_c$ by this majorant, using positivity of the Schur structure constants. For each intermediate shape the normalized coefficient of $e^{p_1}R_{-|c|}$ is at most $\exp(a^{o(1)})$ by Dual. The remaining convolution is bounded by this same bound times $\mathcal P_\nu(I_C)\le\exp(a^{o(1)})$, by (2) of Dual. Reinsert $G$ via (1). This holds uniformly on subshapes and also for an inverse factor at a complex center of modulus $C$.

These absolute bounds can be used **before** summing over count indices or taking absolute upper bounds on omitted terms. More precisely one can sum absolute values of the scalar coefficients in any additional grading of $G$, weighting them at positive radii, in the definition of its norm. The proof works verbatim for $\gamma$ and the inverse factors with the corresponding sums in place of their moduli. For $R_c$ we use individual one-letter factors, whose unsigned Schur majorants are the elementary sums at $1/|c_j|$. Alternatively for a product of sites with fixed total short degree, each count and main monomial has a Schur-positive coefficient in the short letters. Indeed group the modes by their main monomial and short degree $k$, giving copies of $h_l[h_k]$ at occupancy $l$. Selection of layers, omission of modes grouped in this way and positive radius tilts preserve this majorization.

## 2. Site factors

Write $X$ for the retained letters and $Y$ for the omitted ones. The ratio of the product over all sites to its restriction at $Y=0$ has log of the form
\[
         \sum_{k,l\ge1}\frac{Z^l}{l} A_{k,l}(X) h_k(Y^l),             \tag{4}
\]
where $A_{k,l}$ is the sum of the allowed main monomials at $X^l$ accompanying short degree $k$. An empty monomial is included when allowed. Put $B=Z A_{1,1}(X)$. For the local calculation take $Y=L/B$. Suppose
\[
 |B|\asymp M,\quad |Z|^l |A_{k,l}(X)|\le M(C_1 a^{o(1)})^{kl},
 \qquad p^2/M\le a^{-\epsilon}                                      \tag{5}
\]
for some fixed $\epsilon>0$ and absolute $C_1$. The same argument allows subpower comparability in the first bound. The term $k=l=1$ is $p_1(L)$. The sum after removing this term has norm at $2p$ bounded by
\[
             \sum_{r\ge2} r M (C_2 a^{o(1)} p/M)^r
                      \le a^{o(1)} p^2/M ,
\]
using the first paragraph. Exponentiation and (2) therefore give, for a list $X^*$ of retained letters also including any fixed letters in the cross factors,
\[
 \begin{aligned}
 &[s_\nu(Y)]\prod_{i,j}(1-Y_i/X_j^*)\,
                 \frac{P(Z,X,Y)}{P(Z,X,0)}\\
 &\qquad =D_\nu B^p r_\nu(BX^*) (1+O(a^{-\epsilon'})),              \tag{6}
 \end{aligned}
\]
where the product $P$ has log ratio (4) and (3) of Dual holds at $c=BX^*$. One can take $\epsilon'$ equal to one fourth of the smaller of the exponents in (3) of Dual and (5). Auxiliary multipliers equal to $1+O(a^{-\epsilon'})$ in the norm at $2p$ after scaling can be included without changing the assertion.

On a torus replace $B$ in the substitution by **any** positive $B_0$ satisfying the same size and separation hypotheses and dominating the sum of absolute values of the degree-one coefficient. Then $\gamma=B/B_0$ has modulus at most one. By (3) the absolute bound in place of (6) is
\[
                      D_\nu B_0^p\exp(a^{o(1)}).                    \tag{7}
\]
This includes $B=0$. It also holds with the optional inverse factor in (3) and with the additional gradings just discussed. If the linear majorant exceeds $B_0$ by a factor $1+\omega$, $\omega\ge0$, allow the extra multiplier $(1+\omega)^p$ since at most $p$ linear factors occur. A marked factor of norm at most $E$ at $p$ costs a further $E$ by (3). These statements apply with no cross factors as well.

## 3. Splitting the Weyl extraction

For $\lambda=(\alpha,\nu)$ with $d$ retained rows and $s$ omitted rows put $\widehat\alpha_i=\alpha_i+d-i$. On the combined alphabet any symmetric series $P$ satisfies
\[
 [s_\lambda]P
    =[X^{\widehat\alpha}]\,\Delta(X)
       [s_\nu(Y)]\prod_{i,j}(1-Y_i/X_j)P(X,Y).                       \tag{8}
\]
Indeed the $s$ powers per main variable in the full polynomial Vandermonde cancel against the extra $s$ in its exponents. Thus only the retained height enters the shifts. With an initial letter set to one, use the factors $1-X_i,1-Y_i$ as well and shift only the free retained letters. This identity is valid for the dehomogenized extraction with the first exponent restored from total degree. In particular the omitted coefficient in (8) has all the factors required for (6) or (7).

