# A linear extension by sign interpolation

Work in characteristic zero. Let $\lambda=(A,B,\nu)\vdash ab$ and put
$$
          q=\nu_1,\qquad l=\ell(\nu),\qquad
          S_b=[s_\lambda]h_a[h_b],\qquad T_b=[s_\lambda]h_b[h_a].
$$
Missing parts are zero. As $b$ varies keep $a,B,\nu$ fixed and take zero for an illegal label.

**Theorem.** Let $b\ge a\ge4$, $D=B+q-2a$ and $K=B-a-1$. Then at every height,
$$
    D\ge2,\qquad q\ge2D,\qquad K\ge 2q+6D
             \quad\Longrightarrow\quad T_b\ge S_b .               \tag{1}
$$

**Corollary.** For $b\ge a\ge4$ a sufficient condition is
$$
 \boxed{\qquad B+q\le2a+\max\left(2,\min\left(\frac q2,\frac{a-1-3q}{5}\right)\right) .\qquad}                     \tag{2}
$$
For example at $a=11r+1$, $q=2r$, this gives $B\le21r+2$ for all positive integers $r$. Both the excess over $2a$ in the sum and the third row can grow linearly in $a$.

This proposed proof builds on [the growing row-sum argument](../growing-row-sum/Proof.md). Its new step is to substitute the squares of scalar variables in one set of arguments and linear forms in the same variables in another set. Changing the signs independently recovers both sets of coefficients. The result concerns ordinary multiplicities. Independent review is pending and the unrestricted conjecture remains open here.

## 1. The adjacent comparison

Assume (1) and take $l\le a-2$, since otherwise the source vanishes by Pieri. Write
$$
    N=a-1=K+q-D,\quad E=K-D,\quad H=q+2D-2,\quad
                   f=E-H,\quad J=2H+1.
$$
For now assume $l+H+2\le N$ and use $b=a+1$. We prove the stronger inequality
$$
                       T_{a+1}\ge S_a+I_N(K,\nu),                 \tag{3}
$$
where $I_N(K,\nu)=\dim(R_K(N)\otimes S_\nu V_N^*)^{\mathfrak S_N}$. The module $V_N$ is the sum-zero representation and $R_K(N)=\operatorname{Sym}^K V_N^*$.

Use the scalar modules, support filtration and invariant pairing of [the scalar estimate](Budget.md). Let $U_a$ denote the unrestricted symmetric centered space of highest type $(B,\nu)$ on $a$ sites. Let $c$ be the codimension of the image in $U_a$ of the corresponding space on $a+1$ sites of individual degrees at most $a$, under adjoining one zero on centered configurations. In particular $T_{a+1}\ge\dim U_a-c$.

Sections 1–2 of [the growing row-sum proof](../growing-row-sum/Proof.md) give
$$
\begin{aligned}
 \dim U_a-S_a-I_N(K,\nu)
       &\ge \langle R,S_\nu V_N^*\rangle_N-\langle L,S_\nu V_N^*\rangle_N,\\
 c &\le \sum_{e=1}^E\langle C_e,A_e(N+1)\rangle_{N+1}
      +\sum_{t=0}^K\langle J_{K-t+E+1}(t,N+1),X\rangle_{N+1},     \tag{4}\\
 X&=S_\nu V_{N+1}^*/F_E(N+1).
\end{aligned}
$$
We spell out the numerical hypotheses in these steps because the earlier theorem assumes $K\ge90D$ and uses a separate estimate on the size of a code. Here $K\ge10D$ and $q\ge2D$ suffice for (4). Indeed $E\ge9D$, $N\ge K+D$ and $a^2-2B-|\nu|\ge a(E-1)+2q-2K-2\ge0$, giving both the first-gap estimate and the binary string bounds there. For the simultaneous powers the remaining check is
$$
        e+\lfloor K/\max(3,e)\rfloor\le E+1
                      \qquad(1\le e\le E).
$$
For $e\le3$ use $3+K/3\le E+1$. From $3$ to $E$ the convex function $e+K/e$ has maximum at an endpoint, and $K/E\le10/9$. These are all the size estimates required before counting the two terms in (4).

The first estimate counts marked coefficients at each cap above $a$, retaining scalar site degrees small enough to avoid the gluing constraint. The second counts dual functionals by an excessive marked site. In the last sum its scalar ideal is spanned by one power at a specified site times scalar polynomials of degree $D-1-2u$, where $u=K-t$. By induction from the stabilizer of that site and restriction of $V_{N+1}$ to $V_N\oplus\mathbb C$, the sum is bounded by
$$
             \sum_{2u+v\le D-1,\ u,v\ge0}
                            \langle R_v(N),X\rangle_N .
$$
Here the stabilizer acts on $X$. By [sign interpolation](Interpolation.md) this uses at most $\langle R_J(N),Z\rangle_N$ where $Z=S_\nu V_N^*/F_f(N)$. By [the scalar estimate](Budget.md) the first sum in (4) and the cost involving $L$ are paid by all of $R$ on $F_f(N)$ and by $R$ with degree $J$ omitted on $Z$. Thus
$$
                 c+\langle L,S_\nu V_N^*\rangle_N
                        \le\langle R,S_\nu V_N^*\rangle_N .
$$
This proves (3).

## 2. Heights and gaps

Continue to assume $l+H+2\le N$. For $i=a+1+h\le B$ with $h\ge0$ put $x=B-i$, $B'=B-h$, $K'=K-h=x$, $D'=D-h$. If $D'\le1$ then $x+q\le a$, and the [earlier first differences](../last-power/Proof.md) compare at this step. Otherwise $q\ge2D'$, $K'\ge2q+6D'$ and $l+q+2D'\le N$. Thus (3) holds for the adjacent tail $(B',\nu)$.

Use [the positive-site argument](../growing-row-sum/Proof.md#4-propagating-the-difference). The adjacent first gap has the needed size since
$$
        a^2-2B'-|\nu|\ge a(K'-D'-1)+2q-2K'-2\ge0,
$$
and each step adds only two to $2B'+|\nu|$ while the available degree increases by $a$. Diagonal equality and (3) give at least $I_N(x,\nu)$ highest classes of the adjacent positive-site kernel. Multiplying by $h$ copies of the first linear bracket brings them injectively into the current positive-site kernel. Hence $T_i-T_{i-1}\ge I_N(x,\nu)\ge S_i-S_{i-1}$ for this step. For $i>B$ the source is constant and the target is nondecreasing. This proves (1) at the stated heights by summing from the diagonal.

If $l+H+2>N$ then $l>K-3D$. In particular
$$
         2l\ge 2K-6D+2\ge K+2q+1=a+D+q .
$$
As $B+q+\nu_2\le 2a+D+q\le a+2l$, the [sum of three rows](../three-row-sum/Proof.md) applies directly at every gap. This proves (1) in the remaining heights.

For (2) use [the two-power comparison](../double-power/Proof.md) at $D\le2$. For larger $D$ the bound is precisely $2D\le q$ and $3q+5D+1\le a$. As $K=a+D-q-1$, the second inequality is equivalent to $K\ge2q+6D$. This proves (2). $\square$
