# A bound of order square root times logarithm for ordinary Foulkes

Work in characteristic zero. For a partition $\lambda=(A,B,\nu)\vdash ab$ write
$$
      S_b=[s_\lambda]h_a[h_b],\qquad T_b=[s_\lambda]h_b[h_a],\qquad
      q=\nu_1,\quad K=B-a-1,\quad E=a-1-q .
$$
Missing parts are zero. When varying $b$ keep $a,B,\nu$ fixed and use zero for an illegal partition.

**Proposed theorem.** Let $b\ge a\ge4$. The ordinary comparison $S_b\le T_b$ holds at every height if
$$
     \boxed{\qquad E\ \ge\ \max\left(2^{18},\,
        4\lceil\sqrt K\rceil\,\lceil\log_2(K+1)\rceil\right).\qquad} \tag{1}
$$
Use zero for the second term at $K\le0$.

For example, at $E\ge2^{18}$ one may take
$$
             B\le a+1+\left\lfloor\frac{E}{8\log_2 E}\right\rfloor^2 .
$$
Indeed for positive $K$ the two rounded factors in (1) are then at most $E/(8\log_2 E)$ and $2\log_2 E$. When $q$ stays below a fixed fraction of $a$, this reaches second rows of order $a^2/(\log a)^2$ with no upper bound on the gap or further condition on the lower rows.

**Three linear consequences.** Each line of this table gives a sufficient condition. At or above the stated value of $a$ the linear inequality in that row suffices by itself.

| Linear inequality | Additional condition | Additional condition can be dropped for |
| --- | --- | --- |
| $B+2q\le3a-1$ | $q\le a-1-2^{18}$ | $a\ge2^{55}$ |
| $B+24q\le25a-23$ | $q\le a-1-2^{18}$ | $a\ge6\cdot 2^{56}$ |
| $B+64q\le65a-63$ | $q\le a-1-2^{20}$ | $a\ge2^{62}$ |

The argument tests the first row against large powers at two sites. Coordinates of a tensor detecting a defect must omit a site. This allows us to bound the dimension of all the large-power tests without a sum over transverse degrees. The rest of the proof compares scalar multiplicities while retaining the finite number of sites. The estimates below concern ordinary multiplicities. The unrestricted conjecture remains open here.

## 1. Reductions and parameters

Suppose $b>a$, since the diagonal gives equality. We may take $\ell(\nu)\le a-2$ by Pieri. Set $N=a-1$ and
$$
            D=B+q-2a=K-E .
$$
The case $D\le2$ follows from the [two largest powers](../double-power/Proof.md), and $q\le1$ from the [column comparison](../polarized-quotient/Comparison.md#5-endpoints). For the adjacent estimate we use the following hypotheses, including $D=2$ to allow for propagation.
$$
    \begin{gathered}
       K\ge2^{18},\qquad q\ge2,\qquad D\ge2,\qquad \ell(\nu)\le N-1,\\
       w=\lceil\sqrt K\rceil,\qquad L=\lfloor\log_2 K\rfloor+1,
                       \qquad E\ge4wL .
    \end{gathered}                                                    \tag{2}
$$
For positive integral $K$, $L=\lceil\log_2(K+1)\rceil$. In (1) with $D\ge2$ we have $K>E\ge2^{18}$.

Take
$$
      r=\lceil2K/E\rceil+2,\qquad F=\lfloor7E/8\rfloor,\qquad
                            C=F+r-2 .
$$
We verify the hypotheses of [the first-row test](Row.md). Since $L\ge19$, $w\ge512$ and $w\ge26L$, we have $r\le w/(2L)+3<w/29$, $2r\le F$ and $E/2\le C\le0.88E<K$. Also $N(r-1)\ge2K+E$ gives $2K+r\le(N+1)(r-1)$. For $1\le e\le C$,
$$
             e+\frac K{\max(r,e)}
           \le\max\{r+K/r,C+K/C\}\le E .
$$
Use convexity on $[r,C]$, $K/r\le E/2$, and $K/C\le 2K/E\le r$. Finally
$$
                a^2-2B-|\nu|\ge a(E-1)+2q-2K-2>0                  \tag{3}
$$
by $|\nu|\le(a-2)q$, $a>E$ and $E\ge4wL$.

## 2. The stronger adjacent estimate

Let $\mathcal U_a$ be the space of symmetric, translation-invariant highest polynomials of type $(B,\nu)$ on $a$ sites. Write $V_m$ for the sum-zero representation of $\mathfrak S_m$, $R_j(m)=\operatorname{Sym}^j V_m^*$, and $\langle X,Y\rangle_m=\dim(X\otimes Y)^{\mathfrak S_m}$, extended by linearity to differences. Put $W=S_\nu V_N^*$ and $I_N(j,\nu)=\langle R_j(N),W\rangle_N$. We claim under (2) that
$$
                        T_{a+1}\ge S_a+I_N(K,\nu).                 \tag{4}
$$
The last term is an upper bound on the source increment, since it ignores the caps on the unmarked sites.

By homogenization the subspace of $\mathcal U_a$ with each individual degree at most $a$ has dimension $S_a$. Increasing the cap to $B$ gives the whole space by horizontal Pieri. Use the [marked-site theorem](../marked-restriction/Proof.md#1-the-restriction-theorem) at each intermediate cap $d=B-j$, $0\le j\le K$. By (3) the difference between the padded first part and $B$ at each such step is at least $a$. On the $N$ remaining sites the scalar degree is $j$ and the transverse type $\nu$. Keep scalar site degrees below $d-q$ so that each total site degree is below $d$, since transverse site degrees are at most $q$. The shear degree too is at most $q$. Hence the matching condition on marks is vacuous on this subspace.

As in [the earlier adjacent estimate, equation (4)](../growing-row-sum/Proof.md#1-a-stronger-adjacent-inequality), this gives
$$
             \dim\mathcal U_a-S_a-I_N(K,\nu)
                   \ge\langle\mathcal R-\mathcal L,W\rangle_N .      \tag{5}
$$
Here $\mathcal R=\bigoplus_{j=0}^{K-1}R_j(N)$. At $j=K-m$ the imposed scalar cap removes the pairing with the ideal of $(d-q)$th powers in degree $j$, by transposition of coordinate derivatives. Since $d-q=E+2+m$ these ideals sum to exactly $\mathcal L$ of [the scalar count](Scalar.md), including the charge at $j=K$.

Let $c$ denote the codimension in $\mathcal U_a$ of the restriction of the cap-$a$ space on $a+1$ sites, obtained by adjoining a zero on centered configurations. Thus $T_{a+1}\ge\dim\mathcal U_a-c$. We use two estimates with the same parameters.

1. [The first-row test, equation (2)](Row.md) bounds $c$ by
$$
     \sum_{e=1}^C\langle C_e,A_e(N+1)\rangle_{N+1}
            +(K+1)\langle\mathcal J,W\rangle_N .
$$
Here $A_e$ is the transverse quotient at support $e$, $C_e$ its scalar charge, and $\mathcal J$ is the permutation module tensored with its $(K-F)$th symmetric power. The first sum comes from a filtration by powers. The last term accounts for the span of the high powers, using the site missing from each raw coordinate.
2. [The scalar count, equation (2)](Scalar.md) bounds that expression by $\langle\mathcal R-\mathcal L,W\rangle_N$. A tableau slide handles the larger supports. For smaller ones we count additional exclusions in the scalar ideals. A growth estimate for partitions controls the corrections in both counts.

Together with (5) these estimates give (4).

## 3. Propagating to every gap

Assume (1) with $D\ge3$, $q\ge2$, $\ell(\nu)\le a-2$. Consider a step $i=a+1+j\le B$ with $j\ge0$. Set $B'=B-j$, $K'=K-j$, $D'=D-j$. If $D'\le1$ then $K'+q\le a$ and the [first-difference theorem](../last-power/Proof.md) applies. Otherwise $K'\ge E+2\ge2^{18}$. The value of $E$ is unchanged, and the two rounded factors in (1) do not increase. Thus (2) holds at the shifted tail $(B',\nu)$.

At the shifted adjacent step, diagonal equality and (4) supply at least $I_N(K',\nu)$ classes in the positive-site kernel. By [positive-site propagation](../growing-row-sum/Proof.md#4-propagating-the-difference) multiplication by the $j$th power of the first linear bracket gives
$$
                     T_i-T_{i-1}\ge I_N(K',\nu)\ge S_i-S_{i-1}.
$$
The first-row condition follows from (3) at $B'$ and $a\ge2$ for each subsequent step. For $i>B$ the source is constant and the target nondecreasing. Summing from the diagonal proves (1).

## 4. The linear inequalities

The inequalities in the table are $K\le sE$ for $s=2,24,64$. Each forces $q\le a-1$ since $B\ge q$. For $(s,E_0)=(2,2^{18}),(24,2^{18}),(64,2^{20})$ we have
$$
        4(\sqrt{sE}+1)(1+\log_2(sE))<E\qquad(E\ge E_0).
$$
The ratio of the left side to the right side decreases on this range, and at the three endpoints it is below $0.91$. This proves the assertions with the additional conditions by (1).

If $0\le E<E_0$ and $D\ge3$, put $k=K+1$. In the three cases respectively $k<2^{19}$, $k<6\cdot2^{20}$ and $k<2^{26}$. Hence $a\ge2^{36}k$ for the stated values of $a$. The [linear second-row corollary](../linear-second-row/Proof.md#1-statement) covers $\ell(\lambda)-1\le2k$ since $2k\le a/50000$. At greater height the [covering criterion](../all-height-excess/Cover.md) applies because the $k$ shortest columns in $(B,\nu)$ all have length one. This proves the three consequences. $\square$
