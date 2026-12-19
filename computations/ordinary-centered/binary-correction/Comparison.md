# Absorbing the finite correction at adjacent odd widths

Research draft of 19 December 2026. Independent mathematical review is pending.

## 1. A comparison below the stabilization threshold

Let $b\ge3$ be odd, $a=b-1$, $\lambda\vdash ab$. Write
$$
                    S=[s_\lambda]h_a[h_b],\qquad
                    T=[s_\lambda]h_b[h_a].
$$
These are the ordinary characteristic-zero multiplicities. Assume $\ell(\lambda)\le a$ by Pieri and append zeros to $a$ rows. Use the notation of [Exact stabilization at adjacent odd widths](../binary-stability/Comparison.md). Relative to $c=b+1$ record the positive deficits and excesses among the first $a-1$ rows in decreasing lists $\sigma,\theta$. Put
$$
 \begin{aligned}
 e&=\lambda_a,\qquad h=|\sigma|,\qquad v=|\theta|,\qquad
 w=h+v=\sum_{i<a}|\lambda_i-c|,\\
 e+v-h&=2,\qquad L=2w-b-1.
 \end{aligned}
$$
At $L=0$ the target can lose a single copy from its stable multiplicity. For positive $L$ the previous correction formula is a signed coefficient. We turn it into a dimension and inject the entire space it counts into the surplus of the stable target over the stable source.

**Theorem 1.** Suppose $0\le e\le2$. Then
$$
              \boxed{\qquad 4b\ge 7w+16+e
                              \quad\Longrightarrow\quad S\le T.\qquad} \tag{1}
$$
Equivalently the sufficient condition is $v\ge2L+11$. The earlier comparison $b\ge2w-1$ remains available. For $e\ge3$ one may apply [the disjoint transfer comparison](../disjoint-transfer/Surplus.md) without (1).

**Corollary 2.** If $M=\sum_i(\lambda_i-b)_+$, the boxes moved from $(b^a)$, then for $K\ge0$ integral
$$
           M\le b+K,\qquad 2b\ge21K+51
                              \quad\Longrightarrow\quad S\le T.       \tag{2}
$$
For an empty last row $2b\ge21K+29$ suffices. Indeed, if $S>0$ and $e\le2$, the alternating count in [Section 6 of the earlier draft](../binary-stability/Comparison.md#6-returning-to-the-original-rectangle) gives $w\le6K+6+3e$. In (1) it suffices to have $4b\ge42K+58+22e$. The case $e\ge3$ uses the transfer comparison.

The conclusion is partial. Both the parity and the gap enter the exact character calculation. The unrestricted ordinary conjecture remains open in this work.

## 2. Which space needs to fit

We recall the inputs from [the binary calculation, Sections 2 to 4](../binary-stability/Comparison.md). Use alphabets $Z,X$ of dimensions $\ell(\sigma),\ell(\theta)$ and two core letters $x_1,x_2$. Write $H$ for their span. Let $U$ have a basis of symbols called modes
$$
           [p(x)Z^\eta X^\nu],\qquad
      s=|\eta|,\quad t=|\nu|,\quad s+t>0,\quad \deg p=2+t-s\ge0,    \tag{3}
$$
where $p$ is a core monomial. There are three exceptions. Omit all modes at $(1,0)$, retain only the pure cubes in the core at $(0,1)$, and retain only the pure squares in the core at $(1,1)$. Brackets indicate a single generator. Work in the space
$$
             \mathcal B=\operatorname{Sym}(U)\otimes
                                         \operatorname{Sym}^e H .
$$
A polynomial is balanced when the two total core degrees are equal in each monomial, including the auxiliary tensor. Let $B$ count balanced polynomials fixed by the core swap and highest of types $\sigma,\theta$ in $Z,X$.

For $b\ge w+1$ the earlier draft gives $S=A$ with an injection of this $A$-dimensional space into the one counted by $B$. The injection uses **no brackets of type $(1,1)$**. For $w\le b$ the earlier draft also gives
$$
                         B-T=[z^L s_\sigma(Z)s_\theta(X)] R(z).     \tag{4}
$$
Here $R$ is [equation (11) there](../binary-stability/Comparison.md#4-a-series-for-the-entire-correction). We will use its factors explicitly below. These character and injection statements, which rely on [the mixed formula](../mixed-center/Mixed.md), are the only previous results required for Theorem 1.

For $L<0$ the correction is zero and $b\ge w+1$. Henceforth assume $L\ge0$ and $v\ge2L+11$. Then $h=v+e-2\ge2L+9$, so $b=2w-1-L\ge w+1$. In particular both alphabets are nonempty. Write $Z_0,X_0$ for their first letters and $Z',X'$ for the others. A bar on a partition deletes its first row. Put $\tau=|\bar\sigma|+|\bar\theta|$.

## 3. Removing the two free rows

In (4) the factors of degree zero in $z$ give $\operatorname{Sym}(Z)\operatorname{Sym}(X)$. Here and below products of characters mean tensor products. After removing these factors, a coefficient of $z^L$ has total degree at most $L$ in $Z,X$. This follows from (11) of the earlier draft, since all nonlinear modes have cost at least $2(s+t-1)\ge s+t$. Thus $\tau>L$ gives zero by Pieri. Assume $\tau\le L$.

Extracting $s_\sigma(Z)s_\theta(X)$ after including the free factors now amounts to setting $Z_0=X_0=1$ in the remaining coefficient and extracting $s_{\bar\sigma}(Z')s_{\bar\theta}(X')$. Indeed, a constituent $\mu$ in the $Z$ alphabet has $|\mu|\le L\le\sigma_1$. Pieri for adjoining the free row requires
$$
                 \sigma_1\ge\mu_1\ge\sigma_2\ge\mu_2\ge\cdots .
$$
The first inequality is automatic, and the rest are branching to $\bar\sigma$ after setting the first letter to one. The same holds for $X$, including the case of a single letter. Linearity allows this operation on a virtual character.

The specialization cancels the signs. In the remaining product, the factor $\prod_i(1-z^2Z_i)$ cancels the modes of type $(2,0)$ containing $Z_0$. The factor $\prod_{i,j}(1-z^4 Z_i X_j)$ cancels one of the three $(1,1)$ copies. The scalar factor $(1-zX_0)^{-1}$ combines with $(1+z)^{-1}$ to give $(1-z^2)^{-1}$.

For precision, define a polynomial algebra $\mathcal C$ on the following generators. Their cost is their degree in $z$. The letters $Z_0,X_0$ have value one in the character but are retained as labels. Degrees $(s,t)$ refer to the labels before specialization.

* At cost one take $X_j$ for $X_j$ in $X'$.
* At cost two take all quadratic monomials in $Z'$.
* At costs two and three take one copy each of every $Z_iX_j$, including the first letters.
* At type $(0,2)$, and at every type $(s,t)$ with $s+t\ge3$ and $s\le2+t$, take one copy of each $Z^\eta X^\nu$ at each integer cost from $2(s+t-1)$ to $s+3t$ inclusive.

The smaller groups act on the primed letters only. Let $\mathcal C_m$ denote cost $m$, zero for $m<0$, and let the subscript of brackets on a module denote the joint highest space. We have proved
$$
     B-T=\dim\mathcal D,\qquad
     \mathcal D=\bigoplus_{i=0}^e\ \bigoplus_{j\ge0}
           [\mathcal C_{L-i-2j}]_{\bar\sigma,\bar\theta}.            \tag{5}
$$
The indices come from $(1+\cdots+z^e)/(1-z^2)$ with numerator one for $e=0$. Only finitely many summands occur. We will realize their whole direct sum in $\mathcal B$, disjointly from the earlier image.

## 4. Assigning modes while keeping four variables free

In (3) use the notation
$$
   W_{ij}=[Z_i Z_j],\quad Q_{+j}=[x_1^3 X_j],\quad
   Q_{-j}=[x_2^3 X_j],\quad
   P_{+ij}=[x_1^2 Z_i X_j],\quad P_{-ij}=[x_2^2 Z_i X_j].
$$
Abbreviate $W_{00},Q_{\pm0},P_{\pm00}$ by $W,Q_\pm,P_\pm$. The two indices of $W_{ij}$ are symmetric. The bias of a mode is the first core exponent minus the second.

First assign each generator of $\mathcal C$ to a distinct mode in $U$ by a map commuting with the two primed letter groups. Send the cost-one generators to $Q_{-j}$ and the pure $Z^\prime$ quadratics to $W_{ij}$. The two copies of $Z_i X_j$ go to $P_{+ij},P_{-ij}$ respectively. At every other type, including $(0,2)$, assign the copies in increasing cost to core monomials in decreasing first exponent. The counts agree by (3).

Make one adjustment to these assignments. On every mode involving just $Z_0^r X_0^r$ in the smaller letters, $r\ge1$, replace this small monomial by $Z_0^{r+1}X_0^{r+1}$, leaving the core part unchanged. Shifting all such modes gives no collisions. Since the degree difference stays fixed, they are still allowed modes. This leaves $P_+,P_-$ unused, as well as $W,Q_+,Q_-$. We will use four of the five for multiplication and the fifth to distinguish the two orientations after averaging.

Work separately on each summand of (5) and each multidegree in the generator spaces, grouping a copy of a type by its cost and by the numbers of primed letters of either kind. Each such space is stable under the primed groups, so the highest space decomposes accordingly. Write $S_0,T_0$ for the total $Z,X$ degrees after the assignment, including the shift. Let $q$ be the number of cost-one generators and $\delta$ the total bias of the assigned modes **other than** those $q$ modes.

For each assigned factor let $r$ be its number of primed $Z$ letters, and set $m$ equal to the sum of $\lceil r/2\rceil$ over the factors. The estimates we need are
$$
 \begin{aligned}
 S_0+2m&\le2L,\qquad T_0+|\bar\theta|\le2L,\\
 |\delta|&\le3(2L-T_0-q).
 \end{aligned}                                                       \tag{6}
$$

To check them, write $k$ for the cost of a generator, $s',t'$ for its two degrees after assignment, and $u$ for its number of primed $X$ letters. Each satisfies
$$
             s'+2\lceil r/2\rceil\le2k,\qquad
                         t'+u\le2k .                                \tag{7}
$$
Indeed $t'\le k$. The first inequality holds directly for the cost-one and quadratic types, including the shifted scalar $P$ modes. For $s+t\ge3$ an unshifted factor has $s+2\lceil r/2\rceil\le2s+1\le4(s+t-1)$. A shifted factor has $r=0$ and $s'=s+1\le k$. For each factor other than a cost-one generator the absolute bias is at most $2+t'-s'\le3(2k-t')$, since $k\ge2$ and $t'\le k$. Each cost-one generator uses one unit of $T_0$ and one of $q$. Summing proves (6), since the sum of costs is at most $L$. In particular type $(0,2)$ has five core choices at costs two through six. Its smallest cost already covers its two $X$ letters and at most two primed positions in (7).

## 5. Lifting the primed highest conditions

We must impose invariance under all substitutions $Z_i\mapsto Z_i+\alpha_i Z_0$ and $X_j\mapsto X_j+\beta_j X_0$ for $i,j>0$. The following replacements act on formal letter positions inside a bracket. Their coefficients $W_{ij},Q_{\pm j}$ are separate polynomial generators outside the bracket. In each case extend linearly. Use only the original positions for the replacements.

**The first alphabet.** In every bracket pair up its primed $Z$ positions, with one unpaired if their number is odd. For a pair use
$$
 Z_i Z_j\longmapsto
 W Z_i Z_j-W_{0i}Z_0Z_j-W_{0j}Z_i Z_0+W_{ij}Z_0^2.                 \tag{8}
$$
For an unpaired letter use $Z_i\mapsto W Z_i-W_{0i}Z_0$. Average over the pairings. For the factor $W_{ij}$ itself with both indices positive use $W W_{ij}-W_{0i}W_{0j}$, half of what (8) would give. These expressions are invariant under the required substitutions. For instance in (8) the change in $W_{ij}$ is
$$
              \alpha_i W_{0j}+\alpha_j W_{0i}+\alpha_i\alpha_j W .
$$
It cancels the changes of the other three terms. The replacements add $2m$ letters $Z_0$ in total. Pairing two positions is what allows a single factor of $W$ to handle them both.

**The second alphabet.** On each of the $q$ factors $Q_{-j}$ coming from a cost-one generator use
$$
                    Q_+Q_{-j}-Q_{+j}Q_- .                          \tag{9}
$$
Its bias is zero. At every other primed $X$ position use either sign $\varepsilon$ in
$$
              X_j\longmapsto Q_\varepsilon X_j-
                                      Q_{\varepsilon j}X_0.         \tag{10}
$$
These expressions are invariant under the $X$ substitutions. We will specify the total number of each sign in (10) and average over all placements with these counts. This includes positions across different brackets. Equivalently take the required coefficient after using a linear combination of the two replacements at each position and divide by the number of choices.

The averaging ensures that all operations descend through the symmetric powers inside brackets and among repeated brackets. The operations commute with changes of primed letters, since all their indexed expressions are multilinear in those letters. They therefore preserve the primed highest equations. Invariance under the two families of substitutions supplies the remaining raising equations. It remains to fill the required first degrees, balance the core, and prove independence.

## 6. Filling the first degrees

Use the auxiliary monomial $x_1^{e-i}x_2^i$ for summand $(i,j)$ in (5). Choose the unique $p\in\{1,\ldots,6\}$ satisfying
$$
           p\equiv h-S_0\pmod 2,\qquad
               \delta+2p+e-2i\equiv0\pmod 3 .                      \tag{11}
$$
Multiply by
$$
                 P_+^p\, W^{(h-S_0-2m-p)/2}.
$$
The exponent of $W$ is an integer and is nonnegative by (6) and $h\ge2L+9$.

The number of $Q$ factors available for (10) and additional multiplication by $Q_\pm$ is
$$
                            N=v-T_0-p-q .
$$
The last subtraction accounts for the extra factor already used in (9). We need $|\bar\theta|-q$ signs for (10). There are enough by (6) and $v\ge2L+11$. Choose total counts $n_+,n_-$ with
$$
       n_++n_-=N,\qquad 3(n_+-n_-)=-\delta-2p-e+2i.                \tag{12}
$$
The right side is divisible by three. Its quotient has parity $N$ because the bias of an assigned mode equals its degree difference modulo two. Indeed $\delta\equiv T_0-q-S_0$ modulo two, and $e=2+h-v$. The magnitude bound is
$$
     |\delta+2p+e-2i|\le3(2L-T_0-q)+2p+2\le3N .
$$
The last inequality uses $3(v-2L)\ge33\ge5p+2$. Thus (12) has a nonnegative integral solution.

Use as many positive signs in (10) as possible up to $n_+$, and use negative signs for the rest of (10). Multiply by the unused $Q_\pm$ factors of the prescribed signs. Every term is balanced and has smaller degrees $h,v$. Its primed letters have types $\bar\sigma,\bar\theta$ since the earlier operations commute with the primed groups. Thus the full highest weights are $\sigma,\theta$. Finally average with the core swap. This gives a linear map from (5) to the space counted by $B$.

## 7. Recovering every input

To test the map use the specialization
$$
                P_-=0,\qquad W_{0i}=0,\qquad Q_{+j}=0
                           \qquad(i,j>0).                            \tag{13}
$$
Before the final swap average every term is divisible by $P_+$. Hence the swapped terms all vanish under (13), while the original terms have a common factor of one half from the average.

Grade the remaining monomials by the total number of factors $W_{ij}$ for $i,j>0$ and $Q_{-j}$ for $j>0$, counting both kinds together. In (8) the first term keeps this count and the last increases it. The exceptional formula for $W_{ij}$ simply multiplies by $W$ on (13). Similarly (9) multiplies by $Q_+$ there, and (10) either keeps the count or increases it by a primed $Q_-$ factor. No other bracket can turn into one of the two counted types since its full bidegree is unchanged. The leading term, of unchanged count, is the assigned input multiplied by
$$
        \frac12\,x_1^{e-i}x_2^i\,
               W^{(h-S_0-p)/2} P_+^p Q_+^{q+n_+}Q_-^{n_-}.          \tag{14}
$$
Here $x_1^{e-i}x_2^i$ belongs to the auxiliary tensor. Averaging the choices of positions gives the same leading term for every choice.

Delete the four scalar generators $W,P_+,Q_+,Q_-$ from (14). None belonged to the assigned input. Undoing the assignment, including the shift of scalar modes, recovers every original generator and its cost. The auxiliary exponent recovers $i$. The sum of costs determines $j$ by (5) once $i$ is known. Thus different input monomials across the entire direct sum have different leading monomials. In any nonzero linear combination choose the least factor count present. Its leading terms cannot be canceled by any correction. This proves injectivity.

All images, including the swapped parts, lie in the span of monomials containing a bracket of type $(1,1)$ because $p\ge1$. This span misses the earlier copy of the source from Section 2. Therefore
$$
                       B\ge A+\dim\mathcal D=A+B-T .
$$
Since $A=S$, this proves Theorem 1.

## 8. Range and limitation

For a sequence in which the order of the correction grows, let $r\ge1$ and take $e=0$, $v=4r+11$, $h=v-2$, $b=14r+39$. Then $L=2r$ and $v=2L+11$. One may take $\sigma=(h)$ and $\theta=(v)$. Equation (5) has nonzero terms at arbitrarily high orders, since the summand $i=0$, $j=r$ contains the constant. The stable source is positive. In the one-letter mode algebra of [the binary draft](../binary-stability/Comparison.md#2-two-spaces-independent-of-the-width) the single bracket of bidegree $(h,v)$ has core exponent three and survives the deletions.

For example, expanding the full mixed character and counting the stable monomial orbits separately gives the following values. The last column also agrees with (5).
$$
\begin{array}{r r r r r r}
 r & b & L & S=A & T & B-T\\ \hline
 1 & 53 & 2 & 3301 & 6060243 & 3\\
 2 & 67 & 4 & 23460 & 276240244 & 10\\
 3 & 81 & 6 & 143933 & 9850488956 & 32\\
 4 & 95 & 8 & 789255 & 290228070971 & 95
\end{array}
$$

One can make both the number of exceptional rows and the actual loss grow. Keep the same $b,h,v,e$ and let $m=\lfloor r/2\rfloor$. Take
$$
                      \sigma=(h-2m,2^m),\qquad \theta=(v).
$$
Use just one letter $X_0$ in the second alphabet. In (5), for each $0\le j\le r-m$ take the determinant of the $m$ by $m$ symmetric matrix of generators of type $(2,0)$ on $Z'$ and multiply it by the $(r-m-j)$th power of the cost-two generator labeled $Z_0 X_0$. This nonzero polynomial has type $(2^m)$ on $Z'$ and cost $2r-2j$. The empty determinant is one. The terms belong to different summands with $i=0$. Thus $B-T\ge r-m+1$.

The source is positive here too. In its polynomial algebra take the determinant of the $(m+1)$ by $(m+1)$ matrix of brackets $[Z_i Z_j X_0]$ using all the $Z$ letters. Its type is $(2^{m+1})$ since the matrix transforms by congruence. Multiply it by one bracket
$$
            [x_1^{1+t-s} Z_0^s X_0^t],\qquad
                      s=h-2m-2,\qquad t=v-m-1.
$$
Both bidegrees are allowed, the last core exponent is $m+4$, and the product has exactly the prescribed highest types. It is nonzero in the polynomial algebra. The comparison in this family therefore requires controlling a growing correction even with positive source.

The proof pays for removing the first rows by giving the primed positions partners in (8) to (10). The bound (6) reserves up to twice the correction order in each alphabet. As $L$ grows past the available first degrees this construction need no longer fit. It gives no conclusion by itself for the full adjacent odd case, for even widths or for arbitrary gaps.
