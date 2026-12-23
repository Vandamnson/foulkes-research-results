# Consecutive drops of two in the ordinary Foulkes comparison

Research draft of 23 December 2026. Work over $\mathbb C$. The proof and its dependencies await independent mathematical review. The unrestricted conjecture remains open.

## 1. Statement

Write $\lambda=(A,B,\nu)\vdash ab$, $b>a$, $4\le L=\ell(\lambda)\le a$, $p=|\nu|$, $q=\nu_1\ge3$, and
$$
        S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Throughout assume
$$
                           2B\le L(L-2q).                                      \tag{1}
$$
The drops are $g_v=\nu_v-\nu_{v+1}$ for $1\le v<L-2$. Neither $B-q$ nor the last part is counted.

**Theorem 1.** Under (1), if all $g_v\le2$, then $T\ge S$. More generally the following three conditions together suffice, whenever the indicated indices exist.
$$
          g_v\le3,\qquad g_v+g_{v+1}\le4,\qquad
                    g_v+g_{v+1}+g_{v+2}\le6.                                \tag{2}
$$
There is no spacing condition for drops of two. For $q=4$ the sum of all drops is at most three, so (1) already suffices. Section 7 gives a family with $N$ consecutive drops of two and strict inequality for all $N\ge4$. Section 8 gives a second strict family at every gap with $L=a/2$.

The [preceding argument](../binary-drops/Drops.md), denoted by D, used a weight inequality to exclude every differential between different shear degrees. The inequality could become an equality at drops $(2,1)$ and reverse at $(2,2)$. We calculate what happens to the filtered representations when these differentials are allowed to have any possible rank. The proof uses [the three-correction calculation](../binary-triples/Triples.md), denoted by R.

For a precise version use the interval $I_v$ from D. Keep $\nu_{v+1}\le h<\nu_v$ when
$$
 \begin{aligned}
 \rho_{v,h}&=(\nu_1-1,\ldots,\nu_v-1,h,\nu_{v+1},\ldots,\nu_{L-2}),\\
 |\rho_{v,h}|&\ge2(L-1)+\#\{i:(\rho_{v,h})_i=1\}.
 \end{aligned}
$$
Write $P_j=\binom{j+1}2$. For nonempty intervals at $u<v$ define
$$
       l=v-u+1,\qquad E=\max I_u-\min I_v+l-1-P_l .
$$

**Theorem 2.** Under (1) assume $|I_v|\le3$ for all $v$, and for all such pairs assume
$$
           E\le \begin{cases}1&l=2,3,\\ 0&l=4,\\-1&l\ge5.\end{cases}           \tag{3}
$$
Then $T\ge S$.

**Theorem 1 from Theorem 2.** The difference of endpoints is at most $\sum_{j=u}^v g_j-1$. For two and three indices use (2). For four indices use two pairs. For $l\ge5$ the sum is at most $2l+1$ by grouping pairs and at most one single drop. Now $2l\le\binom l2$. This proves (3). $\square$

## 2. The filtration to be followed

Use [D, Section 2](../binary-drops/Drops.md#2-taking-the-two-cohomologies-in-order), including its good truncation in shear degree and the spectral sequence **before incidence**. The case $q=3$ already follows from [the tableau theorem](../binary-tableaux/Tableaux.md#1-a-comparison-beyond-termwise-positivity), so take $q\ge4$. Write $U_n=\operatorname{Sym}^n\mathbb C^2$. For $s$ total sites, $c\ge a$ and $m$ symmetric sites the first page at $(-J,v)$, $J=s-m$, is
$$
              \bigwedge^J U_c\otimes H^v_\nu(m,c),\qquad 1\le v<L-2 .
$$
Here $H^v_\nu$ takes cohomology for the shears adding the first two letters to the remaining letters, then extracts the transverse type $\nu$. The first differential is the outer Koszul differential multiplying one exterior argument into the symmetric sites. Later page arrows have the form
$$
                     (v,m)\longrightarrow (v-l+1,m+l),\qquad l\ge2 .          \tag{4}
$$
The total degree at the source is $v+m-s$. Consider all $s\ge0$, including $s>b$. The maps on every page are natural for the coefficient multiplication raising $c$ and for contraction by arbitrary elements of $U_c^\vee$ lowering $s$ and $J$ together, up to the Koszul signs. These assertions and the comparison after the last page are the inputs of D. We do not assume degeneration in (4).

At $(v,m)$ the filtration factors used below are indexed by $h\in I_v$ and a triple $[k,t,\sigma]$. Put
$$
 \begin{aligned}
       M&=m+t,\qquad w=h-v+\sigma,\qquad j=s-M,\\
       \mathcal L_k(M,w)_{s,c}
            &= U_{Mc-p-2w-kj}\otimes\bigwedge^j U_{c-k}.                      \tag{5}
 \end{aligned}
$$
Take zero outside $0\le j\le c-k+1$. All nonzero factors have $m\ge L$. A layer means a family (5) tensored with a fixed finite multiplicity space. We specify filtrations **from subobject to quotient**. All filtrations, kernels and quotients in the proof respect both operations above. Exact sequences are taken at each $s,c$.

The initial filtration on page two comes from computing the outer cohomology at fixed $v$. It has decreasing $h$, and the possible triples, with zero multiplicities allowed, are
$$
 \begin{array}{c|l}
 k&(t,\sigma)\\ \hline
 1&(0,0)\\
 2&(0,0),(1,1)\\
 3&(0,0),(1,1),(1,2),(2,3)\\
 4&(1,1),(2,5).
 \end{array}                                                                 \tag{6}
$$
Here is the ordering information we need. For one $h$ there is just the order-one layer. For two use [R (9)](../binary-triples/Triples.md#4-the-filtered-outer-cohomology), with the $t=0$ layer first and $t=1$ last. For three use [R (10)–(13)](../binary-triples/Triples.md#5-the-second-differential). At the lowest $h$, $\ker f$ there has the order-two and order-three terms at $t=0$ in direct sum. The quotient $\ker\theta$ has $t=1,\sigma=1$ at orders $2,3,4$ in direct sum. At the highest $h$, $\operatorname{coker}\theta$ has $[2,0,0],[3,1,2],[4,2,5]$ in direct sum, followed by $\operatorname{coker}g$ with $[2,1,1],[3,2,3]$ in direct sum. The middle $h$ uses (9) of R. These direct sums use only complements for constant matrices in R. In particular an extension between two successive pieces of a filtration is allowed to be nonsplit.

## 3. Restrictions and natural maps

Recall the polynomial model of [R, Section 2](../binary-triples/Triples.md#2-families-of-binary-representations). For (5) use an argument $X$ of degree $D_0=Mc-p-2w$ and alternating arguments $Y_i$ of degree $c$, with divisibility by all $[X,Y_i]^k$, using brackets for determinants. For $j>0$ divide by the first such power and set $Y_1=X$. At $j=0$ take the zero map. This gives
$$
 0\longrightarrow\mathcal L_{k+1}(M,w)\longrightarrow\mathcal L_k(M,w)
 \xrightarrow{\partial_k}\mathcal L_{k+1}(M+1,w+k)\longrightarrow0 .           \tag{7}
$$
As in R, alternation gives the additional brackets and the exterior sequence for evaluation on the line proves surjectivity. The degree bounds needed here are checked in Section 6. We also write $\partial_k$ for its composition with inclusion in the order-$k$ target. Refining a layer by (7) replaces $[k,t,\sigma]$ in order by
$$
                    [k+1,t,\sigma],\qquad [k+1,t+1,\sigma+k].                  \tag{8}
$$

For an equivariant natural map $\mathcal L_k(M,w)\to\mathcal L_{k'}(M+\delta,w+e)$ with $\delta\ge0$, the first possible target index $s=M+\delta$ determines the map at all $s$ by contraction. At that first index equivariance requires
$$
                   e\ge k\delta+\binom{\delta}2 .                              \tag{9}
$$
For $\delta=0$ one needs $e=0$. When $k'=k$, the cases $(\delta,e)=(0,0),(1,k)$ give the identity and $\partial_k$, respectively, tensored with constant matrices. This follows exactly as in [R, Lemma 3](../binary-triples/Triples.md#3-restrictions-on-maps). The top component has multiplicity one at the first index, and multiplication by the product of the first coordinates identifies the matrices at successive $c$.

We need the following further vanishing, also for $k=3,4$,
$$
       \operatorname{Hom}\big(\mathcal L_k(M,w),
                    \mathcal L_{k+1}(M+1,w+k+1)\big)=0                         \tag{10}
$$
for the same equivariance and naturality. With one free argument, after removing the $k$ brackets, the map would be a matrix times the first transvectant on degrees $D_0-k,c-k$. With two free arguments use
$$
  [X,Y]^k[X,Z]^k[Y,Z]X_0^{D_0-2k}Y_0^{c-k-1}Z_0^{c-k-1}.
$$
Contraction in $Z$ forces the same transvectant in $X,Y$ after division by $[X,Y]^k$. Evaluate at $X=Y=(1,0)$. The differential operator $\partial_{X_0}\partial_{Y_1}-\partial_{X_1}\partial_{Y_0}$ gives
$$
                         \big(k(c-k)-(D_0-k)\big)Z_1^k Z_0^{c-k}.
$$
The scalar is nonzero by Section 6. The required $(k+1)$st power of $Z_1$ is absent, so the matrix vanishes. This proves (10).

## 4. Which layers can communicate

At page $l=2,3,4$ put $k=l+1$. We process that page when $q\ge\binom l2+3$, so the respective thresholds are $4,6,9$. The remaining pages will be excluded by weight. Refine (5) using (8) until its order is at least $k$, with one exception. At a row $v<l$ only refine the pieces with $t=0$, stopping on each branch as soon as $t>0$. This row can only be a target on the current page. The exception ensures that $t\le v+1$.

At a source row write $h_0=\min I_v$. At its target row write $h_1=\max I_u$. Use these four types, with the indicated $h$ left as an argument,
$$
 \begin{array}{c|c}
 \text{source}&\text{target}\\ \hline
 X(h)=[k,l-1,P_{l-1}]&Z(h)=[k,0,0]\\
 Y(h)=[k,l,P_l]&W(h)=[k,1,l].
 \end{array}                                                                 \tag{11}
$$
We claim that every possible nonzero map between individual layers in (4) is in the following list.
$$
 \begin{array}{c|c|c}
 E&\text{arrow}&\text{map apart from multiplicities}\\ \hline
 0&Y(h_0)\to Z(h_1)&1\\
 1&Y(h_0+1)\to Z(h_1),\quad Y(h_0)\to Z(h_1-1)&1\\
 1&X(h_0)\to Z(h_1),\quad Y(h_0)\to W(h_1)&\partial_k .
 \end{array}                                                                 \tag{12}
$$
Omit missing layers. Here and below $1$ means that the parameters $M,w$ and orders in (5) agree. In particular $E<0$ leaves no arrow.

We give the verification together with the induction data needed after a page. Besides preserving previous labels, a page with $E=1$ can produce only the following additional triples, as Section 5 proves.
$$
 \begin{array}{c|l}
 \text{kernel}&[k+1,l-1,P_{l-1}],\ [k+1,l,P_l],\ [k+2,l,P_l]\\
 \text{cokernel}&[k+1,1,k],\ [k+1,2,2k-1],\ [k+2,2,2k+1].
 \end{array}                                                                 \tag{13}
$$
An $E=0$ operation only changes multiplicities. For the order of layers, $h$ is weakly decreasing from subobject to quotient. At each $h$, $Z(h)$ is a single initial layer, and for a source $Y(h)$ is a single final layer, with zero multiplicity allowed. There can be several intervening layers of type $X$ or $W$. We will preserve these endpoint properties in the induction.

Here are details of the check. For page two the endpoint assertions follow from (6) and (8). For instance in a direct sum at the last position combine all copies with $[3,2,3]$ after refinement, putting them last. Starting the next page, only an initial $t=0$ layer can give the new $Z$. Only the old final $Y$ can give the new $Y$ in a source row. Indeed to reach $[l+1,l,P_l]$ there, the preceding order-$l$ parent is $[l,l-1,P_{l-1}]$. The extra labels of (13) on the preceding page have $t\le l-1$ and order at least $l+1$. In a source row all earlier refinements have been full. This proves the assertions on refinement once Section 5 gives preservation at the end of a page.

For a source triple $[K,t,\sigma]$ and target $[K',r,\tau]$ the first target index is $s=m+l+r$. Thus $\delta=l+r-t$ and the necessary inequality (9) becomes
$$
        \sigma+K(l+r-t)+\binom{l+r-t}{2}
       \ \le\ P_l+E+\tau-(h-h_0)-(h_1-h').                                   \tag{14}
$$
Here $h$ is from the source and $h'$ from the target. Every triple has $\sigma$ a sum of $t$ distinct numbers in $1,\ldots,K-1$, by (6), (8) and (13). In particular $\sigma\ge P_t$. At the source $t\le l$ and $K\ge l+1$. The left side is at least $P_{l+r}$, with excess
$$
              (\sigma-P_t)+(K-1-t)(l+r-t).                                    \tag{15}
$$
For reference, the upper bounds on $\tau$ after the indicated refinement are
$$
 \begin{array}{c|rrrrr}
 l\ \backslash\ r &0&1&2&3&4\\ \hline
 2&0&2&5&-&-\\
 3&0&3&7&6&-\\
 4&0&4&9&9&10 .
 \end{array}                                                                 \tag{16}
$$
Indeed a full refinement to order $k$ has maximum sum $kr-P_r$. Previously larger orders keep their labels. For $l=2$ the extra terms are the last line of (6). At $l=3,4$ use the extra terms (13) of the preceding pages. Refining only $t=0$ cannot increase an upper bound in this table. In the $r=1$ column equality $\tau=l$ has order $k$. The kernel changes in (13) on the current page respect the same target bounds. They affect $X,Y$ at that position and leave $Z,W$ unchanged.

For $r\ge2$, (16) gives $P_{l+r}>P_l+E+\tau$. For $r=1$ the only possibility is $E=1$, $\tau=l$, $h=h_0$, $h'=h_1$, with zero excess in (15), hence $t=l$, $K=k$, $\sigma=P_l$. This is the last arrow of (12).

For $r=0$ and $t\le l-1$ the excess is at least $(l-t)^2$. Equality at one requires $X(h_0)$, $Z(h_1)$ and $E=1$. When $t=l$ the site indices agree, so the offsets must agree. In a source row $t=l$ gives $Y(h)$ except for $[4,2,5]$ on page two, which has excess two. Thus only the identity cases in (12) remain. This proves the claim on individual layers. The same check works when the target has already been replaced by the kernel of its own outgoing map, since the kernel changes above do not change $Z,W$.

## 5. Passing through the extensions

It remains to calculate with filtered objects. A map whose every pair of layers has zero Hom is zero, by the short exact sequences of the filtrations. We will use this observation repeatedly. We also use two elementary consequences of the snake lemma. To compute a map out of a filtered source, first map the subobject to the target, then map the quotient to the resulting cokernel. This filters the kernel by the two kernels. Dually one can first project to a quotient of the target, then map the resulting kernel to the target subobject. This filters the cokernel by the two cokernels. All these operations are natural for the two operations in Section 2.

On one page process arrows in increasing order of the **source** row $v$. Thus the target has already been replaced by the kernel of its outgoing map, and the source is still unchanged. The page differential squares to zero, so this is legitimate. Each position has at most one incoming and one outgoing arrow. Its eventual entry on the next page is the quotient of that kernel by the incoming image.

For $E<0$ there is no map. For $E=0$ the only map factors through the last source layer $Y(h_0)$ into the first target layer $Z(h_1)$. It is the identity tensored with a constant matrix. This only changes multiplicities at the two ends.

Let $E=1$. Denote the full source by $S_*$ and its last quotient by $Y=Y(h_0)$. Denote the current target by $T_*$ and its first subobject by $Z=Z(h_1)$. There is a diagram with exact rows
$$
 \begin{array}{ccccc}
 U &\longrightarrow&S_*&\longrightarrow&Y\\
 \downarrow f&&\downarrow &&\downarrow g\\
 Z &\longrightarrow&T_*&\longrightarrow&V .
 \end{array}                                                                 \tag{17}
$$
Indeed $U\to V$ vanishes by (12). Use $f,g$ as follows.

* **The map $f$.** Work through $U$ from its subobject end. The only possible layers mapping to $Z$ are $Y(h_0+1)$ by identity and $X(h_0)$ by $\partial_k$. All the identity operations come first. They just lower the available multiplicity of $Z$. Each order-$k$ restriction gives, on the copies of nonzero matrix rank, the kernel $[k+1,l-1,P_{l-1}]$ and replaces the corresponding $Z$ in the cokernel by
$$
                            Z^+=[k+1,1,k]\quad\text{at }h_1 .
$$
No remaining source layer of $U$ maps into $Z^+$. Indeed it is at $h_0$, and in (14) with $r=1,\tau=k$ the allowed excess is at most one. A layer with $t\le l-1$ has excess at least two by (15). At this $h_0$ the only other possibility with $t=l$ in $U$ is the exceptional page-two label with excess at least two. Consequently $\operatorname{coker}f$ is a direct sum of copies of $Z$ and $Z^+$. This follows step by step by taking complements in the constant multiplicity space of the remaining $Z$.

* **The map $g$.** Work through $V$ from its quotient end. Identity operations to $Z(h_1-1)$ precede the order-$k$ restrictions to $W(h_1)$. After such a restriction the affected copies of $Y$ are replaced in the kernel by
$$
                            Y^+=[k+1,l,P_l]\quad\text{at }h_0 .
$$
These have no further map to $W(h_1)$ since $\delta=1$, $e=k<k+1$. The weight test still excludes all other remaining layers, since raising the source order only increases the left side of (14). Thus $\ker g$ is a direct sum of $Y$ and $Y^+$ copies. The changed cokernel layers in $V$ are $[k+1,2,2k-1]$, by (8).

The snake lemma for (17) leaves a map
$$
                   \theta:\ker g\longrightarrow\operatorname{coker} f .        \tag{18}
$$
Neither source type maps to $Z$ because the site indices agree and the offset difference is one. For $Z^+$ the site increment is one and the offset increment $k+1$. The component from $Y$ is zero by (10). From $Y^+$ it is $\partial_{k+1}$ tensored with a constant matrix. The new kernel and cokernel types are $[k+2,l,P_l]$ and $[k+2,2,2k+1]$, respectively.

This proves exactly (13). The kernel of the middle arrow of (17) has $\ker f$ as subobject and $\ker\theta$ as quotient. In the latter direct sum put all remaining $Y$ copies last. The cokernel has $\operatorname{coker}\theta$ as subobject and $\operatorname{coker}g$ as quotient. Put all remaining $Z$ copies first. At the other $h$ only the identity operations changed the corresponding endpoints. This preserves the ordering used in Section 4, including the unchanged initial layer at each source $h$ and the unchanged final $Y$ at each receiving $h$ in a row that is also a source. In fact $X$ and $W$ have different labels even at $l=2$. The filtrations are obtained without splitting (17), and their multiplicities are independent of $s,c$.

This finishes the induction for the pages processed in Section 4. On any later page $l$ one has $E<0$ by (3) or $q-2<\binom l2+1$. For a target layer in the last processed row of (16), including the new cokernels (13), we have
$$
                    \tau\le P_{l+r}-P_l .
$$
For the first omitted page $l=3,4,5$ the largest possible $\tau$ at $r=1,2$ is respectively $(3,7),(4,9),(4,9)$, and the columns $r\ge3$ already satisfy the bound. The right side is nondecreasing with $l$. At the source the lower bound $P_{l+r}$ in (14) uses only $\sigma\ge P_t$ and $K\ge t+1$ in (15), still valid here. Hence all later maps vanish.

## 6. Parameter bounds and the comparison

All the families used above satisfy
$$
 \begin{gathered}
       m\ge L,\qquad 1\le k\le q,\qquad t\le v+1,\qquad
       2\sigma\le4+tq,\\
       w\ge-(L-2),\qquad p+2w\le Mq,\qquad p+w\le Mq.                         \tag{19}
 \end{gathered}
$$
Indeed (6) has these bounds for $q\ge4$. Each refinement at page $l$ uses orders at most $l$ in (8), with $2l\le q$. At a source $t\le l\le v$ after refinement, and at a target-only row the extra restrictions produce only $t=1$. The additional triples (13) require $E=1$, hence $q\ge\binom l2+4$, giving $q\ge5,7$ at $l=2,3$ respectively. Direct substitution verifies the first line of (19) for these triples, since their maximum shift for $t=2$ is $2l+3$ and the kernel triples have $t\le l$ at a source. Finally $p\le(L-2)q$, $h-v\le q-2$ give the second line.

In particular for every $c\ge a$,
$$
       D_0-kc\ge(M-k)c-Mq\ge L(L-k-q)>0 ,
$$
since $L>2q$. Hence the string in (5) exists for all $0\le j\le c-k+1$, the twist in the kernel of (7) is nonnegative whenever the kernel is nonzero, and the witness and scalar in (10) are valid. For $s\le a$ all degree hypotheses of [the simultaneous incidence theorem](../binary-incidence/Incidence.md#2-a-vanishing-theorem-for-higher-orders-of-divisibility) follow from (19).

We now apply [D, Section 4](../binary-drops/Drops.md#4-returning-to-multiplicities) to the resulting filtration of total cohomology before incidence. For clarity, the argument there needs a filtration by (5) compatible with coefficient multiplication, uniform as $s,c$ vary, and the degree bounds. Degeneration on page two in D was used only to produce such a filtration. Here convergence at each $s,c$ and Sections 4–5 supply it. There are only finitely many nonzero terms for each $s$. A factor at total degree $v-t-j$ has
$$
                          R_0=v+1-t\ge0 .
$$
The simultaneous incidence theorem excludes incidence cohomology of degrees at least two on the required weight interval, also for extensions. Hence in the signed sum on negative total degrees we may use incidence Euler characters as a lower bound. The term left out is incidence degree one of the prior degree $-1$ with **positive** sign, as in [R (14)](../binary-triples/Triples.md#6-incidence-after-the-outer-calculation). Above $a$ sites there is no incidence step. In the highest-weight difference used to restore the two orientations, the long string has no far endpoint in range because
$$
         Mc-p-2w-kj-(B-w)\ge L(L-k-q)-B\ge L(L/2-k)>0 .
$$

Explicitly let $G(H,W)$ count partitions in an $H$ by $W$ rectangle by area, taking zero for negative sides. Write $F_{r,k}(H,W)$ for the same count restricted to at least $r$ distinct sizes $\ge k$, with weight $\binom{d-1}{r-1}$ when there are $d$ such sizes. The lower bound for $T-S$ is a sum over final copies of
$$
 [x^{B-w}]
 \begin{cases}
  F_{R_0,k}(b-M,a)-F_{R_0,k}(a-M,b),&R_0\ge1,\\
  G(k-1,b-M)-G(k-1,a-M),&R_0=0 .
 \end{cases}                                                                 \tag{20}
$$
This is the alternating sum [R (15)](../binary-triples/Triples.md#7-the-comparison-for-each-family) starting at $j=R_0$. The first case is nonnegative by [the marked-part comparison](../binary-jets/Jets.md#5-the-alternating-sums-in-the-ordinary-comparison) since $M\ge k-1$, and the second by inclusion. This proves Theorem 2. $\square$

## 7. A surviving term and strict inequality

Under the hypotheses of Theorem 2 one lower bound in (20) can be read off without any ranks. Suppose $q\ge4$, the last positive drop is at $v$ and it has size one or two. Take $h=\nu_{v+1}$ at that drop and assume it passes the size test. Use the centered multiplicity
$$
  I_m(\rho)=\dim(\mathbf S_\rho E_m)^{\mathfrak S_m},\qquad
  E_m=\{(x_1,\ldots,x_m):\textstyle\sum x_i=0\},\qquad \rho=\rho_{v,h}.
$$
At each $m\ge L$ the initial layer with $t=0$ at this $h$ has multiplicity $I_m(\rho)-I_{m-1}(\rho)$ by [R (7)–(9)](../binary-triples/Triples.md#4-the-filtered-outer-cohomology). No smaller $h$ can map to it. There is no higher shear row to supply an incoming arrow in (4) in the truncated calculation, and no outgoing operation changes $t=0$. Thus all these copies at $t=0$ persist, with final order $k=3,4,5$ according as $4\le q<6$, $6\le q<9$ or $q\ge9$.

Take an integer $N\ge4$ and set
$$
 \begin{aligned}
 L&=10N,\qquad a=11N+1,\qquad b=11N+2,\qquad z=N+3,\\
 \nu&=(2N+3,2N+1,\ldots,5,3,2^{L-N-3}),\\
 B&=4N+9+\binom z2,\qquad A=ab-B-|\nu|.
 \end{aligned}
$$
There are $N$ drops of two, then a drop of one. We have $A\ge B$, $q=2N+3$ and $2B=N^2+13N+24\le10N(6N-6)$, so (1) holds.

First, $S>0$. Let $[I]$ denote the leading determinant of height $|I|$ on columns indexed by $I$ in increasing order, and $X_i$ the first coordinate of column $i$. Use
$$
 \begin{aligned}
     H_d&=\sum_{|I|=d}[I]^2\prod_{i\notin I}X_i^2,\\
     J_z&=\sum_{|I|=z}[I]\prod_{i<j,\ i,j\in I}[i,j]\prod_{i\notin I}X_i^z .
 \end{aligned}
$$
Both are highest polynomials symmetric in the $a$ columns. For $J_z$ the alternating signs cancel. Every summand is positive at columns $(1,y_i,\ldots,y_i^{L-1})$ with distinct increasing real $y_i$, by the Vandermonde determinant. Put $d_j=2+\#\{i:\nu_i\ge2j\}$ and form
$$
          J_z H_2^{N+3}\prod_{j=1}^{N+1}H_{d_j}.
$$
It has degree $5N+11\le b$ at each site. The paired columns supply the even parts of $\nu$ rounded down. The determinant in $J_z$ adds one to its first $N+1$ parts. The second part is $1+\binom z2+2(N+3)+2(N+1)=B$. Padding by the product of the $X_i$ to the remaining power gives a nonzero source vector of the stated weight.

For strictness take $v=N+1$, $h=2$, $m=L$. The shape $\rho$ has length $L-1$ and all its parts are even and at least two. Its increment is positive. Indeed the centered quadratic sums of $L$ points in $L-1$ letters form a Gram matrix, and the product of its leading minors of size $j$ to powers $(\rho_j-\rho_{j+1})/2$ is a symmetric highest polynomial, with a zero appended to $\rho$. On the centered rows $e_i-e_L$ the minors are $j+1$, so it is nonzero. At $L-1$ sites the length is too large. Thus the first case of (20) occurs with
$$
          R_0=N+2=b-L,\quad k=5,\quad w=1-N,\quad a-L=R_0-1 .
$$
The subtracted rectangle is too short. In the positive rectangle take the $R_0$ distinct sizes $5,6,\ldots,5+R_0-1$ and increase the largest by $N$. These are at most $a$ and have sum $5R_0+\binom{R_0}2+N=B-w$. This proves $T>S>0$.

The [exact calculations](ordinary.txt) also evaluate this surviving term across all $m$ in smaller examples. The argument does not treat every larger drop or remove (1).

## 8. A strict family with half the rows missing

The last example made the subtracted rectangle empty for one term. Here both rectangles contribute to the polynomial, and we obtain strictness for **every** $b>a$ with the same $B,\nu$.

We first record an explicit part of the marked-part difference. Suppose $a-M\ge r\ge1$ and $M\ge k\ge1$. Set
$$
             n=a-k-r+1,\qquad C_0=rk+\binom r2 .
$$
Then coefficientwise
$$
 F_{r,k}(b-M,a)-F_{r,k}(a-M,b)
       \ \succeq\ x^{C_0+n}\,G(n,r-1)G(M-k,a-M-r+1).                            \tag{21}
$$
Indeed in [the marked-part proof, Sections 3–4](../binary-jets/Jets.md#3-splitting-at-the-largest-part), put $H=a-M$, $W=a$, $h=H-r$, $w=n$. The comparison splits into nonnegative differences for $j=1,\ldots,b-a$. Keep $j=1$. Equations (5)–(6) there give a lower bound $x^{C_0+h+1}P_{0,1}(h)$ in that paper's notation. In its [reversal identity (7)](../binary-jets/Jets.md#4-pairing-after-reversal) every term is nonnegative. Keep $\ell=h+1\le n$, where the subtracted factor vanishes. Reversing back gives $x^{n-h-1}G(n,r-1)G(n-h-1,h+1)$ inside $P_{0,1}(h)$. Now $n-h-1=M-k$, proving (21).

For integers $N\ge16$, even $a\ge100N^2$, and arbitrary $b>a$, put
$$
 \begin{aligned}
       L&=a/2,\quad z=N+3,\quad D=\lfloor a/N\rfloor,\\
       \nu&=(4N+1,4N-1,\ldots,2N+1,(2N)^{L-N-3}),\\
       B&=4N+1+\binom z2+aD,\qquad A=ab-B-|\nu| .
 \end{aligned}                                                                \tag{22}
$$
Then $T>S>0$. In fact $q=4N+1<a/100$ and $p=2N(L-2)+(N+1)^2<a^2/100$. Since $4N+1+\binom z2\le N^2$ for $N\ge16$, we have $2a<B-(N-1)<B<a^2/12$, proving dominance and (1). Again there are $N$ drops of two followed by one of size one.

For positivity take $J_z$ and the product of $H_{d_j}$ for $1\le j\le 2N$ as in Section 7, using the present tail to define $d_j$. Multiply by the $D$th power of
$$
                 \sum_{\text{perfect matchings }P}
                         \prod_{\{i,j\}\in P}[i,j]^2 .
$$
This last sum has degree two at every site and weight $(a,a)$, and is positive at the same real columns. The second part of the product is $B$, its tail is $\nu$ and its degree $z+4N+2D$ at each site is at most $b$. Padding as before proves $S>0$.

At the last drop take $v=N+1$, $h=2N$, $m=L$. Again $\rho$ has all parts even, so we have a surviving copy by Section 7. Here $r=R_0=N+2$, $w=N-1$, $k=5$, and $M=L$. In (21) the initial exponent is $C_0+n<2a$, while the second Gaussian has degree
$$
                          (L-5)(a-L-r+1)\ge a^2/9 .
$$
Every integer area from zero to the area of a rectangle is realized by filling full rows and then one partial row. Thus (21) is positive at $B-w$, proving strictness.

For an explicit overlap check set $a=2^N,b=a+1$ in (22). Then $B\sim a^2/N$, $p\sim aN$ and $b-L=a/2+1$. The second row is below each fixed positive fraction of $a^2$ eventually. For every fixed number of columns the excess beyond them is asymptotic to $aN$, so the [fixed-column allowance](../extra-columns/Extra.md#1-the-comparison) does not apply. Neither alternative of the [binary diagonal corollary](../binary-diagonal/Diagonal.md#1-the-comparison) holds. In D the first two drops have intact intervals and violate the separation bound. These are comparisons with particular earlier sufficient conditions. We make no claim of priority or of disjointness from all other results.
