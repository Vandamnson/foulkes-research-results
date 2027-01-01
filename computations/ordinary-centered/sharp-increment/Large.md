# The adjacent estimate for growing lower partitions

Use the notation of the [main argument](Proof.md). In particular $K=B-a-1$, $N=a-1$, $E=N-q$, $q=\nu_1$, $p=|\nu|$, $h=\sqrt{6K}/\pi$ and $L=\log h$. All logarithms are natural.

**Proposition.** Fix $\epsilon>0$. Suppose
$$
 q\ge2,\qquad \ell(\nu)\le N-1,\qquad K-E\ge2,\qquad
        E\ge(\sqrt2+\epsilon)hL,\qquad K\to\infty,\qquad p/h\to\infty .
$$
Then eventually
$$
                   T_{a+1}-S_a\ \ge\ I_N(K,\nu).                   \tag{1}
$$

## 1. Estimating the two losses

Use the [first-row test](../missing-site/Row.md), referred to as Row. Write $U_m$ for the permutation representation of $\mathfrak S_m$, $V_m$ for its sum-zero subspace, $P_t(m)=\operatorname{Sym}^t U_m$, $R_t(m)=\operatorname{Sym}^t V_m^*$, and $J_d(t,m)$ for the degree-$t$ part of the ideal of $d$th powers of the centered coordinates. Use zero for negative degrees. Let $\langle X,Y\rangle_m=\dim(X\otimes Y)^{\mathfrak S_m}$, and $W=S_\nu V_N^*$. Write $A_e(m)$ for the quotient at support $e$ in $S_\nu V_m^*$, defined by filtering by the number of distinct coordinate labels. Then $W$ has graded pieces $A_e(N)$ with $e\ge1$.

Set
$$
  r=\lceil2K/E\rceil+2,\qquad C=E-r,\qquad F=E-2r+2 .
$$
Thus $r=O(h/L)$ and $2r\le F$ for large $K$. The conditions of Row hold. Indeed $C=F+r-2\le E<K$, $N(r-1)\ge2K+E$, and for $1\le e\le C$,
$$
   e+K/\max(r,e)\ \le\ \max(r+K/r,C+K/C)\ \le\ E
$$
by convexity, $K/r\le E/2$ and $K/C\le2K/E\le r$. The diagonal is legal since
$$
 a^2-2B-p\ge a(E-1)+2q-2K-2>0
$$
by $p\le(a-2)q$ and $E^2/K\to\infty$.

For $1\le e\le C$ put
$$
 C_e=\bigoplus_{u=0}^K
   \begin{cases}
       R_{K-u}(N+1),& u+e<r,\\
       J_{u+e+1}(K-u,N+1),& u+e\ge r .
   \end{cases}
$$
For $0\le u\le K$ put
$$
  s_u=\begin{cases}
      K-C,&u<F-1,\\
      K-u-1,&F-1\le u<K,\\
      0,&u=K .
      \end{cases}
$$
Our scalar modules are
$$
 \mathcal B=
   \bigoplus_{m=0}^K J_{E+2+m}(K-m,N)
            \ \oplus\ \bigoplus_{u=0}^K U_N\otimes R_{s_u}(N),
 \qquad
       \mathcal R=P_{K-1}(N).
$$

It suffices to prove
$$
 \boxed{\quad
    \sum_{e=1}^C\langle C_e,A_e(N+1)\rangle_{N+1}
         +\langle\mathcal B,W\rangle_N
             \le\langle\mathcal R,W\rangle_N .\quad}               \tag{2}
$$
Indeed in [the comparison by centered restriction](../missing-site/Proof.md#2-the-stronger-adjacent-estimate), the first sum of $\mathcal B$ accounts for the source loss in equation (5) there. That equation uses the diagonal gap just verified and the marked-site theorem. The other costs bound the restriction defect, with one refinement of Row.

We record why the second sum of $\mathcal B$ uses centered powers. In Row, equation (3), restrict $\psi$ to $\operatorname{Sym}^s L_{zi}$ as well as using the stated restriction on $\Psi$. The leading coefficients are unchanged as a spanning space since $L_{zi}\longrightarrow H_z^*$ is an isomorphism. The exponent estimates in Row, equation (4), remain true, hence the quotient argument and its charge $C_e$ are unchanged.

For the row tests on the high generators, the residual first row is now also projected orthogonally onto $\operatorname{Sym}^s L_{zi}$. In Row, Section 3, $e_z-e_i\in W_j$ for each omitted outside label $j$. The projection thus sends the corresponding output into
$$
       \operatorname{Sym}^s(W_j\cap L_{zi})
                      \otimes S_\nu(W_j\cap L_{zi}).
$$
Since $W_j\cap L_{zi}\simeq V_N^*|_{\mathfrak S_{N-1}}$, Frobenius reciprocity gives $\langle U_N\otimes R_s(N),S_\nu V_N^*\rangle_N$ as an upper bound. The actual degree $s=t-d_0$ with $t=K-u>0$ is exactly $s_u$ above. At $t=0$ Row, Section 4, gives the trivial scalar module, which is included in $U_N\otimes R_0(N)$. This proves the claimed charge without any further restriction on the source or on the defect.

## 2. Two growth rates

Put
$$
   H=\sqrt2+\epsilon,\qquad t=\min(H/2,1),\qquad
   D_e(m)=\langle P_{K-1}(m),A_e(m)\rangle_m .
$$
Choose fixed constants
$$
       \beta_1=0.96,\qquad 1<\beta_2<\sqrt2,\qquad
             \beta_2 t>1 .
$$
This is possible because $t>1/\sqrt2$. Also $\beta_2(H-t)>1$ and $\beta_2 H>2$.

Use [the growth estimates](Growth.md), with $\gamma=1/4$ and $M\ge5$ sufficiently large for $\beta_2$. At every support and both ranks $m=N,N+1$ we can use $\beta=\beta_1$ in (5) and (7) there. For
$$
                     Mh\le e\le1.1hL                                \tag{3}
$$
we can use $\beta=\beta_2$, since $e\le C$ and $N-e\ge hL/4$ for large $K$. This is where the [separation of labels used just once](Singleton.md) enters. The two factors in the scalar generating series give a faster growth rate when both are large. If the factor on repeated labels is small, the other factor has many boxes below the first row and its hook product gives the same improvement.

Multiplication by powers at a marked site makes $J_d(j,m)$ a quotient of $U_m\otimes R_{j-d}(m)$. By the marked estimate (7) of [Growth](Growth.md), the first sum of $\mathcal B$ therefore costs at most
$$
       O\big(h\exp(-\beta E/h)\big)D_e(N)
$$
at support $e$, by summing the geometric series on degrees $K-E-2-2u$. For the second sum all $s_u\le K-3h$ and
$$
    \sum_{u=0}^K \exp(-\beta(K-s_u)/h)
                \le O(E+h)\exp(-\beta E/h)
$$
since $F,C=E-O(h/L)$. The first $F-1$ terms are equal, and the rest are bounded by a geometric sum plus the final term. The function $(E+h)\exp(-\beta E/h)$ is decreasing here. With $E\ge HhL$ we get
$$
  \langle\mathcal B,A_e(N)\rangle_N
    \le O(hL\exp(-\beta H L))D_e(N)
    \le\begin{cases}
          o(1/h)D_e(N),&\text{in (3)},\\
          o(1)D_e(N),&\text{at every support}.
        \end{cases}                                                  \tag{4}
$$

## 3. The scalar cost on the other rank

At $Mh\le e\le C$ we have $e>r$. The same multiplication argument on the other rank and the geometric sum over $K-e-1-2u$ give
$$
        \langle C_e,A_e(N+1)\rangle_{N+1}
                    \le O(h\exp(-\beta e/h))D_e(N+1).                \tag{5}
$$
For $Mh\le e\le t hL$ we will use instead the [uniform gain](Gain.md), valid at every Specht shape since $N+1\ge H hL$ and $e\ge 5h$. It gives
$$
        \langle C_e,A_e(N+1)\rangle_{N+1}
                    \le (1-\Omega(1/h))D_e(N+1).                    \tag{6}
$$

To change ranks apply (9) of [Growth](Growth.md). There are three ranges.

1. At $Mh\le e\le t hL$ the relative correction is $O(\exp(-\beta_2(H-t)L))=o(1/h)$. Thus (6) saves a fixed positive multiple of $D_e(N)/h$ after paying (4).
2. At $t hL<e\le1.1hL$ the correction is $o(1)$ since $E-e\ge hL/4$. The factor in (5) is $o(1)$ by $\beta_2 t>1$. Together with (4) this saves a fraction $1-o(1)$.
3. At $1.1hL< e\le C$ use $\beta_1$. The factor for the rank change is $O(1+h/(E-e))=O(1+e/h)$. Indeed for $e\le E/2$ it is bounded, and otherwise $E-e\ge r\ge2K/E$. As $1.1\beta_1>1$ we have
$$
         h(1+e/h)\exp(-\beta_1 e/h)=o(1)
$$
uniformly here, by monotonicity above the lower endpoint. Thus again the two costs together leave a fraction $1-o(1)$.

## 4. The remaining supports

For $e>C$ the only charge is (4). For $e<Mh$ use (4) for $\mathcal B$ and the inclusion $C_e\subseteq P_K(N+1)$, since $P_K(N+1)$ is the direct sum of $R_j(N+1)$ through degree $K$. By the [balanced weight comparison](Weights.md) using $p/h\to\infty$, the sum of these latter costs is at most
$$
                       \exp(-h)D_f(N),\qquad f=4Mh+O_M(1).
$$
Eventually $Mh<f<t hL$, so the saving at that one support suffices. Summing proves (2) and hence (1). $\square$
