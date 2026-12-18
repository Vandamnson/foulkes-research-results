# A finite identity test for any fixed tail

Research draft. This explains which part of the calculations in [Three.md](Three.md) and [Four.md](Four.md) does not require a special shape. It tests a proposed identity. It does not reduce the unrestricted sign question to checking finitely many pairs.

Fix $\nu\vdash m$, $m>0$, and work over $\mathbb Q(z)$. Use transverse letters $X=(x_1,\ldots,x_h)$ with $h\ge\ell(\nu)$, and binary letters $z,z^{-1}$. Put
\[
 E=\prod_{x\in X}(1-zx)(1-z^{-1}x),\qquad
 V_\nu(l,c)=[s_\nu(X)]\, E\,h_l[h_c](z,z^{-1},X).
\]
The multiplicity of $U_{A-B}$ in $V_\nu(b,a)-V_\nu(a,b)$ gives the ordinary difference whenever $(A,B,\nu)$ is a partition of $ab$. This is the Weyl denominator formula with the cross factors taken first. In general the full $V_\nu$ can have terms at binary weights violating dominance. Use the full, untruncated expression in the identity test below.

**Lemma.** For $a,b\ge m$ set $N=a+b$, $R_m=[N-m]!/([a]![b]!)$. There is a single antisymmetric Laurent polynomial $F_\nu(s,t)$ with coefficients in $\mathbb Q(z)$ such that
\[
          V_\nu(b,a)-V_\nu(a,b)=R_m F_\nu(z^a,z^b).
\]
In each variable the only possible exponents are $-m,-m+2,\ldots,m$. Hence $F_\nu$ is determined by the $\binom{m+1}{2}$ full binary differences with $a<b$ chosen from any fixed set of $m+1$ distinct integers at least $m$.

**Proof.** Set $J_k=z^k-z^{-k}$, and define the following polynomials in the transverse letters with rational Laurent coefficients in $s$:
\[
 P_k(s)=\sum_{r=1}^m \frac{s^k z^{k(1-r)}-s^{-k} z^{-k(1-r)}}{J_k}
                          h_r(x_1^k,\ldots,x_h^k).
\]
At $s=z^c$ these are the Adams operations on the positive transverse part of $h_c$, through degree $m$. For $0\le j\le m$ put
\[
 L_j(s)=[s_\nu(X)]\,E\sum_{\rho\vdash j}
                \frac{\prod_{k\in\rho}P_k(s)}{\prod_i i^{m_i(\rho)}m_i(\rho)!},
\]
where $m_i(\rho)$ counts parts equal to $i$ and all products over parts include multiplicity. The possible exponents of $s$ are $-j,-j+2,\ldots,j$. Separating the binary summand of the inner power and using the cycle formula for the remaining symmetric power gives
\[
                         V_\nu(b,a)=\sum_{j=0}^m G(a,b-j)L_j(z^a).
\]
Write $B_h(x)=(xz^{-h}-x^{-1}z^h)/J_1$. The factorial formula for $G$ now gives $F_\nu(s,t)=Q(s,t)-Q(t,s)$, with
\[
 Q(s,t)=\sum_{j=0}^m L_j(s)\prod_{h=0}^{j-1}B_h(t)
                                    \prod_{h=j}^{m-1} B_h(st).
\]
Counting exponents gives the asserted support in both variables. After multiplying by $s^m t^m$ the result is a polynomial of degree at most $m$ in each of $s^2,t^2$. The nodes $z^{2a}$ are distinct in $\mathbb Q(z)$, so ordinary interpolation on the product grid applies. Antisymmetry supplies the diagonal and the reversed pairs. This proves the lemma.

Moreover $J_1^m\prod_{h=1}^m J_h$ clears all denominators in $z$ up to rational constants and Laurent monomials. Indeed $\prod_{k\in\rho}J_k$ divides $\prod_{h=1}^m J_h$ in the Laurent ring. At a root of unity where $z^2$ has order $e$, there are at most $\lfloor j/e\rfloor$ parts divisible by $e$, while the second product contains $\lfloor m/e\rfloor$ such factors. Each vanishes simply there.

## How to use the test

Given a proposed positive character formula, first divide it by $R_m$. Check formally that the result is an antisymmetric Laurent polynomial in $s,t$ with the stated support. In that case equality at the indicated grid proves the identity over the whole range. Without antisymmetry or with larger support use an appropriately enlarged grid, or compare Laurent coefficients directly. If the gap is fixed, substitution $t=sz^d$ reduces this step to univariate interpolation with exponents between $-2m$ and $2m$ in steps of two for the left side.

The unresolved part is constructing positive decompositions uniformly in $\nu$ and handling parameters below $m$. Neither a sign check at the nodes nor positivity of uncentered weight coefficients implies positivity of all binary highest-weight differences.

