# The remaining tails of width six

Use [PlusOne](PlusOne.md) with
$$
   \nu=(6,2^{s-6},1^3),\qquad s=m+2\ge8,\qquad p=2s-3 .
$$
We prove the ordinary comparison for all these tails. The [verification](six_layers.py) and [output](six_layers.txt) are part of the proof. The cases $s=6,7$ use [the separate calculation](SixInitial.md).

Write $[l]=U_{l-1}$, $E_i^l=G(i,l-i)$ with $G(h,t)=\operatorname{Sym}^t U_h$. Set a Gaussian to zero at either negative index. We can assume $b>a\ge s$.

## 1. The two repeated-root modules

In the proof of PlusOne, the $(m,0)$ shuffle now has centered shape $(5,1^{s-6})$, impossible since $5+(s-6)<2(s-5)+(s-6)$. The $(1,5)$ shuffle has a single start at $s$, as shown in [SixInitial §1](SixInitial.md#1-two-corrections). Its centered multiplicity calculation there works for every $s\ge6$. It already applies at inner degree three, since after determinant removal exactly the linears and quadratics described there are needed. Increasing the inner degree or adjoining a site preserves this start. Thus at $c\ge3$ the row consists of $U_{nc-2s-5}$ at each site count $n\ge s$ and vanishes at smaller counts.

The correction from $Y$ to $K$ is genuine in the difference of orientations by [the sign criterion](../hook-classification/Proof.md#2-the-criterion-at-every-gap). Thus it suffices to compare
$$
               G(a,b-n)P_{n,a}\quad\text{and}\quad G(b,a-n)P_{n,b}
$$
at every occupied count $s\le n\le\min(p,a)$, since counts above $a$ only help.

First take $n>s$. In the occupied shear calculation of [GeneralRow §§2–4](../mean-two/GeneralRow.md#2-a-single-shuffle-and-the-small-degrees) put $r=n-m-1\ge2$. The line count gives $c(1-k)\ge r$ at positive $c$, with $k$ first-cohomology sites. Thus only sections occur and degree one vanishes. The estimate of [PlusOne §3](PlusOne.md#3-the-higher-site-counts) rules out moving the first binary letter, since $m\ge6>q-2$. At $c=2$ even the $(1,5)$ row is absent by the even-row formula. On quotienting by the degree-zero shear kernels we have precisely one possible nonzero row. At $J=n-s$ its outer homology is
$$
     G(J,c-J)\,[s(c-2)-4-J], \qquad c\ge3,\ J\le c,
$$
in total degree $1-J$. This follows from the same exterior evaluation sequence as in GeneralRow (7). The required twist is nonnegative since $s(c-2)-5\ge c$ at $s\ge8$, $c\ge3$. At $c\le0$ the occupied complex has no hypercohomology below height $n$, and all groups at zero vanish as $p<2n$.

For $n>s+1$ there are therefore no positive heights below $n$, and height zero is $P_n$. The base-point-free Koszul calculation of [GeneralRow §5](../mean-two/GeneralRow.md#5-why-the-relations-separate) gives a free expansion in shifts at most $n$. The usual free comparison from PlusOne §5 applies. For $n=s+1$ the same reasoning gives a free module $\mathcal H^0$, with shifts at most $n$, in a sequence
$$
         0\longrightarrow P_n\longrightarrow\mathcal H^0\longrightarrow B_1\longrightarrow0 .
$$

The two modules we need, taken to be zero below degree three, are
$$
             B_{0,c}=[s(c-2)-4],\qquad B_{1,c}=[c][s(c-2)-5]\quad(c\ge3).
$$
Here $B_1$ uses the preceding formula with $J=1$ and the graded action of $\mathcal R_{s+1}=\operatorname{Sym}U_{s+1}$ via $(x,y)\mapsto x^s y$ on $\mathbf P^1\times\mathbf P^1$. Compatibility follows exactly by the maximal first-letter slice and division by the single point bracket as in GeneralRow §4.

At $n=s$ use $K_{s,c}$ in place of $P_{s,c}$ for all $c\ge1$. The two agree at $c\ge4$, the only degrees where equality is used. Indeed at $c=4$, even in the leftmost outer column the site count is at least $s-5$, giving $4(s-5)-(s-1)\ge5$ and excluding a first-letter move as in PlusOne §3. At $c\ge5$ such a move is impossible by width. Hence the first correction to the full highest space begins at count $s+2$ by the same quotient calculation. In particular at $c=4,5$ we also have $P_{s+1,c}=K_{s+1,c}-U_c K_{s,c}$.

Remove a determinant on $s$ sites as in [PlusOne §2](PlusOne.md#2-the-minimal-site-count). The alternating calculation has only height zero and a single positive height one below height $s$. Indeed equality in its minimum cost test is exactly the three-quadratic configuration above. At $c=1,2$ the exterior space vanishes, and at $c\ge3$ the first-letter move would require $s(c-1)\le s+3$. Thus height one is $B_0$ with the action of $\mathcal R_s$ via $x\mapsto x^s$, again by the maximal first-letter slice.

## 2. Free shifts and syzygies

For $k=0,1$ put $n=s+k$ and use the graded coefficient ring $\mathcal R_n$. In characters the module at height zero for $k=0$, or $P_n$ for $k=1$, has the form
$$
                   C_k+\sum_{g=4}^n W_{k,g}\mathcal R_n(-g),
                  \qquad W_{k,g}\succeq0.                                   \tag{2}
$$
Here $C_0$ is the second syzygy of $B_0$, and $C_1$ the first syzygy of $B_1$, taken in minimal equivariant free resolutions. Explicitly
$$
 \begin{aligned}
 C_{0,c}&=[s][s-5]G(s,c-4)-[s-4]G(s,c-3)+B_{0,c},\\
 C_{1,c}&=[3][s-5]G(s+1,c-3)-B_{1,c}.
 \end{aligned}                                                             \tag{3}
$$
Their resolutions have shifts at homological degree $j$ at most $6-k+j$. Moreover $C_0$ is generated at degree five. For $C_1$ degree four suffices at $s\ge9$.

Here are details. The line module $B_0$ starts in degree three with twist $s-5$. The kernel for the coefficient action on the line is $U_{s-1}\mathcal O(-1)$. Hence the two possibilities for $\operatorname{Tor}_j B_0$ are in degrees $3+j,4+j$, with characters
$$
 E_j^s[\max(s-4-j,0)],\qquad
 E_{j+1}^s[\max(j+5-s,0)] .
$$
This is the line computation of GeneralRow (9). For $j=0,1,2$ only the first term occurs.

In the base-point-free Koszul calculation the height-one terms at columns $-j$, $j\ge2$, map by page two injectively to the bottom row two columns to the right. No term above height one can hit them since its height is at least $s$ and the entire width is $s+1$. At negative columns the bottom row is exhausted by these maps since terms at height at least $s$ can reach only column zero. At column zero the remaining generators are supported through degree $s$ since upper heights only arise at negative twists. This proves (2) at $k=0$, temporarily allowing a free shift three. Shifts below three are excluded by the vanishing at one and two.

For $B_1$ work over the first projective line. Its starting twist is $s-6$ there, with the second-line module $\bigoplus_{l\ge0}U_{l+2}$ beginning at degree three and with an additional first-line twist $sl$ in degree $3+l$. The coefficient evaluation is
$$
        U_{s+1}\mathcal O\longrightarrow U_1\mathcal O(s)
$$
with kernel $U_{s-1}\mathcal O(-2)$, since vanishing of the first polar at a point requires a double root. The second-line module over the polynomial ring on $U_1$ has generators $U_2$ and linear relations $U_1$ with no higher relations, by the two-variable resolution of the square of the homogeneous maximal ideal. Thus the sheaf Koszul homology in degree $3+j$ is in homological degree $j$ only, with successive pieces
$$
     E_j^s U_2\mathcal O(s-6-2j),\qquad
     E_{j-1}^s U_1\mathcal O(2s-4-2j).
$$
Indeed locally split the evaluation and filter by the number of kernel factors. The two terms are the contributions with $j$ and $j-1$ such factors, omitting the latter at zero.

All sheaf Koszul terms have nonnegative line twist, so taking line cohomology of these pieces bounds ordinary Tor. Hence $\operatorname{Tor}_j B_1$ is confined to degrees $3+j,4+j$. The extra degree for generators is absent as $s-8\ge0$, and for first relations it is absent when $s-10\ge-1$. In particular the free module $\mathcal H^0$ surjecting onto $B_1$ contains its cover in degree three. Removing the latter leaves a genuine free remainder through degree $s+1$. Taking characters proves (2)–(3), again temporarily allowing a free shift three.

## 3. The fourth coefficient

The free shift three vanishes, and at $s\ge20$ we have
$$
          W_{k,4}\succeq b_k[2][s-8][s-6],\qquad (b_0,b_1)=(2,15).           \tag{4}
$$
For this calculation write $\mathcal E_{s+k}(c)$ for the occupied Euler character of SixInitial. At $c=3,4$ the full occupied computation also works at $n=s$. Indeed $3(s-4)-(s-1)\ge5$, so there is again no first-letter move. Only the single row at $(1,5)$ occurs, in total degree one at $n=s$ and zero at $n=s+1$. At $c=3$ compare the two free remainders with
$$
           \mathcal E_s(3)+[s-4],\qquad
           \mathcal E_{s+1}(3)-[3][s-5].
$$
The first is $K_{s,3}$ and the second is $P_{s+1,3}$. These are the shift-three remainders since both syzygies vanish there.

For $c=3,4$, $\mathcal E_{s+k}(c)$ is a combination of the powers $z^{s(c-2-2l)}$, $0\le l\le c-2$, over $\mathbb Q(z)$ when $s\ge 2c+4$. Here is a direct bound for the start of this formula. Transpose the transverse Schur labels, extracting $(s-2,s-5,1^4)$ in six variables $T_j$. The occupied alphabet before transpose is $\sum_{d=1}^c U_{c-d}h_d(T)$. After transpose the site monomials use squarefree products of $d$ letters, with binary factor $U_{c-d}$. Their repetitions form exterior powers for odd $d$ and symmetric powers for even $d$. Indeed under the transverse involution the $r$th Adams operation on a homogeneous alphabet of transverse degree $d$ acquires the additional sign $(-1)^{(r-1)d}$. The shear Euler factor becomes
$$
                        \prod_{j=1}^6 ((1+zT_j)(1+T_j/z))^{-1}.
$$
All extractions are after multiplying by the ordinary six-variable alternant.

The last four variables have combined target degree at most four in each nonzero alternant term. In fact the permuted indices assigned to these positions have sum at most $3+4+5+6$, and the shift of a target exponent is the assigned index minus the position. Thus at most four sites involve these letters. The individual singleton sites $T_1,T_2$ have at most $c$ copies each by the exterior rule. All other sites must be $T_1 T_2$. Fix the bounded choices. The remaining site count is therefore $s+k-j$ with $j\le 2c+4$, giving $G(c-2,s+k-j)$ by binary reciprocity. The required exponents of the shear Euler factor are independent of $s$, since the two growing target exponents each lose one per remaining site. The Gaussian product proves the assertion.

Thus at three there are just two powers. The script checks the vanishing of both remainders for $8\le s\le11$, including two consecutive values in the power range. At four the characters
$$
            W_{0,4}=\mathcal E_s(4)+[2s-4],\qquad
            W_{1,4}=\mathcal E_{s+1}(4)-[3][s-5][s+2]
$$
are combinations of $z^{2s},1,z^{-2s}$ for $s\ge12$, using (3). For $s\ge14$ the multiplicities on the successive brackets $[2l]$, in descending order starting at $l=s-5$ and $s-3$ respectively and ending at one, are
$$
 \begin{array}{c|l}
  k=0& 2,3,5,5,\ \underbrace{6,\ldots,6}_{s-11},\ 5,3\\
  k=1& 3,9,17,25,32,36,38,\ \underbrace{39,\ldots,39}_{s-13},\ 37,30,17 .
 \end{array}
$$
Indeed these expressions also use just the three powers, since $\sum_{l=1}^t[2l]=[t][t+1]$. The script checks $s=14,15,16$. This proves the table by the Vandermonde determinant, and (4) follows since $[2][s-8][s-6]$ starts at $[2s-14]$, with multiplicity one at both endpoints and two in between.

For $8\le s\le19$ the script computes $W_{k,4},W_{k,5}$ directly from (2)–(3) by full Weyl extraction. At four the remainder after subtracting $C_{k,4}$ is $W_{k,4}$. At five subtract also $[n+1]W_{k,4}$. The formula for $P_{s+1,c}$ in §1 applies at both degrees.

## 4. Keeping all but the last two possible source layers

Fix one of $k=0,1$ and put
$$
 n=s+k,\qquad x=a-n,\qquad y=b-n,\qquad D=x+y .
$$
At $n>a$ the source term is absent. At $x=0$ generation through degree $n$ suffices in (2). At an even gap use [the quotient transfer](../even-gap-transfer/Proof.md#3-one-map-at-all-twists), again by generation through degree $n$. Accordingly take $x\ge1$ and odd $D$. At $D<45$ the script uses (3) and verifies the $C_k$ comparison directly through $s=27$. For $s\ge28$ use [the exterior-drops theorem](../exterior-drops/Proof.md#2-binary-modules) since $x\le21$, $6-k\le n-x-1$. The free terms are covered as before. Henceforth $D\ge45$.

Abbreviate $B_j=E_j^D$, $T_i=B_{x+i}-B_{x-i}$. We use the common-root filtration of [the binary argument](../common-roots/Binary.md). The ambient module for $C_k$ is
$$
             C_k\ \subseteq\ A_k\mathcal R_n(-g_k),\quad
             (A_0,g_0)=([s][s-5],4),\quad(A_1,g_1)=([3][s-5],3).
$$
The two sides being compared on this module are $C_{k,a}G(a,y)$ and $C_{k,b}G(b,x)$. At common-root index $i$, let $h=n-i$. We retain the genuine section space $V_i$ of that argument when $h\ge6-k$, using the resolution bound of §2.

More precisely for $0\le i\le x$ in this range the source layer is bounded above by $V_iB_{x-i}$ and the target layer below by $V_iB_{x+i}$. We spell this out since we impose no regularity on the omitted layers. Evaluate at $X=HL$, $Y=HQ$ on the kernel of the preceding restrictions, where $H,L,Q$ have degrees $h,i,y+i$ on the source and $h,i,x+i$ on the target. The ambient evaluation is divisible by the resultant of $L,Q$. At $i=0$ omit this division. On the source, after division the result still lies in the pullback of the sheaf of $C_k$. Indeed the quotient of the ambient sheaf by this sheaf pulls back exactly by flatness of $(H,L)\mapsto HL$. Its pullback is independent of $Q$, and multiplication by the resultant is injective there. Locally one can choose a form $Q_0$ with no root in common with $L$ and use the unit coefficient of the pure $Q_0$ power. The remaining degrees give precisely the bound by $V_i B_{x-i}$, with the two twists of the sheaf $(n+D,h)$.

The target lower bound follows by the maximal minors on each generator as in [§§1–2 there](../common-roots/Binary.md#1-the-calculation-with-free-coefficients). For a generator of shift $g$ one has $a-g\ge x+i$ by $g\le h$, as needed at this individual layer. The free presentation spans the sections since its shifts at position $j$ are at most $h+j$. The same bound suffices to use the calculation for any index $i$ through $x$ separately.

Each such difference $V_i T_i$ is genuine. At $i=0$ it vanishes. At $0<i<x$ apply the [exterior classification](../exterior-drops/Proof.md#3-the-exterior-differences) as in SixInitial §3. Every constituent of $V_i$ has odd index since $ab-p$ is odd and the exterior factors are even. At $i=x$ the generator shifts are at most $h-1$ except possibly at $s=8,k=1,h=5$. Thus one linear coefficient of $L$ can be reserved, giving $V_i U_{2i}\succeq V_i$ by [property 1 and its application](../exterior-drops/Proof.md#4-applying-the-classification). This suffices since $G(2i,y-x)$ contains $U_{2i}$ by the quadratic invariant. In the exception $i=4$, $y-x=D-8\ge37$ and $G(8,y-x)$ already contains the scalar by the cubic and quadratic invariants.

The remaining source layers embed by ambient evaluation into the free layers of index $h<6-k$, hence vanish at $h<4-k$. Put
$$
                   i_*=n-6,\qquad N=D+s+2k-4 .
$$
The two possible losses are bounded by
$$
 \begin{aligned}
      &A_k[s+2k-4]G(5-k,N)B_{x-i_*-1-k},\\
      &A_k G(4-k,N) B_{x-i_*-2-k}.
 \end{aligned}                                                             \tag{5}
$$
Indeed the free coefficient at any $h$ is $A_k G(h,N)G(n-h,h-g_k)$. If $x\le i_*$ both losses vanish. Take $x>i_*$ from now on.

## 5. A retained free layer

At the free shifts $g=4,5$ use [the exact common-root identity](../common-roots/Binary.md#1-the-calculation-with-free-coefficients) in both orientations. We retain the layer $i_*$, obtaining
$$
    V T_{i_*},\qquad
    V=\sum_{g=4}^5 W_{k,g}G(n-6,6-g)G(6,D+n-g).                              \tag{6}
$$
All other layers of these shifts are genuine. At $i>x$ there is no subtraction. At $i<x$ or $i=x<n-g$ use the same argument as above. At $i=x=n-g$ it suffices to have
$$
                G(g,N') U_{2i}\succeq G(g,N'),\qquad N'=D+i .
$$
For $g=5$ use [the shift theorem](../folded-products/Proof.md#1-claims) with indices $N',5$, since $N'+5\ge53$ and $U_{2i}-1$ sums symmetric shifts through $2i$.

For $g=4$ we use $\mu_{2j+2i}\ge\mu_{2j}$ in $G(4,N')$ at $0\le2j<i$, $N'\ge3i+1$, $i\ge4$. This suffices by Clebsch–Gordan, since larger indices cover themselves and lower outputs use the indicated larger inputs. For $u=j,j+i$ the multiplicity at $2u$ is
$$
      P(2N'-u)-\sum_{r=1}^4P(N'-u-r),\qquad
      P(l)=[q^l]\frac1{(1-q^2)(1-q^3)(1-q^4)} .
$$
This follows by the Gaussian product and weight subtraction. All arguments are nonnegative, so these expressions have degree at most two on residue classes modulo twelve.

The function `quartic` checks this difference on $j=0$, $j=1$ and $j=2+u$ with
$$
      i=\max(4,2j+1)+v,\qquad N'=3i+1+d,\qquad u,v,d\ge0.
$$
It checks nonnegative initial forward differences on every residue cell in steps of twelve through total order two. The Newton expansion gives the result for all parameters.

## 6. An exterior factor for each loss

For $i=i_*$ let
$$
               K=x-i,\qquad J=\min(x+i,y-i),\qquad d=(D+1)/2 .
$$
Thus $1\le K<J<d$, $T_i=B_J-B_K$. We claim
$$
         A_k[D]^v T_i\succeq A_k B_l\qquad (v\ge1,\ 0\le l<K).               \tag{7}
$$
Write $Z_j=B_j-B_{j-1}$. By [the classification](../exterior-drops/Proof.md#3-the-exterior-differences), $A_k Z_j$ is genuine for $2\le j<d$. Indeed any negative entry has both neighbors positive, so multiplication by a positive-index irreducible leaves at worst a scalar loss with a copy at two. Multiplication by a second positive-index irreducible covers this, and $A_k$ is a product of two such factors. For $v\ge2$, $[D]^v\succeq[D]$ by Clebsch–Gordan and oddness of $D$, so it suffices to prove (7) at $v=1$, and we can keep just $Z_J$ in $T_i$.

For $3\le J\le7$ we have
$$
                     [D] Z_J\succeq B_{J-1}.                                 \tag{8}
$$
The function `exterior` checks $D\le257$ directly. For larger $D$ use [the proof at small exterior indices](../binary-kernel/Exterior.md#2-large-output-weights). At output $v\ge d-1$ that proof gives
$$
  [D]Z_J-Z_{J-1}=(z^{d-1}+z^{1-d})[d-J]E_J^{D+1}-B_J+B_{J-2},
$$
with the first term covering $B_J$ at this output by the endpoint recurrence. Thus $[D]Z_J$ covers $Z_{J-1}+B_{J-2}=B_{J-1}$. At even $0\le v<d-1$, inequality (5) there bounds the multiplicity of $B_{J-1}$ by the multiplicity at $D-1$ in $Z_J$. All remaining terms of the Clebsch–Gordan interval are nonnegative as shown there.

For $J\ge8$ the same paper gives $[D]Z_J\succeq B_{J+1}$. By duality if necessary, for all $J\ge3$ we now have $B_t$ with $2\le t<d$, $t\ge K$. After multiplication by $A_k$ this covers any $B_l$ in (7). For $l\ge1$ use the differences already proved. For $l=0$ first reach $B_2$ and use $U_2\subset B_2$ and $A_k U_2\succeq A_k$.

It remains to treat $J=2$, hence $K=1$, $l=0$. Here
$$
           [D]Z_2-1=[D]\big(U_2+U_6+\cdots+U_{2D-4}-U_{D-1}\big)-1 .
$$
When $4\mid D-1$ the only loss is two scalars, and there is a copy each at two and four by the tensor rule. At $D-1\equiv2\pmod4$ the only loss is one scalar and there are two copies at four. In both cases multiplication by the factor $[s]$ or $[3]$ in $A_k$ covers the loss. This proves (7).

## 7. Comparison of the coefficients

It suffices to show, with some $v_h\ge1$,
$$
   V\succeq\sum_{h=4-k}^{5-k} A_k b_h' G(h,N)[D]^{v_h},
       \qquad b_{4-k}'=1,\qquad b_{5-k}'=[s+2k-4].                          \tag{9}
$$
In fact the difference has only odd-index constituents by parity. Every such constituent times $T_{i_*}$ is genuine as in §4 since $x>i_*$. The two terms on the right cover (5) by (7).

For $8\le s\le19$ take $v_h=6-h$. The function `short` verifies (9) with the [finite coefficient procedure](BinaryCut.md) there, using $B=224$ and the new four summands supplied by `terms`. All summands have top slope six in $D$. The offsets of the full polynomials range from 33 to 155. The procedure checks all positive odd $D$ from one at $k=0$ and three at $k=1$, so in particular through the required infinite range.

For $s\ge20$ take $v_h=1$ and keep only $g=4$ in (6). Write
$$
 P=D+s+k-4=N-k,\qquad e=1+(s\bmod2).
$$
By (4) we have $V\succeq LG(6,P)$, where
$$
            L=b_k[2][s-8][s-6]G(2,s+k-6).
$$
We bound the right side of (9) by $Y_kG(6,P)$ with
$$
 \begin{aligned}
 Y_0&=[s][s-5][6]\big([e][s-4]+[2][5]\big),\\
 Y_1&=[3][5][6]\big([2][s-5][s+2]+[s-2][4][e]\big).
 \end{aligned}
$$

At $k=0$ we have
$$
 [D]G(5,P)\preceq [e][P+6]G(5,P)=[e][6]G(6,P).
$$
Indeed $[e][P+6]$ contains $[P+6]$ for even $s$ or $[P+5]$ for odd $s$. The indicated bracket has odd length larger than $D$. Apply [the shift theorem, (3)](../folded-products/Proof.md#1-claims) with $n=P,p=5,Z=1$, since $P+5\ge53$ and $D+P+6\le2(P+5)$. For both $k$ we also have
$$
     [D]\preceq [D]^2\preceq [2][P+5][P+6],
     \qquad [D]G(4,P)\preceq[2][5][6]G(6,P).
$$
The tensor rule proves the first chain, and multiplication by $G(4,P)$ gives the second inequality. This proves the bound for $k=0$.

At $k=1$ use the bracket identity
$$
             [l+h]G(h,P)-[l]G(h,P+1)=[P+1-l]G(h-1,P+1).
$$
It follows by a common denominator. At $h=4$ apply it with $l=s-2$ and use the preceding estimate at four. At $h=3$ apply it with $l=s-5$. Here $[D]\preceq[e][P+4][P+5][P+6]$ by the tensor rule, since the triple product has all indices of parity $s$ down to zero or one and reaches $3P+12$. This gives $[D]G(3,P)\preceq[e][4][5][6]G(6,P)$ and proves the bound with $Y_1$.

## 8. All larger site counts

To conclude it suffices to prove $L\succeq Y_k$ at $s\ge20$. This is the calculation `large`. Here are details establishing its finite range.

All outputs are odd. At output $2j+1$, write $s=2l+\epsilon$, $\epsilon\in\{0,1\}$, $j=a'l+u$ with $0\le u<l$. The top indices in $L,Y_k$ are below $4s-20$ by addition, so only $a'=0,1,2,3$ are needed. Set $v=l-1-u$.

Normalize each product by its top power of $z$, put $q=z^{-2}$ and multiply by $1-q$ for weight subtraction. Expand the bounded brackets as polynomials. Keep each bracket $[s+c]$ as the ratio $(1-q^{s+c})/(1-q)$ after normalization. Expand the numerators in these factors and in $G(2,s+k-6)$. The remaining denominator for $L$ is $(1-q)^2(1-q^2)$, and each term of $Y_k$ leaves $(1-q)^t$ for $0\le t\le2$. Thus for positive indices the coefficients are polynomials of degree at most two on each parity, with the same formula at zero for a nonempty denominator. For an empty denominator the coefficient is supported just at zero.

Each required coefficient has argument
$$
      r l-j+c=(r-a')u+(r-a'-1)v+r-a'+c .
$$
Here $|r|\le4$, $|c|\le35$ by the displayed products. In fact for $L$ the initial argument is $4l+2\epsilon+k-14-j$, shifted down by zero or one and by a subset of $s-8,s-6,s+k-5,s+k-4$. Each $Y_k$ term has at most three growing brackets with offsets between $-5$ and $2$ and total bounded-bracket degree at most fifteen.

The slopes in $u,v$ have the same weak sign. Take each coordinate either fixed at one of $0,\ldots,63$ or of the form $64+2X$ or $65+2X$ for a nonnegative integer $X$, independently. If an argument varies on such a region it is always strictly positive or always strictly negative there, since $|r-a'+c|<64$. Its parity is fixed. Hence each multiplicity is a polynomial of total degree at most two in the varying parameters. The script checks all initial forward differences through total order two on all 68,976 regions, omitting just the fixed points with $u+v<9$ since $s<20$ there. The binomial expansion gives $L\succeq Y_k$ throughout. This proves (9) and completes the comparison. $\square$
