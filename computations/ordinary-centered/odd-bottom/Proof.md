# The lower odd width with a linear bottom

Research draft of 25 December 2026, developed with OpenAI Codex. The proposed proof and its project inputs await independent mathematical review and formal verification. All representations are over $\mathbb C$.

## 1. Statement

Fix $r\ge2$. Let $g=b-a>0$, $d=r+g\ge5$ and take
$$
                       c=b+r-2=a+d-2\quad\text{odd}.
$$
For $\lambda\vdash ab$ of length at most $a$, use zero padding and let $\delta$ be its last $r$ rows, $\Delta=|\delta|$. Put
$$
 E=\sum_{i\le a-r}(c-\lambda_i)_+,\quad
 J=\sum_{i\le a-r}(\lambda_i-c)_+,\quad
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Longer partitions have $S=0$.

**Theorem 1.** Some $\eta_r>0$ and $a_r$ depending only on $r$ give, for every $a\ge a_r$ and all indicated gaps,
$$
              \boxed{\quad E+(a-\Delta)_+\le\eta_r a
                         \quad\Longrightarrow\quad S\le T .\quad} \tag{1}
$$
Equivalently one can use $E+(J-a)_+$ as the cost, up to changing the allowance and onset. There is no condition on the split among the bottom rows. A further sufficient condition, again with some positive allowance, is
$$
             E+\sum_{i\le a-r}(\lambda_i-c-2)_+\le\eta_r a.         \tag{2}
$$
The last condition does not mention the bottom. The constants are nonexplicit.

At the [lower even width](../bottom-weights/Proof.md) one can omit $(a-\Delta)_+$ altogether. Here the odd parity makes the pairs exterior and the singles commuting. When the source is positive in the limiting regime of (1), nearly all sites are singles. We distribute the core weight of the bottom over several heights in their polynomial algebra. The [plane argument](Planes.md) supplies the necessary core differences for fixed dimensions, including those too large for the direct construction on fewer letters. The unrestricted ordinary conjecture remains open.

## 2. Reduction

Take failures with $a\to\infty$, $E=o(a)$ and $(a-\Delta)_+=o(a)$. This suffices by negating the uniform constants with allowances $1/j$ and onsets $j$. As in [the large-gap argument](../uniform-pairs/Proof.md#2-reductions) we may assume $g\le 2\mathrm e^{280}\log b$, using only $c\ge b$ and $E\le a$. Thus $b\sim a$, $d=O(\log a)$, and
$$
                        J+\Delta=2a+r(d-2)+E .                    \tag{3}
$$
This proves the equivalence of the sequence conditions using $J$ or $\Delta$. The bound on the cost involving $J$ implies the same bound on the cost involving $\Delta$ directly since $(a-\Delta)_+\le(J-a)_+$. Pass to fixed $d$ or $d\to\infty$.

We can take $\delta_1\le(1-\kappa)a$ for some fixed $\kappa>0$. Indeed if $\delta_1/a$ has limit at least one on a subsequence, the [higher-width comparison](../rotation-sites/Proof.md#1-a-one-sided-bound-for-every-gap) with parameter $r-1$ applies when $r\ge3$. For $r=2$ the full deficit from $(b^a)$ is then at most $b+o(a)$ and [the uniform increment](../directional-lift/Directions.md#1-a-common-bound-at-both-parities) applies. By [the disjoint transfer result](../disjoint-transfer/Surplus.md), Theorem 2, we can also take $\delta_r=\lambda_a<13g$.

Write $\alpha,\beta$ for the positive excesses and deficits in the counted rows, in decreasing order. Set $\tau=\alpha'$. Use [the transposed site model at odd width](../linear-sites/Proof.md#2-the-transposed-model), with site difference $t-2$ in core dimension $t=r,d$ at $a,b$ sites. The shift by $c$ gives this difference in the two models and the original length condition is $t+\ell(\alpha)+\ell(\beta)\le a+t-r$. We have $\delta_1<c$ eventually. The generator with $i$ row letters and $j$ deficit letters has space
$$
   \operatorname{Sym}^{t-2+i-j}F_t\otimes
         \bigwedge^i Y\otimes \operatorname{Sym}^j W,
           \qquad F_t=\mathbb C^t,\qquad\text{parity }i+1\bmod2 .    \tag{4}
$$
Use nonnegative degrees. Impose replacements from $W$ to the core and odd contractions of core and deficit letters against $Y$. Take highest types $\tau,\beta$ on $Y,W$ of dimensions their lengths, tensor with $\mathbb S_\delta F_t$ and take core special linear invariants. These dimensions give $S,T$.

Put
$$
 A_t=\binom{2t-3}{t-1},\qquad D_t=\binom{2t-2}{t-1},\qquad
 B_t=\binom{2t-1}t.
$$
These are the core dimensions on pure ($j=0$) empty, single and pair sites. Pure empty sites are exterior. In source dimension at most $A_r+E$ sites have $i=0$. Thus $J\ge a-A_r-E$ at positive $S$, and
$$
              J=a+o(a),\qquad \Delta=a+o(a),\qquad
             \sum_{i\ge2}(i-1)n_i=J-a+n_0=o(a)                    \tag{5}
$$
for the counts $n_i$ by row degree. These conclusions also hold if instead of the bottom condition we start with the cost in (2) being $o(a)$. In that case all but $o(a)$ sites have $j=0$ and use just the first two row letters, since the total number of later letters is the tail in (2). Such sites have $i\le2$ and there are at most $A_r+B_r$ of degrees zero and two, both exterior. The remaining $o(a)$ sites use at most two initial letters each and $o(a)$ later letters in total, giving (5). This justifies the additional criterion.

## 3. Free coefficients

By (5) all but $o(a)$ of the row degree is on pure singles. By Cauchy on those sites and Pieri on the remaining letters, $\sum_{i>D_r}\tau_i=o(a)$. Pass to a subsequence with normalized first $D_r$ entries converging. Their limits sum to one. Write $k$ for the last index with positive limit. If $k=1$ then the deficit through row $a-r$ at $c+1$ is $E+a-r-\tau_1=o(a)$ and [the higher-width comparison](../rotation-sites/Proof.md#1-a-one-sided-bound-for-every-gap) applies. Now
$$
    2\le k\le D_r,\quad
    Y=U\oplus V,\quad\dim U=k,\quad
    \gamma=(\tau_1,\ldots,\tau_k),\quad \sigma=(\tau_{k+1},\ldots),
    \quad \gamma_k\asymp a,\quad H=|\sigma|=o(a).
$$

Set aside the pure empty sites and the pure singles on $U$. Give a product defect equal to its total $Y$ degree minus its site count. Let $N$ be the maximum free residual dimension on the source at fixed residual count $n\le a$ and defect $J-a+p_0$ for some $0\le p_0\le A_r$. Keep highest types $\sigma,\beta$ on $V,W$, omitting all other conditions and the auxiliary. Then
$$
             S\le C_r a^{k(D_r-1)+1+r(r-1)/2}N.                  \tag{6}
$$
Indeed the omitted auxiliary costs at most order $a^{r(r-1)/2}$ by Weyl dimension. Empty choices are bounded, there are at most $a+1$ counts, and a residual $U$ weight specifies the remaining single degree in each of the $k$ rows. Each row gives at most order $a^{D_r-1}$ monomials. For every chosen count the residual sites and all core and alphabet degrees sum to
$$
              O_r(1+E+H+|J-a|)=o(a)
$$
since low residual degrees use later or deficit letters and the higher ones are controlled by defect. Fix a maximizing count and $p_0$.

## 4. Preparing the bottom

Write $F=F_d$, $s=d-1$, and use the polynomial algebra of the pure singles on $U$,
$$
                      R=\operatorname{Sym}(\operatorname{Sym}^s F\otimes U).
$$
For each height $1\le h\le k$ and each $1\le t\le r-1$ we need a core highest weight $(A^{d-t},B^t)$ using a highest rectangle of height $h$ and width $w$ on the first $h$ rows of $U$. Write $l_{ht}=A-B>0$, $w_{ht}=w$. We have choices such that
$$
 \frac{h w_{ht}}{l_{ht}}\le t,\qquad
 \frac{h w_{ht}}{l_{ht}}\le t-\epsilon\quad(t\ge2)                 \tag{7}
$$
for some $\epsilon>0$ uniform along our sequence. Their degrees and differences are bounded by a fixed polynomial in $d$ along this sequence. At fixed $d$ this is [the rectangular plane result](Planes.md#1-the-assertion) since $h\le D_r\le D_{d-1}$ and $t\le d-2$. At growing $d$ use a rectangular invariant on $h$ forms of degree $s$ on $d-t$ letters from [the interpolation lemma](Interpolation.md#2-growing-dimensions). Here $B=0$, $A=shw/(d-t)$, giving ratio $(d-t)/s\le1$. Using just the first $d-t$ letters makes these core highest vectors in the larger alphabet as required.

Set $\gamma_{k+1}=0$ for the differences within this block, $m_h=\gamma_h-\gamma_{h+1}$ and $\pi_h=h m_h/|\gamma|$. For $z_t=\delta_t-\delta_{t+1}$ with $t<r$ use
$$
                 b_{ht}=\left\lfloor\pi_h z_t/l_{ht}\right\rfloor
$$
copies of each choice. Multiplying the highest vectors is nonzero by the polynomial domain property. The product has row label $\rho$ with successive differences $\sum_t w_{ht} b_{ht}$. Its core label is the complement of a partition $\delta^0$ in a $d$-row rectangle, with bottom differences $\sum_h l_{ht}b_{ht}$ at $t<r$ and zero thereafter. Thus there is a nonzero core special linear invariant of that row label using these singles and $\mathbb S_{\delta^0} F$. The remainder $\xi=\delta-\delta^0$ has size bounded by a fixed polynomial in $d$ by the rounding errors and $\delta_r<13g$.

We must leave enough of **every** row difference. By (5) and $\delta_1\le(1-\kappa)a$ we have $\sum_{t=2}^{r-1}z_t\ge c_0 a$ eventually for some $c_0>0$, since $\sum_{t\ge2}(t-1)z_t=\Delta-\delta_1$ with $z_r=\delta_r=o(a)$. If $r=2$ this already contradicts the reductions. By (7),
$$
    h\sum_t w_{ht} b_{ht}
       \le\pi_h(\Delta-\epsilon c_0 a)\le (1-c_1) h m_h
$$
for some $c_1>0$, as $|\gamma|=a+o(a)$. Consequently $\chi=\gamma-\rho$ is a partition with $\chi_k\asymp a$. Also
$$
                         d\mid s|\rho|+|\delta^0| .                 \tag{8}
$$
The product with this invariant in the leading module used below is injective. Indeed realize auxiliary tensors by Cartan multiplication in a matrix polynomial ring as in [the bottom argument](../all-pairs/Bottom.md#2-carrying-a-subpartition-on-the-empty-sites). The multiplier belongs to the domain of the single variables and auxiliary entries, and the ambient algebra is free in the remaining monomial basis over that domain. Multiplication restores the full auxiliary. It suffices to construct the smaller row label $\chi$ and auxiliary $\xi$.

## 5. Fixed dimension

Apply [fixed normalization on linear sites](../linear-sites/Slice.md#1-variables-and-the-normalization-lemma) in (4), with the following degree changes. The pure singles are degree $d-1$ forms. Take a frame $u^0$ on the plane in [Section 1 of the interpolation argument](Interpolation.md#1-fixed-dimension). Set the pure empty sites to zero and later insert their full exterior product $\Theta$ of size $A_d$. In the quotient the pure singles are killed by all site operators. The row substitutions and translations use exactly the table of that lemma with the copy count
$$
                   \binom{k}{i-v}\dim\operatorname{Sym}^{d-2+i-j}F
$$
when $v$ row letters are later letters. Indeed the translations on pure pairs multiply the forms by linear forms, on marked singles they use directional derivatives, and on marked pairs they use the row entries themselves. The two required ranks are built into $u^0$. Each family consumes the same number of pivot coordinates as in that table. In the [ordered substitutions](../linear-sites/Slice.md#3-solving-the-equations) the commutators, cost per letter, parity and changes of defect are unchanged by the common shift of core degree.

The inequalities allowing the source copy and the additional pure pairs on $U$ are
$$
 \begin{aligned}
 D_d-D_r&\ge k,& k(A_d-A_r)&\ge d,\\
 \binom k2(B_d-B_r)&\ge kd+A_d-g,& k(B_d-B_r)&\ge d,\\
 \binom k2(D_d-D_r)&\ge k,& k(D_d-D_r)&\ge1 .
 \end{aligned}
$$
Indeed $D_d=2A_d$, $D_d\ge3D_{d-1}$, $B_d=(2-1/d)D_d$, and $d\ge5$. For the pure pairs use $B_d-B_r\ge D_d$ and $A_d\ge2d$, first at $k=2$ and then increasing $k$. At the other types multiply the core monomials inside sites by a fixed monomial of degree $g$. Use $A_d-g-p_0\ge0$ additional unused pure pair coordinates as an exterior product. Nonnegativity follows from $A_d-A_r\ge g$. These extra factors are disjoint from the source copy. Their defect together with $\Theta$ is $-g-p_0$, leaving total defect $J-b$.

Normalize and clear the denominators as in [the degree argument](../linear-sites/Slice.md#4-cost-and-homogeneity). The cost is $o(a)$ because all residual site and alphabet degrees are $o(a)$ and $d$ is fixed. Tensor with one nonzero auxiliary vector of type $\xi$. The resulting $N$ solutions are independent upon evaluating the pure singles on $U$ at $u^0$. They have a common character $\det_U^l$ with $l=o(a)$, defect $J-b$, and highest types $\sigma,\beta$ on $V,W$. They satisfy the additions from $U$ to $V$ in the sense that replacing a later letter by an initial one kills them. Multipliers in $R$ are applied before restoring $\Theta$, or equivalently on its multiples, and preserve these equations.

Use core invariant highest polynomials at heights $h<k$ of common width $w$ divisible by $d$ as in the interpolation argument. Write
$$
          \chi_h-\chi_{h+1}=w l_h+e_h,\qquad 0\le e_h<w.
$$
First multiply by initial minors to powers $e_h$ chosen nonzero at $u^0$. The vectors now have common core degree $e=o(a)$. In fact at $U$ degree $m$ before restoring $\rho$, the count is $b+m+H-J$ by defect and the core degree is
$$
           e(m)=(d-2)(b+m+H-J)+m+H-E+|\xi|.
$$
Hence for any such $m$
$$
                   e(m)+s(|\chi|-m)=dc-s|\rho|-|\delta^0|
                                            \equiv0\bmod d         \tag{9}
$$
by (8).

Take $y$ the largest multiple of $d$ at most $\chi_k/2$. Use (I1) in rectangular width $\chi_k-l-y$ to project to core invariants while preserving the evaluations. This width is of order $a$ and the congruence follows from (9) since the remaining degrees $ky$ and $\sum_{h<k}h w l_h$ are divisible by $d$. Explicitly, in the core span prescribe each input vector as the value of an invariant tensor and multiply its coefficients into the module. The evaluations give independence over the fraction field of $R$. Multiply by the nonzero highest invariants to powers $l_h$ and fill the remaining rectangle of width $y$ by independent invariants using (I2). This produces label $\chi$. Restore $\rho$ and $\delta^0$ by Section 4. The resulting highest types on the two row blocks combine to $\tau$ by the later-to-initial equations, and defect forces count $b$. Thus
$$
                   T\ge c_2 a^{k(D_d-k)-(d^2-1)} N .
$$
The exponent exceeds the loss in (6), since $k(D_d-k-D_r+1)\ge 2(D_{d-1}+1)>d^2+(d-1)(d-2)/2$ at $d\ge5$. This excludes fixed-dimensional failures.

## 6. Growing dimension

Use the [growing lift for linear variables](../wide-sites/Lift.md) on the residual space with auxiliary omitted, adjoining one nonzero vector of $\mathbb S_\xi F$ at the end. We specify the changes to ensure its uniformity at the present degree.

* In dimension $d$ the site difference is $d-2=s-1$. The reserved quadratics in [Section 3 of that lift](../wide-sites/Lift.md#3-reserving-exterior-factors) are now $[z_h^s z_l\,;\,y_i\wedge y_j]$, still $Q=\binom k2 d^2$ in number. Reserve $Q-kd+g+p_0$ empty variables of degree $s-1$ including all pure powers, possible even on monomials of support at most two for large $d$. The full product of $kd$ initial contractions completes the same defect change $-g-p_0$. In the leading component at exactly the stated number of empty variables the singles on $U$ act by multiplication. Each contraction hitting a single introduces a further empty variable.
* For the [later directions](../wide-sites/Lift.md#4-later-letters-and-row-replacements) use the powers $s+1,s,s-1$ and derivative coefficients $s+1,s$ in (L3) in place of $d+1,d,d-1$ and $d+1,d$. The $d$-dimensional rank test per initial row uses the $d$ basis directions, with diagonal factor $1+s{\bf1}_{h=l}$ in the quadratic derivative matrix. The entries on pure powers of the linear variables are still the rows $(1,h/d,\ldots,(h/d)^{k-1})$. The deficit contraction pivots use $z_l^s w$ and their replacements lie among the reserved quadratics. For the paired alternating blocks imposing deficit replacements use $s$ columns of $d$ positions per block. There are still enough local columns after $\lceil\log_2 d\rceil$ exchanges and $\lfloor d/32\rfloor$ markings. The determinant count changes from one per site to $s$ per block, affecting only a determinant twist.
* The source embedding adds $g$ letters per residual site as before. In [the output coefficient](../wide-sites/Lift.md#7-a-scalar-on-the-output) replace $u_1(z_h^{d-1}x_h)$ by $u_1(z_h^{s-1}x_h)$. The ten-block test, including the mixed-support deletions, is unchanged. In (L9)–(L11) the column degrees become $(s-1)L+b_h+s e_h$ and the off-diagonal counts from the clearings are $s j_h$. The determinant inverses still have polynomial bounds by the same Vandermonde matrices. With $L=K(\lceil M/d\rceil+d^K)$ for sufficiently large fixed $K$, where $M=O_r(1+E+H+|J-a|)$ bounds the old inputs, the two terms of the norm estimate are bounded by $d^{-4}$ and $d^{O_k(1)}4^{-s/2}$ per positive unit, increasing $K$ if necessary. In particular the total off-diagonal norm is $o(1)$. The [Casimir projection](../wide-sites/Lift.md#9-projection-with-controlled-output) costs $O_{r,k}(M+d^{K+4})$ spread and retains the common nonzero coefficient.

Thus the leading module is torsion-free over $R$ with equivariant lifts to solutions. There is a core and $U$ subrepresentation $L_0$ of $U$ degree $m_0=o(a)$ and core spread $D_0=o(a)$ containing $N$ vectors independent over the field of $R$. Adjoining $\xi$ costs only a polynomial in $d$ in spread. The defect and (9) hold throughout. The number of first rows $k$ is fixed on the chosen sequence.

Apply [growing interpolation](Interpolation.md#2-growing-dimensions) with $f=d$, $s=d-1$. As before take a common polynomially bounded width $w$ divisible by $d$ for the invariants of heights $1\le h<k$ and write $\chi_h-\chi_{h+1}=wl_h+e_h$ with $0\le e_h<w$. Set
$$
 \mu_i=\sum_{h=i}^{k-1} e_h,\qquad
 \nu_i=\mu_1-\mu_{k+1-i},\qquad Z=\mathbb S_\nu U .
$$
Use the module tensored with $Z$, taking
$$
 z=\left\lfloor\frac{\chi_k}{10(C_k+1)d}\right\rfloor,\quad
 L=(R_z L_0)\otimes Z,\qquad t=k\chi_k+|\mu|-m_0-z.
$$
We have $\dim L\ge N\dim R_z$, core degree $e=e(m_0+z)=O(da)$, spread at most $D_0+sz$, and $U$ degree $m=m_0+z+|\nu|=o(a)$. The congruences in (I3) follow from (9), $d\mid w$, and $t+m=k(\chi_k+\mu_1)$. The cost bound holds since $C_k sz\le\chi_k/10$ and every other cost is $o(a)$. Estimate (I4) therefore supplies at least
$$
                    \frac{N\dim R_z}{(e+1)^{d^2}(m+1)^{k^2}}
$$
simultaneous special linear invariants. By $Z=\det_U^{\mu_1}\otimes(\mathbb S_\mu U)^*$ these give as many independent highest vectors of type $(\chi_k+\mu_i)_i$ in the core invariants before tensoring by $Z$. Fill the remaining differences using the invariant polynomials to powers $l_h$ and restore the bottom as in Section 4. All products are in the leading space and lift equivariantly in final degree, giving actual solutions of the required types on $b$ sites.

Since $D_d\ge d^5$ eventually, $z\asymp a/d$ and $d=O(\log a)$, just $d^5$ variables give $\dim R_z\ge (z/d^5)^{d^5-1}\ge a^{(d^5-1)/2}$ eventually. The total loss from the denominator and (6) is at most $a^{O_r(d^2)}$. This excludes the remaining failures and proves Theorem 1. $\square$

## 7. A positive adjacent family

Take an even integer $q\ge8$ and set
$$
 \begin{gathered}
 r=4,\quad a=6q-22,\quad b=a+1,\quad c=a+3,\quad
             z=3q,\quad h=3q-16,\\
                 \lambda=((c+2)^h,c^{a-4-h},z,z,0,0).
 \end{gathered}
$$
Then $|\lambda|=ab$, $c$ is odd, $E=0$, $\Delta=a+22$, $\tau=(h,h)$, and the deficit through row $a-4$ at $c+1$ is $3q-10$.

In source dimension four take the full wedge of the ten empty quadratic entries. It has core weight $(5^4)$. The remaining $2h=a-10$ sites will be pure singles on two rows of quaternary cubics. The odd contractions vanish on such products with the top wedge since they would introduce another empty entry. There are no deficit letters.

On the first two core coordinates the alternating determinant pairing of binary cubics supplies a nonzero highest polynomial with row weight $(1,1)$ and core weight $(3,3,0,0)$. Indeed expand the cube of the determinant on two vector slots. Raise this polynomial to power $q$. We also use a nonzero polynomial of row weight $(4,4)$ on quaternary cubics with core weight $(6^4)$. For reproducibility let
$$
        H_j(x)=[t^j]\prod_{|\alpha|=3,\ \alpha\in\mathbb N^4}
                                    (1-t x^\alpha)^{-1}.
$$
The multiplicity of this second polynomial is
$$
 \sum_{\pi\in S_4}\operatorname{sgn}(\pi)
     [x^{(6-i+\pi(i))_{i=1}^4}]\,(H_4^2-H_3H_5)=2
$$
by Jacobi–Trudi and Weyl extraction. The [exact calculation](family.py) expands one factor at a time through degree five. For a direct check, grouping by decreasing rearrangement of the exponent in ascending lexicographic order gives the signed summands
$$
 \begin{aligned}
 &55511,-151077,45720,81242,-28155,84392,-75048,-68112,\\
 &51998,25426,-21820,-33050,58762,-22443,-23742,20398.
 \end{aligned}
$$

Raise this second polynomial to power $(q-8)/2$. Their product is nonzero in the commuting single variables and has row width $q+2(q-8)=h$. Including the empty wedge the core weight is
$$
                  (c,c,c-z,c-z)
$$
since $5+3q+3(q-8)=c$. This pairs with the bottom auxiliary of type $(z,z)$ to give $S>0$. Hence both multiplicities are positive for all sufficiently large even $q$ by (1).
