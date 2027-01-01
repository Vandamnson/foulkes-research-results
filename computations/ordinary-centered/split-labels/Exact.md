# Comparing the exact marked losses at consecutive ranks

Use the notation of [Large](../sharp-increment/Large.md) and [Row](../missing-site/Row.md). Write $n=a+1=N+2$, $B=n+K$, $p=|\nu|$, $q=\nu_1$, $E=N-q$ and $r=\lceil2K/E\rceil+2$, $C=E-r$. Assume $a^2\ge2B+p$, the numerical inequalities of Row, $q\ge2$, $\ell(\nu)\le N-1$, and $K-E\ge2$.

**Proposition.** In the range $p\le C$ the comparison of [Large, equation (2)](../sharp-increment/Large.md) suffices with **both terms of $\mathcal B$ deleted**. Precisely,
$$
 T_{a+1}-S_a-I_N(K,\nu)
    \ge \langle P_{K-1}(N),S_\nu V_N^*\rangle_N
        - \sum_{e=1}^{p}\langle C_e,A_e(N+1)\rangle_{N+1}.           \tag{1}
$$
For larger $p$ the same formula holds with $\min(C,p)$ in the sum and the extra subtraction
$$
  \sum_{u=0}^K
    \langle J_{u+C}(K-u,N+1),S_\nu V_{N+1}^*/F_C(N+1)\rangle_{N+1}.
                                                                    \tag{2}
$$
Here $\mathcal B$ is the cost of estimating losses at two ranks independently. The point is that multiplication by the constant bracket injects the space of losses at the smaller rank into that at the larger rank.

## 1. The marked cap filtration

For $m=N,N+1$ and $0\le u\le K$, use $d=n+u$, $t=K-u$. Write $\mathcal I_m(t,\nu)$ for the centered symmetric scalar and transverse space, with dimension $I_m(t,\nu)$. Within it let $Z_m(d)$ be the subspace satisfying the three [marked-site conditions](../marked-restriction/Proof.md#1-the-restriction-theorem) at cap $d$. Thus the individual total degree is at most $d$, the shear degree is at most $d$ automatically by $q\le d$, and the degree-$d$ component in any one site satisfies the evenness condition there. Write
$$
             L_m(d)=I_m(t,\nu)-\dim Z_m(d).
$$
We claim
$$
                          L_N(d)\le L_{N+1}(d).                     \tag{3}
$$
Indeed symmetrized extension by one empty site is multiplication by $[1]$ in the symmetric algebra on all one-site monomials. This preserves centering, scalar degree and transverse highest type. The individual cap holds after extension exactly when it held before, since all monomials in an orbit are extended by a single empty site and distinct orbits stay distinct. At a fixed marked site the degree-$d$ component is multiplied, up to a nonzero constant, by $[1]$ on the remaining sites because $d>0$. The shear of the other transverse variables in the evenness condition commutes with this operation, since the constant bracket is unchanged. Its odd part vanishes after extension exactly when it vanished before, again by cancellation of $[1]$. Hence the map induces an injection on the quotients by $Z_m(d)$, proving (3).

For $M=m+1=a,n$, let $\mathcal U_M$ be the centered invariant space of highest type $(B,\nu)$, with $\mathcal U_M(j)$ the subspace of individual degree at most $j$. By homogenization, $\mathcal U_a(a)$ and $\mathcal U_n(a)$ have dimensions $S_a$ and $T_{a+1}$ respectively. The first-row gap at cap $d$ is at least $M-1$ since $d\ge a+1$ and $a^2\ge2B+p$. The marked-site theorem identifies
$$
          \mathcal U_M(d)/\mathcal U_M(d-1)\simeq Z_m(d).            \tag{4}
$$
The map takes the coefficient at the marked site of pure scalar degree $d$ and zero transverse degree. Each $\mathcal U_M$ is reached at cap $B$ by Pieri. In particular
$$
        \dim\mathcal U_a-S_a-I_N(K,\nu)=
          \langle P_{K-1}(N),S_\nu V_N^*\rangle_N-\sum_{u=0}^K L_N(d).
                                                                    \tag{5}
$$

## 2. Exact leading classes in the dual

Let $\mathcal D$ be the actual dual defect of the degree-$a$ restriction viewed inside $\mathcal U_n^*$ as in [Cap](../double-power/Cap.md). Put $H_d=\mathcal U_n(d-1)^\perp$ and $\mathcal D_d=\mathcal D\cap H_d$. Thus $\mathcal D_n=\mathcal D$, $H_{B+1}=0$ and $H_d/H_{d+1}=Z_{N+1}(d)^*$ by (4).

Use $m=N+1$. Take the entire preimage $X_t\subset\mathcal I_m(t,\nu)^*$ of the image of $\mathcal D_d/\mathcal D_{d+1}$ in $Z_m(d)^*$. Then
$$
                 \dim X_t=\dim(\mathcal D_d/\mathcal D_{d+1})+L_m(d).
                                                                    \tag{6}
$$
Every element $\alpha$ of $X_t$ is a leading coefficient for a covering family of the kind in Cap. Indeed choose $G\in\mathcal D_d$ giving its class. Extend $\alpha$ to all polynomials at scalar and transverse degrees $t,p$ on the remaining $m$ labels, averaging over those labels. At a marked site $z$ apply this extension to the pure scalar coefficient $x_z^d$, with zero marked transverse degree. Average also over $z$, giving a functional $\widetilde\alpha$ on $\mathcal U_n$. By (4) it agrees with $G$ on $\mathcal U_n(d)$. Thus $G-\widetilde\alpha$ belongs to $H_{d+1}$ and can be expressed as an average of marked coefficient tests of total marked degree at least $d+1$.

Apply the resulting expression for $G$ to products of initial minors as in Cap. Its sum satisfies the covering condition. The terms in $G-\widetilde\alpha$ use at least $d+1-q$ copies of the marked covector in singleton slots and vanish at leading degree $t=B-d$. For $\widetilde\alpha$ at this degree, the marked entry $x_z$ must occur in every longer minor. Its coefficient there is the transverse minor after contracting the input wedge by $\ell_z$. These wedges and the $t$ remaining scalar inputs are on $\ker\ell_z$, the centered space of the other $m$ labels. Thus $\alpha$ sees the average of a product of centered scalar forms and transverse highest minors on these labels, a polynomial in $\mathcal I_m(t,\nu)$ unaffected by its chosen extension. The contractions onto exterior powers of $\ker\ell_z$ are onto and these products span. Hence the leading coefficient is precisely $\alpha$ up to a fixed nonzero placement factor, proving the claim even on the entire annihilator of $Z_m(d)$.

## 3. Costs of these classes

Apply [Row, Section 2](../missing-site/Row.md#2-the-quotient-by-the-high-generators) without any high generators or errors. At fixed $t$ the tests can now run through scalar exponent $d_0=u+C+1$. Indeed for $r\le j\le d_0$ the parameter $e'=j-u$ has $e'\le C+1$, so the cover uses $E+2-e'\ge1$ singleton entries and the transverse support test has $q+\max(1,e')\le N$. The preliminary tests give support $F_{\max(1,e')-1}$ modulo $J_j$. At $j<d_0$ the simultaneous-power improvement on $J_j/J_{j+1}$ needs only $e'\le C$ and the numerical conditions of Row. There is no restriction $j\le t$ for the preliminary test, since $J_j(t,m)=0$ for $j>t$ and the covering differentiation still uses at most $d-q=E+2+u$ scalar positions. Successive quotients beyond $t$ vanish.

Consequently, modulo $J_{d_0}(t,m)$, the same filtration charges $X_t$ at support $1\le e\le C$ by the degree-$t$ term of $C_e$ **modulo** $J_{d_0}(t,m)$. Indeed if $u+e<r$ the preliminary quotient and successive scalar quotients telescope from $R_t$, otherwise they telescope starting at $J_{u+e+1}(t,m)$. The final preliminary test gives support at most $C$ on this quotient. Restoring $J_{d_0}(t,m)$ on all transverse factors then costs the unmodified $C_e$ terms at $e\le C$, and at larger supports only $J_{d_0}$, which is even contained in the ideal in (2).

Sum over $u$ and apply (6). We obtain
$$
        \dim\mathcal D+\sum_{u=0}^K L_{N+1}(d)
            \le\sum_{e=1}^{\min(C,p)}
                   \langle C_e,A_e(N+1)\rangle_{N+1}
                      +\text{the quantity in (2)} .
$$
Since $T_{a+1}\ge\dim\mathcal U_a-\dim\mathcal D$, equations (3) and (5) give the claimed bound. $\square$
