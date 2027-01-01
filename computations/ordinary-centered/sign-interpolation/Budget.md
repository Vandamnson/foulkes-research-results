# Leaving one scalar degree unused

Work with the parameters and notation of [the scalar count](../growing-row-sum/Scalar.md), over $\mathbb C$. Assume
$$
      D\ge2,\qquad q\ge2D,\qquad K\ge2q+6D,\qquad
      N=K+q-D,\qquad E=K-D.
$$
Put
$$
        H=q+2D-2,\qquad J=2H+1,\qquad f=E-H,\qquad W=D+H-2 .
$$
Thus $K\ge2W+8$, $1\le f<E$, and $J\le K-1$. Use
$$
 R_j(m)=\operatorname{Sym}^j V_m^*,\qquad
 J_d(t,m)=(\ell_1^d,\ldots,\ell_m^d)_t\subseteq R_t(m).
$$
Here $V_m$ is the sum-zero permutation representation. Write $F_e(m)$ for support at most $e$ in $S_\nu V_m^*$ and $A_e(m)=F_e(m)/F_{e-1}(m)$, where $\nu$ has width $q$. Use $\langle P,Q\rangle_m=\dim(P\otimes Q)^{\mathfrak S_m}$.

Recall the scalar modules
$$
 \begin{aligned}
 R&=\bigoplus_{j=0}^{K-1}R_j(N),&
 L&=\bigoplus_{t=0}^K J_{2K+2-D-t}(t,N),\\
 C_e&=\bigoplus_{t=0}^K C_{e,t},&
 C_{e,t}&=\begin{cases}
        R_t(N+1),&K-t+e\le2,\\
        J_{K-t+e+1}(t,N+1),&K-t+e>2 .
   \end{cases}
 \end{aligned}
$$
Set $R'=\bigoplus_{0\le j<K,\ j\ne J}R_j(N)$ and $Z=S_\nu V_N^*/F_f(N)$.

**Proposition.** With this notation,
$$
 \sum_{e=1}^{E}\langle C_e,A_e(N+1)\rangle_{N+1}
      +\langle L,S_\nu V_N^*\rangle_N
  \ \le\ \langle R,F_f(N)\rangle_N+\langle R',Z\rangle_N .            \tag{1}
$$

Through support $f$, (1) follows from [the sharper small-support estimate](Small.md) since $K\ge10D$. That proof compares separately at every support strictly below $E$. The pairing for a column tail uses companions at that same support. The point of (1) is that degree $J$ on the larger quotient $Z$ can still be reserved.

## A single large entry

Consider $f<e\le E$. Write $t=K-u$. The two costs take the common form
$$
             J_{K-w+u}(K-u,m),\qquad
   \begin{array}{c|ccc}
          &m&w&\epsilon\\\hline
      C_e&N+1&K-e-1&0\\
      L&N&D-2&1 .
   \end{array}
$$
Here $0\le w\le W$. We need only $2u\le w$. Put $z=w-2u$. We claim that the multiplicity at a Specht tail $\kappa$ of size $c$ in this cost equals the multiplicity at the same tail in
$$
                        J_{j-z}(j,N),\qquad
    j_0=K-1-2u-\epsilon,\quad j=j_0-\mathbf1_{j_0\le J}.             \tag{2}
$$
A nonzero multiplicity requires $c\le z+1$ and the claim is made for tails defined on both sets of labels.

Use the [tableau rule](../simultaneous-powers/Charge.md#3-the-scalar-inequality) with nonnegative entries, weak rows and strict columns. For $J_b(t,m)$ count semistandard tableaux of shape $(m-c,\kappa)$ with an entry at least $b$ and cost $t$, subtracting the corresponding count at $t-1$ with the same threshold. The condition $2t-1\le m(b-1)$ holds in both uses since $b\ge K-3-W\ge W+5$ and $m\ge N\ge K$.

At costs $t$ and $t-1$ on the input side the large entry is unique, as all other entries sum to at most $z$ and $b>z$. Each entry below the first row costs at least one, giving $c\le z+1$. All zeros are in the first row. There are at least $N-z-1\ge c$ of them. The same facts hold on the output side with threshold $j-z$, since $j-z\ge K-3-w>W$.

Decrease that unique entry by $t-j$ and, when $m=N+1$, remove a zero from the first row, keeping its entries in order. The resulting costs are $j$ and $j-1$, respectively. The large entry is still strictly largest, and the first row still has zeros above every lower box. Both changes are reversible, preserving the tableau conditions. This proves (2) by subtraction.

## Summing

The indices $j$ in (2) are all distinct at fixed support, since the two lists of $j_0$ have opposite parities and the last shift skips precisely $J$. We have $0\le j<K$. For each nonzero contribution from $C_e$,
$$
              c\le K-e,\qquad e+q\le N,\qquad e+c\le N .
$$
Thus the multiplicities at the same tail in $A_e(N+1)$ and $A_e(N)$ agree by [stability of the support quotient](../simultaneous-powers/Charge.md#2-stability-of-the-transverse-coefficients). The cost $L$ already uses the latter module. Since $J_{j-z}(j,N)\subset R_j(N)$, the two costs together at this support are bounded by $\langle R',A_e(N)\rangle_N$. On $S_\nu V_N^*/F_E(N)$ there is only the cost of $L$, for which the same argument needs no stability. Summation proves (1). $\square$
