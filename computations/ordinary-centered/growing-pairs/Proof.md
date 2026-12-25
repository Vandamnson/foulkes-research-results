# A lower even reference width with a uniform allowance

Research draft of 25 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification of this argument and its project inputs are pending. We work over $\mathbb C$.

## 1. Statement

Fix $r\ge2$. For $b>a$, put
$$
            g=b-a,\qquad d=r+g,\qquad c=b+r-2=a+d-2 .
$$
Suppose $c$ is even. For $\lambda\vdash ab$ write
$$
             S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
If $\ell(\lambda)>a$ then $S=0$ by Pieri. Otherwise pad to $a$ rows. Let $\delta$ be the last $r$ rows and $\Delta=|\delta|$. All the other sums and counts below run through row $a-r$.
$$
 E=\sum(c-\lambda_i)_+,\quad
 J=\sum(\lambda_i-c)_+,\quad h=\#\{i:\lambda_i>c\},\quad
 H=\sum(\lambda_i-c-3)_+ .
$$

**Theorem 1.** There are $\eta_r>0$ and $a_r$ depending only on $r$ such that, for every $a\ge a_r$ and **all** gaps with $d\ge5$ and the indicated parity,
$$
 \boxed{\quad
          \sum_{i\le a-r}(b+r-2-\lambda_i)_+
                 +\sum_{i>a-r}\lambda_i\ \le\ \eta_r a
                         \quad\Longrightarrow\quad S\le T .
       \quad}                                                     \tag{1}
$$
In particular, with the last $r$ rows empty, the allowance on the first $a-r$ rows is independent of the gap. There is no upper condition on the lengths of those rows. The constants are nonexplicit. This extends [the fixed-gap comparison](../pair-frame/Proof.md#1-ordinary-comparisons). For $r\ge4$ the size condition $d\ge5$ is automatic.

**Theorem 2.** For each $\kappa>0$ there are constants $\eta>0$, $a_0$ and $g_0$ depending only on $r,\kappa$ such that, for $a\ge a_0$ and even $c$,
$$
 \begin{gathered}
   g_0\le g\le 2\mathrm e^{280}\log b,\qquad
   E+\Delta+H\le\eta a,\qquad a-h\ge\kappa a\\
                       \Longrightarrow\quad T\ge a^{d^3} S .
 \end{gathered}                                                     \tag{2}
$$
Logarithms are natural. The quantitative gain here concerns the part with nearly all excess in three columns. [Section 5](#5-uniform-gains-on-the-whole-region-of-theorem-1) also gives this gain for all sufficiently large gaps in the stated interval under just the hypotheses of Theorem 1. The unrestricted ordinary conjecture remains open.

To deduce Theorem 1, otherwise choose failures with $a\to\infty$ and $E+\Delta=o(a)$ by taking allowances $1/j$ and onsets $j$. The [large-gap reduction](../pair-compression/Proof.md#2-reduction-and-model) gives $g\le 2\mathrm e^{280}\log b$. Pass to $g\to\infty$ by the fixed-gap comparison. A positive limiting fraction for $H$ along any subsequence is excluded by [the pair filtration comparison](../pair-compression/Proof.md#1-two-criteria), Theorem 1(2). If $a-h=o(a)$ on a subsequence, the deficit at $c+1$ is $E+a-r-h=o(a)$, so [the higher odd-width comparison](../wide-sites/Proof.md#1-results) applies. Passing to a further subsequence leaves $H=o(a)$ and $a-h\ge\kappa a$ for some fixed $\kappa>0$. This contradicts (2).

## 2. The source and the pair variables

It suffices to exclude failures of (2) with $S>0$ along a sequence
$$
 a,g\longrightarrow\infty,\qquad
 g\le 2\mathrm e^{280}\log b,\qquad E+\Delta+H=o(a),\qquad a-h\ge\kappa a .
$$
Indeed one may choose $a,g\ge j$ and allowance $1/j$ if the stated constants do not exist. We have $b\sim a$, $d=O(\log a)$ and every fixed polynomial in $d$ is $o(a)$.

We recall the [model and counting argument](../pair-frame/Proof.md#2-only-three-rows-of-the-transposed-excess-are-large) to specify the uniformity needed here. Eventually $\delta_1<c$. Let $\alpha,\beta$ be the positive excesses and deficits through row $a-r$, in decreasing order. Write
$$
 \tau=\alpha',\quad \gamma=(\tau_1,\tau_2,\tau_3),\quad
 \sigma=(\tau_4,\tau_5,\ldots).
$$
Then
$$
 J+\Delta=2a+r(d-2)+E,\qquad |\sigma|=H,\qquad
 \tau_3\ge J-H-2h\ge 2\kappa a-o(a).
$$
Let $U,V,W$ have dimensions $3,\ell(\sigma),\ell(\beta)$. In dimensions $t=r,d$ take $a,b$ sites respectively. In the [even transposed model](../pair-compression/Proof.md#2-reduction-and-model) these are free supercommuting generators on
$$
 \operatorname{Sym}^{t-2+i+v-j}F_t\otimes\bigwedge^i U
   \otimes\bigwedge^v V\otimes\operatorname{Sym}^j W,\quad
 F_t=\mathbb C^t,\qquad \text{parity }i+v\bmod 2,                  \tag{3}
$$
using nonnegative degrees. We impose replacements $A:W\to F_t$, $D:V\to U$, and odd contractions $B_U,B_V$ against core letters and $C_U,C_V$ against deficit letters, with the row groups indicated by the subscripts. Take highest types $\gamma,\sigma,\beta$ on $U,V,W$, tensor with the auxiliary $\mathbb S_\delta F_t$ and take core special linear invariants. This computes $S,T$. The $D$ equations are the cross terms of the highest condition on $U\oplus V$.

Use the difference equal to $U$ degree minus twice the number of sites. The two required differences are
$$
         R_a=r(d-2)+E-\Delta-H,\qquad R_b=R_a-2g.
$$
Call sites with $v=j=0$ pure. Give pure sites of $U$ degrees zero and one orders two and one respectively. Give all others and the auxiliary order zero. The pure pairs ($i=2$) are commuting variables of difference zero. Their space is $\operatorname{Sym}^t F_t\otimes\bigwedge^2 U$ with $P_t=\binom{2t-1}t$ core coordinates per pair row.

Take residual products on the source, omitting just the pure pairs. Maximize over counts $n\le a$ and orders $w$ the dimension $N$ with difference $R_a$, highest types $\sigma,\beta$ and the auxiliary, dropping all other equations and conditions. Then
$$
                S\le C_r a^{3(P_r-1)+2} N.                        \tag{4}
$$
For fixed residual weight on $U$ the remaining three pair counts are unique since the three weights are independent. The pair monomials give $O_r(a^{3(P_r-1)})$ choices. There are at most $(a+1)(2a+1)$ counts and orders. The residual weight spaces have already been summed in their dimension.

For these residual products the total of site count and all core and alphabet degrees, including the auxiliary, is
$$
                 O_r(M),\qquad M=1+d+E+H+\Delta=o(a).
$$
Indeed there are at most $E+H$ nonpure sites and at most $\binom{2r}{r+1}$ pure triples since the latter are odd. The difference is the count with $i=3$ minus that with $i=1$ minus twice that with $i=0$. This bounds the remaining counts. The old core dimension is fixed.

Choose a maximizing $n,w$. Write $F=F_d$, $X=\bigwedge^2 U$ and
$$
       R=\operatorname{Sym}(\operatorname{Sym}^d F\otimes X).
$$
The [lifting lemma](Lift.md#1-statement) supplies a graded module $\mathcal L$ of leading components of genuine target solutions, of difference $R_b$ and later and deficit types $\sigma,\beta$. It is torsion-free over $R$. Within it we have a finite-dimensional $\mathrm{GL}(F)\times\mathrm{GL}(U)$ submodule $L_0$ containing $N$ vectors independent over the fraction field of $R$, in common $U$ degree $m_0=o(a)$ and core spread $D_0=o(a)$. Spread bounds the largest minus smallest part of every occurring core type. These estimates use $M=o(a)$ and $d=O(\log a)$. At any count $n'$ the core degree including the auxiliary is
$$
    (d-2)n'+2n'+R_b+H-E+\Delta=d(n'+r-2).                         \tag{5}
$$
In particular it is divisible by $d$.

## 3. Translating the row action

Put $N_U=|\gamma|=J-H$. We must add
$$
             p=(N_U-m_0)/2
$$
pair variables. This is integral since $m_0\equiv R_b\equiv N_U\bmod 2$. We explain explicitly the change from $U$ to $X$ so that [interpolation on tuples of forms](../wide-sites/Frames.md#1-statement) can be used.

The special linear group on $U$ acts on $X$ by the contragredient representation via a volume element. This identifies $\mathrm{SL}(U)$ with $\mathrm{SL}(X)$. Order the basis of $X$ by $12,13,23$ so upper triangular additions correspond to upper triangular additions. For the inverse identification, $U$ as an $\mathrm{SL}(X)$ representation is $\bigwedge^2 X$. Give $L_0$ the polynomial $\mathrm{GL}(X)$ action obtained by this latter exterior square. Its degree is $2m_0$. Give $R_j L_0$ the quotient action from $R_j\otimes L_0$ of degree $j+2m_0$. This is well defined since the kernel is stable under the special linear group and scalars. The degrees for distinct $j$ are separate already on $U$, and multiplication is equivariant. Thus the submodule generated by $L_0$ has the required polynomial actions. In particular no change of degree is applied to the standard pair generator in $R$.

At degree $p+2m_0$ on $X$, the label corresponding to $\gamma$ is
$$
       \rho_i=p+m_0-\gamma_{4-i},\qquad 1\le i\le 3.
$$
Its successive differences are the reversed differences of $\gamma$, and the total is $3(p+m_0)-N_U=p+2m_0$. Moreover
$$
              \rho_3=(N_U+m_0)/2-h\ge\kappa a-o(a).               \tag{6}
$$
Conversely the $\mathrm{SL}(X)$ label of $\rho$ together with total $U$ degree $N_U$ recovers exactly $\gamma$.

## 4. Simultaneous invariants and completion

Use [the module estimate (F7)](../wide-sites/Frames.md#7-a-consequence-for-modules) with $k=3$, writing $C_3,P_3^{\rm int}(d)$ for its constant and polynomial cost. Its last assertion supplies a common positive $w_0$, bounded by a polynomial in $d$, with nonzero core invariant highest polynomials in the first $i$ pair rows of type $(w_0^i)$ for $i=1,2$. Write
$$
 \rho_i-\rho_{i+1}=w_0 l_i+e_i,\quad 0\le e_i<w_0,\qquad
 \mu=(e_1+e_2,e_2,0),\quad \nu_i=\mu_1-\mu_{4-i}.
$$
Let $Z=\mathbb S_\nu X=\det_X^{\mu_1}\otimes(\mathbb S_\mu X)^*$. In the module tensored with $Z$ take
$$
 \begin{aligned}
 z&=\left\lfloor\frac{\rho_3}{10(C_3+1)d}\right\rfloor,&
 L&=(R_z L_0)\otimes Z,\\
 t&=3\rho_3+|\mu|-2m_0-z,& m&=2m_0+z+|\nu|.
 \end{aligned}
$$
The bidegree on $F,X$ is $(d\chi,m)$ with $d\chi=O(da)$ by (5), $m=o(a)$, and $t+m=3(\rho_3+\mu_1)$. The spread on $F$ is at most $D=D_0+dz$ by the weight bounds on the factors. Consequently
$$
             t\ge C_3(D+m)+P_3^{\rm int}(d)
$$
eventually by (6) and $C_3dz\le\rho_3/10$.

By field independence $\dim L\ge N\dim R_z$. Applying (F7) gives at least
$$
                   \frac{N\dim R_z}{(d\chi+1)^{d^2}(m+1)^9}        \tag{7}
$$
independent simultaneous special linear invariants in $R_t L$. By the duality defining $Z$ this gives the same lower bound on the number of independent highest vectors of type $(\rho_3+\mu_i)_i$ in the core invariants of $R_{t+z}L_0$. Indeed the special linear type is that of $\mu$ and the scalar degree fixes the determinant twist. Multiply by the two highest polynomials to powers $l_1,l_2$, an injective operation by torsion-freeness. This adds the remaining differences and yields $\rho$, using $t+z+w_0(l_1+2l_2)=p$ pairs in all.

The first three rows now have type $\gamma$. The later type and the $D$ equations give precisely $\tau$. The difference $R_b$ forces site count $b$, and (5) gives core degree $dc$. The equivariant lifting of the components preserves these types and all equations. Therefore (7) bounds $T$ below.

Finally $P_d\ge d^5$ eventually. Using just $d^5$ pair variables,
$$
        \dim R_z\ge\binom{z+d^5-1}{d^5-1}
                    \ge(z/d^5)^{d^5-1}\ge a^{(d^5-1)/2}
$$
since $z\asymp a/d$ and $d=O(\log a)$. The denominator of (7) is at most $a^{O(d^2)}$. Comparison with (4) gives $T\ge a^{d^3}S$ eventually. This excludes the proposed failures and proves both theorems. $\square$

## 5. Uniform gains on the whole region of Theorem 1

In fact there exist choices of $\eta_r,a_r$ in Theorem 1, $C_r'>0$ and $g_r$ such that **under the deficit and bottom bound in (1)** with $a\ge a_r$, $c$ even and $d\ge5$ one has
$$
\begin{aligned}
   b\le a^2 &\ \Longrightarrow\ T\ge C_r' a S,\\
   g_r\le g\le2\mathrm e^{280}\log b
                &\ \Longrightarrow\ T\ge a^{d^3}S,\\
   g>2\mathrm e^{280}\log b,\quad b\le a^2
                &\ \Longrightarrow\ T\ge \exp(ga/8)S.
\end{aligned}
$$

The last line uses the [large-gap bound](../uniform-pairs/Proof.md#2-reductions) with $E\le a$. For the middle line, take the same failure sequence as in Section 2 but initially without conditions on $H,a-h$ other than $E+\Delta=o(a)$. A subsequence with $a-h=o(a)$ is covered by [the odd-width gain](../wide-sites/Proof.md#1-results) at $c+1$, with the same $d$. Otherwise $a-h\ge\kappa a$ after passing to a subsequence. If $H=o(a)$ apply Theorem 2. If $H\ge\kappa' a$ after passing further, the margin in [the pair filtration argument](../pair-compression/Proof.md#3-the-available-degree) is a fixed positive fraction since $J-2h\ge2\kappa a-o(a)$. Its [growing-dimension estimate](../pair-compression/Proof.md#4-completing-the-core) gives a gain at least $a^{d^5/2-O_r(d^2)}$ by dividing the last displayed lower bound there by its source estimate (5). The counting and construction there use only $S>0$ and the stated margin. This proves the middle line.

For the finitely many smaller gaps, suppose that $S>0$, $E+\Delta=o(a)$ and $T/(aS)\to0$ for some fixed $d\ge5$. The same split now gives respectively the factor $1+\lfloor b/(16d^3)\rfloor$ at $c+1$, the [fixed-gap frame gain](../pair-frame/Proof.md#1-ordinary-comparisons) of order $a^5$, or the fixed-dimensional estimates (5),(8) of the pair filtration argument. In that last case the gain is at least a constant times $a^4$. Indeed at $d=5$ the target exponent is $10$ and the source loss is at most $6$. For $d\ge6$, writing $G_j=\binom{2j-3}{j-1}$, the difference is at least
$$
     G_d-d^2-G_{d-1}+1-(d-1)(d-2)/2\ge4 ,
$$
by $G_5=35$ and $G_j=(4-2/(j-1))G_{j-1}$. Each case is impossible. Taking the common minimum allowance and increasing the onset proves all three bounds.

## 6. An increasing gap with exact source one

Take $r=2$, $a=3m+4$ and any $g\ge1$ with $b=a+g$ even. Put $c=b$, $d=g+2$ and
$$
             \lambda=((c+3)^{2m+2},c^{m},(d-1)^2),\qquad m\ge1 .
$$
This partition has size $ab$, $E=H=0$, $\Delta=2d-2$ and $a-h=m+2$. At width $c+3$ its deficit in the first $a-2$ rows is $\zeta=(3^m)$. We have $2(d+1)=4+\Delta$, so the [exact formula at equality](../pair-frame/Proof.md#8-exact-formula-at-equality) gives
$$
 S=\dim\left(\mathbb S_{(m^3)}(\operatorname{Sym}^2\mathbb C^2)
                  \otimes\mathbb S_{((d-1)^2)}\mathbb C^2\right)^{\mathrm{SL}_2}
       =1.
$$
Both factors are determinant powers on the binary core. Choosing $g$ from $\lfloor\log a\rfloor,\lfloor\log a\rfloor+1$ to have the required parity gives $T\ge a^{d^3}$ for all sufficiently large $m$. The deficit at $c+1$ through row $a-2$ is $m$, and the tail beyond $c+3$ is empty. This is a nonzero source in the part treated by the growing frame construction.
