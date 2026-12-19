# An alternating formula for all deficit rows

Research draft of 19 December 2026. Independent mathematical review is pending.

## 1. The ordinary comparison

Let $b\ge3$ be odd, $a=b-1$ and $\lambda\vdash ab$. Work over the complex numbers. Our question is whether
$$
                    S=[s_\lambda]h_a[h_b]\le T=[s_\lambda]h_b[h_a].
$$
By Pieri the source is zero beyond $a$ rows. Pad shorter partitions to $a$ parts. Set $c=b+1$ and $e=\lambda_a$. Among the first $a-1$ rows let $\sigma$ list the positive deficits from $c$, and $\theta$ the positive excesses, both in decreasing order. Missing parts are zero. Write
$$
  h=|\sigma|,\quad v=|\theta|,\quad w=h+v,\quad
  \ell=\ell(\sigma),\quad L=2w-b-1 .
$$
The size identity gives $e+v-h=2$. The [disjoint transfer](../disjoint-transfer/Surplus.md) covers $e\ge3$. Throughout the calculation assume $0\le e\le2$.

The [binary formula](../binary-stability/Comparison.md) gives limits $A\le B$ for the two multiplicities when the small partitions are fixed and $b$ grows through odd widths. The [transfer action](../binary-strings/Comparison.md) expresses $B-T$ as a count of high spins when one deficit is sufficiently large. We extend that calculation in two directions.

* We give an exact formula for $A-S$ and $B-T$ with **no size assumption on the deficits or on $w$**. Deleting successive rows gives an alternating sum of spin counts. There is a further term when the number of available sites is small.
* We give two sufficient conditions for the inequality. One uses the number of deficit rows. The other uses the second deficit in place of the first, by lifting all pure quadratic factors together.

**Theorem 1.** Suppose $0\le e\le2$. Each of the following conditions suffices for $S\le T$.
$$
 \begin{aligned}
            L&<2(\ell-1),                                      &&\text{or}\\
            h&\ge L+\sigma_2+6. &&
 \end{aligned}                                                   \tag{1}
$$
The first condition gives $S=A$ and $T=B$. The second allows $B-T$ to grow without bound.

**Corollary 2.** Let $M=\sum_i(\lambda_i-b)_+$ count the boxes moved from the rectangle $(b^a)$. For integral $K\ge0$, with no condition on the last row,
$$
              \boxed{\qquad M\le b+K,\quad b\ge8K+18
                                     \quad\Longrightarrow\quad S\le T.\qquad}    \tag{2}
$$
If $e=0$, $b\ge8K+10$ suffices.

The alternating sum and the additional term in the exact formula can be large. Controlling them together in general is open in this work.

## 2. The height bound

We first prove the first assertion of Theorem 1 directly. The hypothesis implies
$$
       b\ge 2w-2\ell+2=2v+2(h-\ell)+2\ge w+2 ,
$$
where $v\ge h\ge\ell$. Thus $S=A$. By [the earlier signed formula](../binary-stability/Comparison.md#4-a-series-for-the-entire-correction), $B-T$ is the coefficient of $z^L s_\sigma(Z)s_\theta(X)$ in a series $R$. Only the following factors of $R$ contain $Z$.
$$
 \operatorname{Sym}(Z)
 \prod_i(1-z^2 Z_i)
 \prod_{i,j}(1-z^4 Z_i X_j)
 \prod_{\substack{s\ge1,\ t\ge0\\s+t\ge2,\ s\le 2+t}}
 \ \prod_{j=2(s+t-1)}^{s+3t}
     \operatorname{Sym}\left(z^j\operatorname{Sym}^s Z
                               \otimes\operatorname{Sym}^t X\right).
$$
Here $\operatorname{Sym}$ without an exponent means the entire symmetric algebra. We call degree in $z$ the cost. The free first factor gives one row. In the two numerators, $q$ copies of $Z$ cost at least $2q$ and can add at most $q$ rows. In the last product $q$ generators of a given type lie in a tensor product with $q$ copies of $\operatorname{Sym}^s Z$. They cost at least $2q$ and add at most $q$ rows by Pieri. Thus at cost $L\ge0$ the height is at most $1+\lfloor L/2\rfloor$. A negative cost gives zero. This proves $B=T$ in the stated range.

For Corollary 2 take $S>0$ and $e\le2$, using the disjoint transfer for the other last rows. We have $M=b-e+h-\ell$ and hence $h-\ell\le K+e$. The [alternating count at reference width $b$](../binary-stability/Comparison.md#6-returning-to-the-original-rectangle) gives $v\le3K+4+e$. In brief, among the $a$ alternating sites at most one is empty, so at least $2a-2-M$ are linear. At most $M-b+e$ of the linear sites use a positive letter other than the first. The remaining linear sites need distinct negative letters. The number of available negative letters is the number of rows longer than $b$, namely $M-v$. This proves the asserted bound on $v$. Consequently
$$
                      2v+2(h-\ell)+2\le 8K+10+4e .
$$
This proves (2).

## 3. The number of sites

We now give the formula at arbitrary width. Use the virtual core characters $E_{D,k}$ of [the binary calculation, equation (8)](../binary-stability/Comparison.md#3-character-extraction-at-finite-width), for $D=1,2$. We recall them to specify the signs. Let $H$ be the $D$-dimensional core, and use letter spaces $Z,X$ of dimensions $\ell,\ell(\theta)$. Set
$$
  \mathcal V_D=\bigoplus_{\substack{s,t\ge0\\s+t>0,\ s\le D+t}}
              \operatorname{Sym}^{D+t-s}H\otimes
              \operatorname{Sym}^s Z\otimes\operatorname{Sym}^t X .
$$
With $\Lambda_-(U)=\sum_i(-1)^i\bigwedge^i U$, take the two Schur coefficients in $Z,X$ to form
$$
 E_{D,k}=\left[\operatorname{Sym}^k \mathcal V_D\ \operatorname{Sym}^e H\
     \Lambda_-\!\left((Z\otimes H^*)\oplus(H\otimes X)\oplus(Z\otimes X)\right)
                                               \right]_{\sigma,\theta}.
$$
Only $k\le w$ occurs. The core degree is $Dk+2$. Let $m_k(P,Q)$ be the signed multiplicity of the rational two-row type $(P,Q)$ in $E_{2,k}$, with $P\ge Q$ and $P+Q=2k+2$. Define
$$
 \begin{aligned}
   C_1 &= \sum_{k\ge b}\dim E_{1,k},\\
   C_2 &= \sum_{k\ge b+3}\ \sum_{\substack{P\ge Q\ge c+3\\
                           P+Q=2k+2,\ P\ \mathrm{odd}}} m_k(P,Q).
 \end{aligned}                                                       \tag{3}
$$
Dimensions and multiplicities here are extended linearly to virtual characters.

**Proposition 3.** Write $R$ for [the full series (11)](../binary-stability/Comparison.md#4-a-series-for-the-entire-correction) including the factors independent of $Z$. Then at every width under consideration
$$
           A-S=C_1,\qquad B-T=[z^L s_\sigma(Z)s_\theta(X)]R+C_2 .       \tag{4}
$$

**Proof.** For the source, equation (9) of the binary calculation sums $\dim E_{1,k}$ through $a=b-1$ while the limit includes every $k$. For the target, the limit counts $P$ even. The finite multiplicity requires also $k\le b$ and $P\le c$ by the decomposition of the binary quadratic ground factor. In fact $P\le c$ implies $k\le b$ since $k+1\le P$. Thus the true loss counts the even $P>c$ with their signs, for every $k$.

Let $f_i$ be the coefficient of $x^i$ in $\sum_k E_{2,k}(x,1)$. The formal expansion of $R$ gives
$$
     [z^L s_\sigma(Z)s_\theta(X)]R
                      =\sum_{j\ge0}(-1)^j f_{c+2+j}.
$$
This algebraic identity uses the substitution $Z\mapsto zZ$, $X\mapsto z^3 X$ and $x=z^{-1}$ as in the earlier proof. It uses no bound on $k$.

One constituent $(P,Q)$ contributes the interval of exponents $Q$ through $P$ to $f$. When $Q\le c+2$, the displayed alternating sum counts it exactly if $P>c$ is even. When $Q>c+2$ the whole interval is present. It has odd length since $P+Q$ is even. Its contribution is $+1$ for even $P$ and $-1$ for odd $P$. For the latter one must add one back. This is precisely $C_2$, since $k+1\ge Q\ge c+3$ implies $k\ge b+3$. This proves (4).

## 4. Deleting successive rows

Pad $\sigma$ indefinitely by zeros. For $i\ge1$ put
$$
      \beta_i=(\sigma_1+1,\ldots,\sigma_{i-1}+1,
                       \sigma_{i+1},\sigma_{i+2},\ldots),\qquad
      r_i=|\beta_i|=h-\sigma_i+i-1 .
$$
In particular $\beta_1$ removes the first row. Even deleting a padded zero may matter.

**Lemma 4.** For a symmetric polynomial $F$ in the stable alphabet convention,
$$
     [s_\sigma(Z)]\operatorname{Sym}(Z)F(Z)
            =\sum_{i\ge1}(-1)^{i-1}[s_{\beta_i}(Z')]F(1,Z').           \tag{5}
$$
Use enough variables for every coefficient before specializing. In particular the right side is evaluated in separate alphabets of suitable lengths. One may apply (5) coefficientwise whenever the degrees in $Z$ are bounded at the chosen coefficient.

**Proof.** Take $F=s_\mu$. By branching the indices on the right satisfy
$$
 \begin{cases}
    \mu_j\ge\sigma_j+1\ge\mu_{j+1} & j<i,\\
    \mu_j\ge\sigma_{j+1}\ge\mu_{j+1} & j\ge i .
 \end{cases}
$$
If $\mu_i>\sigma_i$, pair $i$ with $i+1$. The first inequality now holds at $j=i$ and $\mu_{i+1}\le\sigma_{i+1}$. In reverse, for $i>1$ with $\mu_i\le\sigma_i$, pair $i$ with $i-1$. The second inequality holds at $j=i-1$ since $\mu_{i-1}\ge\sigma_{i-1}+1$. The unpaired index is $i=1$ with $\mu_1\le\sigma_1$ when all its other inequalities hold. These are exactly the horizontal strip conditions of Pieri on the left.

For a partition $\beta$ use the [transfer space of Section 3](../binary-strings/Comparison.md#3-a-different-action-on-the-modes), with $\beta$ in place of the first-row deletion. Here is its full description. Write $V_j=\operatorname{Sym}^{2j}\mathbb C^2$ for spin $j$, with weights $-j,\ldots,j$. For each $u,t$ take $\operatorname{Sym}^u Z'\otimes\operatorname{Sym}^t X$ times a space given as follows.
$$
 \begin{array}{c|c}
    (u,t) & \text{space}\\ \hline
    (2,0) & V_0\\
    t=1,\quad 0\le u\le3 & V_{3-u}\\
    t\ge2,\quad 0\le u\le2+t & \operatorname{Sym}^{2+t-u}V_1
 \end{array}
$$
Take the symmetric algebra on the sum of these spaces and then its joint highest space of types $\beta,\theta$. Denote this finite space by $\mathcal P_\beta$ and its spin multiplicities by $a_J(\beta)$. Put
$$
 \begin{aligned}
   D_i&=r_i+3v-L=c+2-e-\sigma_i+i-1,\\
   F_i&=\sum_J a_J(\beta_i)
         \#\{j:0\le j\le e,\ J\ge D_i+j,\ J-D_i-j\text{ even}\}.
 \end{aligned}
$$

**Theorem 5.** At every odd adjacent width in Section 1,
$$
              \boxed{\quad B-T=C_2+\sum_{i\ge1}(-1)^{i-1}F_i.\quad}       \tag{6}
$$
Each $F_i$ is nonnegative. Write $o(\beta)$ for the number of odd parts. A necessary condition for $F_i>0$ is
$$
                         r_i+o(\beta_i)\le L .                        \tag{7}
$$

**Proof.** In $R$ remove the factor $\operatorname{Sym}(Z)$ and apply (5) to what remains at cost $L$ and fixed $X$ type. This is legitimate since its $Z$ degree is at most $L$, with negative cost giving zero. The calculation of the specialized character in [Proposition 2 of the transfer draft](../binary-strings/Comparison.md#3-a-different-action-on-the-modes) now applies to each term. Explicitly, the cost-two numerator cancels the pure quadratic modes containing the specialized letter. The cost-four contraction cancels one mixed copy. At $t=1$ the costs at fixed $u$ are $2u$ through six. At $t\ge2$ the costs after subtracting $u+3t$ are the weights on the indicated symmetric power of $V_1$. Thus the unsigned term is
$$
        [z^{-D_i}]\frac{\sum_{j=0}^e z^j}{1+z}\chi_{\mathcal P_{\beta_i}}(z).
$$
Here $D_i\ge2$ since $\sigma_i\le c-e$. Taking the alternating sum on each spin gives exactly $F_i$. Equation (4) proves (6).

For (7) fix a multidegree in the types $(u,t)$, let $k$ be its number of factors and $n_0$ the number with $t=0$. Set $r=r_i$ and $m=r-2n_0$. The largest possible spin is bounded by $K_0=2k+v-r$ from the table. Hence
$$
     d=K_0-D_i=L-2(v-k+r)\le L-r-m ,                               \tag{8}
$$
because $k\le v+n_0$. A contribution needs $d\ge0$.

The $n_0$ quadratic factors form $\operatorname{Sym}^{n_0}(\operatorname{Sym}^2 Z')$. Every highest type $\delta$ here has even rows. Indeed, in the symmetric matrix of generators, products of leading principal minors are highest. On the open set of invertible leading minors, triangular substitutions reduce the matrix to a diagonal one. A highest vector is determined by that restriction, which must be a single monomial of even weight. Conversely the products of minors realize all decreasing even weights. This also proves multiplicity one. Since the remaining factors have $Z'$ degree $m$, Pieri in the tensor power of $m$ letters forces $\delta\subseteq\beta_i$. Each odd part of $\beta_i$ costs at least one of the $m$ boxes, giving $m\ge o(\beta_i)$. This proves (7) and finiteness.

**Two examples.** At $b=7$, $\sigma=(1,1)$ and $\theta=(4)$ the successive nonzero counts are $5,5,1$. The third comes from a padded row. The full loss is one. At $b=5$, $\sigma=(3)$ and $\theta=(5)$ one has
$$
           (S,T,A,B)=(2,3,7,68),\qquad B-T=115-102+55-4+1.
$$
The final $+1$ is $C_2$ and $C_1=5$. Here ignoring the site restriction would give the wrong target even after all row cancellations.

## 5. Lifting the quadratic factors together

We prove the second assertion of Theorem 1. The [binary comparison](../binary-stability/Comparison.md) suffices at $L\le0$. Assume $L>0$ and $h\ge L+\sigma_2+6$. Then $b\ge w+1$, so $S=A$ and $C_2=0$. For $i\ge2$ one has $r_i\ge h-\sigma_2+1>L$. Thus (6) gives $B-T=F_1$, even when $\sigma_1<L$. Set $\beta=\beta_1$, $r=|\beta|$, $D=D_1$.

**The space to be lifted.** We recall the [construction of the transfer draft](../binary-strings/Comparison.md#5-from-the-top-strings-to-the-middle). In the stable target one has the core letters $x_1,x_2$, the deficit alphabet $Z=(Z_0,Z')$ and the alphabet $X$. Each variable has the form
$$
            [x_1^i x_2^j Z^\eta X^\nu],\qquad
       s=|\eta|,\quad t=|\nu|,\quad s+t>0,\quad i+j=2+t-s.
$$
Omit $(s,t)=(1,0)$ and retain only $ij=0$ at $(0,1),(1,1)$. Include also an auxiliary factor $\operatorname{Sym}^e H$ in the two core letters. The dimension $B$ counts the joint highest space of types $\sigma,\theta$ with equal core exponents and invariant under the core swap. Both conditions include the auxiliary factor.

Write $W_{ij}=[Z_i Z_j]$ and $W=W_{00}$. Omit all $W_{0i}$ including $W$ and postpone the auxiliary factor. The highest space of types $\beta,\theta$ for $Z',X$ is exactly $\mathcal P_\beta$. In the table of Section 4, $u$ counts the primed positions and the spin weight is the difference of core exponents.

For each multidegree with $d\ge0$ in (8), [Sections 4 and 5 of the transfer draft](../binary-strings/Comparison.md#4-interpolation-near-the-ends-of-chains) give independent vectors realizing its contribution to $F_1$. They are balanced and swap invariant after including the auxiliary factor. They are highest of types $\beta,\theta$. Every monomial in them has first-letter degree $p$ satisfying
$$
                  p\le d+5,\qquad p\equiv\sigma_1\pmod2 .           \tag{9}
$$
For clarity, the projection giving this bound uses chains of length at most six in steps, and keeps total distance at most $d+5$ from their ends. This distance equals $p$. Injectivity on the high spins uses only $D\ge2$ and the parity $D\equiv r+v$ modulo two. The parity of $p$ follows from the even total core degree $2k+v-r-p+e$. These steps use no lower bound on $\sigma_1$.

Split the space after projection by $p$ and by the isotypic component $\delta$ of its pure quadratic block. The splitting commutes with the smaller groups and preserves balance and swap. We construct the lift on each component and prove independence across the whole sum.

**The quadratic block.** Let $W'=(W_{ij})_{i,j>0}$ and $y=(W_{0i})_{i>0}$. On the component of type $\delta$ replace a polynomial $f$ of $W'$ by
$$
                  W^{\delta_1/2} f(W'-yy^{\mathsf T}/W).            \tag{10}
$$
Use $\delta_1=0$ for the empty partition. The matrix argument is invariant under the substitutions $Z_i\mapsto Z_i+\alpha_i Z_0$ for $i>0$. The replacement commutes with the primed group. It is polynomial. Indeed, for each leading minor of size $j$ the substituted determinant is the leading minor of size $j+1$ including index zero, divided by $W$. The highest polynomial of type $\delta$ is a product of $\delta_1/2$ such minors. Its translates span the component and give the same denominator bound. Thus (10) needs just $\delta_1$ first letters, even if the block contains many more primed letters.

**All other positions.** The remaining $m$ primed positions belong to the factors with $t>0$. Pair them across the entire product, leaving one single position if necessary. For a pair use
$$
      Z_i Z_j\longmapsto
       W Z_i Z_j-W_{0i}Z_0 Z_j-W_{0j}Z_i Z_0+W_{ij}Z_0 Z_0 ,
$$
and for a single position use $Z_i\mapsto W Z_i-W_{0i}Z_0$. The two positions keep their original brackets, also when those brackets differ. The $W_{ij}$ coefficients are external factors. Invariance under the same substitutions follows by expansion in the two slots. Average over all pairings with the indicated number of pairs. This is symmetric in the slot labels, so it descends to symmetric powers within brackets and to unordered products of brackets. It commutes with the primed group. It adds $2\lceil m/2\rceil$ first letters.

Since $\delta\subseteq\beta$ gives $\delta_1\le\sigma_2$, equations (8) and (9) give
$$
 \begin{aligned}
       p+\delta_1+2\lceil m/2\rceil
            &\le L-r-m+5+\sigma_2+m+1\\
            &=L-r+\sigma_2+6\le h-r=\sigma_1 .
 \end{aligned}                                                       \tag{11}
$$
The unused degree is even by (9). Multiply by the corresponding power of $W$. This restores exactly $\sigma_1$ first letters and supplies the full highest conditions.

**Independence.** Set $y=0$ and count the factors in $W'$. In (10) this leaves the old polynomial times $W^{\delta_1/2}$. The terms from the remaining positions either preserve their original letters or increase the count of $W'$ factors. At unchanged count the entire output is the original polynomial times $W^{(\sigma_1-p)/2}$, independently of $\delta$. Removing $W$ recovers the input. Taking the least initial count proves simultaneous injectivity, including across the components used for the splitting.

The earlier copy of $A$ has no $t=0$ factors and every $t=1$ factor in it has $s=2$. If $n_0>0$ the new image contains a pure quadratic factor in every term by (10). Otherwise let $n_1$ count the $t=1$ factors. Since $2k\le v+n_1$ and $v\ge h\ge L+6$,
$$
                 p\le d+5\le L-v+n_1-2r+5\le n_1-2r-1.
$$
Thus $n_1>0$ and not all these factors can have $s=2$, which would require $p\ge 2n_1-r$. The replacements preserve each original bidegree. Hence the image is disjoint from the earlier copy of $A$. We have proved $A+F_1\le B$, whence $S\le T$.

## 6. An unbounded family

Take $j\ge5$, $m\ge2$, and let
$$
  \sigma=(2j,2^m),\quad h=2j+2m,\quad
  e=0,\quad \theta=(h+2),\quad b=3h+11.
$$
The first $a-1$ rows consist of the excess, the intervening rows of length $c$, and the rows shortened by $\sigma$ in reverse order. Append zero. The size is $ab$ and $L=h-8$. Thus $h=L+\sigma_2+6$ exactly. Here $\sigma_1<L+5$, so the earlier single-row estimate does not apply. The [earlier bound](../binary-correction/Comparison.md) $4b\ge7w+16+e$ also fails for these parameters.

The source is positive. In its one-core algebra take the determinant of the symmetric matrix $[Z_i Z_k X_0]$ on the $m+1$ deficit letters and multiply by
$$
                   [x_1^{m+4} Z_0^{2j-2}X_0^{2j+m+1}] .
$$
Both kinds of brackets are allowed. The determinant has type $(2^{m+1})$ by congruence. The product is nonzero and has types $\sigma,\theta$.

For the loss use the determinant of $W'$ in $\mathcal P_\beta$ and multiply by
$$
            [x_1^3 X_0]^{v-2q}[x_1^4 X_0^2]^q,
                            \qquad 0\le q\le j-4 .
$$
These are highest vectors of the required smaller types. Every factor is at the top of its string and the spins $J=3v-2q$ satisfy $J-D=2(j-4-q)$. Hence $B-T\ge j-3$. Both the height and the loss can grow. Already the choice $q=0$ uses a quadratic block of degree $2m$ in the primed letters, yet (10) uses only two first letters.

## 7. Why separate injections cannot suffice

Equations (4) and (6) give an exact remaining inequality
$$
            \sum_{i\ge1}(-1)^{i-1}F_i\le B-A+C_1-C_2 .              \tag{12}
$$
The first term alone can exceed the entire stable target, even for a positive source. Consider $\lambda=(11,6,3,0)$ at $b=5$, the second example of Section 4. There is one letter in each smaller alphabet and $e=0$. Here $D_1=5$. The spin multiplicities in $\mathcal P_{\varnothing}$ in descending order are
$$
 \begin{array}{c|rrrrrrrrrrr}
     J &15&14&13&12&11&10&9&8&7&6&5\\ \hline
     a_J&1&0&2&2&7&8&18&19&36&35&51 .
 \end{array}
$$
One can reproduce the row by taking the coefficient of $X^5$ in the symmetric algebra of the $u=0$ entries in the table of Section 4, then differencing adjacent weight counts. Summing the odd spins gives $F_1=115$.

To compute $B$, enumerate unordered products of the variables of Section 5 of total smaller degrees $(3,5)$. There are 122 with equal core exponents, 14 fixed by the swap. Thus $B=(122+14)/2=68$. The [finite check](https://github.com/Vandamnson/foulkes-research-results/blob/main/computations/ordinary-centered/binary-rows/sites.py) includes both calculations. The inequality (12) reads $64\le65$. This example rules out extending the injection of Section 5 unchanged to the first term at every width. It leaves open whether one can realize the row cancellations inside a common representation before lifting.
