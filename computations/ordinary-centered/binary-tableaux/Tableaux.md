# Cancellation by standard tableaux in the ordinary Foulkes comparison

Research draft of 23 December 2026. We work over the complex numbers. Independent mathematical review of this argument and its inputs is pending.

## 1. A comparison beyond termwise positivity

Let $b>a$, $\lambda=(A,B,\nu)\vdash ab$, $L=\ell(\lambda)\le a$, $q=\nu_1\ge3$, $p=|\nu|$. Write
$$
     S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
     t_0=A-B=ab-p-2B .
$$
We assume throughout that
$$
                         2B\le L(L-2q).                                      \tag{1}
$$
In particular $L>2q$. For $\alpha$ a partition let $f(\alpha)$ be the number of its parts equal to one.

**Theorem 1.** Under (1), $T\ge S$ in each of the following ranges.

* All parts below row two are $q$ or $q-1$. Their numbers are arbitrary.
* With $z=\#\{i:\nu_i=q\}$, one has
$$
                  p+q-1-z\le 2(L-1)+f(\nu).                                 \tag{2}
$$

The second statement includes equality. In particular (1) alone suffices for $q=3$, since then $p=2(L-2)+z-f(\nu)$. The case $q=2$ of (1) was already included in the [repeated-root criterion](../binary-veronese/Veronese.md#1-statement), referred to below as V.

**What happens at equality.** In the [boundary example of V](../binary-veronese/Veronese.md#8-examples-and-limits-of-the-argument), $a=8,b=11,B=7,\nu=(3,2^5)$. One summand of the ordinary difference is negative. The calculation below separates a signed part of each summand. The exact values are

| Number of sites $s$ | Original difference | Remaining difference | Signed part |
| --- | ---: | ---: | ---: |
| 8 | 1 | 1 | 0 |
| 9 | 19 | 19 | 0 |
| 10 | 9 | 3 | 6 |
| 11 | $-1$ | 0 | $-1$ |
| Total | 28 | 23 | 5 |

The remaining differences are nonnegative separately. The signed sum is positive because it counts five standard tableaux, two of one shape and three of another. Sections 2–7 give the construction in general. The [finite calculations](repair.txt) include the table above. Section 8 gives a family with $T>S>0$ in which $q$ grows and occurs only once.

## 2. The precise test and lower bound

Form a list of pairs $(v,h)$ with
$$
 \begin{gathered}
       1\le v<L-2,\qquad \nu_{v+1}\le h\le\nu_v-1,\\
       \rho=(\nu_1-1,\ldots,\nu_v-1,h,\nu_{v+1},\ldots,\nu_{L-2}),\\
                    |\rho|\ge 2(L-1)+f(\rho).                               \tag{3}
 \end{gathered}
$$
Each $\rho$ has length $L-1$. Order the list by increasing $v$, then increasing $h$.

**Theorem 2.** Assume (1). An empty list gives $T\ge S$. Otherwise keep the first pair $(v,h)$ and suppose every later pair $(v',h')$ satisfies
$$
             v'(v'-1)+2h'-2v'\mathbf1_{\{v'=v\}}>2B .                         \tag{4}
$$
In particular a one-element list requires no further test. Put $d=h-v$, $P=p+2d$, $r=v+1$. For $L\le m\le b$ let $I_m$ be the multiplicity of $\rho$ in the symmetric polynomial functions on $m$ centered points in at least $L-1$ coordinates, taking the highest type in the letters. More explicitly, if $E_m$ is the sum-zero representation of the symmetric group, let
$$
              I_m=\dim(\mathbf S_\rho E_m)^{\mathfrak S_m},
        \qquad I_{L-1}=0,\qquad e_m= I_m-I_{m-1}.
$$
Let $\operatorname{maj}(D)$ of a standard Young tableau $D$ be the sum of the integers $l$ for which $l+1$ occurs in a lower row than $l$. Define
$$
 \begin{aligned}
   M_m(x)&=\sum_{H=\max(0,a-m)+1}^{\min(a,b-m)}
          \quad\sum_{D\in\operatorname{SYT}(W-r,H-r+1,1^{r-1})}
                           x^{\operatorname{maj}(D)},\\
   W&=a+b-m-H+1 .
 \end{aligned}                                                               \tag{5}
$$
Skip $H<r$. The bound is
$$
                  \boxed{\quad T-S\ \ge\ \sum_{m=L}^b
                          e_m [x^{B-d}] M_m(x)\ \ge\ 0 .\quad}               \tag{6}
$$
Here $W>H$, and all $e_m$ are nonnegative. Negative exponents give coefficient zero.

**Theorem 1 from Theorem 2.** For two consecutive lengths there is at most one internal drop and just one possible $h$ at that drop. For (2), each pair in (3) satisfies
$$
   2(L-1)+f(\nu)\le 2(L-1)+f(\rho)
       \le|\rho|=p+h-v\le p+q-1-z .
$$
An internal drop retains all the final ones. Equality is the only possibility and it forces $v=z$, $h=q-1$. Again there is at most one pair. $\square$

The proof of Theorem 2 uses two distinct facts. A calculation of the outer Koszul cohomology gives an exact correction to each virtual term in V. A separate identity turns the signed sum of corrections into (5). We start with this second fact.

## 3. Corners in consecutive rectangles

Let $(x)_i=\prod_{l=1}^i(1-x^l)$, write Gaussian binomials with subscript $x$, and let $c(\mu)$ count distinct positive parts. For $r\ge1$ set
$$
 F_r(u,w)=\sum_{\substack{\ell(\mu)\le u,\ \mu_1\le w\\ c(\mu)\ge r}}
                 \binom{c(\mu)-1}{r-1}x^{|\mu|}.
$$
Use zero when a side is negative. Marking $j$ distinct positive parts and removing one instance of each gives
$$
 F_r(u,w)=\sum_{j=r}^{\min(u,w)}(-1)^{j-r} x^{\binom{j+1}2}
           \genfrac{[}{]}{0pt}{}{w}{j}_x\,\genfrac{[}{]}{0pt}{}{u+w-j}{w}_x .                                \tag{7}
$$
Indeed the two choices are a size-$j$ subset of $1,\ldots,w$ and an unrestricted partition in the smaller rectangle. The partial alternating sum of $\binom{c(\mu)}j$ gives the stated corner weight.

**Lemma 3.** For $1\le H<W$,
$$
 F_r(H,W-1)-F_r(H-1,W)=
     \sum_{D\in\operatorname{SYT}(W-r,H-r+1,1^{r-1})}x^{\operatorname{maj}(D)}   \tag{8}
$$
when $H\ge r$, and the difference is zero otherwise.

**Proof.** Subtract the two unsigned $j$ terms of (7) before taking alternating signs. Their difference is $x^H(1-x^{W-H})A_j$, where
$$
 A_j=\frac{x^{\binom j2}(x)_{H+W-1-j}}{(x)_j(x)_{H-j}(x)_{W-j}} .
$$
The expression includes $j=H$, where only the first term exists. For $1\le j\le H$ set
$$
 B_j=A_j\frac{(1-x^j)(1-x^{H+W-j})}{(1-x^H)(1-x^W)},\qquad B_{H+1}=0 .
$$
Then $A_j=B_j+B_{j+1}$ by
$$
 (1-x^j)(1-x^{H+W-j})+x^j(1-x^{H-j})(1-x^{W-j})=(1-x^H)(1-x^W).
$$
The sum telescopes to
$$
 x^{H+\binom r2}
 \frac{(1-x^{W-H})(x)_{H+W-r}}
      {(1-x^H)(1-x^W)(x)_{r-1}(x)_{H-r}(x)_{W-r}} .
$$
This is [Stanley's major index hook formula, Theorem 10 in Swanson](https://arxiv.org/pdf/1701.04963#page=5) for the shape in (8). The first two hooks in column one have lengths $W,H$. The rest of that column gives $(x)_{r-1}$. Off the first column the shape is $(W-r-1,H-r)$, giving $(x)_{W-r}(x)_{H-r}/(1-x^{W-H})$. The sum of row lengths weighted by row index minus one is $H+\binom r2$. $\square$

Conjugation preserves the number of corners. Thus $F_r$ is symmetric in the sides. Move the shorter side from $\max(0,a-m)$ to $\min(a,b-m)$ keeping the sum $a+b-m$ fixed. If $a<m$ the initial rectangle has height zero. Applying (8) at each step gives
$$
                        F_r(b-m,a)-F_r(a-m,b)=M_m(x).                         \tag{9}
$$
Here $m\le b$ and $a<b$, so the upper limit is at least the initial height. This comparison is coefficientwise at every area.

## 4. Reducing the obstruction to one shear degree

Here are the precise inputs from V. All weight intervals are for binary highest weights with $U_t=\operatorname{Sym}^t\mathbb C^2$ and $G(c,n)=\operatorname{Sym}^n U_c$. We keep the [complexes and notation of V, Section 2](../binary-veronese/Veronese.md#2-the-two-complexes). Take $L\le s\le b$. On $n$ symmetric degree-$c$ sites in $L$ letters, let $H^v_\nu(n,c)$ denote shear cohomology, with the transverse type $\nu$ extracted. The shears add the two binary letters to the remaining letters. Write $K_{n,c}=H^0_\nu(n,c)$. At $U_{t_0}$ the spaces $K_{a,b},K_{b,a}$ give $S,T$. We have
$$
 \begin{aligned}
 Q_s(c)&=\sum_{j=0}^s(-1)^j\bigwedge^j U_c\otimes K_{s-j,c},\\
 K_{n,c}&=\sum_{s=L}^n Q_s(c)G(c,n-s).                                       \tag{10}
 \end{aligned}
$$
The first line is the Euler characteristic of an outer Koszul complex in degrees $-j$, with differential multiplying one binary site into the symmetric sites.

For $L\le s\le a$ set
$$
 \begin{gathered}
       u=a-s,\quad k=b-s,\quad D=s+u+k,\qquad 0\le i\le\min(k,s),\\
                 \Delta=u+k+i,\qquad T_i=(u+i)(k-i).
 \end{gathered}
$$
Apply the divisor complex $\mathcal I_i$ of V (5) to the outer complex. It is a functor of the graded action raising $c$ by one by multiplication by a symmetric multilinear binary polynomial in the $s$ sites. It uses the twists $c=D-l\ge a$ in degrees $i-l\ge0$ for $0\le l\le i$. Write $\mathcal A_i$ for the total complex and $Z_i$ for its Euler character.

* The $s$ contribution to $T-S$ comes from $Z_i$ multiplied by
$$
               D_i=G(u+i,k-i)-\mathbf1_{\{i\le u\}}G(k+i,u-i).
$$
The $i=0$ term cancels. For $i>0$ it suffices to know the highest coefficients of $Z_i$ on $|w-t_0|\le T_i$. On this interval $[U_{t_0}]\,(U_wD_i)$ is nonnegative by [V, Section 7](../binary-veronese/Veronese.md#7-the-ordinary-inequality). These statements use (1) alone, including $t_0>T_i$.
* By [V, Lemma 3](../binary-veronese/Veronese.md#3-positive-degrees), strictly positive cohomology of $\mathcal A_i$ does not meet that interval, again using only (1).
* Replace the invariants by the full shear cochain complex and denote the resulting complex by $\mathcal C_i$. It has no negative cohomology by exactness of the outer complex before taking invariants. The quotient $\mathcal R_i=\mathcal C_i/\mathcal A_i$ is taken by the subcomplex of degree-zero shear kernels. Its shear cohomology is the original positive shear cohomology. See [V, Section 4](../binary-veronese/Veronese.md#4-how-negative-degrees-arise).

For $s>a$ the same notation without incidence means the three complexes at $c=a$, with the required interval $|w-t_0|\le a(b-s)$ coming from the factor $G(a,b-s)$. Here $\mathcal A$ has no positive terms.

**The sign at the truncation.** At every required weight, the Euler character of $\mathcal A_i$ is the sum of a genuine character and
$$
                \sum_{k'<0}(-1)^{k'+1}H^{k'}(\mathcal R_i).                  \tag{11}
$$
Indeed for $l<0$, $H^l(\mathcal A_i)\simeq H^{l-1}(\mathcal R_i)$. At $l=0$ there is an injection $H^{-1}(\mathcal R_i)\hookrightarrow H^0(\mathcal A_i)$. Its cokernel is genuine and the positive cohomology has already been excluded. Thus (11) includes $k'=-1$ with **positive** sign. Omitting this term would lose the $+6$ in Section 1.

**Removing other cohomology groups.** For shear degree $v'>0$ and $n=s-j>0$, [V (13)–(14)](../binary-veronese/Veronese.md#4-how-negative-degrees-arise) give a binary weight $nc-p-2d'$ with $d'=h'-v'$. For $v'<L-2$ its associated tail is exactly the $\rho$ of (3) for $(v',h')$. If the size condition there fails this space vanishes. Indeed the proof of V, Lemma 4 on centered site sums gives $|\rho|\ge 2\ell(\rho)+f(\rho)$ for every nonzero such multiplicity. For $n=0$ only $v'\ge L-2$ is possible, with $d'\ge-v'$.

To contribute to strictly negative total degree we need $j\ge v'+1$. The upper bound from [V, (19)–(20)](../binary-veronese/Veronese.md#6-divisors-of-a-form-with-a-repeated-root) on all incidence cohomology at fixed $j,v',d'$ is
$$
                   w+T_i\le ab-p-j(j-1)-2d'.                                \tag{12}
$$
The calculation before applying V (15) is valid for every $j$. For $s>a$ the identical estimate holds with $a(b-s)$ in place of $T_i$ by V (16). Thus $v'\ge L-2$ is harmless since
$$
       j(j-1)+2d'\ge v'(v'-1)\ge(L-2)(L-3)>L(L-2q)\ge2B
$$
using $q\ge3$. For an internal pair the cost is at least $v'(v'-1)+2h'$, so (4) excludes all later pairs.

For clarity, the exclusions hold on the needed side of the long exact sequences. If the list is empty, take the outer index as a filtration, and at fixed $j$ take shear cohomology and then incidence. These weight bounds give zero in all negative degrees of the quotient at the required weights. Otherwise first take the good truncation through shear degree $v$ as a subcomplex of the shear quotient, using the kernel in degree $v$. It is preserved by the outer and incidence maps. The quotient above $v$ has no negative total cohomology in the interval by (12) and (4). Inclusion of the truncation therefore induces isomorphisms in all strictly negative total degrees. The retained complex has shear cohomology only in degree $v$, since no earlier pair survives (3). It can be projected onto that row by a natural quasi-isomorphism.

At fixed $v$ both the multilinear coefficient action and multiplication by a new binary site preserve the filtration by $d'$ above a threshold. The former tensors the binary module with $U_n$, the latter with $U_c$, and neither can raise the leading weight past the sum of leading weights. The terms with $d'>d$ form a subcomplex. For these we need vanishing through degree **zero** in order to project onto the first quotient without changing (11). Now $j\ge v$ suffices as a necessary condition, with cost at least $v(v-3)+2h'$. This is precisely the extra margin in (4) at $v'=v$. Filter the subcomplex by $j$, and at fixed $j$ by $d'$, and use (12). The long exact sequence justifies projection in every strictly negative degree. The retained term is thus the single graded piece indexed by $(v,h)$, with its induced outer and incidence maps.

## 5. Outer cohomology of the retained term

**Lemma 4.** The retained term on $n$ symmetric sites of degree $c\ge a$ is $U_{nc-P}$ with multiplicity $I_n$ for $n\ge L$, and vanishes for $n<L$. Under suitable identifications of its multiplicity spaces $V_n$, the action of $U_n$ raising $c$ is binary multiplication tensored with the identity. The action of $U_c$ adding one symmetric site is binary multiplication tensored with a fixed injection $V_n\to V_{n+1}$ independent of $c$.

**Proof.** The full highest shape supplying this term is $(nc-|\rho|,\rho)$ by V (14). It has length $L$. For $n\ge L$ its first part is at least $c$, since $|\rho|\le (L-1)q$. Dehomogenize by setting the first letter of each site to one. Full highest vectors become transverse highest vectors for the $L-1$ other letters on $n$ points, invariant under simultaneous translation. Conversely every such vector homogenizes at site degree $c$. Indeed each component at fixed individual site degrees $a_l$ in the other letters belongs to a tensor product of symmetric powers of degrees $a_l$. Each $a_l\le \rho_1\le q$ by Pieri. Thus the first letters restore degree $c$ everywhere and translation invariance gives the remaining highest conditions. By the Cauchy formula on centered points the dimension is $I_n$.

For the two actions use the highest input binary monomial. In the first action it is the product of all the first letters, which is an isomorphism on the full highest spaces by the dehomogenization just given. In the second it is multiplication in the outer polynomial ring by the generator given by the $c$th power of the first letter. This is injective. After dehomogenization it symmetrizes a function of $n$ points over the choices of $n$ from $n+1$, independently of $c$. Use the averaging normalization of symmetric tensors. The two operations commute, since on the added site the first operation also raises the power of its first letter.

We justify these descriptions on the shear cohomology quotient. For the full shape above, the maximal first-letter slice is type $\rho$ on the remaining letters with the full highest multiplicity. Both monomial actions commute with those remaining linear changes. They send this slice into the corresponding slice for the new full shape, as it is generated by its highest vectors. The shear cochains in the maximal slice involve only shear duals for the second binary letter. Thus they use the same cochain complex on $\mathbf S_\rho\mathbb C^{L-1}$ tensored with the respective multiplicity spaces before and after each map. By the shuffle formula the indicated top binary part is in exactly that slice and has multiplicity one for one copy of the full shape. This is the [maximal-slice argument of V, Lemma 5](../binary-veronese/Veronese.md#5-the-graded-action-on-higher-shear-cohomology) for both actions. Finally on the retained quotient only the top component of a tensor product of binary strings can survive. Its map is determined by the highest monomial, proving both assertions. $\square$

Choose complements in the nested spaces $V_n$. Each new copy beginning at $m$ occurs at every $n\ge m$ and its multiplicity is $e_m\ge0$. This decomposition is compatible with both actions. In particular it can be used before the incidence calculation. At fixed $s,m$ put $J=s-m$. For one copy the remaining complex, apart from the shift $v$, has terms
$$
              \bigwedge^j U_c\otimes U_{(s-j)c-P},\qquad
                     0\le j\le J,\quad\text{degree }-j .                      \tag{13}
$$
The differential multiplies one exterior form into the last factor. We suppress zero terms for $m>s$.

**Lemma 5.** For $J\le c$ the cohomology of (13) is concentrated at $-J$ and equals
$$
                 R_{m,J}(c)=\bigwedge^J U_{c-1}\otimes U_{mc-P-J}.           \tag{14}
$$
For $J>c$ the entire cohomology is zero. When $s\le a$, as $c$ varies in $c\ge a$ the sections in (14) have their natural coefficient action from
$$
   \mathbf P^1\times\mathbf P^J\longrightarrow\mathbf P^s,\quad
           (x,W)\longmapsto x^mW,\qquad
      \mathcal O(mc-P-J,c-J).                                                 \tag{15}
$$

**Proof.** On the line with coordinate $x$ use evaluation $U_c\mathcal O\to\mathcal O(c)$. Its kernel is $U_{c-1}\mathcal O(-1)$ by divisibility by the bracket with $x$. Take the exterior sequence for this line quotient starting at exterior order $J$, twisted by $mc-P$. It is exact apart from the exterior power of the kernel in the leftmost position, as follows by splitting locally. Its terms of positions $-j$ have twists $(s-j)c-P\ge0$, since $P=p+2d\le Lq$. The kernel twist at $J\le c$ is also nonnegative since $m\ge L$ and $c\ge L>2q$. For $J>c$ the exterior power of the kernel is zero. Taking sections proves (14) and the vanishing.

In the first term $j=J$ write the exterior sites as $y_1,\ldots,y_J$. Membership in the kernel means vanishing when one of the $y_l$ equals $x$. Divide by all $[x,y_l]$ and by the Vandermonde of the exterior sites. This leaves degree $mc-P-J$ on $x$ and symmetric degree $c-J$ on each remaining site. The coefficient action on the $m$ symmetric sites of (13) is evaluation on $x^m$ by Lemma 4. On the other sites it is ordinary multiplication. The divisions commute with it. This proves (15), including $J=0$. $\square$

## 6. The incidence and the correction

For $s\le a$ apply the incidence complex to (13), taking outer cohomology first for each increment. By Lemma 5 only one outer degree survives. The divisor calculation of [V, Section 2](../binary-veronese/Veronese.md#2-the-two-complexes) applies to (15), since $c\ge a$ at all twists. In the fiber product of the two multiplication maps write
$$
                H L'=x^m W,\qquad \deg H=s-i,\quad\deg L'=i .
$$
The twists on $(H,L')$ are $(D,s-i)$ and on $(x,W)$ they are $(-P-J,-J)$.

**Lemma 6.** In $|w-t_0|\le T_i$, incidence cohomology for (15) is concentrated in degree zero.

**Proof.** Use [the word filtration of V, Lemma 6](../binary-veronese/Veronese.md#6-divisors-of-a-form-with-a-repeated-root). Recall that a copy of $x$ can be assigned to either factor. Restriction to $x\mid L'$ has kernel on $x\mid H$ twisted by the negative of the resultant divisor of $x,L'$. Flatness over the form before a root is repeated ensures exactness after specialization. The filtration counts each order of the assignments, even though the repeated roots agree.

If $t$ of the $i$ divisor roots are left to come from $W$, the twist on their $\mathbf P^t$ is now $-t$ since the constant twist on $W$ is $-J$. Thus $t>0$ contributes nothing. At $t=0$ all $i$ copies come from $x^m$ and in particular $i\le m$. The two surviving degrees on $\mathbf P^1\times\mathbf P^J$ are
$$
       E=mD-P-J-i\Delta-2R,\qquad D-J,                                      \tag{16}
$$
where $R$ counts pairs of an $H$ assignment before an $L'$ assignment. We have $0\le R\le i(m-i)$ and
$$
       E\ge m(s-i)-P-J
$$
by $D\ge s+i$. The second twist is nonnegative. For $E\le-2$ the possible weight $w$ in degree one is bounded using $sD+T_i-i\Delta=ab-2i(u+i)$,
$$
 \begin{aligned}
 w+T_i&\le E+J(D-J)+T_i+2(-E-1)\\
      &=ab-p-2d-J(J+1)-2i(u+i)-2R-2E-2 .
 \end{aligned}
$$
Since $s=m+J$ and $P\le mq$,
$$
 2i^2+2E\ge 2i^2+2m(s-i-q)-2J
         \ge \tfrac32m^2-2mq+2J(m-1) .
$$
Here $\tfrac32m^2-2mq\ge L(L-2q)+L^2/2$ and $d\ge-(L-2)$, so $w+T_i<t_0$ by (1). For $E=-1$ there is no cohomology. The long exact sequences of the filtration now give the claim. $\square$

Define a signed correction at each $s$ by
$$
          C_s(c)=\sum_{\substack{L\le m\le s\\ J=s-m\ge r}}
                      (-1)^{J-r}e_m R_{m,J}(c),\qquad
                  Q_s^{\,0}(c)=Q_s(c)-C_s(c).                                \tag{17}
$$
Use $R_{m,J}=0$ for $J>c$. We claim that the comparison of the $Q_s^{\,0}$ in (10) is nonnegative for each $s$.

Indeed after the reductions of Section 4 the cohomology in (11) for one increment occurs in degree $v-J$ on the required weight interval by Lemmas 5 and 6. It enters (11) if $J\ge v+1=r$, with sign $(-1)^{J-r}$. Since the incidence cohomology in this interval is concentrated in degree zero, its character there equals its incidence Euler character. Thus subtracting the incidence Euler character of $C_s$ removes exactly (11), leaving a genuine character in the interval. At $s>a$ the same statement uses just (14). For $s\le a$ the common-root expansion V (6) applies separately to (14) by (15). The section modules are finitely generated by coherence of the pushforward under the projective map, with vanishing of higher cohomology for the twists used. Equivalently use the finite graded resolution in [V, Section 2](../binary-veronese/Veronese.md#2-the-two-complexes). Thus the virtual difference with $Q_s^{\,0}$ is assembled using exactly the same $D_i$. The positivity rule in Section 4 proves the claim.

It remains essential to compare the subtracted parts themselves. Some of their individual differences are negative.

## 7. Restoring the signed terms

**Proof of Theorem 2.** If the list is empty, (11) contributes nothing and the comparison follows from Section 4. Otherwise fix $m$ in (17). Use $(n,c)=(a,b)$ or $(b,a)$, write $u'=n-m$, and initially omit $e_m$. The subtracted contribution for one orientation is the multiplicity of $U_{t_0}$ in
$$
       \sum_{J=r}^{\min(u',c)}(-1)^{J-r}
              U_{mc-P-J}\ \bigwedge^J U_{c-1}\ G(c,u'-J).                    \tag{18}
$$
The sum is empty when $u'<r$. Each term has largest weight
$$
      mc-P-J+J(c-J)+c(u'-J)=ab-p-2d-J(J+1).
$$
Measure steps of two down from that weight by $x$. The exterior and symmetric factors give $\genfrac{[}{]}{0pt}{}{c}{J}_x$ and $\genfrac{[}{]}{0pt}{}{u'+c-J}{c}_x$ respectively by the distinct and weak subset formulas. Multiplication by $1-x$ to take the binary highest-weight difference cancels the denominator of the long first string, leaving $1-x^{mc-P-J+1}$.

The second monomial cannot enter the desired coefficient. Indeed
$$
 \begin{aligned}
      mc-P-J-(B-d)
       &\ge (L-1)c-(p+d)-B\\
       &\ge (L-1)L-(L-1)q-\tfrac12 L(L-2q)>0 ,
 \end{aligned}
$$
since $|\rho|=p+d\le(L-1)q$. For term $J$ the required exponent is $B-d-\binom{J+1}2$. Thus (18) contributes exactly $[x^{B-d}]F_r(n-m,c)$ by (7). Subtracting the source from the target by (9) and restoring $e_m$ gives the right side of (6). The remaining difference is nonnegative by Section 6. $\square$

In the example of Section 1 we have $v=1,h=2,d=1$ and $\rho=(2^7)$. We have $I_m=1$ for $m\ge8$. Indeed only quadratic site sums can supply a centered shape of length seven and size fourteen. The multiplicity of $(2^7)$ in their symmetric algebra is at most one by restriction to diagonal symmetric matrices. It is at least one by the determinant square at $m=8$ and Lemma 4 thereafter. Hence only $m=8$ enters. In (5) the shapes $(8,1,1)$ and $(7,2,1)$ give respectively two and three tableaux of major index six. The [tableau calculation](corners.txt) counts them by removing the largest entry.

## 8. A strict comparison at unbounded width

Let $N\ge128$ be an integer. Take
$$
 \begin{gathered}
 a=2^N,\quad b=a+1,\quad L=\lfloor a/3\rfloor,\quad D_0=\lfloor a/N\rfloor,
                 \qquad q=2N^2+1,\\
 \nu=(q,(q-1)^{L-3}),\qquad B=q+3+aD_0,\qquad A=ab-p-B .
 \end{gathered}
$$
Then $T>S>0$. Indeed $L>.32a$, $q<a/1000$ and $B,p<a^2/100$ by the value at $128$ and monotonicity of $N^2/2^N$ thereafter. In particular (1) and dominance hold. Neither of the extra alternatives in V holds. Here $z=1$ and $p=(q-1)(L-2)+1$, so $p+q-1-z>2(L-1)$.

For positivity of $S$ take the symmetric highest polynomials $H_L,F$ in [V, Section 8](../binary-veronese/Veronese.md#8-examples-and-limits-of-the-argument). Use the same leading minors $[I]$ on the indicated ordered columns and first letters $X_i$. Put
$$
     J=\sum_{i<j<k} [i,j,k][i,j][i,k][j,k]\prod_{l\notin\{i,j,k\}}X_l^3 .
$$
The two alternating factors on a triple give a symmetric expression. This is a highest polynomial of degree three per site and weight $(3a-5,4,1)$. On columns beginning with $(1,y_i,y_i^2)$ at distinct real $y_i$ the summands are positive Vandermonde squares. The product
$$
             J\,H_L^{(q-1)/2}F^{D_0}
                    \left(\prod_l X_l\right)^{b-3-(q-1)-2D_0}
$$
is therefore nonzero, has nonnegative last exponent, and has the required site degree and highest weight.

For strictness, $(v,h)=(1,q-1)$, $d=q-2$, $\rho=((q-1)^{L-1})$. The $m=L$ increment is one, since the determinant of the sum-zero representation of $\mathfrak S_L$ is sign and $q-1$ is even. Its contribution counts tableaux of shape
$$
                 (a-1,a-L,1)\qquad\text{at major index }5+aD_0 .
$$
Here $H=a-L+1$, $W=a+1$ in (5). We give a direct existence argument. Set $M=a-L$, $k=2D_0$, and use a word of row indices for the successive entries. Place one letter $2$ after each of the $x_1,\ldots,x_{k-1}$ first-row counts, where $1\le x_1<\cdots<x_{k-1}<M$. At first-row count $M$ place all remaining letters $2$. Complete the first row and put $3$ last. Every initial segment has weakly decreasing letter counts, so this word defines a standard tableau. Its major index is
$$
           (2a-L-1)+M+\binom{k}{2}+\sum_{j=1}^{k-1}x_j .
$$
The first term is the descent into the last row. The subset sums run through every integer from $\binom k2$ to $(k-1)M-\binom k2$ by incrementing entries from right to left. Consequently every index in
$$
           [\,2a-L-1+M+k(k-1),\quad 2a-L-1+kM\,]
$$
occurs. This contains $5+aD_0$ since $M\ge2a/3$, $D_0\ge10$ and $4D_0^2\le aD_0/32$. This proves strictness by (6).

The example has a linear number of missing rows and $p=O(aN^2)$. It avoids the [two alternatives of the earlier diagonal corollary](../binary-diagonal/Diagonal.md#1-the-comparison) as well as the extra conditions of V. The comparison is with these particular tests only.

## 9. Remaining obstruction

With several relevant pairs in (3), the separate corrections can interact. At the same shear degree a map to a larger $h$ can hit degree zero from degree $-1$. Between distinct shear degrees there can be higher differentials after taking outer cohomology. Neither the Gaussian weights nor the tableau identity implies that the ranks of these connecting maps vanish. Formula (4) excludes those interactions in the stated range. There is also no treatment here of general shapes outside (1). The ordinary Foulkes conjecture remains open in this work.
