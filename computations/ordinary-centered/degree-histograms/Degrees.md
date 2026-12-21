# A single logarithm in the ordinary Foulkes bound

Research draft of 21 December 2026. This argument and the earlier estimates on which it depends await independent review. No formal verification or priority claim is made.

We propose an upper bound of order $a\log a$ on the area below row two in any failure of the ordinary comparison when the degree ratio stays bounded away from one. First we separate the third row from all the rows below it. In the remaining range a single scalar grade controls the comparison. We count according to the degrees in the other letters at each site. Many different degrees give many small hooks. If there are too few different degrees, we can store the same data in a small part of a two-dimensional array and use the rest of the array to construct independent vectors.

## 1. The result

Work over $\mathbb C$. For $1\le a<b$ and $\lambda\vdash ab$, set
$$
 \begin{aligned}
   S&=[s_\lambda]h_a[h_b], & T&=[s_\lambda]h_b[h_a],\\
   \lambda&=(ab-m-p,m,\nu), & \nu&=(w,\tau),\qquad p=|\nu|,\qquad H=\log a .
 \end{aligned}
$$
Use zero parts when necessary. A failure means $S>T$. It requires $\ell(\lambda)\le a$ by horizontal Pieri.

**Theorem 1.** For every fixed $\eta>0$ and sufficiently large $a$, every failure with $b\ge (1+\eta)a$ satisfies $p\le C_\eta a\log a$. Consequently there are absolute constants $C',a_0$ such that
$$
         \boxed{\quad a\ge a_0,\qquad b\ge C'a\log a
           \quad\Longrightarrow\quad S\le T\quad
                    \text{for every }\lambda\vdash ab .\quad}                   \tag{1}
$$
Indeed take $\eta=1$. Then [Peng, Lemma 2.1](https://hexagonmath.org/pdf/2612.01518v1#page=3) gives $b<a+p$ in a failure. His criterion is needed only for this consequence. The bound concerns ordinary multiplicities. The unrestricted comparison remains open here, including at gap one. The constants are ineffective.

**The new comparison at every gap.** We prove the following assertion without any restriction on the height or on $b-a$ beyond positivity. Suppose $a\to\infty$ and
$$
 \begin{gathered}
  R=a^2/m=O(H^2),\qquad P=w/a,\qquad
  P/H\longrightarrow\infty,\qquad P=O(R),\\
                         |\tau|=O(w),\qquad \limsup \tau_1/w<1.
 \end{gathered}                                                               \tag{2}
$$
Then eventually $T\ge S$. More precisely, at $\ell(\lambda)\le a$ the upper bound $Z$ on the loss at the degree cap in Section 4 satisfies $Z\le a^{-A}D$ for every fixed $A$ and all sufficiently large $a$, with $D$ the increment before imposing the cap. This includes possible zeros. Sections 4 through 9 give a self-contained proof of this assertion using standard representation theory. In particular its application does not require the asymptotic coefficient formulas of the earlier drafts.

**An example.** Put $m=\lfloor a^2/H^{7/4}\rfloor$, $w=\lfloor aH^{3/2}\rfloor$ and $\tau=(\lfloor H\rfloor^{a-3})$, meaning $a-3$ parts of length $\lfloor H\rfloor$. Fill the first row by total size for any $b>a$. These are full-height labels satisfying (2), even at gap one. The product $mw/a^3$ tends to zero.

**Plan.** Sections 2 and 3 reduce the theorem to (2) using estimates from this project and a modification of the [preceding interpolation construction](../grouped-slots/Groups.md). The rest of the paper is independent of those two sections. The argument can therefore be checked in two parts.

## 2. Restricting the possible shapes

Suppose there is a sequence of failures with $a\to\infty$, $b\ge(1+\eta)a$ and $p/(aH)\to\infty$, with $0<\eta\le1$ fixed. The following three inputs are earlier research drafts. For the two deviation bounds, $b-a$ padded zeros after row two turn a bound $E$ on deviations about a common length $c$ into $p\le E+bc\le(1+b/(b-a))E$. Constants here can depend on $\eta$.

* [Absolute bounds, Corollary 2](../absolute-rows/Absolute.md#1-a-product-and-a-family-of-bounds) at index three gives $p=O(a^{3/2})$.
* [Redistribution, Theorem (1)](../redistribution/Comparison.md#1-the-proposed-bound) gives $m+p>a^2/(10^{14}H^2)$. Hence $m\ge c a^2/H^2$ for an absolute $c>0$.
* [Equal coordinates, Theorem 1](../thin-classes/Thin.md#1-the-comparison) gives $p=O_\delta(a)$ on any subsequence with $m\ge\delta a^2$ for fixed $\delta>0$. Thus $m=o(a^2)$.

Write $n=\min(4a,b)$ for this section and the next. Shorten the first row if necessary to obtain $\gamma=(na-m-p,m,\nu)$. This is a partition eventually. With $D_j(\rho)=\dim\mathbf S_\rho\mathbb C^j$ we have
$$
                T\ge T_0=[s_\gamma]h_n[h_a],\qquad
                S\le D_a((m,\nu))\le D_a(\gamma).                             \tag{3}
$$
The first inequality multiplies highest vectors by the $(b-n)$th power of the first pure generator in the symmetric algebra. For the second, ignore symmetry in the $a$ source sites and retain highest weight $(m,\nu)$ in the letters after the first. The first exponent at each site is determined by its other exponents. Matrix Cauchy gives the bound. Here is a dimension check for the last inequality. In Weyl dimension, the factors internal to $(m,\nu)$ give $D_{a-1}((m,\nu))$. Extending this list by a final zero to rank $a$ costs at most
$$
             \prod_{i=1}^{a-1}\left(1+\frac{(m,\nu)_i}{a-i}\right).
$$
The extra factors for the first row of $\gamma$ have the same denominators in reverse order, and all their numerators of the form $\gamma_1-\gamma_j$ in the additive term are at least $m$, since $\gamma_1\ge2m$ eventually. This proves (3).

Apply the [shifted layers area theorem](../shifted-layers/Layers.md#1-the-area-bound) to $\gamma$ at $a,n$. Its conclusion for large area is $T_0\ge D_a(\gamma)$. Since $n-a\ge\eta a$, (3) gives a bound $O(aH)$ on the area of the first $n$ columns, and hence
$$
                         \sum_i\min(\lambda_i,4a)=O(aH).                      \tag{4}
$$
The clipping width grows by a factor at most four, and shortening does not change the contribution of the first row. This uses the dimension conclusion of the area theorem. The ordinary comparison at the shortened first row alone would not suffice.

Let $F=\max(R,H)$, so $H\le F\le C H^2$. We will prove
$$
 \begin{aligned}
      \lambda_{q+2}&=O(aF^{1/q})\qquad(q=1,2,3),\\
      \#\{i:\lambda_i\ge a\}&=O(H^{1/4}).
 \end{aligned} \tag{5}
$$
The entries of $\tau$ smaller than $a$ sum to $O(aH)$ by (4). The first entry is $O(aH)$ by (5) with $q=2$. The remaining entries of size at least $a$ total $O(aH^{1/4+2/3})$ by (5) with $q=3$. Thus $|\tau|=O(aH)$ and $P/H\to\infty$. The first estimate of (5) forces $P=O(R)$. We have reached (2).

## 3. Reading several slots with one minor

We use the [interpolation inequality](../grouped-slots/Groups.md#2-interpolating-the-order-of-the-slots). Select columns from $\gamma$, leaving a partition $\xi$. A test is a product of initial minors of a variable matrix $X$ with $n$ columns called slots. Each selected diagram column of height $h$ specifies one determinant in the first $h$ rows and any $h$ distinct slots. Require the same degree $d_0\le a$ at every slot. If the test values on the $n!$ column permutations span dimension $n!$ over $\mathbb C(X)$, then
$$
                        T_0\ge D_n(\xi)/(n!(e(a+1))^n).                       \tag{6}
$$
Indeed multiply a highest polynomial of label $\xi$ and slot degrees $a-d_0$ by each of $n!$ independent tests and symmetrize. Joint vanishing forces every permuted value of this polynomial to be zero, by matrix inversion. By the two-position strings the balanced weight has maximal dimension. There are at most $\binom{na+n}{n}$ weights, giving (6).

Let $q$ be fixed, $1\le g\le H^{1/4}$ integral, and $k$ the largest power of two at most $\kappa n/F$ with a small fixed $\kappa$. For any fixed $C_0$ there is an even integer
$$
             e_\ast=O(n F^{1/q}/g)
$$
such that any $e_\ast$ heights in $[2+qg,C_0 H]$ of even total size work in (6) when supplemented with two-row columns to give $d_0=200k$ at every slot. Choose $\kappa$ so that $200nk\le m/4$ and $200k<a$. There are enough two-row columns since $p=o(m)$.

**The first two rows.** Use [the color construction and proof](../grouped-slots/Groups.md#3-determining-the-color-of-each-slot) with this $k$. Its preliminary classes have sizes through $3\log_2 k+3$. The main sizes are $L-2$ through $L+3$, with $L=n/(3k)+O(1)\asymp F$. Since $F\ge H$, by decreasing $\kappa$ we have $L>10\log_2 k$ eventually. These are the needed separation and size conditions. There are $k$ singleton colors. Row one is constant, and row two is constant on each color, with different colors distinguished by a constant term and a power of an indeterminate. The two-row tests determine the entire color assignment, allowing every permutation within each color. We recall the use of this conclusion after specifying the taller tests.

**The higher rows.** Split the nonsingleton colors into $g$ batches with $O(n/g)$ slots each, putting whole colors into a least loaded batch in succession. Each color has $O(F)=o(n/g)$ slots. Set $M=\lceil (L+3)^{1/q}\rceil$. In each color give the columns distinct words $v(i)$ of $q$ digits in $\{0,\ldots,M-1\}$. In rows $3,\ldots,2+qg$ use one row for each batch and digit. On a nonsingleton column $i$ of that batch put $s^{M-v_j(i)}$ in its row for digit $j$, with $s$ a new indeterminate. In all rows of other batches put zero.

Fix the color assignment to positions and specify a desired order within colors. For digit $j$ make a list in each batch, putting the position intended for $i$ in it $2v_j(i)$ times. Read the lists together, using one position from each still active batch at a step. Each step uses one minor. The number of steps for this digit is the largest list length, even and $O(nM/g)$ independently of the desired order. Their total over the digits is $e_\ast$. The active sets for a digit are nested, so there are at most $qg$ distinct nonempty row sets in the whole procedure.

For each such set reserve a disjoint pool of at least $\lfloor k/(qg)\rfloor$ singleton columns. In the rows of the set put zero on its pool. On these singleton columns all entries below the first two rows outside the prescribed set are independent indeterminates. In a step reading $l$ positions at height $h$, complete the minor with $h-l$ distinct singleton positions from the corresponding pool, taken cyclically, continuing the cycle between uses. Each pool is much larger than $C_0 H$. Expanding along the $l$ active rows gives, up to sign, the product of the $l$ requested powers of $s$ times a nonzero cofactor independent of the internal permutations. The active submatrix is diagonal after ordering the positions. At least two singleton columns remain, with distinct second coordinates, and the other cofactor rows are free. This works even when several batches end simultaneously.

All slot degrees contributed so far by the taller tests are $o(k)$. The bounds are $2qM$ at a nonsingleton and $1+C_0 H e_\ast/\lfloor k/(qg)\rfloor$ at a singleton. Both are at most fixed powers of $H$. Use [the two-row filling argument](../grouped-slots/Groups.md#4-separating-the-slots-of-one-color) unchanged. The maximum degree before filling is at most $31k$, the three color sets have $(1/3+o(1))n$ positions each and the deficits between $169k$ and $200k$ per slot have even total. Thus edges between sets fill all deficits. For each fixed taller product, take all the two-row ordering tests with these fillings. They still span the indicator of the fixed color assignment, since the added edges have order zero on every surviving assignment. Multiplying this linear combination by the common taller product isolates the desired assignment. Within it, after dividing by the cofactors, the excess order in $s$ over the desired permutation is the sum of squared distances between desired and actual words. Thus each row has a unique minimum on the diagonal. The full rank at this specialization proves the assertion for (6).

**The first line of (5).** Suppose $\lambda_{q+2}/(aF^{1/q})\to\infty$ for $q=1,2$ or $3$. Use $g=1$. Put $r=\#\{i:\lambda_i\ge aH^{1/4}\}=O(H)$ by (4). We can select the $e_\ast$ taller columns of one height parity from indices in $(\lambda_{q+2}/2,\lambda_{q+2}]$, with heights between $2+q$ and $r$. Each of the first $r$ rows keeps at least half its length in $\gamma$ and the rest $\rho$ is unchanged. With
$$
                U=R^{-1}\prod_{i=3}^r(\lambda_i/a)
$$
we have $\log U/r\to\infty$. Indeed $U\ge (\lambda_{q+2}/(aF^{1/q}))^q H^{(r-2-q)/4}$.

We detail the dimension comparison from [the preceding paper, Section 5](../grouped-slots/Groups.md#5-comparing-the-two-dimensions) for this cutoff. The source is bounded by $D_a(\rho)$ times the number of multisets of $a$ exponent vectors in letters two through $r$ with the required sums. A symmetric vector is determined by one ordering for each multiset. For that ordering the lower letters have total multiplicity at most $D_a(\rho)$ by matrix Cauchy, since their degrees determine the first exponents. Set $x_i=\lambda_i/(a+\lambda_i)$, $B_0=\prod_{i=2}^r(1+\lambda_i/a)$ and $z=a/(2B_0)\le1/2$. In the multiset product $\prod_{\alpha\ge0}(1-zx^\alpha)^{-1}$ the log is at most $2zB_0=a$ and the spatial prices cost at most $e^{ar}$. Since $B_0/a\le 2^{r-1}U$, this gives
$$
                S\le D_a(\rho)\exp(a\log U+O(ar)).
$$
In $D_n(\xi)$ keep the lower factors giving $D_{n-r}(\rho)\ge D_a(\rho)$. For each of the first $r$ rows use all factors against lower entries at most $a$, each at least $\gamma_i/(4n)$ eventually. At most $O(r+\sqrt a)$ copies per row are missing by $p=O(a^{3/2})$, with total log cost $o(n)$ per row. Since $\prod_{i=1}^r(\gamma_i/a)\asymp a^2 U$, (6) gives $T_0\ge D_a(\rho)\exp(n\log U-O(nr))$. This contradicts failure since $n-a\ge\eta a$.

**The row count in (5).** Suppose at least $2+12\lfloor H^{1/4}\rfloor$ rows reach $a$. Take $q=12$ and $g=\lfloor H^{1/4}\rfloor$. Then $e_\ast=O(aH^{-1/12})=o(a)$. Write $r=\#\{i:\lambda_i\ge a/2\}=O(H)$. The columns indexed by $a/2<j\le a$ have permissible heights. We show they may be chosen at a cost $o(ar)$ in the log dimension of the tail $\nu$.

To see this put $l=n-2$, and for a column of $\nu$ of height $h$ charge
$$
             C_h=\sum_{i\le h<j\le l}
                          (\nu_i-\nu_j+j-i)^{-1}.
$$
The sum of charges over the indicated interval is at most $rl$, since each pair with $i\le r$ occurs at most $\nu_i-\nu_j$ times. Keep a fixed positive fraction of the columns with charges $O(r)$, then a common height parity and a common index parity. There are still enough. The last condition prevents adjacent deletions. Each Weyl denominator in this charge loses at most half its size, since at most $\lceil(\nu_i-\nu_j)/2\rceil$ columns are deleted between the two lengths. Thus for the remaining tail $\nu'$ the log loss is $O(e_\ast r)=o(ar)$ by $-\log(1-x)\le2x$ for $0\le x\le1/2$.

The increase from $D_a(\nu)$ to $D_l(\nu)$ contributes at least $c_1 ar$ in the log, using just the pairs from the first $r-2$ tail parts to the $l-a\ge\eta a-2$ new zeros. As above, the first two retained rows give at least $n\log(a^2/R)-O(n)$ in the log of $D_n(\xi)$ beyond $D_l(\nu')$. Hence (6) gives
$$
           \log(T_0/D_a(\nu))\ge c_1 ar-o(ar)-n\log R-O(n).
$$
Here $r\ge 12\lfloor H^{1/4}\rfloor$ and $\log R=O(\log H)$. On the other hand $S\le D_a(\nu)\exp(O(a))$ by the same multiset argument with the second letter alone. For that letter the multiset count is bounded by the number of partitions of $m$, at most $\exp(O(\sqrt m))$ by evaluating its generating function at $e^{-1/\sqrt m}$ and using $\sum_{j\ge1}j^{-2}<\infty$. This contradiction proves (5).

## 4. A scalar grade and two distinguished sites

Assume (2) for the rest of the proof. We may assume $\ell(\lambda)\le a$ throughout. Put $\mu=(m,\nu)$ and use letters $x,Y$ for the rows of $\mu$, with $x$ a scalar. For a list of vector variables, called sites, a centered configuration is one with vector sum zero. Let $I_j(\theta)$ denote the multiplicity of type $\theta$ in symmetric polynomials on $j$ centered sites. Put
$$
 \begin{aligned}
    n&=a+1,\qquad L=n-2=a-1,\qquad D=I_n(\mu)-I_a(\mu),\\
    Z&=\sum_{\substack{\mu/\chi\ \mathrm{horizontal}\\|\mu|-|\chi|\ge n}}
                     I_a(\chi).
 \end{aligned}
$$
Then
$$
                            T-S\ge D-Z .                                     \tag{7}
$$
Indeed dehomogenize in the initial letter, before $x,Y$. The raising operators into this letter become joint translations, so the multiplicity counts symmetric polynomials of type $\mu$ on centered sites whose translation-invariant extension has degree at most the inner degree at each site. In particular $S\le I_a(\mu)$. On $n$ sites use coordinates given by the first $a$ sites centered among themselves and the last minus their mean. The last coordinate is the only one involving the last independent site. By Pieri the image in degrees at least $n$ there has multiplicity at most $Z$. Its kernel satisfies the cap $a$ at every site by symmetry. The first row for outer degree $n$ and inner degree $a$ is legal since $2m+p=o(a^2)$. Multiplication by a pure power now proves (7). This is the [centered projection](../redistribution/Comparison.md#2-two-bounds-on-the-same-difference).

Write $W(s)$ for the multiplicity of $\nu$ in the $Y$ letters at $x$-degree $s$ on $L$ symmetric, independent sites. Write $W^+(s)$ when each site must have positive total degree. Then
$$
                         Z\le\sum_{0\le s\le m-n}W(s).                         \tag{8}
$$
Indeed each $\chi$ in $Z$ interlaces $\nu$ on branching off $x$. The corresponding line of $Y$-highest vectors has scalar degree $s=|\chi|-p$. These subspaces are independent. Eliminate one of the $a$ sites by centering. This is injective and preserves symmetry on the remaining $L$.

Take an even integer $B\ge4$ to be chosen below. Put
$$
                   s_0=m-B,\qquad U=W^+(s_0).
$$
Let $\mathcal V$ be the polynomial space on $L$ symmetric sites of positive total degree strictly less than $B/2$ at each site. Use its component of degree $m+p-B$. We have
$$
                      D\ \ge\ [s_\mu]\, h_B\,\operatorname{ch}\mathcal V .     \tag{9}
$$
To recall the [two-site construction](../redistribution/Comparison.md#3-two-equal-largest-degrees), polarize the degree $B$ factor equally on two new sites and symmetrize on all $n$ sites. Restrict to the centered locus. Substitute $u,-u-\sum z_i,z_1,\ldots,z_L$. Degree $B$ in $u$ requires exactly the distinguished pair on the first two sites, giving back the tensor up to a nonzero scalar. The image vanishes on setting one site to zero. This restriction onto the centered $a$-site polynomials is surjective. Positive-degree sums of single-site monomials generate by expansion of products and induction on coincidences, and lift by the same expressions. This proves (9).

The $\nu$ multiplicity at $x$-degree $s_0$ in $\mathcal V$ counts constituents $\chi$ interlacing $\nu$, with
$$
      \chi=(s_0+t,\rho),\qquad \nu/\rho\ \text{horizontal},\qquad
                                      t=p-|\rho|.
$$
Indeed $\chi_1\ge\nu_1\ge\chi_2\ge\nu_2\ge\cdots$. Pieri in (9) keeps exactly those with $t\le B$, since $\chi_1\le m$ is the only additional inequality. For each $t>B$ their sum is bounded by
$$
                 [s_\nu]\, h_t(Y)\, \mathcal W_{t}(Y),                        \tag{10}
$$
where $\mathcal W_t$ is the character of symmetric polynomials on $L$ sites of scalar degree $s_0+t$, total $Y$-degree $p-t$ and the same site bounds as $\mathcal V$. Branch off $x$ at degree $\chi_1$ and use Pieri on $Y$ to see this. Thus we can compare $D$ with $U$ by estimating two losses, the omitted site degrees in $U$ and (10).

## 5. Profiles and scales

For $k\ge0$ let $V_k=\operatorname{Sym}^k Y$, writing $Y$ also for the underlying letter space. A profile is a multiset of pairs $(i,k)$ of scalar and $Y$ degrees. It contributes the multiplicity of $\nu$ in
$$
            \bigotimes_{i,k}\operatorname{Sym}^{c_{ik}}(V_k),                 \tag{11}
$$
where $c_{ik}$ is the multiplicity of a pair. This follows by taking one assignment to the sites and imposing its stabilizer. Distinct profiles give a direct sum. For (10) tensor also with $V_t$.

The relevant scales are
$$
 \begin{gathered}
   N=(mw)^{1/3},\qquad v=\left\lceil\sqrt{mH}(P/H)^{1/8}\right\rceil,
       \qquad l=\lfloor m/v\rfloor,\qquad h=\lceil v/l\rceil,\\
                         B=2\lfloor v/32\rfloor .
 \end{gathered}                                                               \tag{12}
$$
We record the limits explicitly. We have $N=O(a)$, $v=o(N)$, $m/v\to\infty$, $v^2/m\gg H$ with ratio tending to infinity, $h=o(P)$ and $p\asymp w=O(aH^2)$. Indeed
$$
       v/N\asymp (H/R)^{1/6}(H/P)^{1/3}(P/H)^{1/8}
                           =O((H/P)^{3/8}).
$$
Also $v\gtrsim a/\sqrt H$, $v=o(a)$ and $v/\sqrt m\to\infty$. In what follows a negligible bound means at most $a^{-A}U$ for each fixed $A$ and all sufficiently large $a$. This convention also covers $U=0$.

For a list $c_k=\sum_i c_{ik}$ call the list spread if
$$
                           \sum_{k\ge1}\min(c_k,l)\ge v.                       \tag{13}
$$
Otherwise call it concentrated. Section 6 shows that all concentrated profiles together are negligible, even at any scalar grade through $m$. Section 7 proves rapid growth at a fixed spread list, and Section 8 deals with the $Y$ degrees.

## 6. Encoding a concentrated profile in two letters

We claim that for some $c>0$ along (2),
$$
       \sum_{s=0}^m W(s)_{\mathrm{concentrated}}\le e^{-cN}U.                 \tag{14}
$$
It suffices to have $\exp(o(N))$ profiles and to bound each contribution by $\exp(-2cN)U$. We do not require independence between the constructions for different inputs.

**Counting the profiles.** Call $k=0$ and all $k\ge1$ with $c_k\ge l$ common. There are at most $h+1$ common values and fewer than $v$ exceptional sites. Recording the common values and their counts costs $O((h+1)\log a)=o(N)$ in the logarithm. For their positive scalar exponents use one partition per value. The number of partitions of $u$ is at most $\exp(C\sqrt u)$, by the same generating function estimate as in Section 3. Recording the sizes and using Cauchy-Schwarz, we pay $O((h+1)\log a+\sqrt{(h+1)m})=o(N)$. Zero exponents are determined by the counts.

For the exceptional sites count multisets of at most $v$ pairs of total degrees bounded by $m,p$. Use
$$
     x=e^{-v/m},\qquad y=e^{-v/p},\qquad z=\frac{v^3}{16mp}=o(1)
$$
in $\prod_{i,k\ge0}(1-zx^iy^k)^{-1}$. Its logarithm is at most $2z/((1-x)(1-y))=O(v)$. Thus the log count is at most $O(v)+v\log(16mp/v^3)=o(N)$, since $mp\asymp N^3$ and $v/N\to0$. Also the number of distinct common pairs is $O(h+1+\sqrt{(h+1)m})=O(v)$ by summing the least possible distinct exponents at each value. The total number of pairs of positive multiplicity is therefore $o(N)$.

**Freeing one site.** Fix an input profile. In the letters $Y=(y,Z')$ take highest vectors of shape $\nu=(w,\tau)$ in (11), using one ordered realization of its groups. Designate one site and set its $Z'$ coordinates to zero. Set every $y$ coordinate to one. This is injective. On the open set of nonzero $y$ coordinates first normalize them by the prescribed separate degrees $k$. Then the common shear $Z'_i\mapsto Z'_i+y_i u$ can kill the designated row of $Z'$ without changing a highest vector. This restriction preserves highest type $\tau$ in $Z'$ and symmetry within each remaining group.

Consequently the input multiplicity is at most the multiplicity of $\tau$ on $L-1$ sites in the $Z'$ letters with just the indicated group symmetries. One may split the remaining groups further, keeping symmetry within each new group, and omit the bounds $k$ on the degrees in $Z'$. We use this freedom to distinguish individual sites.

**Packing the groups.** Fix $0<\zeta<1/2$ with $\tau_1\le(1-\zeta)w$ eventually. Choose a small constant $0<\delta<\zeta$ with $\delta N<L/2$ eventually. Separate $\lfloor\delta N\rfloor$ sites individually, in any fixed way. Give every remaining group and each separated site a distinct pair $(i',j')$ of new $x,y$ exponents. We require $i'\ge1$. For remaining common groups take
$$
      i'=1+\lfloor i/4\rfloor,\qquad
      j'=4\,\operatorname{rank}(k)+(i\bmod 4),
$$
with ranks of the common values starting at zero. The total cost, counting all sites, is at most $L+m/4$ in $x$ and $4(h+1)L=o(w)$ in $y$.

For remaining exceptional groups and for the separated sites use the rectangle of integer points
$$
                 1\le i'\le m/(10N),\qquad
                        w/(20N)\le j'\le w/(10N).                             \tag{15}
$$
The intervals grow and the second is disjoint from the common range because $N=O(a)$ and $h=o(P)$. Its size as a rectangle is asymptotic to $N/200$. Allocate distinct points to the remaining exceptional groups first, at cost $o(N)$ points. For sufficiently small fixed $\delta$ there are $\exp(\Omega(N))$ choices of the unordered set of points for the separated sites. Use a fixed order for assigning any such set. Fewer than $v+\delta N$ sites use the rectangle, so the combined costs for all $L-1$ sites are below $m/2,\zeta w$ respectively, eventually.

**Restoring the highest type.** For each packing let $I,J$ be its total $x,y$ grades. Give the designated site $x$-degree $s_0-I>m/3$ and total $Y$-degree $d=w-J>(1-\zeta)w$. This site is isolated by its scalar degree, since all other scalar degrees are at most $1+m/4$. It contributes $V_d$. On the remaining sites keep the multiset of scalar degrees and allow all $Y$ polynomials of degree $J+|\tau|$, imposing symmetry for equal scalar degrees. Call the resulting $Y$ module $A$. At $y$-degree $J$ its $\tau$ multiplicity in $Z'$ is exactly the $\nu$ multiplicity in $V_d\otimes A$. In fact branching counts the constituents $\theta$ of $A$ interlacing $\tau$ with $\theta_1=J+|\tau|-|(\theta_2,\ldots)|$. The excess $\theta_1-J$ is the size of a horizontal strip from $\tau$, at most $\tau_1\le d$ by (2). Thus $\theta_1\le w$, precisely the remaining Pieri requirement.

At fixed $I,J$ and fixed multiset of scalar degrees, distinct packings give distinct multisets of pairs $(i',j')$ because the individually assigned points can be read off after removing the fixed groups. Their $\tau$ spaces therefore add before applying this equality of multiplicities. Different scalar multisets or values of $I$ are already separated by the scalar degrees, including the unique large one. Different $J$ give different $Y$ degrees on that site. All sites have positive total degree. This proves that $U$ dominates the input multiplicity times the number of choices, proving (14).

## 7. Growth at a spread list

Write $A_c(s)$ for the contribution to $W(s)$ at one fixed list of counts $c=(c_k)$, leaving the scalar exponents free. With $c_0$ pure scalar sites the corresponding contribution to $W^+(s)$ is $A_c(s-c_0)$ by adding one to the exponent at each pure site. Negative grades have count zero.

For any fixed $\epsilon>0$, at a spread list we have
$$
 A_c(u)\le\exp(-c_\epsilon v^2/m) A_c(u+t)
              \qquad(0\le u,\quad t\ge\epsilon v,\quad u+t\le m).            \tag{16}
$$
Here $c_\epsilon>0$. Decomposing by the permutation group within each $k$ gives a nonnegative linear combination of products
$$
         \prod_k s_{\theta(k)}(1,q,q^2,\ldots),\qquad |\theta(k)|=c_k
$$
as the generating function for these scalar grades. Indeed take the multiplicity space of $\nu$ in the ordered tensor of the $V_k$, then take its simultaneous invariants with the scalar polynomials. Schur-Weyl duality and self-duality of Specht modules give the products. By principal specialization each is a fixed power of $q$ times a product of factors $(1-q^j)^{-1}$ indexed by the hook lengths $j$. At least $\min(c_k,l)$ hooks in each diagram have length at most $l$. Take the last $\min(c_k,l)$ boxes in any standard numbering. All the other boxes in each of their hooks have larger numbers.

**A coefficient comparison.** Reserve a factor of length one and choose $v-1$ other factors of lengths at most $l$. In an occupation vector for grade $u$, at least $v/2$ chosen factors have weight (length times occupancy) at most $4m/v$ for large $a$. Put
$$
                 j_\ast=\left\lfloor \min(1,\epsilon)
                                      \frac{v^2}{64m}\right\rfloor .
$$
Choose $j_\ast$ of these light factors. On each add the least occupancy of weight at least $16m/v$. The cost per factor is at most $17m/v$, so the remaining shift can be put on the reserved factor. An output of grade at most $m$ contains at most $v/16$ factors of weight at least $16m/v$. Specifying the chosen subset determines the input by subtraction. Comparing the binomial counts gives a gain of at least $4^{j_\ast}$ eventually, proving (16). The initial power of $q$ is unchanged.

At grades $s\le m-n$ the shift to $s_0-c_0$ is at least $n-B-c_0\ge v+2-B$ by (13). Apply (16), sum over lists and use (14). Since $v^2/m$ grows faster than $\log a$, (8) gives
$$
                                 Z\le a^{-A}U                                 \tag{17}
$$
for every fixed $A$ eventually.

**Large scalar exponents in $U$.** For spread lists the contribution with some exponent $i\ge B/4$ is negligible as well. Fix a profile having such an exponent. Choose its largest exponent and one corresponding $k$ by a fixed rule. Replace one occurrence of that pair by $(i',k)$, with $1\le i'\le\lfloor 2\sqrt m\rfloor+1$ absent among all scalar exponents. Such a value exists by summing distinct positive integers. The chosen occurrence splits off from its symmetric power and has no further imposed symmetry at the new pair. This bounds the old multiplicity by the new one. The list $c$ and positivity of every site are unchanged. The output profile and the three integers $i,i',k$ recover the input, with only polynomially many possible records. The new scalar grade is lower by at least $B/8$ eventually. Apply (16) from this grade after subtracting $c_0$ to $s_0-c_0$. The polynomial number of grades and records is absorbed by the exponential bound. Concentrated lists are already covered by (14).

## 8. Redistributing a large degree in the remaining letters

We control both the part of $U$ having some $k\ge B/4$ and the sum of (10). Put $J=\lfloor a^{2/3}\rfloor$ and call a site small here if $k\le H^6$. We use a donor of $Y$-degree $d$ with
$$
                      B/4\le d\le p,\qquad K=\lfloor d/(2J)\rfloor .
$$
Then $K\gtrsim a^{1/3}/\sqrt H$ and $K=O(a^{1/3}H^2)=o(J)$. The donor occupies one of the $L$ output sites. We explain how to make room for it in each application.

**The transfer on $K$ positions.** Besides the donor select $K-1$ ordered small sites with old $Y$ degrees $k_2,\ldots,k_K$. Replace all $K$ degrees by distinct integers $z_1,\ldots,z_K$ in $[J,4J]$ of sum $d+\sum_{i=2}^K k_i$, avoiding the final $Y$ degrees of the other sites. The latter forbid at most $p/J=o(J)$ integers in the interval. There are at least $(J/8)^{K-1}$ ordered choices, as in [the distinct-entry count](../redistribution/Comparison.md#4-redistributing-a-list). Indeed the required mean is in $[2J,3J]$ eventually. Choose the first $K-2$ entries within $J/4$ of that mean on the side opposing the current cumulative deviation, keeping it within $J/4$. Choose the penultimate within $J/4$ and force the last, excluding used and forbidden values at either position and the one possible equality.

For each choice we have an equivariant injection
$$
                      V_d\otimes\bigotimes_{i=2}^K V_{k_i}
                            \longrightarrow \bigotimes_{i=1}^K V_{z_i}.       \tag{18}
$$
The input dominates the output. In every proper suffix of the decreasing lists all input entries are below $J$ and all output entries are at least $J$. Any balancing of an ordered degree list by dominance is obtained by moving units from larger entries to smaller ones and reordering. Take the first surplus and next deficit against the decreasing target. Prefix dominance persists, the two degrees differ by at least two, and the sum of squares decreases. Each single transfer is injective by the two-position $\mathfrak{sl}_2$ commutator, since the squared norm of the transfer minus that of its adjoint on the same input is the positive degree difference times the squared norm of the input in the factorial norm. This proves (18). The new factors cannot collide with any others. Splitting off selected factors from old symmetric powers before the transfer is an inclusion.

**Large $k$ in $U$.** Choose one site with largest $k\ge B/4$ as the donor, taking $d=k$. Choose $K-1$ small sites by a fixed rule, since at most $p/H^6=o(a)$ sites are not small. Keep every scalar degree unchanged. Formula (18) gives an output in $U$.

**The strip error (10).** Here $d=t$ is a separate factor. There are initially $L+1$ positions including it. We first remove an ordinary small site, retaining its scalar degree for the donor. The following argument uses the length bound and is essential when every ordinary $Y$ degree is positive.

For a fixed profile work on ordered variables with the prescribed symmetries, taking the letter dimension to be $\ell(\nu)\le a-2=L-1$. This preserves the multiplicity of $\nu$. Select a small site $i_0$ by a fixed rule and write $k_0$ for its $Y$ degree. Replace its vector argument by
$$
                    Y_{i_0}=\sum_{j\ne i_0} u_j Y_j,                          \tag{19}
$$
summing only over the other $L-1$ ordinary sites. Take all coefficients in the independent indeterminates $u_j$. These maps are jointly injective, since the remaining ordinary vectors span the letter space on a dense open set and the omitted argument then ranges freely. They are equivariant. For a monomial $\prod u_j^{r_j}$ the coefficient has degrees $k_j+r_j$. At most $k_0\le H^6$ sites are hit, meaning $r_j>0$. All permutations within each untouched group still preserve the coefficient. Hence the original multiplicity is at most the sum of the multiplicities with these changed degrees, keeping the hit sites separate. We may use all $(L-1)^{k_0}$ ordered strings as an upper bound on the number of coefficients, including the empty string.

Place the donor at the released position, with that position's original scalar degree. On each hit site change the scalar exponent to a distinct value $2a+j$, using its ordinary site index $j$. This separates it from every unhit site, since each original scalar exponent was at most $B/2\le a$. Let $\Delta$ denote the total increase, at most $3aH^6$. We must reduce the scalar sum by $t+\Delta$ to reach $s_0$.

Select the $K-1$ largest scalar exponents on the small sites excluding the released and hit sites. The eligible sites have total scalar degree at least $m/2$ eventually. Indeed the nonsmall sites cost at most $ap/H^6=o(m)$, and exclusions cost at most $a(1+H^6)=o(m)$. Thus the first
$$
                         j_0=\lceil 2a(t+\Delta)/m\rceil=O(1+H^8)
$$
largest already have sum at least $t+\Delta$, and $j_0<K-1$ eventually. Reduce the exponents in descending order until the required sum is removed, using whole exponents except possibly the last. Use (18) on the donor and the $K-1$ selected sites. The new $Y$ degrees ensure positivity even at scalar exponent zero. Every coefficient comparison has now been made with the same output space $U$.

**Counting backwards.** For fixed $d$, given the output there are at most $(p/J)^K$ ways to name the ordered new sites, since each has $Y$ degree at least $J$. Record the old small degrees in at most $(1+H^6)^{K-1}$ ways. The first position was the donor. In the first construction its scalar degree did not change. In the second we can record the index and old pair of the released site, the index, old pair and increment of each hit, and the old scalar degrees on the initial segment of selected sites where subtraction occurred. Record also the length of this segment. The scalar degrees of all others are read unchanged. The number of these extra records is at most $\exp(O(H^9))$, since each entry is polynomially bounded in $a$ and there are $O(1+H^8)$ entries. The hit sites are identified by their special scalar exponents. These data recover the input multiset, the coefficient of (19) with a fixed original indexing, and the ordered choice of new degrees. Use deterministic rules for all ties. No ordering of identical initial sites needs to be recovered.

For a fixed $d$, sum the individual coefficient comparisons over choices and divide by the minimum number of choices per coefficient. Relative to $U$ the resulting bound is at most
$$
            \exp(O(H^9))\,\frac{(p/J)^K(1+H^6)^{K-1}}{(J/8)^{K-1}} .
$$
Because $p/J^2=O(a^{-1/3}H^2)$ and $K\gtrsim a^{1/3}/\sqrt H$, this is negligible even after summing over $d\le p$. This bounds both losses.


## 9. Conclusion

If the total degree at a site reaches $B/2$, at least one of its two degrees reaches $B/4$. Sections 7 and 8 therefore bound all contributions of $U$ excluded from $\mathcal V$, as well as all terms in (10). Equations (9) and (17) imply for every fixed $A$ and sufficiently large $a$ that
$$
                           D\ge(1-a^{-A})U,\qquad Z\le a^{-A}U .
$$
Increasing $A$ gives the assertion about $Z/D$ in the inequality form of Section 1. In particular (7) proves the comparison under (2). The reductions in Sections 2 and 3 yield Theorem 1.

**The remaining logarithm.** In (16) the gain has logarithm of order $v^2/m$. The proof pays polynomial factors in (8) and in the removal of a large scalar exponent. To absorb them this argument takes $v^2/m$ larger than $\log a$. At the same time the packing of common groups needs $v^2/m$ small compared with $w/a$. This is the present obstruction when $w/a$ grows more slowly. Improving the scalar estimates alone would also leave the short-row area bound (4) to be sharpened.


## 10. A finite comparison at gap one and above

Take $a=32$ and $\lambda=(32b-66,33,33)$ for any $b\ge33$. Then
$$
                         T-S\ge 1\,249\,793,\qquad S=2\,137\,322\,867 .       \tag{20}
$$
For clarity we give two calculations. Write $M_{l,r,c}(u,v)$ for the number of multisets of $l$ pairs of nonnegative integers with vector sum $(u,v)$ and each pair sum in $[r,c]$. These are coefficients of
$$
               \prod_{r\le i+j\le c}(1-z x^i y^j)^{-1}.
$$
The [integer calculation](example.py) multiplies these series by the usual increasing recurrence in the power of $z$.

First take $B=12$ in (9), so the other $31$ sites have degrees between one and five. A horizontal strip of size $12$ from $(33,33)$ leaves $(33,21)$. The two-letter Weyl difference in (9) gives
$$
      D\ge M_{31,1,5}(21,33)-M_{31,1,5}(34,20)
                      =2\,206\,100-2\,041\,712=164\,388 .
$$
Here (8) has only scalar grade zero, so $Z\le M_{31,0,33}(0,33)=10\,141$. This single choice of the pair proves $T-S\ge154\,247$ by (7).

For the sharper number take $b=33$. Put $A=M_{l,0,c}$ and
$$
             F(u,v)=A(u,v)-A(u-1,v)-A(u,v-1)+A(u-1,v-1).
$$
Dehomogenizing the first letter, the two subtractions impose the crossing factors of the Weyl denominator. Its remaining factor gives $F(33,33)-F(34,32)$. At $(l,c)=(32,33)$ this is $2\,137\,322\,867$ and at $(33,32)$ it is $2\,138\,572\,660$. For $b\ge33$ the source cap is automatic by horizontal Pieri at width $33$ on centered sites. The target is nondecreasing by multiplication by the initial pure power. This proves (20) independently of the asymptotic arguments.
