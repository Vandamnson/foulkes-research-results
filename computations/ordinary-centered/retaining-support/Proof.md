# A linear bound past twice the smaller parameter

Work in characteristic zero. For $\lambda=(A,B,\nu)\vdash ab$ put
$$
        q=\nu_1,\qquad l=\ell(\nu),\qquad D=B+q-2a,\qquad K=B-a-1,
$$
with missing parts zero. Write $S_b=[s_\lambda]h_a[h_b]$ and $T_b=[s_\lambda]h_b[h_a]$. When taking differences fix $a,B,\nu$ and use zero for an illegal label.

**Theorem.** Let $b\ge a\ge4$. The ordinary comparison $T_b\ge S_b$ holds if
$$
         D\ge2,\qquad 2\le q\le2D,\qquad
                 K\ge10D,\qquad K-D\ge2^{18}.                      \tag{1}
$$

**Corollary.** For all $b\ge a\ge320400$, at every height,
$$
 \boxed{\qquad
   9B+10q\le19a-1,\qquad 5B+8q\le11a-1
                    \quad\Longrightarrow\quad T_b\ge S_b .\qquad}    \tag{2}
$$
In particular $B\le2a$ suffices for $q\le(a-1)/10$. At $q\le(a-1)/11$ the first inequality in (2) permits an excess over $2a$ of at least $\lfloor(a-1)/99\rfloor$, and the second inequality holds throughout that interval.

The [sign interpolation bound](../sign-interpolation/Proof.md) treats the other range $q\ge2D$ under the second inequality in (2), down to $a=4$. The new part permits $q<D$, equivalently $B>2a$. The lower threshold in (1) is explicit. The proof is proposed for independent review and the unrestricted ordinary conjecture remains open here.

## 1. Starting the scalar filtration at four

Take $l\le a-2$, since otherwise the source vanishes by Pieri. For the adjacent argument assume
$$
             2\le q\le2D,\qquad D\ge2,\qquad K\ge\max(2^{18},10D)
$$
and set
$$
   N=a-1=K+q-D,\quad n=N+2,\quad E=K-D=N-q,\quad
           p=B-q=2K+2-D,\quad f=\lfloor K/4\rfloor .
$$
Thus $N\ge9K/10$. For now assume $l\le K-3D$. We will prove
$$
                      T_{a+1}\ge S_a+I_N(K,\nu),                    \tag{3}
$$
where $I_N(K,\nu)=\dim(\operatorname{Sym}^K V_N^*\otimes S_\nu V_N^*)^{\mathfrak S_N}$ for the sum-zero representation $V_N$.

Use $R_j(m)=\operatorname{Sym}^j V_m^*$ and the modules $R,L,C_e$ of [the scalar comparison](Scalar.md), defining $C_e$ by the same formula up to $e=E$. Write $F_e(m)$ for support at most $e$ in $S_\nu V_m^*$ before centering and $A_e(m)=F_e(m)/F_{e-1}(m)$. Write $\mathcal U_a$ for unrestricted centered symmetric highest polynomials of type $(B,\nu)$ on $a$ sites. The cap-$a$ target on $n$ sites restricts to this space by adjoining a zero on centered configurations. Denote the codimension of its image by $c$. Thus $T_{a+1}\ge\dim\mathcal U_a-c$.

We use the following estimates with $\langle-,-\rangle_m$ denoting invariant dimension of a tensor product on $m$ labels.
$$
 \begin{aligned}
 \dim\mathcal U_a-S_a-I_N(K,\nu)
       &\ge\langle R,S_\nu V_N^*\rangle_N-\langle L,S_\nu V_N^*\rangle_N,\\
 c &\le\sum_{e=1}^E\langle C_e,A_e(N+1)\rangle_{N+1}\\
   &\quad +\sum_{\substack{u,v\ge0\\2u+v\le D-1}}
                      \langle R_v(N),X\rangle_N,\qquad
        X=S_\nu V_{N+1}^*/F_E(N+1).
 \end{aligned}                                                      \tag{4}
$$
Here $X$ is restricted to the subgroup fixing one label. We detail the changes to [the growing row-sum proof](../growing-row-sum/Proof.md).

The first estimate follows from the marked formula exactly as in Section 1 there. Indeed $a^2-2B-|\nu|\ge a(E-1)+2q-2K-2\ge0$. For every cap above $a$, a marked scalar polynomial of degree $j$ with individual degrees strictly below $p-j$ satisfies the required tests. This accounts for the ideals $J_{p-j}(j,N)$ in $L$, including $j=K$.

For the codimension use [the marked family](../double-power/Cap.md), with minimum short power $n-q=E+2$. Filter by the largest residual scalar degree $t\le K$ and put $u=K-t$. In the [simultaneous power argument](../simultaneous-powers/Powers.md) take
$$
      d=u+e,\quad Q=q+e,\quad L'=n-Q,\qquad p-t-L'=d .
$$
Now take $d_*=\max(4,u+1)$. For $d\ge4$ the string estimate
$$
                        2t+d\le(N+1)(d-1)
$$
follows from $N\ge9K/10$. This replaces the previous initial exponent three, which may fail when $N<K$. As in Section 2 of the growing row-sum proof, the covering test modulo $J_d(t,N+1)$ gives transverse support at most $e-1$ when $1\le e\le E+1$, since $q+e\le N+1$.

For $d_*\le d\le\min(t,u+E)$ the test at $d+1$ first gives support at most $e$ on the quotient at $J_d/J_{d+1}$. For $m$ simultaneous powers the outside count is sufficient since
$$
        m+e\le e+\lfloor K/\max(4,e)\rfloor\le E+1 .
$$
Indeed $4+K/4\le E+1$ and the convex function $e+K/e$ on $[4,E]$ has maximum at an endpoint, with $K/E\le10/9$. The string length condition
$$
              (N+1-m)(d-1)-2(t-md)\ge(m+1)d
$$
follows from the displayed string estimate. Hence Sections 3–5 of the simultaneous power argument allow support $e-1$ in the dimension bound at this quotient.

Including the preliminary quotient modulo $J_{d_*}$, the bound on each $A_e(N+1)$ through support $E$ telescopes to $J_{u+e+1}(t,N+1)$ except at $u+e\le3$, where one uses the full degree. This gives $C_e$ exactly. On the remaining quotient $X$ the scalar ideal is $J_{u+E+1}(t,N+1)$. It is spanned by a power on one label times residual scalar degree $D-1-2u$. Restricting that residual module to the stabilizer of one label gives $\bigoplus_{0\le v\le D-1-2u}R_v(N)$, so induction and Frobenius reciprocity give the second line of the bound on $c$ in (4).

## 2. Reserving one degree

Put
$$
         H=q+2D-2,\qquad J=2H+1,\qquad f'=E-H .
$$
We have $H\le4D-2$, $f'>f$, $J\le\lfloor4K/5\rfloor$, and $l+H+2\le N$ since $l\le K-3D$. By [sign interpolation](../sign-interpolation/Interpolation.md), the last sum of (4) is bounded by
$$
                 \langle R_J(N), S_\nu V_N^*/F_{f'}(N)\rangle_N.
$$
The [scalar count](Scalar.md) pays for $C_e$ and $L$ through support $f$. The [deletion argument](Deletion.md#paying-for-the-larger-supports) pays for the rest, including the reserved degree $J$ on the entire quotient above $f$. In particular the indicated quotient above $f'$ is covered. This gives
$$
           c+\langle L,S_\nu V_N^*\rangle_N
                         \le\langle R,S_\nu V_N^*\rangle_N.
$$
Together with (4) this proves (3).

## 3. Completing the comparison

Assume (1). If $l>K-3D$, then $2l\ge2K-6D+2\ge K+2q+1=a+D+q$. Hence $B+q+\nu_2\le a+2l$ and the [sum of three rows](../three-row-sum/Proof.md) proves the result directly.

Otherwise consider each step $i=a+1+h\le B$, $h\ge0$. Use $B'=B-h$, $D'=D-h$, $K'=K-h=B-i$. If $D'\le1$, then $K'+q\le a$ and [the previous first-difference theorem](../last-power/Proof.md) applies. If $D'\ge2$, then
$$
             K'\ge K-D\ge2^{18},\quad K'\ge10D',\quad
                         l\le K'-3D' .
$$
For $q\le 2D'$ use (3) at this smaller adjacent tail. For $q>2D'$ the same adjacent estimate follows from [Section 1 of sign interpolation](../sign-interpolation/Proof.md#1-the-adjacent-comparison) since $K'\ge2q+6D'$ by $K\ge10D$ and $q\le2D$.

As in [the positive-site propagation](../growing-row-sum/Proof.md#4-propagating-the-difference), the adjacent estimate gives at least $I_N(K',\nu)$ classes in the positive-site kernel by equality on the diagonal. Multiplying by $h$ copies of the first linear bracket transports them injectively to the current difference. The first-gap condition holds since $2B'+|\nu|\le a^2$, and increasing $B'$ by one costs two boxes in this condition while the available total increases by $a$. Thus $T_i-T_{i-1}\ge I_N(K',\nu)\ge S_i-S_{i-1}$ at these steps. Above $B$ the source is constant and the target nondecreasing. This proves (1).

Finally the inequalities of (2) are equivalent to
$$
                  9D+q\le a-1,\qquad 5D+3q\le a-1 .
$$
The case $D\le2$ is covered by [the two powers](../double-power/Proof.md), and $q\le1$ by [the column comparison](../polarized-quotient/Comparison.md#5-endpoints). For $q\ge2D$ use the sign interpolation bound. For $2\le q\le2D$, the first inequality gives $K\ge10D$ and $11q\le2(a-1)$. Consequently
$$
                 K-D=a-1-q\ge9(a-1)/11\ge2^{18},
$$
so (1) applies. This proves (2). $\square$
