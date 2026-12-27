# A quadratic tail bound at every gap

Research draft, 27 December 2026. Characteristic zero. Byline left blank. Independent mathematical review and formal verification are pending.

## 1. The result

Let $b\ge a\ge2$ and $\lambda\vdash ab$. Use
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
 h=\ell(\lambda),\quad \mu=(\lambda_2,\lambda_3,\ldots),\quad
 m=\lambda_2,\quad d=|\mu|.
$$
Pad with zeros when needed. We may assume $b>a$ and $h\le a<m$, by the [elementary reductions](../height-and-gaps/Proof.md#2-two-increments-and-their-grades). Put
$$
 c=\lfloor a/4\rfloor,\qquad
 P=\max\left\{k:k(c+1)\le\sum_{s=1}^k\mu_s\right\},\quad
 J=a-h,\qquad H=J+2 .
$$
Logarithms without a subscript are natural.

**Theorem.** For every gap $b-a$ we have $S\le T$ if
$$
 \boxed{\qquad
     2^{30} P\le a,\qquad
     H\le\max\left\{\frac{\sqrt a}{64},\ \frac{a}{2^{20}(\log a)^2}\right\}.
      \qquad}                                                              \tag{1}
$$
In particular, at full height $h=a$, the area condition
$$
                          2^{32}d\le a^2                                     \tag{2}
$$
suffices, by $P\le d/(c+1)$ and $d\ge m>a$ in the nontrivial range. The same replacement of the prefix test by (2) is valid throughout the height range in (1).

The constants leave room in the estimates. No upper bound on an individual row other than that implicit in the tests is needed. For instance the second row can grow quadratically while $b-a$ grows linearly, and one can have $T>S>0$ in this range. Section 9 gives an example. The unrestricted ordinary conjecture remains open here.

The [previous comparison](../height-and-gaps/Proof.md), denoted **A**, gives a much larger area allowance $a^2/256$ when $144(\min(b,m)-h)^2\le a$. We use its decomposition by low degrees and its insertion operators. To treat a general gap we change two parts of the argument.

* Compressing the list of degrees now admits two descriptions. With many sites near the top, deleting empty levels frees many letters. With fewer, we remove whole blocks of empty levels. The record needed to undo the change is bounded by a weighted partition count.
* Every receiving site except one can now generate pairs of low sites. The last site records their total cost. We control intersections by undoing the insertions in reverse order, using the Veronese decomposition for one donor at a time. No simultaneous diagonalization for distinct donors is required.

## 2. Input and output spaces

We recall the formulas of [A, Sections 2 and 3](../height-and-gaps/Proof.md#2-two-increments-and-their-grades). Keep $\mu$ fixed and use
$$
 f(n,t)=[s_{(nt-d,\mu)}]h_n[h_t],\quad
 K_i=f(i,a)-f(i-1,a),\qquad C_i=f(a,i)-f(a,i-1).
$$
Invalid labels give zero. The increments are nonnegative, $C_i=0$ for $i>m$ and $T-S=\sum_{a<i\le b}(K_i-C_i)$. We prove $C_i\le K_i/2$ for $a<i\le\min(b,m)$. Write $g=i-a$.

Use $V_r=\operatorname{Sym}^r V$ on a space of letters of dimension at least $\ell(\mu)$. For a multiset $\alpha$ of degrees of length $\ell(\alpha)$, sum $|\alpha|$ and counts $n_u(\alpha)$, write $W_\alpha=\bigotimes_u\operatorname{Sym}^{n_u(\alpha)}V_u$. Juxtaposition means tensor product. The positive bracket space
$$
                   Q_{q,c}=\operatorname{Sym}^q\left(\bigoplus_{u=1}^c V_u\right)
$$
has generators $[f]$, linear in one-site polynomials. The joint kernel $L_{q,c}$ uses the simultaneous derivatives acting inside brackets by the product rule and taking $[1]=0$. Filter by the multiset $\omega$ of bracket degrees in lexicographic order of counts from $c$ down to one. The leading grade $L_{q,c}(\omega)$ is a subspace of $W_\omega$. Brackets outside this low space will have degrees above $c$.

The cap increment $C_i$ is bounded above by the sum of the type $\mu$ multiplicities in the inputs
$$
 V_i W_\alpha L_{q,c}(\omega),\qquad
     c<v\le i\ (v\in\alpha),\qquad
     r=\ell(\alpha),\qquad j=1+r+q\le a.                                  \tag{3}
$$
The site increment $K_i$ is exactly the analogous sum for the outputs
$$
                   W_\beta L_{i-\ell(\beta),c}(\omega'),\qquad
                        c<v\le a\ (v\in\beta).                              \tag{4}
$$
These are A (4), after the low filtration. In particular the lifting used for equality is at the fixed low cap $c$. On positive contributions we have
$$
          h\le j\le a,\qquad k=n_1(\omega)\le H,\qquad
                         1+r,\ \ell(\beta)\le P .                            \tag{5}
$$
These follow from A (5) and horizontal Pieri. We use the [Veronese decomposition, A (6)](../height-and-gaps/Proof.md#3-inserting-low-degrees) on the ambient low grades and prove the required overlap count in Section 6.

Here and below (1) implies $a\ge 3\cdot 2^{30}$, since $P\ge1$ first gives $a\ge2^{30}$ and then $m>a$ gives $P\ge3$. In particular
$$
 \sqrt a\ge 2500\log a,\qquad
 H\le a/10^6,\qquad
             \frac a{32H}\ge 2500\log a .                                   \tag{6}
$$
For the first estimate check the lower endpoint and use monotonicity. For the last use each of the two height bounds separately. Thus the size hypotheses for (3)–(5) hold. We also have
$$
             \sum_{s=1}^P\mu_s<(P+1)(c+1)\le a^2/2^{30}                     \tag{7}
$$
by the first failed prefix.

### 2.1. Small increments

Suppose $g\le 2^{16}\log a$. Use A (13). We have $l_*\le g\le a/64$ and the deletion ratio is at most $(1-5/2^{30})^{-g}\le e^{g/10^8}$. Choose
$$
       M_0=\lceil\log_2 a\rceil,\qquad
       s=\min\{\lfloor(i-j-1)/3\rfloor,M_0\}.
$$
This leaves room for all $l\le l_*$ as in A, Section 6. We have $M_0\le2\log a$ and $180M_0(M_0+H)/a\le1/8$. Indeed the part from $M_0^2$ is at most $720(\log a)^2/a$. The part from $M_0H$ is bounded by the larger of $360\log a/(64\sqrt a)$ and $360/(2^{20}\log a)$. Thus A (15) and the binomial estimate there give $R_{j,l}\le5\cdot 8^{-s}$ for $s>0$ and we use the same bound at $s=0$.

At most three $j$ occur for each $s<M_0$ and $g\le3s+3$ there. At $s=M_0$ the deletion ratio is at most $a^{1/1000}$. Consequently
$$
 C_i\le\frac{16P}a\left(15\sum_{s\ge0}8^{-s} e^{(3s+3)/10^8}
            + 5a^{1+1/1000}8^{-M_0}\right)K_i\le K_i/2 .
$$

## 3. Two rules for lowering degrees

Now $g>2^{16}\log a$. Put
$$
              T_0=\lfloor4a/5\rfloor,\quad T_1=\lfloor9a/10\rfloor,
              \qquad B_0=2^{24}.
$$
For an input (3) let $F$ count all entries of $\alpha$ above $T_1$, including repetitions. We lower entries to obtain $\alpha'$ of maximum at most $a$, preserving the order of the distinct degrees and keeping equal groups together. Only entries above $T_0$ will change, and they stay above $T_0$. Put $\Delta=|\alpha|-|\alpha'|$.

Put $H_*=0$ if $H\le\sqrt a/64$ and $H_*=H$ otherwise.

**Many entries at the top.** If $F\ge8\max(g,H_*)$ use the deletion rule of A. Choose $g$ absent levels in $(T_0,i]$, lowering each entry above $T_0$ by the number of deletions below it. Retain choices with at least $g/8$ deletions in $(T_0,T_1]$. There are at least
$$
               \tfrac14\binom{i-T_0-P}{g}                                    \tag{8}
$$
such choices. Indeed $g\le F\le P$, so the fraction of available levels in that interval exceeds $2/5$ by $T_1-T_0\ge a/10-1$. A uniform subset has expected count at least $2g/5$, and the count is at most $g$, proving the stated fraction. Every retained choice has
$$
                     g\max(g,H_*)\le\Delta\le g P.                             \tag{9}
$$

**Fewer entries at the top.** If $F<8\max(g,H_*)$ we use just one compression. If the upper levels already fit, do nothing. Otherwise consider the gaps of empty levels between $T_1$ and the first occupied level above it, and between successive occupied levels above $T_1$. For each gap let $k$ count the entries above it with repetitions, so its values are distinct positive integers at most $P$. Take the block size for this gap to be
$$
 B_k=
 \begin{cases}
 B_0,& H\le\sqrt a/64,\\
 B_0+\lceil 2^{15}H\log(k+1)/k\rceil,&H>\sqrt a/64.
 \end{cases}                                                               \tag{10}
$$
Remove blocks of $B_k$ empty levels, starting from the lowest gap and continuing upwards. Stop as soon as the upper levels fit. This rule is well-defined. After exhausting the removable blocks, the remaining width above $T_1$ is bounded by
$$
 P+\sum_{k=1}^P B_k\le a/16 .
$$
Indeed the constant and rounding terms cost at most $B_0P+2P$. If the additional term occurs, $\sum_{k=1}^P\log(k+1)/k\le\log(P+1)(1+\log P)\le (\log a)^2$ and we use $H\le a/(2^{20}(\log a)^2)$. Since $a-T_1\ge a/10$ the procedure suffices. Each individual block accounts for at most $kB_k\le a/16$ letters, by the same estimates. The final block may remove more levels than necessary.

Use a fixed order for the deletions within each gap. Record the numbers of blocks by their indices $k$. In the shifted list the same values of $k$ occur at the same boundaries between equal-degree groups, allowing gaps of length zero. Thus the record and the shifted list recover the original, including the gap above $T_1$ and below the first group. Write $\Delta_*$ for the letters freed before the final block, using zero when there is no block. We have
$$
      \Delta_*=\sum_{k\ge1} k B_k n_k\le gF,\qquad
                     \Delta\le gP+a/16,                                     \tag{11}
$$
where $n_k$ omits the final block. Indeed before the final block fewer than $g$ levels have been deleted.

In both cases
$$
                 \Delta\le \sum_{k=1}^P\mu_k\le a^2/2^{30}                    \tag{12}
$$
by (7). The number of records needed in the second case will be estimated in Section 7.

## 4. Choosing the number of insertions

For either compression put
$$
 \begin{gathered}
 W=\sqrt{a+\Delta},\qquad
 M=\min\left(g,W,\frac{W^2}{32H}\right),\qquad
 S_0=\lfloor M/256\rfloor,\\
 l=1+\left\lfloor\frac{5\Delta}{2a}+\frac12\right\rfloor,\qquad
 w=\lceil S_0/l\rceil .
 \end{gathered}                                                             \tag{13}
$$
We shall have $l+1$ ordered high factors, the first $l$ of which insert a total of $S_0$ pairs. Give them counts $s_0,\ldots,s_{l-1}$ summing to $S_0$, as equal as possible, with the larger counts first. We check
$$
 \begin{gathered}
 M\ge2048\log a,\qquad M/260\le S_0\le M/256,\qquad l\le M/2000,\\
 w\le 2S_0/l,\qquad W^2\le6al/5,\qquad w\le\sqrt a/100,\qquad
                         2S_0+l\le g.                                      \tag{14}
 \end{gathered}
$$
The first two estimates use (6) and $g>2^{16}\log a$. We have $W\le a/20000$ by (12) and $a\ge3\cdot2^{30}$. Rounding in (13) gives $W^2\le6al/5$ and $l\le 5W^2/(2a)$. The latter proves $l\le W/2000$ and $l\le W^2/(32H\cdot2000)$ using (6). Also $l\le2+3gP/a\le g/2000$ by (9), (11). Hence $l\le M/2000$. The remaining bounds follow by substitution.

As in A, split the odd numbers in $[3,\lfloor a/(32w)\rfloor]$ into five consecutive groups of sizes differing by at most one. The minimum group size is
$$
                    N=\lfloor(a/(32w)-1)/10\rfloor\ge a/(350w),              \tag{15}
$$
by (14). Choose the first group with at most $q/5$ entries of $\omega$, counted with multiplicity. This group and degree one will be called active. For each $t=0,\ldots,l-1$ take an arbitrary multiset $\tau_t$ of $s_t$ members of the group, independently, with repetitions allowed. The number of lists of choices is at least
$$
                     \prod_{t<l}\binom{N+s_t-1}{s_t}.                        \tag{16}
$$
Define
$$
 B_t'=\sum_{v\in\tau_t}(v-1),\quad b_t=B_t'+2s_t,\quad
 D=\sum_{t<l}B_t',\quad e=i-j-l-2S_0 .
$$
Thus $e\ge0$, $B_t'\le a/32$, $b_t\le a/32+w$ and $D\le la/32$. The symbol $B_t'$ measures letters while $B_k$ in (10) measures levels.

## 5. Moving the letters

Choose ordered, distinct degrees $x_0,\ldots,x_l$ in $(a/4,7a/10]$ absent from $\alpha'$, satisfying
$$
                   \sum_{t=0}^l x_t=j+l-D+\Delta .                           \tag{17}
$$
There are at least $(a/32)^l$ choices. Indeed the mean $A$ of these degrees satisfies $0.35a\le A\le0.62a$ by (5), (6), (14), $D\le la/32$ and $|\Delta-2a(l-1)/5|\le a/5$. For the first $l$ choices keep each partial sum within $a/32$ of the corresponding multiple of $A$. At each step the permitted interval has length $a/16$ and lies inside the required range. The last entry is determined by the sum and is also in range. Forbid previously used entries and $\alpha'$ and at the penultimate choice also forbid collisions involving the final entry. At most $2(r+l)+1$ values are excluded at any step. This leaves the asserted number by (5), (12) and (14).

Set $\beta=\alpha'\cup\{x_0,\ldots,x_l\}$ and
$$
                 \omega'=\omega\cup(1^{S_0+e})\cup\bigcup_{t<l}\tau_t .
$$
These are output profiles in (4).

**High factors.** First polarize the distinguished $V_i$ into $V_{x_0+b_0+e}$ and $V_R$ with
$$
           R=i-x_0-b_0-e=j+l+2S_0-x_0-b_0>0 .
$$
Set $b_l=0$. Independently of the first factor and the low brackets, embed
$$
                V_R W_\alpha\ \longrightarrow\
                   \left(\prod_{t=1}^l V_{x_t+b_t}\right) W_{\alpha'}.         \tag{18}
$$
The total degree in the displayed $l$ receivers is $R+\Delta$ by (17). Each desired receiving degree is at most $3a/4$. For completeness, begin with $R$ single letters from the separate symmetric power. For each unit of decrease required from an equal-degree group of size $u$, append one block of size $u$ to this list. Keep all blocks intact, packing in order to capacity $T_0$. Since $u\le P$, each receiver closed before the end has at least $3a/4$ letters. Consequently at most $l$ receivers are needed, and their degrees padded by zeros dominate the desired list.

This is the construction of [A, Section 4.1](../height-and-gaps/Proof.md#41-the-actual-injection). Polarize the initial symmetric power between receivers. In a block, transfer one letter from each donor into the same receiver. Each donor stays above $T_0$ and each receiver stays at most $T_0$, so the two-position $\mathfrak{sl}_2$ weight strings give injectivity. Within each block the operators commute, preserving the symmetry of the equal donors. Distinct groups keep distinct degrees. Finally balance the ordered receivers to the desired degrees by two-position transfers, using dominance. The receivers are kept separate until the insertion step is complete, so equality of two preliminary degrees causes no loss.

**Low factors.** Apply the pair operators of A (7) in order $l-1,l-2,\ldots,0$ from the corresponding donors, with $e$ additional linear insertions only at donor zero. At stage $t$ the donor decreases from $x_t+b_t$ to $x_t$ (from $x_0+b_0+e$ at the last stage). To recall the operation, $Z_v$ is polarization of $v$ letters out of the donor into a new degree $v$ bracket, with the normalization of A. The pair for odd $v$ is
$$
               \sum_{p=0}^{v-1}(-1)^p\binom{v-1}{p} Z_{v-p} Z_{p+1}.
$$
It commutes with translation and has leading operator $2 Z_v Z_1$. Use one for each member of $\tau_t$ and insert the extra linear brackets by $Z_1^e$ at zero.

Before each stage the number of active brackets is at most
$$
                     q/5+H+2S_0\le\lfloor a/4\rfloor.                        \tag{19}
$$
All current donor degrees, including the final ones, exceed $a/4$. Hence the leading operator injects on the entire corresponding ambient bracket grade by A (6), as in A (7). All lower terms from earlier stages stay lower by compatibility of the profile order with addition. Thus we obtain injections into the stated grades of the actual joint kernel. At the end the high degrees $x_t$ occur once each, separate from the shifted groups. The low count is $q+2S_0+e=i-\ell(\beta)$, as required.

## 6. Intersections among the images

Fix an output grade $\beta,\omega'$, a compression record, $j$ and the active group. In the first rule the record consists of the deleted levels. In the second it gives the numbers of blocks in each gap. The entries above the respective threshold $T_0$ or $T_1$ recover the shifted upper list because all $x_t$ are lower. Thus the record recovers $\Delta$, and (13) recovers $l,S_0,w$ and all $s_t$. Fix the ordered labels $x_0,\ldots,x_{l-1}$. There are at most $P^l$ choices. We leave $x_l$ unknown.

Work on multiplicity spaces. At one stage let $\theta$ be the active input profile of length $p$ and let $\theta'$ be the active output of this stage. By A (6) the compatible summands at label $\gamma$ use a factor of length at most $1+\ell(\gamma)$ for the donor and the active brackets together. The total number of factors, counting brackets separately, just before this stage is at most $j+l+2S_0$. In particular the $e$ linear insertions have not yet occurred. Thus the height of $\mu$ implies
$$
                   p-\ell(\gamma)\le J+1+l+2S_0=:D_0 .                       \tag{20}
$$
Indeed subtract $p+1$ factors and add back at most $1+\ell(\gamma)$ rows. This estimate allows all earlier pairs to count against the height.

Undo the stages in order $0,1,\ldots,l-1$. For fixed data already recovered, the active output profile of the current stage is known. In the Veronese decomposition with the current donor of degree $x_t$, any coordinate in the image has $\theta'-\gamma$ containing the newly inserted peaks and the prescribed new ones. By (20), after those ones are subtracted there are at most $s_t+D_0$ entries left. Consequently each coordinate is used by at most
$$
                            \binom{s_t+D_0}{s_t}                              \tag{21}
$$
choices of $\tau_t$. The total degree of the active output and this donor is fixed, so the compatible decomposition applies across those choices.

Here is the dimension argument in detail. Group the images by the choice at the current reversal and take the span in each group. By the coordinate inequality of [A, Section 3.1](../height-and-gaps/Proof.md#31-how-many-choices-can-meet), the sum of the dimensions of these spans is at most (21) times the dimension of their total span. At a fixed choice the current leading map is a common injection on the ambient input grade by (19). Passing to its inverse on the image preserves all dimensions of spans. The current donor before insertion and the preceding low profile are now known, so one may repeat the argument with the next donor. The still unknown last label lies in the spectator factors throughout. After all reversals (17) determines $x_l$. Removing the labels from $\beta$, reversing the compression and subtracting the inserted low degrees determine the entire input. Fix one rule for the ordered transfers and polarizations, so there is at most one assignment left. The product of (21) therefore bounds the total use of the actual output dimension. This argument needs only coordinate decompositions at individual stages.

For each input and each compression divide all outgoing dimensions by
$$
                (a/32)^l\prod_{t<l}\binom{N+s_t-1}{s_t}.
$$
By (16) and (17) the sum so normalized is at least the input dimension. At a fixed output, compression record and $j$, the preceding argument bounds its use, as a multiple of its dimension, by
$$
  5(32P/a)^l\prod_{t<l}
                 \frac{\binom{s_t+D_0}{s_t}}{\binom{N+s_t-1}{s_t}}
                          \ \le\ 5\exp(-M/200).                              \tag{22}
$$
To check this, $s_t+D_0\le H+6S_0$ and $w\le2S_0/l$. Hence
$$
 \frac{s_t+D_0}{N}
   \le \frac{700 S_0(H+6S_0)}{al}
   \le \frac{840 S_0(H+6S_0)}{W^2}
   \le 840\left(\frac1{32\cdot256}+\frac6{256^2}\right)<\frac15 .
$$
The binomial quotient is at most the $s_t$th power of this ratio. Apply $S_0\ge M/260$ to obtain (22). The factor five accounts for the choice of group. The order of all transfers is fixed once the degree data are specified.

## 7. Counting records

Return to the second compression rule. Fix the output upper list and an integer $\Delta$. We claim the number of possible records is at most
$$
                       2(a+1)\exp(M/400).                                   \tag{23}
$$
There are at most $a+1$ choices of the final block, including no block. The positive integers $k$ occurring at boundaries of the output list are distinct. It suffices to bound all sequences of nonnegative integers $n_k$ for the earlier blocks. Write
$$
                 E_*=\min\{\Delta,\ 8g\max(g,H_*)\}.
$$
By (11) we need $\sum k B_k n_k\le E_*$.

First, the number of sequences satisfying $\sum k n_k\le u$ is at most $\exp(3\sqrt u)$ for every real $u\ge0$. For $u>0$ take $t=1/\sqrt u$. The count is at most $e^{tu}\prod_{k\ge1}(1-e^{-tk})^{-1}$. The logarithm of the product is $\sum_{l\ge1}1/(l(e^{tl}-1))\le 2/t$ by the elementary bound on the sum of inverse squares. The case $u=0$ is immediate. Thus the number of earlier records is at most
$$
                          \exp(3\sqrt{E_*/B_0}).                             \tag{24}
$$
When $H_*=H$ there is also the bound
$$
           2\exp(E_*/(16384 H)).                                              \tag{25}
$$
Indeed take $t=1/(16384 H)$ and use the product with costs $kB_k$. By (10) it is at most $\prod_{k\ge1}(1-(k+1)^{-2})^{-1}=2$.

If $M=W$ use (24) with $E_*\le W^2$. If $M=W^2/(32H)$ we must have $H_*=H$, since otherwise $32H\le W/2$. Here (25) with $E_*\le W^2$ gives an exponent $M/512$. If $M=g$ and $H_*\le g$ use (24) with $E_*\le8g^2$ and $3\sqrt8/4096<1/400$. If $M=g$ and $H_*>g$ use (25) with $E_*\le8gH$. These estimates bound all inverses. No probability on the input degrees is assumed.

## 8. Summing the comparison

For the first rule divide the contributions of (22) further by (8). The outgoing sum still bounds the total input multiplicity of this class. By (9) we have $W\ge g$, and if $H_*=H$ also $W^2/(32H)\ge g/32$. When $H_*=0$ this last term is at least $2W$. Hence $M\ge g/32$. At any output grade there are at most $\binom{i-T_0}{g}$ deletion sets, each determining $\Delta$. As in Section 2.1 the ratio to the binomial in (8) is at most $e^{g/10^8}$. Allowing all $j$ gives total use of the output dimension at most
$$
                    20a\exp(-g/6400+g/10^8)<1/4
$$
since $g>2^{16}\log a$.

For the second rule use (22) and (23) directly. There are at most $a$ possible $j$ and at most $a^2$ integer values of $\Delta$ by (12). At each value, $M$ depends only on the fixed parameters and $\Delta$. By (14) total use is at most
$$
            10(a+1)a^3\exp(-2048\log(a)/400)<1/4 .
$$
We have bounded both classes on the same grades, with their combined use at most $1/2$. Summing over (4) proves $C_i\le K_i/2$. This includes the small increments by Section 2.1, and is immediate for $i>m$. In particular
$$
                         T-S\ge S-f(a,a)\ge0.                                \tag{26}
$$
This proves the theorem. $\square$

## 9. A strict family and remaining restrictions

For $n\ge1$ let
$$
 a=2^{37}n,\qquad b=2a,\qquad v=2n,\qquad
                 m=v+v(b-v),\qquad \mu=(m,v^{a-2}) .
$$
Then $h=a$, $d=v(3a-1-v)$ satisfies (2), and $m>b$ with a legal first row. The source in [A, Section 8](../height-and-gaps/Proof.md#8-simultaneous-attainment-of-the-cap) works with these parameters. More explicitly take the $v$th power of the determinant on all $a$ sites with rows the constant one and the first $a-1$ letters. Multiply by the $(b-v)$th powers of first-letter differences on $v$ disjoint pairs and average over the sites. The polynomial is highest of type $\mu$ and translation invariant. Its individual cap is at most $b$, and the even powers give a nonzero average on generic real inputs.

Selecting one end of each pair, the coefficient of simultaneous degree $b$ on those $v$ sites is positive on generic real inputs. The determinant can take its linear term in all selected sites since there are unselected sites. The differences can take the full selected powers. In every averaged term the simultaneous top coefficient is nonnegative by squaring, as in A. Thus $C_b>0$ and (26) gives $T>S>0$.

The proof spends the height allowance in (19) and (20). It spends the prefix allowance both to find empty levels and to limit the size of a block moved into a receiver. It does not require $b$ to stay in any prescribed range. The parameter $i$ is cut off only at $m$, where later cap increments vanish by Pieri.
