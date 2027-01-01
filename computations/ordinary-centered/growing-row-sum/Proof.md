# A growing extension of the sum of two rows

Work in characteristic zero and let $\lambda=(A,B,\nu)$ be a partition of $ab$. Write
$$
     q=\nu_1,\quad l=\ell(\nu),\qquad S_b=[s_\lambda]h_a[h_b],
               \qquad T_b=[s_\lambda]h_b[h_a].
$$
Use zero for missing parts. Differences in $b$ keep $a,B,\nu$ fixed, with zero for an illegal label.

**Theorem.** Suppose $b\ge a\ge4$. Put
$$
                 D=B+q-2a,\qquad K=B-a-1 .
$$
Let $H(D,q)$ be the explicit integer in [the two-alphabet lemma](Coding.md). The ordinary inequality $T_b\ge S_b$ holds under the hypotheses
$$
         D\ge2,\qquad q\ge2D,\qquad K\ge\max(90D,H(D,q)+2).         \tag{1}
$$
The proof also compares all first differences from the diagonal up to the given parameter, for $l\le a-2$.

**Corollary.** For all $b\ge a\ge4$ we obtain
$$
 \boxed{\qquad
 q\le 2a/5,\quad B+q\le 2a+\min\left(q/2,\sqrt a/256\right)
                        \quad\Longrightarrow\quad T_b\ge S_b .
 \qquad}                                                          \tag{2}
$$
Thus at every fixed limiting fraction $0<q/a<2/5$ the increase in the sum can grow as the square root of the smaller parameter. The constants are sufficient and have not been optimized. This is a proposed proof for independent review. The unrestricted ordinary conjecture remains open here.

## 1. A stronger adjacent inequality

Assume (1). It suffices to consider $l\le a-2$ by Pieri. For now take the adjacent value $b=a+1$. Set
$$
 n=a+1,\qquad N=a-1=K+q-D,\qquad E=N-q=K-D,\qquad
                 p=B-q=2K+2-D .
$$
In particular $a\ge K+D+1$ and $E\ge4$. For the tail $\rho=(B,\nu)$ write $U_j(\rho)$ for the space of symmetric translation-invariant highest polynomials of that type on $j$ sites, as in [the simultaneous power comparison](../simultaneous-powers/Proof.md). Write $I_j(v,\nu)$ for the dimension of site invariants in $\operatorname{Sym}^v V_j^*\otimes S_\nu V_j^*$ with $V_j$ the sum-zero representation. A cap is a bound on the degree at each individual site in the polynomial before restriction to centered configurations.

We will show
$$
                   T_{a+1}\ \ge\ S_a+I_N(K,\nu).                    \tag{3}
$$
Here $S_a$ is evaluated at the same tail. The ordinary comparison only needs the marked subspace of this last summand. Obtaining all of it allows us to compare further gaps.

By homogenization $S_a$ is the dimension in $U_a(\rho)$ with cap $a$. The cap $B$ is automatic. For every intermediate cap $d>a$ the first-row gap is at least $a-1$ since
$$
             a^2-2B-|\nu|\ge a(E-1)+2q-2K-2\ge0.
$$
Use the [marked-site theorem](../marked-restriction/Proof.md#1-the-restriction-theorem) at $d=B-j$ with $0\le j\le K$. The marked polynomials on $N$ sites have scalar degree $j$ and transverse highest type $\nu$. It suffices to keep individual scalar degrees below $d-q=p-j$. Indeed each transverse site degree and the shear degree are at most $q$ by horizontal Pieri. The total site degree is then strictly less than $d$, so the gluing condition is vacuous. On the scalar factor, the annihilator of the imposed restriction is the degree-$j$ part of the ideal of $(p-j)$th powers of the site coordinates. These powers are the transposes of the corresponding derivatives on translation-invariant polynomials. Identify the site representation with its dual by the permutation metric. Taking site invariants is exact.

Use the scalar modules $L,R,C_e$ and pairing of [the scalar count](Scalar.md). The preceding argument gives
$$
 \dim U_a(\rho)-S_a-I_N(K,\nu)
       \ \ge\ \langle R,S_\nu V_N^*\rangle_N
                        -\langle L,S_\nu V_N^*\rangle_N .          \tag{4}
$$
In particular the term at scalar degree $K$ is included in the cost $L$, even though that degree has been removed from $R$.

Let $c$ be the codimension of the image of the cap-$a$ part of $U_n(\rho)$ in $U_a(\rho)$ by adjoining one zero on centered configurations. Since $T_{a+1}\ge\dim U_a(\rho)-c$, it remains to bound $c$ by the right side of (4).

## 2. The part detected on fewer labels

Write $F_e(m)$ for the filtration on $S_\nu V_m^*$ by support at most $e$ in uncentered coordinate representatives, and $A_e(m)=F_e(m)/F_{e-1}(m)$. Use $J_d(t,m)$ for the ideal of $d$th powers on $m$ labels in scalar degree $t$. The claim is
$$
\begin{aligned}
 c\ \le\ &\sum_{e=1}^E\langle C_e,A_e(N+1)\rangle_{N+1}\\
 &+\sum_{0\le t\le K}
      \left\langle J_{K-t+E+1}(t,N+1),
                    S_\nu V_{N+1}^*/F_E(N+1)\right\rangle_{N+1}.    \tag{5}
\end{aligned}
$$
We detail the changes to [the simultaneous power proof](../simultaneous-powers/Powers.md) and [the last-power filtration](../last-power/One.md).

Express dual cokernel functionals by coefficients with an excessive marked site, as in Section 1 of the last-power filtration. Make the choices linearly, by a section of the surjection from the space of coefficient expressions onto the functionals they realize. Average the expressions with their marks. On products of initial minors the resulting family of summands $G_z$ indexed by the marked label determines the functional, since their sum evaluates it on averaged products spanning the space. This suffices for an embedding. Uniqueness of the family from its polynomial sum is unnecessary.

In every $G_z$ at least $n$ occurrences of the coordinate $\ell_z$ are used, of which at most $q$ come from the nonsingleton columns. The diagonal polynomial in the $p$ short slots is therefore divisible by $\ell_z^{n-q}=\ell_z^{p-K}$. Filter the family by the largest residual degree $t\le K$ off this line, using the fixed projection onto $\ker\ell_z$ along the centered coordinate vector. Each $G_z$ satisfies the short-column exchange separately, by the polynomial determinant identity. After placing $t$ short arguments in $\ker\ell_z$, the remaining $p-t\ge E+2$ short arguments must all enter the pure power. Exchanging one of them into each nonsingleton column in turn shows that the leading coefficient factors by contraction with $\ell_z$ in every such column. As in [the first power bound](../simultaneous-powers/Defect.md#1-the-coefficient-of-largest-residual-degree), the transverse part factors through the Cartan summand. Thus each graded space embeds, at one marked label, in the site invariants in
$$
                   R_t(N+1)\otimes S_\nu V_{N+1}^* .
$$

For $u=K-t$ and $1\le e\le E+1$ put
$$
             d=u+e,\qquad Q=q+e,\qquad L'=n-Q,
             \qquad p-t-L'=d .
$$
At $d\ge3$ the covering equation of the simultaneous power proof applies, using $L'$ short directions at any long tuple with union at least $Q$. Indeed $2t+d\le (N+1)(d-1)$ since $N\ge K+D$ and $D\ge2$. Modulo $J_d(t,N+1)$ the leading transverse coefficient has support at most $e-1$ by [the dual support lemma](../simultaneous-powers/Support.md), since $q+e\le N+1$. Start at $d_*=\max(3,u+1)$. The contribution before entering $J_{d_*}$ therefore uses only $F_{d_*-u-1}(N+1)$, including if $d_*>t$.

For $d_*\le d\le\min(t,u+E)$ take the quotient at $J_d/J_{d+1}$ in degree $t$. Its preliminary support bound is $F_e(N+1)$ by the result at $d+1$. For $m$ simultaneous powers we have
$$
             m\le\lfloor K/\max(3,e)\rfloor,\qquad
             m+e\le E+1.
$$
For $e\le3$ the latter follows from $K\ge90D$. For $3\le e\le E$ use convexity of $e+K/e$, whose values at both endpoints are strictly less than $E+2$. Thus the outside count $N+1-m$ is at least $q+e$. These are the string and support estimates required in Sections 3–5 of the simultaneous power proof. Its proof at a fixed power uses only the covering equation on the sum, the leading contraction and the stated support bound. Hence its dimension estimate replaces $F_e$ by $F_{e-1}$ in this scalar quotient.

The rest of the scalar filtration is $J_{u+E+1}(t,N+1)$ with the entire transverse factor. Split it at $F_E(N+1)$, obtaining the second line of (5) on the quotient above that support. On each $A_e(N+1)$ through support $E$, the other terms telescope to the ideal at $u+e+1$, except when $u+e\le2$. In that event the preliminary part before $J_3$ supplies its entire quotient, so the bound is the full $R_t(N+1)$. This proves (5).

## 3. Restricting a new direction

Put $W=V_N^*$, $W^+=V_{N+1}^*$. Choose a distinguished label $i$ and identify $W^+=W\oplus\mathbb C\ell_i$ by sending each coordinate on the $N$ other labels to $\ell_j+\ell_i/N$. For $y\in W$ let $\phi_y:W^+\to W$ fix $W$ and send $\ell_i$ to $y$.

**Lemma.** As an $\mathfrak S_N$-module the quotient $S_\nu W^+/F_E(N+1)$ embeds in
$$
             \bigoplus_{r=0}^q\operatorname{Sym}^r W^*
                          \otimes\left(S_\nu W/F_{E-1}(N)\right).   \tag{6}
$$

**Proof.** First use $C\mapsto S_\nu(\phi_y)C$ on the whole Schur space without quotienting the output. This map is polynomial of degree at most $q$ in $y$, since in each exterior column a vector on the distinguished line occurs at most once. It is injective. Indeed realize $S_\nu W^+$ by the products of initial minors on $l$ rows of linear functionals on $W^+$. On a dense set their restrictions to $W$ are independent since $l\le a-2=\dim W$. Varying $y$ therefore realizes arbitrary values on the distinguished line.

The degree-$r$ component is injective on the part using the line exactly $r$ times. Choose a $\operatorname{GL}(W)$-equivariant left inverse there by complete reducibility. For any subspace $W'\subset W$ scale a complement by an independent parameter while fixing $W'$ and $\ell_i$. On $\operatorname{Sym}^r W^*\otimes S_\nu W'$ all weights are nonpositive. The original space on $W^+$ has only nonnegative weights. Hence the left inverse sends this tensor space into the part using only $W'$ and the line $\mathbb C\ell_i$.

Apply this to spans of at most $E-1$ coordinate labels on the $N$ sites. In $W^+$, together with the new line, each such span uses at most $E$ labels. Since the Schur images on the small spans sum to $F_{E-1}(N)$, the kernel upon quotienting the output in (6) lies in $F_E(N+1)$. Taking an equivariant complement of that input space gives the asserted injection. $\square$

Now $J_{u+E+1}(t,N+1)$ is an equivariant image of the module induced from $R_{t-u-E-1}(N+1)$ on the stabilizer of one label, by multiplication by its $(u+E+1)$st power. Use zero for a negative subscript. As $t-u-E-1=D-1-2u$, restriction of this residual scalar module to the stabilizer is the direct sum of $R_v(N)$ for $0\le v\le D-1-2u$. By exactness, Frobenius reciprocity and (6), the second line of (5) is bounded by the invariant dimension of
$$
             \bigoplus_{\substack{u,v\ge0\\2u+v\le D-1}}
                \ \bigoplus_{r=0}^q R_v(N)\otimes R_r(N)\otimes Z,
       \qquad Z=S_\nu W/F_{E-1}(N).
$$
Here we use the permutation metric on $W$. By [the two-alphabet lemma](Coding.md) and $N\ge K\ge H(D,q)+2$, this uses at most scalar degrees $0$ through $K-2$ on $Z$. The [scalar count](Scalar.md) bounds the first line of (5) plus the cost of $L$ by the remaining terms of $R$. This proves (3) by (4).

## 4. Propagating the difference

Consider a step $i=a+1+h\le B$ with $h\ge0$. Put $x=B-i=K-h$, $B'=a+1+x=B-h$, $D'=D-h$. If $D'\le1$, then $x+q\le a$ and we use [the first-difference theorem](../last-power/Proof.md). Otherwise $q\ge2D'$ and $x\ge90D'$. Also $H(D',q)\le H(D,q)-h$ since the term $DR$ in [its formula](Coding.md) decreases by at least $h$ and all other terms are nondecreasing in $D$. Thus (3) applies with the same $a,\nu$ and with $B',x,D'$ in place of $B,K,D$.

Write $\mathcal K_{i,a}$ for the joint kernel of simultaneous derivatives on $i$ positive sites of cap $a$, with linear brackets killed. The [positive-site description](../site-differentiation/Proof.md#1-positive-sites) gives
$$
              T_i-T_{i-1}=[\mathcal K_{i,a}]_{(B,\nu)},\qquad
              S_i-S_{i-1}\le I_N(x,\nu).
$$
Indeed the first-gap estimate at the smaller adjacent label holds at the current step as well, since the allowed total degree increases by $a$ per step while $2B'+|\nu|$ increases by two. By diagonal equality and (3), $[\mathcal K_{a+1,a}]_{(B',\nu)}\ge I_N(x,\nu)$. Multiplication by the $h$th power of the linear bracket of the first remaining letter sends this space injectively into the current positive kernel, preserving the highest equations. Hence the differences compare. For $i>B$ the source is constant and the target nondecreasing. This proves the theorem.

## 5. A convenient uniform range

For (2), use [the preceding comparison](../last-power/Proof.md) when $D\le1$. Otherwise write $z=\sqrt a$, so $z\ge512$, $q\ge2D$, $D\le z/256$ and $K=a+D-q-1\ge3a/5+1$. In the notation of [the coding estimate](Coding.md) we have
$$
             R\le0.64z,\qquad L+1\le z/40,\qquad M\le z/20 .
$$
The first bound follows from $q\le2a/5$. The second follows from $\log_2 z+2\le z/40$ for $z\ge512$. For the third, use
$$
            M\le 2D+D\log_2\big(\mathrm e(2+R/D)\big).
$$
This expression increases with $D$ and with $R$. At $D=z/256$, $R=0.64z$ the logarithm is below nine, giving $M\le11z/256$. Substitution into (1) of the coding estimate gives $H(D,q)\le q+0.15a$. Thus $K\ge H(D,q)+2$ and $K\ge90D$. This proves (2). $\square$
