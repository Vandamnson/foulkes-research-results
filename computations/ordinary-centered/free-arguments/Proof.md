# Leaving arguments free in the repeated-factor test

Research draft of 27 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending.

## 1. A rank bound without a penultimate-row condition

Let $a\ge6$, $\dim V=a-1$, $V_j=\operatorname{Sym}^j V$ and $X=\bigwedge^a V_a$. Write $F\in X$ as an alternating polynomial in covectors $v_i$, homogeneous of degree $a$ in each. Its order $r$ is its order of vanishing when two arguments coincide, using $v_1=v_2+t z$ and all the other arguments free. Write $X_{\ge R}$ for order at least $R$, including zero. A nonzero $F$ has odd order less than $a$, by the [pair decomposition](../leading-collision/Proof.md#2-the-equations-before-taking-determinants).

Use $E_{xy}=x\cdot\partial_y$ and write $s_{xy}$ for interchange of arguments. For another argument $u$ define
$$
 \begin{aligned}
  DF&=\prod_{i=1}^a E_{u v_i}F,\qquad
  BF=DF+\sum_i s_{u v_i}\prod_{j\ne i}E_{u v_j}F,\\
  D_{S,2}F&=\prod_{i\in S} E_{u v_i}^2 F .
 \end{aligned}
$$
Thus $D_{S,2}F=0$ means that the alternating multilinear form vanishes whenever the inputs in $S$ have the form $u^2 P_i$, with $P_i\in\operatorname{Sym}^{a-2}V^*$, for the same $u$. Inputs outside $S$ are arbitrary.

**Theorem 1.** Suppose $BF=0$ and $0\ne F$ has order $r\ge5$. Put $c=a-r$. For every $S$ of size $a-M$,
$$
                 \boxed{\quad D_{S,2}F=0\quad}                                      \tag{1}
$$
whenever $M=1$, or $M\ge2$ and
$$
                              a\ge(c+1)M^2+M-1 .                                  \tag{2}
$$
The more precise test in Section 2 also suffices. The result applies in either parity of $a$.

To state the consequence for ordinary Foulkes, let $b=a+1$ and $\lambda\vdash ab$ have length $a$ and $\lambda_a=1$. Let $\mu=\lambda-(1^a)$ with the final zero dropped. There is no restriction on the other rows. Use the [two-operator lift](../leading-collision/Proof.md#1-a-descent-at-every-odd-order-above-one)
$$
 \mathcal L=\pi(D+\mathrm iB),\qquad
 \pi:V_a\otimes\bigwedge^a V_{a-1}\longrightarrow
       (V_a\otimes\bigwedge^a V_{a-1})/j(V\otimes\bigwedge^{a+1} V_{a-1}),
 \qquad jT=\langle u,T(u,v_1,\ldots,v_a)\rangle .
$$
By [exterior reduction and the joint kernel identity](../alternating-recovery/Recovery.md#3-two-maps-with-a-common-obstruction), the source and target dimensions at highest weight $\mu$ are $[s_\lambda]h_a[h_b]$ and $[s_\lambda]h_b[h_a]$, respectively, and every lost vector satisfies $BF=0$. Hence, for odd $5\le R<a$ and $M$ allowed at $r=R$,
$$
       [s_\lambda]h_b[h_a]\ge \operatorname{rank}\mathcal L[\mu]
                      \ge\operatorname{rank}(D_{S,2}|_{X_{\ge R}[\mu]}).             \tag{3}
$$
Indeed, as $r$ increases through the odd orders the lower bounds $s_l$ in Section 2 increase and the quantities $C_{k,q}$ do not increase. Thus $\ker\mathcal L$ on this subspace is contained in the kernel of the indicated extraction.

The previous repeated-factor argument used both equations of the lift and required a square factor in every slot, without an order restriction. At orders at least five we can always leave one slot free and can leave a growing number free at bounded $c$. [Section 7](#7-separating-the-extractions) gives a family detected by the new extraction on which the preceding one is zero. These tests bound rank. The unrestricted comparison remains open.

## 2. The precise test

For $h=\lfloor c/2\rfloor+1$ set
$$
       s_1=r-1,\qquad
       s_l=r-1-\min(2,h)-(l-2)h\qquad(l\ge2).
$$
Use falling and rising factorials $v^{\underline j}$ and $v^{\overline j}$. For $k\ge1$ and $q\ge0$ put
$$
     C_{k,q}=\sum_{j=1}^k\binom{q+j-1}{j}
               \frac{k^{\underline j}(c+1)^j}{(a-k+1)^{\overline j}} .               \tag{4}
$$
The test is
$$
             2M\le a,\qquad s_{2M}\ge2,\qquad
              C_{k,2M-2k}<1\quad(1\le k<M).                                      \tag{5}
$$
For $M=1$ it is automatic. For $M\ge2$ condition (2) implies $2M\le a$ and
$$
            s_{2M}\ge a-M(c+2)-1\ge(c+1)M(M-1)-2\ge2 .
$$
For $q=2M-2k>0$ we have $2kq\le M^2$, and $\binom{q+j-1}j\le q^j$ by counting multisets by words. Thus (2) bounds each summand of (4) by $2^{-j}$, which proves strict inequality in the finite sum.

For instance $(a,r)=(19,13)$ allows $M=2$ by (5). At $(401,395)$ the two tests (2) and (5) give $M=7$ and $M=9$ respectively. At $(1001,995)$ they give $11$ and $14$.

## 3. Transfers with unaltered arguments

For $1\le l\le a$, transfer from all but $l$ slots,
$$
                   N_l(u;x_1,\ldots,x_l;Z)
                      =\prod_{v\in Z}E_{u v} F(x_1,\ldots,x_l,Z).
$$
Here $Z$ is the list of the other $a-l$ arguments. The $x_i$ still have degree $a$, and the old pair order between any two of them is at least $r$.

**Lemma 2.** Under the hypotheses of Theorem 1, $N_l$ has order at least $s_l$ when $u=x_1$. Nonpositive lower bounds impose nothing.

First, $DF$ has order at least $r-1$ at $u=x_1$. Indeed let $Q_i$ be the $i$th swapped term of $B$. Then $DF=A_i Q_i$ with $A_i=E_{u v_i}s_{u v_i}$ on degrees $(a,a-1)$. This operator has eigenvalue $(-1)^j(a-j)$ at second row $j$ by the usual two-variable highest vector calculation. Every other swapped term has order at least $r-1$ at $u=v_i$, as only one differentiation has occurred at that old pair. Consequently $(1+A_i^{-1})DF$ has that order, and the multiplier can vanish only at $j=a-1$. The order filtration consists precisely of the components with second row at least the indicated order. This proves the assertion and also gives the same order for $Q_i$ and $N_1$.

There is a further saving for $l=2$. Write $N=N_2(u;x,y;Z)$. At the old diagonal $x=y$, $DF$ and all terms of $B$ swapped outside $x,y$ have order at least $r-2$. The two remaining terms sum to
$$
                          (1-s_{xy})s_{uy} E_{u x}N
$$
by alternation of $F$. Applying $s_{uy}$, we find that $(1-s_{xu})E_{u x}N$ has order at least $r-2$ at $x=u$.

Write $N(u;u+t z,y;Z)=\sum_j t^j n_j(u,z,y;Z)$. Since $E_{u y}N$ is a reordering of $N_1$, we have $E_{u y}n_j=0$ for $j<r-1$. On this expansion $E_{u x}N$ has coefficients $(a-j)n_j$ by homogeneity in $x$. Its swapped value has expansion
$$
                      \sum_j(-t)^j(a-j)n_j(u+t z,z,y;Z).
$$
If the first nonzero $n_j$ has $j<r-3$, then $j$ must be even, and comparison at $j+1$ gives
$$
                       2(a-j-1)n_{j+1}=(a-j)E_{zu} n_j.
$$
Applying $E_{u y}$ gives $E_{zy}n_j=0$ by the commutator. This is impossible since the donor degree $a$ exceeds the receiving degree $j$. Thus the order is at least $r-3$.

For any $l\ge2$ take $x=x_1,y=x_2$. Since $E_{u y}N_l$ is a reordering of $N_{l-1}$, Lemma 3 below loses at most $h$ in passing from $N_{l-1}$ to $N_l$. Combining with the preceding argument for $l=2$ gives the claim. $\square$

## 4. The loss of order in one step

**Lemma 3.** Let $N$ have degrees $a,a$ in $x,y$, be alternating there and have pair order at least the odd integer $r<a$. Other variables, including $u$, are allowed. If $E_{u y}N$ has order at least $s\le r-1$ at $x=u$, then $N$ has order at least $s-h$ there.

For a pair of degrees $(a,a)$, set $C=E_{y x}E_{x y}$ and
$$
                  T_j(X)=\prod_{i=0}^{j-1}(X-i(i+1)).
$$
The two-slot decomposition gives $T_j(C)=E_{y x}^j E_{x y}^j$. Indeed on second row $k$ the latter has eigenvalue $(a-k)^{\underline j}(a-k+1)^{\overline j}$ and $C$ has eigenvalue $(a-k)(a-k+1)$. By the order and the swap sign only $k=r,r+2,\ldots\le a$ occur. Thus
$$
       P_c(C)N=0,\qquad
       P_c(X)=\prod_{i=c,c-2,\ldots\ge0}(X-i(i+1))
                         =\sum_{j=0}^{h}p_j T_j(X).                               \tag{6}
$$

Use $n_b=[t^b]N(u;u+t z,y;\ldots)$. We have $E_{u y}n_b=0$ for $b<s$. For $b<s-h$ and $j\le h$, the same substitution into $T_j(C)N$ gives at degree $b$ precisely
$$
                             E_{y z}^j E_{z y}^j n_b .
$$
Indeed $E_{y x}$ becomes $t^{-1}E_{y z}$, and $E_{x y}$ becomes $E_{u y}+tE_{z y}$. In the latter power all terms using $E_{u y}$ vanish on the coefficients through $b+j<s$. On second row $v$ in the pair $(z,y)$ of degrees $(b,a)$, (6) now acts by
$$
                 \sum_{j=0}^h p_j A^{\underline j}(B+1)^{\overline j},
                             \qquad A=a-v,\quad B=b-v.                           \tag{7}
$$
We prove this number positive whenever $B\ge0$ and $A-B\ge c+2$, as holds here.

Let $R_c(A)$ be (7) at $B=0$. We have
$$
 R_c(A)=h!\begin{cases}
              (A-h-1)^{\underline h} & c=2h-1,\\
              A(A-h-1)^{\underline{h-1}} & c=2h-2 .
          \end{cases}                                                            \tag{8}
$$
For verification, under the linear map $T_j\mapsto j!A^{\underline j}$, multiplication by $X$ acts on the resulting polynomial $R$ by
$$
                          R\longmapsto A(A+1)R(A)-A^2 R(A-1)
$$
since $X T_j=T_{j+1}+j(j+1)T_j$. Thus $R_{c+2}$ is this expression at $R_c$ minus $(c+2)(c+3)R_c$. Substitution of the two falling factorials gives (8) by induction from $R_0=A$ and $R_1=A-2$.

Write $\Delta R(x)=R(x+1)-R(x)$. Using $\binom{B+j}j=\sum_l\binom Bl\binom jl$ and the difference of a falling factorial, (7) becomes
$$
                \sum_{l=0}^{\min(B,h)}
                    \binom Bl\binom Al\Delta^l R_c(A-l).
$$
Every difference here is nonnegative. Each product in (8) has only linear factors with roots at most $c+1$, and $A-l\ge c+2$. Equivalently its expansion about $A-l$ has nonnegative coefficients, and the forward differences of each power at zero are nonnegative. The term at $l=0$ is strictly positive. Thus every $n_b$ with $b<s-h$ vanishes. $\square$

**The local loss is sharp.** In two letters let $[x,y]=x_1 y_2-x_2 y_1$. For odd $r\ge3$ set
$$
 N=[x,y]^r\sum_{i=0}^c \binom{r+\min(i,c-i)-1}{\min(i,c-i)}
          [u,x]^i [u,y]^{c-i}x_1^{c-i}y_1^i .
$$
This is alternating in $x,y$. Take $u=e_1$, $x=(1,X)$ and $y=(1,Y)$, which suffices by homogeneity and simultaneous lower unitriangular changes of coordinates. The coefficient list in $X^iY^{a-i}$ comes from multiplying $(1-t)^r$ by the palindromic polynomial of degree $c$ in the sum. It starts with one, then zeros through $h-1$, then a nonzero coefficient at $h$, since the inverse series coefficients of $(1-t)^r$ strictly increase for $r>1$. The operation $E_{u y}$ multiplies each coefficient by $i$. The two orders are therefore $0$ and $h$. This only illustrates Lemma 3, without the other conditions on a lost vector.

## 5. A sum of transfers from different subsets

We will need to recover several coefficients at once. Equip polynomial spaces with the Fischer inner product in which monomials are orthogonal with squared norms their exponent factorials. Then $E_{v w}^*=E_{w v}$ and
$$
             \|E_{v w}P\|^2-\|E_{w v}P\|^2
                        =(\deg_w P-\deg_v P)\|P\|^2 .                             \tag{9}
$$

**Lemma 4.** Use $k+q$ positions with $1\le k\le a$, $q\ge0$, and a fresh argument $z$. For each $k$-subset $S$ let $T_S$ have degrees $a$ on $S$ and $a-1$ off $S$, independently of $z$. Require order at least $r$ between positions in $S$ and at least $r-1$ between a position in $S$ and one outside. Extra coefficients may be spectators. Set $D_S=\prod_{i\in S}E_{z v_i}$. Then
$$
                \left\|\sum_S D_S T_S\right\|^2
                      \ge(1-C_{k,q})\sum_S\|D_ST_S\|^2 .                          \tag{10}
$$
In particular the sum determines all the inputs if $C_{k,q}<1$. No symmetry between different inputs is required.

For two $k$-subsets $X,S$, expand $D_X^*D_S$. Differentiating in $z$ pairs each donor in $S$ with one destination in $X$ by a bijection. In each term all differentiations act on the input and none on the coefficients supplied by these destinations. Draw the arrows from donors to destinations. For $X\ne S$ there are disjoint paths from $S\setminus X$ to $X\setminus S$ and a permutation on the remaining common vertices, including fixed points.

Fix all the paths, with $j$ arrows in total. Let $B$ be the set of $k-j$ common vertices outside them. Summing the remaining permutations gives $D_B^*D_B$. Each path is the product of the ordinary transfers along its arrows, **applied from the last arrow back to the first**. This ordering prevents any derivative from hitting a coefficient. Call the product on all paths $L$. It commutes with $D_B,D_B^*$ and the contribution to the pairing is
$$
                              \langle D_B T_X,L D_B T_S\rangle .                   \tag{11}
$$

Each path transfer has donor degree $a$ and destination degree $a-1$. At the last arrow the destination was outside $S$. At each earlier arrow its destination was initially in $S$ and one differentiation has been taken there. Thus the pair order at the moment of that transfer is at least $r-1$. Operations at disjoint positions preserve the bound. On a pair of degrees $(a-1,a)$ at second row $v$ the transfer has norm $a-v$, by the two-slot decomposition and adjunction. Each step therefore has norm at most $c+1$ on the indicated input. From (9),
$$
             \|D_X T_X\|^2\ge (a-k+1)^{\overline j}\|D_B T_X\|^2 ,
$$
and likewise with $S$. Thus the absolute contribution in (11) is at most
$$
            \frac{(c+1)^j}{(a-k+1)^{\overline j}}
                                 \|D_X T_X\|\,\|D_S T_S\| .                       \tag{12}
$$

Fix $X$ and allow $S$ to vary. The $q$ vertices outside $X$ can each start one path or be unused. Specify a list of $j$ distinct vertices from $X$ and split it in a fixed order among the $q$ starting vertices, allowing empty pieces. Each nonempty piece prescribes the successive destinations on that path. This uniquely specifies $S$, by exchanging the final vertices for the initial ones. Thus the number of systems with $j$ arrows is $\binom{q+j-1}{j} k^{\underline j}$, zero if $q=0$. Reversing paths gives the same count with $S$ fixed. Sum (12) using $2uv\le u^2+v^2$ to bound the off-diagonal part by $C_{k,q}\sum_S\|D_S T_S\|^2$. This gives (10). Every individual $D_S$ is injective by (9) for $k\le a$, the range used here. $\square$

## 6. Removing the common factors

We prove (1) under (5). First let $H$ be a set of $a-m$ positions, with $0\le m\le 2M-1$. Take two directions $e,z$ and put $w=e+t z$, $u=e-t z$. Use $BF=0$ with receiver $w$ and polarize its low arguments of degree $a-1$. In positions $H$ insert $u R_i$ with $R_i$ arbitrary of degree $a-2$, and elsewhere insert arbitrary $P_i$ of degree $a-1$. We claim
$$
                F\big((w u R_i)_{i\in H},(w P_i)_{i\notin H}\big)
                                        = O(t^{s_{m+1}}).                          \tag{13}
$$
The displayed slots are taken in their original order. Products inside a slot denote symmetric products.

In fact in the term swapped at $i$, before polarizing that one position the multilinear expression is, up to a constant,
$$
                 F\big(w^a \text{ at }i,\ v_i L_j\text{ at }j\ne i\big),
$$
where $L_j$ is the low input. At least $a-m-1$ of these other positions contain $u$. Lemma 2 at $l=m+1$ states that with a pure power $w^a$ in one free position and $a-m-1$ other positions divisible by $u$, the order at $w=u$ is at least $s_{m+1}$. This is exactly its polarized form, since powers span the remaining factors. Any further slots and factors can depend polynomially on the parameters. Here $w-u=2t z$, so this order persists after the substitutions, and then also after polarizing $v_i$ and inserting its low input. Thus every swapped term has the stated order. The unswapped term proves (13).

Fix $e$ as the first basis covector and count its coordinate exponent separately at each position in a monomial of $F$. Let $k$ count the zeros and $q$ the ones. We show the following coefficients vanish:
$$
 \begin{array}{ll}
                  k=0,& q\le 2M-1,\\
                  k\ge1,&2k+q\le 2M .
 \end{array}                                                                     \tag{14}
$$
For each pattern take $H$ to be the positions of exponents at least two, fixing those exponents $\alpha_i$. Thus $m=k+q$. Take $R_i=e^{\alpha_i-2}R'_i$ with the remaining factors transverse, and take all $P_i,z$ transverse to $e$, meaning in a fixed complementary coordinate space. If $k=0$, equation (13) at $t=0$ gives the claim directly. Here $m+1\le2M$.

For $k\ge1$ argue by induction on $k$. We have $m+1\le2M-k+1$ and $s_{m+1}\ge k+1$, since $s_{2M}\ge2$ and each step costs at least one. Take the coefficient of $t^k$ in (13). At positions of $H$ one has
$$
                                  wu=e^2-t^2 z^2.
$$
If $j>0$ positions there use the second term, precisely $k-2j$ positions outside $H$ receive $z$ and the others receive $e$. The number $k'$ of zero exponents is at most $k-j$. The quantity $2k'+q'$ counts missing powers up to two at each position. The $m$ outside positions contribute $m+k-2j$ and the $j$ changed positions contribute at most $2j$. Thus $2k'+q'\le 2k+q$. If $k'=0$, none of the changed positions can contribute two, so this inequality is strict. Every such term therefore vanishes by induction, including the stated base case. The opposite directions in $w,u$ are used here to avoid changes of degree one at positions in $H$.

Only the terms with all $H$ unchanged remain. For each $k$-subset $S$ of the $m$ outside positions take the coefficient with zero first exponents on $S$ and one on its complement. As a polynomial in the transverse arguments this is a $T_S$ of Lemma 4. Indeed the positions of $S$ are restricted to the transverse space, and at each position outside $S$ in this list we take one derivative along $e$ before restriction. The original order $r$ therefore gives the two pair bounds of that lemma. Coefficients at $H$ commute with these operations.

The remaining equation is $\sum_S D_S T_S=0$. More explicitly, one may take $P_i=v_i^{a-1}$ on the outside positions. In a zero position $z P_i$ corresponds to $E_{z v_i}/a$, and in a one position $e P_i$ to the coefficient of the first coordinate divided by $a$. The common factor $a^{-m}$ cancels. By (5) and monotonicity in $q$, $C_{k,q}<1$ for $k<M$, and $k=M$ requires $q=0$. This proves (14).

If a monomial has exponents at least two on $a-M$ specified positions then $k+q\le M$. This is included in (14). The argument works in every basis, so evaluation of $D_{S,2}F$ vanishes in every direction. This proves Theorem 1. $\square$

## 7. Separating the extractions

For every $M\ge1$ and all sufficiently large odd $a$, there are nonzero highest vectors of order at least $a-6$ with
$$
   D_{S,2}F\ne0\quad (|S|=a-M),\qquad
   D_{S',2}F=0\quad (|S'|=a-M+1).                                                   \tag{15}
$$
One can take $a\ge9$ for $M=1$, and $a\ge7M^2+M-1$ for $M\ge2$. The same construction works whenever $a\ge5(2M-1)$, the order lower bound is at least five, and (5) applies at the stated order lower bound, taken as $a-4$ for $M=1$.

Write $a=2n+1$, $p=2M-1$, $v=(a-5p)/2$. On the $a$ columns in $a-1$ letters let $p_i$ be the signed maximal minor omitting $i$. Put $X_i=p_i x_i$, $Y_i=p_i y_i$ for the first two coordinate rows $x,y$. Sum the following expression over all injections of the displayed $2p+v$ indices into the positions:
$$
             F=\sum\prod_{\ell=1}^p
                X_{i_\ell}^2 X_{j_\ell}
                      (X_{j_\ell}Y_{i_\ell}-X_{i_\ell}Y_{j_\ell})
                     \ \prod_{\ell=1}^v X_{k_\ell}^2 .                            \tag{16}
$$
Every $X_i,Y_i$ has degree one at every column and the common sign under permutations occurs to odd power $a$. Thus $F\in X$. The brackets are unchanged under adding the first row to the second, and the minors respect all highest row operations. The type is
$$
                       \mu=(2a-p,a+p,a^{a-3}).
$$
At a collision all $X_i,Y_i$ outside the two indicated positions vanish. At most six factors are supported on the two positions, or at most five for $M=1$. Thus the order is at least $a-6$, and at least $a-4$ for $M=1$ by oddness. Since $\mu_1=2(a-M)+1$, the larger extraction in (15) vanishes by Pieri. It would have to produce a symmetric factor of degree $2(a-M+1)$ in the common direction.

For nonvanishing split the positions into $A,B$ of sizes $n,n+1$. Omit $M$ positions of $B$, setting their $x_i$ to zero. Let $y$ be zero on $A$, one on the active part of $B$, and choose its remaining entries to sum to $-(n+1-M)$. Complete $y$ to a basis of the rows summing to zero on each of $A,B$. These $a-2$ rows form the transverse matrix. Its kernel is spanned by the two indicators. Thus the signed minors of the full matrix, up to a single nonzero common constant, are
$$
                       p_i=L_B\ (i\in A),\qquad p_i=-L_A\ (i\in B),
                \qquad L_C=\sum_{j\in C}x_j .
$$
Indeed the minors are linear in $x$, lie in the indicated kernel and annihilate $x$, giving this formula by independence of the two linear forms.

Fix one position in $A$ to have target exponent three, and every other active position to have exponent two. Every index in (16) uses an $X$ and hence is active in a contributing term. With the common constant removed, the first term of a pair can contribute only for $i_\ell\in B$, when $X_{i_\ell}^2 X_{j_\ell}^2Y_{i_\ell}$ has nonpositive coefficients. The second can contribute only for $i_\ell$ the exceptional position in $A$ and $j_\ell\in B$, since it contains $X_{i_\ell}^3$. Then $-X_{i_\ell}^3X_{j_\ell}Y_{j_\ell}$ also has nonpositive coefficients. The square factors have nonnegative coefficients. Thus there is no cancellation.

Take all $i_\ell$ in active $B$ and all $j_\ell,k_\ell$ in $A$, using the first terms. This fits since $p\le n+1-M$ and $p+v\le n$. The remaining powers $L_A^{3p} L_B^{2(p+v)}$ fill precisely the missing exponents in the two groups. Consequently the indicated coefficient is nonzero. This proves (15), since differentiation twice in every active position preserves distinct surviving monomials. Alternation gives the assertion for all choices of positions. Theorem 1 excludes these vectors from the kernel of $B$ and hence of $\mathcal L$.

The example separates the two extractions. At these particular weights the [one-short-row comparison](../one-deficit/Comparison.md) already applies to the ordinary inequality.
