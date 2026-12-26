# An interval of excesses at the lower odd width

Research draft of 25 December 2026, developed with OpenAI Codex. The argument and its project inputs await independent mathematical review and formal verification. Work over $\mathbb C$.

## 1. Statement

Fix integers $r\ge2$, $K\ge3$. Let
$$
 g=b-a>0,\quad d=r+g\ge5,\quad c=b+r-2=a+d-2\quad\text{odd},
 \qquad D_t=\binom{2t-2}{t-1}.
$$
Use gaps satisfying $K\le D_{d-1}$. For $\lambda\vdash ab$ of length at most $a$ pad with zeros and put
$$
 E=\sum_{i\le a-r}(c-\lambda_i)_+,\qquad
 H_K=\sum_{i\le a-r}(\lambda_i-c-K)_+,\qquad
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$

**Theorem 1.** For some $\eta_{r,K}>0$ and $a_{r,K}$ and all indicated gaps,
$$
           \boxed{\qquad a\ge a_{r,K},\quad E+H_K\le\eta_{r,K}a
                        \quad\Longrightarrow\quad S\le T .\qquad}    \tag{1}
$$
Longer partitions have $S=0$. The constants are nonexplicit. In particular one may take $K=20$ at every $d\ge5$, or any fixed $K$ along growing gaps. No uniformity in $K$ is asserted.

The [three-column comparison](../odd-triples/Proof.md) uses commuting triple sites on three long rows. With many long rows there are also higher commuting sites. We reserve a small positive share of the degree for polynomials on all those sites, and use a mixture of single and triple sites for the rest of the row label. At equality in the first two rows a different construction is needed. Most triples must contain both of those rows. Such triples provide a second matrix of forms with its own row conditions.

The [even-width result](../bottom-weights/Proof.md) has no upper condition on the lengths. The analogous unrestricted odd-width result and the full ordinary conjecture remain open in this work.

## 2. A constraint on the first two rows

Take a sequence of failures with $a\to\infty$ and $E+H_K=o(a)$, as would exist by negating (1) with allowances $1/j$ and onsets $j$. Use the [odd-width reductions](../odd-triples/Proof.md#2-the-two-possible-ranks) up to the site model. For clarity, let $\delta$ be the bottom $r$ rows, $\Delta=|\delta|$, and let $\alpha,\beta$ be the positive excesses and deficits in the other rows, sorted decreasingly. Put $\tau=\alpha'$, $J=|\alpha|$. We may take
$$
 \begin{gathered}
 b\sim a,\quad d=O(\log a),\quad
 J+\Delta=2a+r(d-2)+E,\qquad
 \Delta,\tau_1\le (1-\kappa)a,\qquad\delta_r<13g
 \end{gathered}
$$
for some $\kappa>0$. These reductions use small $E$ alone, including the [previous large-bottom theorem](../odd-bottom/Proof.md#1-statement) when $\Delta$ approaches or exceeds $a$. Pass to fixed $d$ or $d\to\infty$. Pass also to limits of $\tau_i/a$ for $i\le K$. Let $k$ count the positive ones. We have $k\ge4$ by the [three-column theorem](../odd-triples/Proof.md#1-statement), since otherwise $H_3=o(a)$. Write
$$
 \gamma=(\tau_1,\ldots,\tau_k),\quad
 \sigma=(\tau_{k+1},\ldots),\quad H=|\sigma|=o(a),\qquad
 m_*=(J-a)/2 .
$$
Then $\gamma_k\asymp a$, $m_*\asymp a$ and $m_*\le a/2+o(a)$.

Recall the [transposed site model](../odd-triples/Proof.md#2-the-two-possible-ranks). In core dimension $t=r,d$ take respectively $a,b$ sites in the free supercommutative algebra on
$$
     \operatorname{Sym}^{t-2+i-j} F_t
       \otimes\operatorname{Sym}^j W\otimes\bigwedge^i Y,
       \qquad F_t=\mathbb C^t,\qquad\text{parity }i+1\bmod 2 .       \tag{2}
$$
Use nonnegative degrees. The row and deficit alphabets $Y,W$ have dimensions $\ell(\tau),\ell(\beta)$ with required highest types $\tau,\beta$. The operators are the replacements $A:W\to F_t$, the odd core and deficit contractions $B,C$ with row letters, and the additions $D$ replacing later row letters by earlier blocks when we split $Y$. Impose their joint kernel, the highest conditions internal to each block and $W$, and core special linear invariance including an auxiliary $\mathbb S_\delta F_t$. The dimensions are $S,T$. A site has defect $i-1$. Pure means $j=0$, and an initial site uses only the first $k$ row letters. Write $V$ for the remaining row alphabet. Put
$$
      P_{ti}=\binom{2t-3+i}{t-1},\quad
      A_t=P_{t0},\quad P_{t1}=D_t,\quad B_t=P_{t2},\quad C_t=P_{t3}.
$$

Only $O_{r,K}(1)+E+H$ source sites can fail to be pure initial of **odd** row degree. Indeed the even degrees there are exterior and have bounded total dimension. The total row and core degrees of the exceptions are $O_{r,K}(1+E+H)$ since each has at most $k$ initial letters. A pure initial site of odd degree contains at most $(i+1)/2$ letters from the first two rows. Equality holds only for a single there or a triple containing both. Summing on a source weight monomial gives
$$
                        \tau_1+\tau_2\le a+m_*+o(a).              \tag{3}
$$
Passing to a further subsequence, there are two cases.
* In the **interior**, $\tau_1+\tau_2\le a+m_*-\kappa'a$ for some $\kappa'>0$.
* On the **boundary**, $\tau_1+\tau_2=a+m_*+o(a)$. In this case all but $o(a)$ sites must realize equality in the single-site bound. The [boundary argument](Boundary.md) excludes these failures.

In the rest of this proof we treat the interior.

## 3. Two kinds of rectangular weights

Use $F=F_d$, $s=d-1$ and $U$ the first $k$ rows. The polynomial ring of pure initial sites of odd degrees is
$$
 \mathcal P=\bigotimes_{1\le i\le k,\ i\ {\rm odd}}
       \operatorname{Sym}\left(\operatorname{Sym}^{d-2+i}F
                                  \otimes\bigwedge^i U\right).
$$
Denote its single-site polynomial ring by $R$, its triple-site polynomial ring by $T_3$. All multipliers below are nonzero, so their products are nonzero.

**Singles.** At any height $h\le k$ one has core invariant row rectangles of some positive width in $R$. Also, for $1\le t<r$ one can use row rectangles of width $w_{ht}$ with core highest label $(A^{d-t},B^t)$, difference $l_{ht}=A-B>0$ satisfying
$$
                            h w_{ht}\le t l_{ht}.                   \tag{4}
$$
Use [balanced planes](../odd-bottom/Planes.md#1-the-assertion) for fixed $d$ since $k\le D_{d-1}$, and [interpolation](../odd-bottom/Interpolation.md#2-growing-dimensions) in $d$ or $d-t$ letters at growing $d$. All widths and differences are polynomially bounded in $d$ along the chosen sequence. We will use only boundedly many heights.

**Triples.** Let $\mathcal C$ consist of the decreasing real vectors $v$ of length $k$ with $1\ge v_1\ge\cdots\ge v_k\ge0$ and sum three. Each vertex has $j$ initial ones, then $l$ equal parts $(3-j)/l$, then zeros, with $0\le j\le2$ and $3-j\le l\le k-j$. Indeed two distinct values strictly between zero and one would admit a perturbation preserving order and sum in both directions. The all-integral vertex uses $j=0,l=3$.

For each vertex $v$ there is a core invariant highest polynomial in $T_3$ of some degree $n_v>0$ and row weight $n_v v$, with $n_v$ bounded by a polynomial in $d$. At the integral vertex use one form on the first triple as in [the triple invariant](../odd-triples/Proof.md#4-the-degrees-to-be-filled). Otherwise put $p=3-j<l$. Use just the triple coordinates with all the first $j$ letters and $p$ of the next $l$. The latter exterior space $\bigwedge^p\mathbb C^l$ has a balanced $l$-plane. Take the $l$ consecutive cyclic intervals of length $p$ as distinct basis monomials. Their compressed trace on a diagonal operator counts each letter $p$ times, and a single off-diagonal replacement has trace zero. By the [balanced-plane criterion](../odd-bottom/Planes.md#1-the-assertion), $\mathbb S_{(w^l)}(\bigwedge^p\mathbb C^l)$ has a special linear invariant for some $w>0$ depending only on $l,p$. Its weight is $((pw)^l)$.

In $\mathbb S_{(w^l)}(\operatorname{Sym}^{d+1}F)$ one can likewise arrange an invariant after taking a common multiple of the two widths. This uses [balanced symmetric planes](../odd-bottom/Planes.md#2-balanced-planes-in-symmetric-powers) at fixed $d$ since $l\le k\le D_{d-1}<C_d$, and [growing interpolation](../odd-bottom/Interpolation.md#2-growing-dimensions) with form degree $d+1$ otherwise. Taking powers preserves nonvanishing of rectangular invariants in the matrix polynomial realization. Cauchy now supplies the required polynomial of degree $n_v=lw$. Each of the first $j$ letters has weight $n_v$, and raising any of the next $l$ to one of the first $j$ gives a repeated exterior letter. Thus the polynomial is highest in the entire initial alphabet.

It follows that a decreasing real vector $t$ of sum $3M$ with $0\le t_i\le M$ and $M>0$ can be rounded to a realizable row label $t^0$ of triple degree $M_0$ so that
$$
       0\le M-M_0\le\sum_v n_v,\qquad
       0\le t^0_i-t^0_{i+1}\le t_i-t_{i+1}\quad(1\le i\le k),       \tag{5}
$$
with last differences to zero. Indeed write $t/M=\sum_v c_v v$ as a convex combination and take $\lfloor M c_v/n_v\rfloor$ copies of each polynomial. Each omitted fraction has a decreasing nonnegative weight.

## 4. Residual products and the leading module

In the source set aside **all** pure initial sites. For a residual count $n$ and defect $\phi$ in the source weight space, keep just the $V,W$ highest types $\sigma,\beta$ on the remaining products at these counts and omit all other conditions and the auxiliary. Take $N$ the maximum dimension and fix a maximizing choice. The site count and all degrees in this residual space are $O_{r,K}(1+E+H)=o(a)$, since each site uses at least one $V$ or $W$ letter. The pure initial exterior factors give only boundedly many monomials. Counting the other pure variables separately, with $j_r=r(r-1)/2$, gives
$$
              S\le C N a^{2+j_r+\sum_{i\ {\rm odd}} P_{ri}\binom ki},
                                                                    \tag{6}
$$
where sums over odd degrees run from one through $k$. We used $O(a^2)$ choices for $n,\phi$, the Weyl dimension of the auxiliary, and at most $a+1$ powers of each commuting variable.

We use [the leading module construction](Module.md#1-the-module-for-the-interior). It supplies the following data without the auxiliary.
* There is a torsion-free equivariant $\mathcal P$-module of leading components of solutions, with $V,W$ types $\sigma,\beta$ and all $A,B,C,D$ equations. Here $D$ means $V\to U$. Multiplication has the actual site and row degrees. At each fixed degree the components lift equivariantly to solutions.
* In defect $f$ with $f-\phi$ polynomially bounded in $d$, one can prescribe either parity of $f$. Choose $f\equiv J-b\bmod 2$. There is a subrepresentation $L_0$ in this defect, polynomial of $U$ degree $x_0=o(a)$ and of core spread $o(a)$, containing $N$ vectors independent over the field of $\mathcal P$. Spread is the largest part minus the smallest part.

The deficit in defect is $2m_0=J-b-f$ with $m_0=m_*+o(a)$. Write $e(x)$ for the core degree after adding multipliers, in final defect $J-b$, at $U$ degree $x$ without the auxiliary. Since the site count is $b+x+H-J$, we have
$$
      e(x)=(d-2)(b+x+H-J)+x+H-E,\qquad
              e(x)+s(|\gamma|-x)+\Delta=dc.                        \tag{7}
$$

## 5. Dividing the row weight

Let $\epsilon>0$ be sufficiently small and fixed, to be chosen after the positive margins along the sequence. Put $n_i=\lfloor\epsilon a/d\rfloor$ for every odd $i\ge3$ and
$$
                        M=m_0-\sum_{i\ge3,\ i\ {\rm odd}}
                                             \frac{i-1}{2} n_i.
$$
Then $M=m_*+O_K(\epsilon a)+o(a)>0$. We want to supply $M$ additional triples up to rounding while retaining a linear last part in the singles. Choose a sufficiently small constant $\omega>0$ depending only on the limiting margins and put $q_i=\gamma_i-\omega a$. We claim
$$
                             \sum_i\min(q_i,M)\ge 3M .             \tag{8}
$$
In fact $q_k$ remains bounded below by a positive multiple of $a$. If three entries reach $M$ the result follows. Otherwise let $j=0,1,2$ count those reaching $M$. It suffices that $\sum_{i>j}q_i\ge(3-j)M$. Before subtracting $\omega a$ and with $m_*$ in place of $M$, the margins for these three inequalities are respectively
$$
         a-m_*-H,\qquad a-\tau_1-H,\qquad
                          a+m_*-\tau_1-\tau_2-H .
$$
All are linear by the interior assumption. Choose $\omega$ first, then restrict $\epsilon$ to a sufficiently small interval. This proves (8) uniformly there for large $a$.

By continuity take $0\le z\le M$ with $\sum_i\min(q_i,z)=3M$. Put $t_i=\min(q_i,z)$. Then $\gamma-t$ is decreasing with last part at least $\omega a$. Use (5) with $M,t$, obtaining $M_0,t^0$. Increase $n_3$ by $M-M_0$, an integer of polynomial size in $d$. Now the free degrees $n_i$ and the prescribed triple multiplier of degree $M_0$ give **exactly** the required additional defect $2m_0$.

The partition $\lambda^s=\gamma-t^0$ has last part at least $\omega a$ and
$$
        |\lambda^s|=J-H-3M_0\ \ge\ a-m_*+o(a),\qquad
                            |\lambda^s|-\Delta\ge m_*+o(a).
$$
Use the [proportional distribution](../odd-triples/Proof.md#3-the-source-cost-and-the-bottom-rows) with this partition, using (4) at all heights $h\le k$. Explicitly distribute each bottom difference $z_j=\delta_j-\delta_{j+1}$, $j<r$, in proportions $h(\lambda^s_h-\lambda^s_{h+1})/|\lambda^s|$ with last difference to zero. Round down to multiples of $l_{hj}$ separately. The resulting single-site row label $\rho$ uses at most the fraction $\Delta/|\lambda^s|$ of every difference and pairs with a subpartition $\delta^0$ of the bottom. Thus
$$
            \chi=\lambda^s-\rho\text{ is a partition},\quad
            \chi_k\ge c_0 a,\quad \xi=\delta-\delta^0
                \text{ is a partition of size polynomial in }d.     \tag{9}
$$
The size bound uses $\delta_r<13g$. Here $c_0>0$ can be chosen independently of sufficiently small $\epsilon$. The multiplier paired with $\delta^0$ is core invariant. Multiplying by it after using auxiliary $\xi$ is injective by the [matrix realization of Cartan multiplication](../all-pairs/Bottom.md#2-carrying-a-subpartition-on-the-empty-sites), since the leading components lie inside an ambient free monomial space over the pure polynomial variables.

## 6. Filling the exact label

For the singles choose a common positive core invariant width $w$ at heights $h<k$, polynomially bounded in $d$ by Section 3. Write
$$
 \chi_h-\chi_{h+1}=w b_h+e_h,\quad 0\le e_h<w,\quad
 \mu_i=\sum_{h=i}^{k-1}e_h,\qquad \nu_i=\mu_1-\mu_{k+1-i}.
$$
Use $n_1=\lfloor\epsilon a/d\rfloor$. Let $P_{\bf n}$ be the multihomogeneous piece of $\mathcal P$ of degrees $n_i$ and set
$$
 L_1=(P_{\bf n}L_0)\otimes\mathbb S_\xi F\otimes\mathbb S_\nu U,
 \qquad x=x_0+\sum_{i\ {\rm odd}} i n_i,\qquad
                   t'=k\chi_k+|\mu|-x ,
$$
where $\mathbb S_\xi F$ is the remaining auxiliary. Then
$$
      \dim L_1\ge N\dim P_{\bf n},\qquad
      \dim P_{\bf n}=\prod_{i\ {\rm odd}}
                   \binom{n_i+P_{di}\binom ki-1}{P_{di}\binom ki-1}.
$$
The core spread and the $U$ degree $u=x+|\nu|$ of $L_1$ are $O_K(\epsilon a)+o(a)$ by (9) and the total new core degree $\sum_i(d-2+i)n_i$. The core degree $e$ is $O_K(da)$.

Apply [simultaneous interpolation](Module.md#3-interpolating-in-the-single-variables) in the singles at degree $t'$. We have $u+t'=k(\chi_k+\mu_1)$, and $d\mid e+s t'$ because the remaining multipliers, namely the prescribed triple polynomial, the single rectangles of widths $w b_h$ and the paired bottom, all have core degree divisible by $d$. Indeed the final defect is $J-b$ and the final row degree is $J$ after removing the temporary tensor $\mathbb S_\nu U$, so (7) gives total core degree $dc$. The degree bound for interpolation holds by taking $\epsilon$ small in terms of $c_0$ and the interpolation constant. Thus the number of simultaneous special linear invariants after applying $R_{t'}$ is at least
$$
                     \frac{N\dim P_{\bf n}}{(e+1)^{d^2}(u+1)^{k^2}} .
                                                                    \tag{10}
$$
Equivalently, before tensoring with $\mathbb S_\nu U=\det_U^{\mu_1}\otimes(\mathbb S_\mu U)^*$, there are at least this many core invariant highest vectors of type $(\chi_k+\mu_i)_i$. Fill the remaining differences by the single rectangles. Multiply by the triple polynomial of weight $t^0$ and restore the paired bottom. These products are injective on the leading space by Section 4 and (9). Now $\chi+t^0+\rho=\gamma$, and the additions give the full type $\tau$. Lift equivariantly, obtaining solutions counted by $T$.

For fixed $d$ the exponent from (10) beyond $N$ is at least
$$
              \sum_{i\ {\rm odd}}\left(P_{di}\binom ki-1\right)
                           -d^2-k^2 .
$$
It exceeds that in (6). Indeed just the gain $k(D_d-D_r)$ in the singles exceeds $k^2+d^2+\lceil k/2\rceil+2+j_r$, since $D_d\ge3D_{d-1}$, $4\le k\le D_{d-1}$ and $D_{d-1}\ge20$ grows at least threefold per step. More explicitly $k(D_d-D_r-k)-\lceil k/2\rceil\ge4(D_{d-1}-1)>d^2+2+(d-1)(d-2)/2$. For growing $d$ just $d^5$ single variables give $\dim P_{\bf n}\ge a^{(d^5-1)/2}$ eventually as $d=O(\log a)$. This beats the loss $a^{O_{r,K}(d^2)}$ in (6) and (10). The interior is excluded. Together with [the boundary](Boundary.md) this proves Theorem 1. $\square$

## 7. Twenty columns at gap one

This example uses the full common value $K=20$ and has positive source. Let $x$ be a positive even integer and set
$$
 \begin{gathered}
   r=4,\quad b=a+1,\quad m=20x+112,\quad a=6772+40x,\quad c=a+3,\\
   h=661+x,\qquad
       \lambda=((c+20)^h,(c+3)^m,c^{a-4-h-m},0^4).
 \end{gathered}
$$
Here $|\lambda|=ab$, $d=5$, $c$ is odd, $E=H_{20}=0$ and $\Delta=0$. The transposed excess is $((h+m)^3,h^{17})$. Already $H_{19}=h$ is linear in $a$, as is the deficit through row $a-4$ at $c+1$.

In the source use the full exterior products of the ten empty variables and the $35\binom{20}2=6650$ pure pair variables on the twenty letters. Multiply by the following polynomials.

* On the singles take power $x$ of the determinant of their $20$ by $20$ matrix, using the twenty cubic monomials in four core letters. This determinant has row weight $(1^{20})$ and core weight $(15^4)$ by symmetry and degree.
* On the pure $123$ triples take the [degree-eight invariant on a quaternary quintic](../odd-triples/Proof.md#7-an-adjacent-family-with-nine-bottom-boxes) to power $m/8$. Its weights are $(m,m,m,0^{17})$ and $((5m/4)^4)$.

Apply all eighty core contractions in a fixed order. There are no deficit letters. Anticommutation proves the equations. The component with $6650-80$ pure pairs uses every contraction on the pair product. The translations on this volume have rank eighty at generic cubics, since $u_i l_j-u_j l_i=0$ for all pairs forces all linear forms $l_i$ to vanish as soon as the first two cubic forms are coprime. This component has a nonzero coefficient, which remains nonzero after multiplication by the indicated polynomials. Thus the vector is nonzero.

The two volumes and contraction product together have constant row weight $19\cdot35-4=661$ and constant core weight $5+6650-20=6635$. Hence the final highest row type is the transposed excess, the core weight is constant $6635+15x+5m/4=c$ and the count is $6660+20x+m=a$. Therefore $S>0$ for every indicated $x$ and $T\ge S>0$ for all sufficiently large ones by (1).

## 8. Four columns on the boundary

Again take $r=4$, $b=a+1$. This time let $x$ be a positive multiple of four. Set
$$
 m=2x+48,\quad a=268+4x,\quad c=a+3,\quad h=125+x,\quad l=149+3x,
 \qquad \lambda=((c+4)^h,(c+2)^{l-h},c^{a-4-l},0^4).
$$
Here $|\lambda|=ab$, $\tau=(l,l,h,h)$, $E=H_4=\Delta=0$ and $a+m_*-2l=110$. Thus the limiting inequality (3) is an equality and both rows of $Z$ are long.

Use the ten empty and $6\cdot35=210$ pair entries on four letters in full exterior products. On the first two rows of singles use the [quaternary cubic pencil invariant](../odd-bottom/Proof.md#7-a-positive-adjacent-family) of width four to power $x/4$. On the two triple rows $123,124$ use a quaternary quintic pencil invariant of width four to power $m/8$. To check the latter invariant put $H_j=[t^j]\prod_{\alpha\in\mathbb N^4,|\alpha|=5}(1-t z^\alpha)^{-1}$. By Jacobi–Trudi and Weyl alternation its multiplicity is
$$
           \sum_{\pi\in S_4}\operatorname{sgn}(\pi)
              [z^{(10-i+\pi(i))_{i=1}^4}]\,(H_4^2-H_3H_5)=12 .
$$
The [integer expansion](family.py) keeps exponents through thirteen since all factors have nonnegative exponents. The triple polynomial has first two row weights $m$ each and last two weights $m/2$ each. Raising either later row into the first two repeats a letter.

Apply the product of the sixteen core contractions as in Section 7. The same full-rank argument gives nonvanishing. The two volumes and the contractions contribute constant row weight $101$ and constant core weight $211$. The final row weights are $101+x+m=l$ twice and $101+m/2=h$ twice. The core entries are $211+3x/2+5m/4=c$, and the site count is $220+2x+m=a$. This gives $S>0$ on the whole family. Again (1) gives $T\ge S>0$ for all sufficiently large members.
