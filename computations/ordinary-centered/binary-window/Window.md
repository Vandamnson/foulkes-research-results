# Missing rows and the second row in ordinary Foulkes multiplicities

Research draft of 21 December 2026. The proof and earlier inputs await independent mathematical review. All representations are in characteristic zero.

## 1. A finite criterion

Let $b>a$, $g=b-a$, and write $\lambda=(A,B,\nu)\vdash ab$, $p=|\nu|$, $q=\lambda_3$. Take $4\le L=\ell(\lambda)\le a$, $h=a-L$, $m=b-L$. Choose an even $2\le r\le q$. Define
$$
 \begin{gathered}
 D=\sum_{j=3}^b|\lambda_j-r|,\qquad
 z=\#\{3\le j\le L:\lambda_j=q\},\qquad
                       T_\ast=\lfloor(h+m)^2/4\rfloor,\\
         S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
 \end{gathered}                                                               \tag{1}
$$
Zero rows after $L$ are included in $D$. The reference width need not be the longest lower row.

**Theorem 1.** The following three conditions together imply $S\le T$.
$$
 \begin{aligned}
                  r+2(q-r)+D+2{\bf1}_{r=2}&\le a,\\
            B>q+am&\quad\text{or}\quad z\ge m,\\
            A-B\ge T_\ast&\quad\text{or}\quad g\text{ is even}.
 \end{aligned}                                                               \tag{2}
$$
In particular at gap one the condition on $B$ can replace the requirement of many copies of $q$, with no bound on the number of missing rows other than (2).

The earlier [common roots argument](../common-roots/README.md) uses exactness after taking shear invariants and a comparison of binary exterior powers at even gaps. We keep the alternating sum when exactness may fail. A resolution of the common factor incidence bounds where those errors can occur in the binary character. At odd gaps, weight positivity of a difference of two Gaussian polynomials suffices away from the binary center.

**Example.** Take $a=100$, $b=101$, $r=4$, $L=90$ and
$$
                  \lambda=(7743,2000,9,4^{87}).
$$
Here $m=11$, $D=49$ and $z=1$. The first cost in (2) is $63$, the second row exceeds $1109$ and the difference of the first two rows exceeds $110$. Thus (2) applies with ten missing rows. The proof compares multiplicities without computing their values.

**Corollary 2.** There exist absolute $\epsilon>0$ and $a_0$ with the following property. For $a\ge a_0$, $b>a$, $\ell(\lambda)\le a$ and any positive integer $r$, the ordinary comparison holds if
$$
                 D\le\epsilon a,\qquad
                   b-\ell(\lambda)\le\frac{a}{10^9(\log a)^2}.                 \tag{3}
$$
In particular $D\le\epsilon a$ alone suffices when $r\ge(\log a)^2$, after reducing $\epsilon$. There is no restriction here on the number of positive rows different from $r$. This complements the [bound by the number of changed rows](../column-splitting/Splitting.md#1-the-comparison).

To see this, failure for every choice of the constants in (3) gives a sequence of failures with $a\to\infty$ and $D=o(a)$. Then $g,r\le D$, $q\le r+D=o(a)$, $p=o(a^2)$ and $L\sim a$. The [short third row estimate](../moving-center/Center.md#1-statement) forces $B=o(a^2)$. The [distributed shear estimate](../distributed-shear/Comparison.md#1-the-result) gives $q+64\lceil80\sqrt B\log a\rceil+1>a$, hence $B\ge a^2/(10^8(\log a)^2)$ eventually. For odd $r$ the [mixed formula](../alternating-columns/Columns.md#3-the-character-as-a-sum-over-diagrams) forces both multiplicities to vanish, since $\binom{a-D}2-D>B$ and $B>r$. For even $r$ we have $q\ge r$ since otherwise $D\ge b-2$. Now $A-B\sim a^2$, $T_\ast=o(a^2)$ and $B>q+am$, contradicting Theorem 1. Finally $mr\le D$ gives the last assertion. Only this corollary uses the earlier asymptotic estimates.
## 2. Outer Koszul terms

Use $\mathrm{SL}_2$ characters, with $U_j=\operatorname{Sym}^j\mathbb C^2$, $G(n,t)=\operatorname{Sym}^t U_n$ for $t\ge0$, and multiplication denoting tensor product. Write $K_{s,c}$ for the transverse highest space of type $\nu$ on $s$ symmetric sites of degree $c$ each, invariant under adding binary rows to the transverse rows. In the language of [the site construction](../common-roots/Many.md#2-separating-the-numbers-of-sites) it is taken on $L$ letters, two binary. Its multiplicities at $U_{A'-B'}$ are those of $(A',B',\nu)$ in $h_s[h_c]$ with $A'+B'=sc-p$ over valid partitions, by parabolic highest weights. It vanishes for $s<L$ by Pieri.

For $L\le s\le b$ set
$$
 E_{s,j}(c)=\bigwedge^j U_c\otimes K_{s-j,c},\qquad
 Q_s(c)=\sum_{j=0}^{s-L}(-1)^j E_{s,j}(c).
$$
The exterior factors use the purely binary generators. These are the terms and the Euler character of the outer Koszul complex after shear invariants and transverse extraction. Index it with $E_{s,j}$ in degree $-j$. Regardless of exactness, cancellation of the exterior and symmetric series gives
$$
                         K_{n,c}=\sum_{s=L}^n Q_s(c)G(c,n-s).                    \tag{4}
$$
We will compare the terms for $(n,c)=(a,b)$ and $(b,a)$. A virtual $Q_s$ cannot simply be used as a genuine module.

**Lemma 3.** Assume the first line of (2). At any $c\ge a$, every irreducible $U_t$ in negative-degree cohomology of $E_{s,\bullet}(c)$ satisfies
$$
                          t\ge sc-p-2(q+(s-L)c).                                \tag{5}
$$
When $z\ge m$ all negative-degree cohomology vanishes.

**Proof.** We recall the obstruction argument of [Many, Section 3](../common-roots/Many.md#3-a-koszul-resolution-after-taking-shear-invariants). Before imposing the shear and highest conditions the terms are
$$
       \bigwedge^j U_c\otimes\operatorname{Sym}^{s-j}(\operatorname{Sym}^c\mathbb C^L).
$$
This is an exact Koszul complex in negative degrees. Apply Lie algebra cochains for the shears and take transverse multiplicity $\nu$, an exact operation on the transverse group. Total cohomology is zero in negative degrees by taking the Koszul differential first. Taking the shears first shows that negative-degree homology of the invariant row is accounted for by terms of positive shear degree $v$ at indices $j$ with $1\le v\le j-1$. Indeed the homology in the bottom row has no outgoing higher differential, and every incoming differential there comes from negative total degree.

As in the cited calculation, the exterior factor is shear trivial. An irreducible of highest weight $\gamma$ in the other factor has length at most $s-j$. The shuffle form of Kostant's theorem gives weights
$$
 \eta_i=\gamma_{\pi(i)}+i-\pi(i),\qquad
 \pi(1)<\pi(2),\quad\pi(3)<\cdots<\pi(L),\quad
 \operatorname{inv}(\pi)=v,\quad(\eta_3,\ldots,\eta_L)=\nu .
$$
We check the two possible final positions, including $s>a$. From (2), $D\ge rm$ and $r\ge2$ imply $L>m$.

If $\pi(L)\ne L$, then $\pi(2)=L$ and $v\ge L-2$. For $r\ge4$, at least $L-2-(D-rm)\ge m+2$ of the transverse entries are at least three, by (2). Their displacements cost at most two each, so $\ell(\gamma)\ge m+2$. Thus $j\le s-m-2\le L-2$, impossible. For $r=2$ let $R$ be the number of transverse entries at least two. The same bound gives $R\ge m+2$ including the extra two in (2). If $\pi(L)=L-1$ put $e=\pi(1)$. For $e\le R$ we have $\pi(2+R)=R+1$ and $\gamma_{R+1}>0$, so $j\le L-2$. For $e>R$ we have $v=L-2+e-1\ge b$. If $\pi(L)=L-2$ then $v=2L-4\ge b$ since $L\ge R+2$. This excludes every moved final index.

Otherwise $\gamma_L>0$, so $j\le s-L\le m$. The first $z$ transverse indices selected by the shuffle are consecutive, since $\gamma_i-i$ decreases strictly in integers. A positive inversion moves a binary index past all of them. This excludes $z\ge m$. In all other cases $\pi(2)>2$ and $\eta_2\le q$ because the first selected transverse index is smaller than $\pi(2)$ and has shifted entry $q$. Before tensoring with $\wedge^j U_c$ the binary size is $(s-j)c-p$. Thus the binary highest weight is at least $(s-j)c-p-2q$. The exterior factor lowers it by at most $jc$. This proves (5).

## 3. Resolving the individual terms

For each $s$ use the polynomial ring $\mathcal S_s=\operatorname{Sym}(U_s)$ on coefficients of a binary form of degree $s$. Its linear forms act on all $s$ sites by symmetric multilinear binary polynomials, increasing the common degree by one. The Koszul differentials are $\mathcal S_s$-linear since the additional multiplication commutes with symmetrization. Put
$$
                c_s=r+2(q-r)+D-(b-s)r\le a-(b-s)r.                             \tag{6}
$$

**Input on shifts.** Each term $E_{s,j}$ truncated in degrees $\ge c_s$ has a graded equivariant free resolution over $\mathcal S_s$ of length at most $s$, with shifts at position $v$ at most $c_s+v$. We use [Mixed, Sections 3 through 5](../common-roots/Mixed.md#3-a-module-on-the-grassmannian) only for this individual-term bound. In particular its use does not assume that the terms form a resolution after taking invariants.

Here is how the parameters enter that proof. The positive sum above $r$ is $t$, the deficit on positive rows is $D_0$, so $D=t+D_0+rm$. With $s-j$ ordinary sites the negative sum becomes $M_{s-j}=D_0+(s-j-L)r$. At position $v$ of the Grassmannian resolution in Mixed, the slot tensor uses at most $2(q-r)+t+v$ positive and $M_{s-j}$ dual occurrences. After adding the $j$ binary sites the number of unused ordinary sites is at least
$$
             s-M_s-2(q-r)-t-v+(r-1)j,\qquad M_s=D_0+(s-L)r.
$$
These are precisely the bounds in Mixed (4) and (5), with $c_s=r+2(q-r)+t+M_s$. The cohomology and unused-site calculation there bounds the shifts on the term after resolving the Grassmannian equations. It uses neither $z$ nor an upper bound $s\le a$ at this step. Multiplication by a nonzero coefficient polynomial is injective on each term by binary factorization on the sites, so the top Koszul homology in position $s+1$ vanishes. This explains the length bound.

Denote the associated sheaf on $\mathbf P^s$ by $\mathcal E_{s,j}$. For all $c\ge c_s$, its twist by $c$ has no higher cohomology and its sections equal $E_{s,j}(c)$. Indeed in resolution position $v\le s$ all twists are at least $-v$, so have no higher cohomology, and the sections give the original free strands. These identifications are natural for the Koszul maps.

## 4. Two expansions with common coefficients

Take $L\le s\le a$, $u=a-s$, $k=b-s$. Then $0\le u<k\le m<L\le s$. For $0\le i\le k$ let $\pi_i:\mathbf P^{s-i}\times\mathbf P^i\to\mathbf P^s$ multiply binary forms. This is finite flat by [Binary, Section 2](../common-roots/Binary.md#2-the-common-coefficient-space). Define
$$
  Z_{i,j}=H^0\left(\pi_i^\ast\mathcal E_{s,j}
                        \otimes\mathcal O(a+k,s-i)\right),\qquad
                          Z_i=\sum_j(-1)^j Z_{i,j}.                             \tag{7}
$$
The suppressed $s$ is fixed. Since $s-i\ge a-u-k\ge c_s$, there is no higher cohomology in (7). In the pulled back resolution a shift $t$ at position $v$ gives twists $a+k-t,s-i-t\ge-v$. Positive cohomology at a degree at least $v$ vanishes by the two projective-space formulas, including all positive cohomology at position zero. Hence positive total degrees vanish.

The Euler identity for binary forms with common roots, [Binary (3)](../common-roots/Binary.md#1-the-calculation-with-free-coefficients), gives
$$
 \begin{aligned}
       Q_s(b)G(b,u)&=\sum_{i=0}^{u}Z_i G(k+i,u-i),\\
       Q_s(a)G(a,k)&=\sum_{i=0}^{k}Z_i G(u+i,k-i).
 \end{aligned}                                                               \tag{8}
$$
For the first line apply that identity on each free shift $t$ with parameters $(n,p,v,w)=(s,b-t,k,u)$ in its notation. For the second use $(s,a-t,u,k)$. The two common factors in either case are $G(s-i,a+k-t)$ and $G(i,s-i-t)$ interpreted by Euler characteristic at negative twists. The left twists $a-t,b-t$ are at least $-s$, so the Euler terms there coincide with the ordinary graded pieces. Summation over resolutions and then over $j$ proves (8). Both identities are exact, with no assertion so far that $Z_i$ is genuine.
## 5. Locating the virtual terms

For $0\le i\le k$ set
$$
                   T_i=(u+i)(k-i),\qquad t_0=A-B=ab-p-2B.
$$
The product $T_i$ is at most $T_\ast$ in (1). The largest weight of the last factor on the first line of (8), for $i\le u$, is $(k+i)(u-i)\le T_i$.

**Lemma 4.** Under the first two lines of (2), every coefficient of $U_t$ in $Z_i$ with $|t-t_0|\le T_i$ is nonnegative.

**Proof.** At $i=0$ the assertion follows directly from Lemma 3 with $c=a+k$ and the weight estimate below with $i=l=0$. For $i>0$ we construct a second complex computing (7), with nonnegative cochain indices. Put
$$
             \Delta=u+k+i,\qquad d_l=a+k-l\quad(0\le l\le i).
$$
Here $d_l$ refers to a twist in the following construction. On $\mathbf P^i$ there is a rank $i$ quotient bundle $C$ with sequence
$$
 0\longrightarrow U_{s-i}\otimes\mathcal O(-1)
       \longrightarrow U_s\otimes\mathcal O\longrightarrow C\longrightarrow0.
$$
At a binary form $Y$ the first map multiplies by $Y$. In $\mathbf P^s\times\mathbf P^i$ impose that $Y$ divide the form $X$ of degree $s$. This is the zero locus of the universal section of $\mathcal O(1)\boxtimes C$. It is the projective bundle of the displayed kernel, hence $\mathbf P^{s-i}\times\mathbf P^i$ in coordinates $(X/Y,Y)$, of codimension $i$. The section is regular. Projection to the first original factor is $\pi_i$ on the zero locus. The twist $\mathcal O(a+k,-\Delta)$ restricts to $\mathcal O(a+k,s-i)$ there.

Tensor its Koszul resolution by the twist and by $\mathcal E_{s,j}$ from $\mathbf P^s$. Exactness is preserved since the locus is flat over that factor and the resolution is by relatively flat terms. At position $l$ the result has factors
$$
              \mathcal E_{s,j}(d_l)\boxtimes
                      \left(\bigwedge^l C^\vee\right)(-\Delta).
$$
The first has sections $E_{s,j}(d_l)$ and no higher cohomology since $d_l\ge a$. The second has only cohomology of degree $i$. Indeed the exterior sequence for the dual inclusion $C^\vee\to U_s^\vee\mathcal O$ resolves it to the right by sums of line bundles of degrees $-\Delta,\ldots,-\Delta+l$, all at most $-i$ since $l\le i\le k$. The line bundle of degree $-i$ is acyclic and lower twists have cohomology only in degree $i$. Thus
$$
 F_l=H^i\big(\mathbf P^i,(\bigwedge^l C^\vee)(-\Delta)\big)
       \ \subseteq\ \bigwedge^l U_s^\vee\otimes H^i(\mathcal O(-\Delta)).
$$
By Serre duality its highest weights are at most
$$
                 W_l=l(s-l+1)+i(u+k-1).                                      \tag{9}
$$
The exterior contribution uses distinct weights. For the other factor use $\Delta-i-1=u+k-1$.

Taking the one cohomology row of this resolution gives a complex with terms $E_{s,j}(d_l)\otimes F_l$ in degrees $i-l$. It has cohomology $Z_{i,j}$ at zero and none elsewhere by Section 4. The construction is functorial in the sheaf. Combine with the outer differential in index $-j$, giving a double complex. Taking the incidence differential first shows that its Euler character is $Z_i$. Taking the outer differential first, every negative total degree must come from a negative outer degree since $i-l\ge0$. Also the first calculation shows there is no positive total cohomology. Thus negative multiplicities can only come from the negative outer degrees.

By Lemma 3 these disappear for $z\ge m$. Otherwise every binary constituent of negative outer cohomology after tensoring by $F_l$ has highest weight at least
$$
                       s d_l-p-2(q+(s-L)d_l)-W_l .                             \tag{10}
$$
This formula also holds for $i=l=0$ with $W_0=0$. A highest weight in (10) could be at most $t_0+T_i$ only if
$$
 \begin{aligned}
 B &\le q+(s-L)d_l+\tfrac12(ab-s d_l+W_l+T_i)\\
   &=q+a(b-L)-L k+L l-\binom l2+i k-\binom{i+1}2\\
   &\le q+a(b-L).
 \end{aligned}                                                               \tag{11}
$$
Indeed $ab-s d_l=uk+sl$, $L l-\binom l2$ increases up to $k<L$, and $ik-\binom{i+1}2\le\binom k2$. This contradicts the second line of (2). The desired coefficients in the Euler character therefore come entirely from degree zero.
## 6. From binary weights to multiplicities

We need to compare the two last factors in (8) for $1\le i\le u$. Their difference in target minus source order is
$$
                         D_i=G(u+i,k-i)-G(k+i,u-i).
$$

**Lemma 5.** Every weight coefficient of $D_i$ is nonnegative. For even $g$ all highest weight multiplicities are nonnegative as well.

For even $g$, binary reciprocity and the Vandermonde identify the two factors with exterior powers of orders $u+i$ and $u-i$ of $U_{u+k-1}$, respectively. This space has an invariant symplectic form. Wedge multiplication by the $i$th power of its inverse gives an injection since $2u\le u+k$, as in [Binary, Section 3](../common-roots/Binary.md#3-comparing-the-remaining-factors).

For odd $g$ write $u+k=2d-1$. By reciprocity we can replace $u+i$ by $\min(u+i,k-i)$, which is at least $u-i$ and at most $d-1$. Telescope over adjacent differences. For $1\le j\le d-1$ let $x$ count steps of two down from weight $j(2d-1-j)$. The centered weight polynomial of the adjacent difference is
$$
 \begin{aligned}
  \genfrac{[}{]}{0pt}{}{2d-1}{j}_x - x^{d-j}\genfrac{[}{]}{0pt}{}{2d-1}{j-1}_x
                     &=\frac{1-x^{d-j}}{1-x^d}\genfrac{[}{]}{0pt}{}{2d}{j}_x .
 \end{aligned}                                                               \tag{12}
$$
Here the brackets denote Gaussian binomials. The identity follows by putting both terms over $1-x^{2d}$ and cancelling $1+x^d$. On the right, the Gaussian binomial is the weight polynomial of $G(j,2d-j)$, so its coefficients are nondecreasing through degree $\lfloor j(2d-j)/2\rfloor$ by the decomposition into binary strings. This extends past the center of the left side. Multiplication by $1-x^{d-j}$ gives nonnegative coefficients up to that center, and expansion of $(1-x^d)^{-1}$ preserves them there. Symmetry of the left side proves nonnegativity everywhere.

**Why the distance from the middle matters.** For a symmetric virtual character $D'$ write $w_t(D')$ for the coefficient of weight $t$. For any $v,t\ge0$,
$$
             [U_t](U_v D')=w_{t-v}(D')-w_{t+v+2}(D').                           \tag{13}
$$
Subtract consecutive weights of the convolution to see this. If $t$ is at least the largest weight of $D'$, the second term vanishes. Thus for $t=t_0$ the multiplicities of $U_vD_i$ at $U_t$ are nonnegative whenever the third line of (2) holds. For odd gap we need the distance condition because weight positivity alone need not imply a genuine character. For instance $G(2,1)-G(3,0)=U_2-U_0$.

**Completion of the comparison.** At fixed $s\le a$ subtract the two lines of (8) in target minus source order. The $i=0$ terms cancel by binary reciprocity. At $i\le u$, only constituents of $Z_i$ with $|v-t_0|\le T_i$ can contribute, by the Clebsch–Gordan rule. They have nonnegative coefficients by Lemma 4, and their products with $D_i$ have nonnegative multiplicity at $U_{t_0}$ by Lemma 5 and (13). At $i>u$ there is just the target factor of largest weight $T_i$, so the same window in Lemma 4 suffices.

For $a<s\le b$, only $Q_s(a)G(a,b-s)$ appears in (4). If $z<m$ every constituent coming from negative cohomology has highest weight at least
$$
          sa-p-2(q+(s-L)a)-a(b-s)=ab-p-2(q+am)>t_0
$$
by Lemma 3 and (2). If $z\ge m$ there is no negative cohomology. Hence these terms contribute nonnegatively as well. This proves Theorem 1.

**Scope.** The finite criterion depends on the earlier resolution bounds for the individual Koszul terms. It does not require the common root quotient to have an exact resolution for every transverse shape. It gives no general control when the deviation from every even width is large or when both tests in the second line of (2) fail. The unrestricted conjecture remains open here.
## 7. A strict comparison and a negative intermediate coefficient

The same calculation can give useful comparisons even when the alternating sums are not honest characters. We record two exact tests. The [calculation of the layers](incidence.py) uses the section formulas. The [second extraction](endpoints.py) uses zero reference width and transposed transverse letters.

**A positive difference.** For $a=13$, $b=14$ take
$$
              \lambda=(120,43,3,2^8),\qquad r=2 .
$$
Here $L=11$, $m=3$, $z=1$, $D=7$. The first cost of (2) is exactly $13$, the threshold on the second row is $42$, and $A-B=77$. The multiplicities are
$$
                         S=1{,}040{,}100,\qquad T=3{,}792{,}950 .
$$

**An actual sign in the Euler sum.** Take $a=15$, $b=16$, $s=15$ and $\nu=(3,2^9)$, so $L=12$, $p=21$. At $i=0$ in (7) one has $Z_0=Q_{15}(16)$. The multiplicities of $U_{205}$ in the four terms $E_{15,j}(16)$ in order are
$$
                         29,\qquad40,\qquad10,\qquad0 .
$$
Thus $[U_{205}]Z_0=-1$. The corresponding second row is $7$, outside the range $B>63$ supplied by (2). Here the layer $i=0$ cancels between the two orientations in (8). This example rules out replacing every $Z_i$ by an honest character without a weight restriction. It gives no counterexample to the ordinary comparison.

**Details for checking the integers.** For the second extraction of these four terms, sum ordinary coefficients on $15-j$ sites at second rows $7-\sum_{e\in I} e$, over $j$-subsets $I$ of $\{0,\ldots,16\}$. Terms with second row below three are zero. This is (13) with the exterior weights $16j-2\sum_{e\in I}e$, since the reflection term vanishes at weight $205$. The transposed lower diagrams in the two examples are $(9,9,1)$ and $(10,10,1)$. The extraction uses the [subset character formula](../fixed-columns/Fixed.md#2-the-exact-character-and-its-positive-groups) with $c=0$.

For the layer calculation the [mixed character routines](../common-roots/mixed.py) compute the site characters entering $Q_s$. For $i>0$ the incidence factors are
$$
              F_l=\sum_{j=0}^l (-1)^j
                \bigwedge^{l-j} U_s\ G(s-i,j)\ G(i,\Delta-j-i-1),               \tag{14}
$$
taking $G(i,-1)=0$. This is the rightward exterior resolution in Section 5. Sum $(-1)^{i-l} Q_s(d_l)F_l$ over $l$ to recover (7). The [record](incidence.txt) checks both lines of (8) and both endpoints of (4) on six profiles. These finite calculations verify instances of the formulas and do not replace the proof.
