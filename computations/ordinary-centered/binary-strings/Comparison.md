# A transfer action on the finite Foulkes correction

Research draft of 19 December 2026. Independent mathematical review is pending.

## 1. The comparison for one large deficit

Let $b\ge3$ be odd, $a=b-1$, $\lambda\vdash ab$. Consider the ordinary characteristic-zero comparison
$$
                 S=[s_\lambda]h_a[h_b]\le T=[s_\lambda]h_b[h_a].
$$
We may take at most $a$ rows by Pieri. Append zeros to this length. Set $c=b+1$ and $e=\lambda_a$. Among the first $a-1$ rows let $\sigma$ list the positive deficits from $c$ and $\theta$ the positive excesses, both decreasing. Use zero for a missing first part. Put
$$
    h=|\sigma|,\quad v=|\theta|,\quad w=h+v,\quad
    L=2w-b-1,\quad r=h-\sigma_1.
$$
The size equation gives $e+v-h=2$. We address the cases $e\le2$ left by [the earlier transfer comparison](../disjoint-transfer/Surplus.md).

**Theorem 1.** For $0\le e\le2$ one has
$$
                  \boxed{\qquad \sigma_1\ge L+5
                                    \quad\Longrightarrow\quad S\le T .\qquad}       \tag{1}
$$
The bound is useful when a substantial part of the deficit is in one row. The excess partition is unrestricted. For example, if $\sigma=(h)$ it suffices that $b\ge h+2v+4$. This is about $3w/2$ in that family. The [previous comparison](../binary-correction/Comparison.md) required about $7w/4$ and remains useful for other shapes.

The argument comes from a second $\mathfrak{sl}_2$ action. It reorganizes the exact correction of [the binary formula](../binary-stability/Comparison.md) into high weights in a polynomial algebra. Some of the same vectors are needed at the center of the weight strings. An interpolation lemma on products of chains allows us to retain only terms with a bounded number of occurrences of the first deficit letter. This is what makes the resulting polynomials fit the original partition. The argument leaves the full conjecture open.

## 2. The two stable spaces

We use [Sections 2 to 4 of the binary draft](../binary-stability/Comparison.md#2-two-spaces-independent-of-the-width). Let $Z,X$ be letter spaces of dimensions $\ell(\sigma),\ell(\theta)$ and let $H$ have basis $x_1,x_2$. The stable target algebra has one variable for each mode
$$
       [x_1^i x_2^j Z^\eta X^\nu],\qquad
   s=|\eta|,\quad t=|\nu|,\quad s+t>0,\quad i+j=2+t-s.             \tag{2}
$$
Exponents are nonnegative. Delete all modes at $(s,t)=(1,0)$ and retain just $ij=0$ at $(0,1),(1,1)$. Write $U$ for the resulting space of variables. Brackets represent single generators, so $[Z_iZ_j]$ is a variable, independent of any bracket of larger degree.

Let $B$ be the dimension of the joint highest space of types $\sigma,\theta$ in $\operatorname{Sym}(U)\otimes\operatorname{Sym}^e H$ with equal total exponents of $x_1,x_2$ and invariant under swapping them. Both conditions include the auxiliary tensor $\operatorname{Sym}^e H$. Call equality of the exponents balance. We need three properties of the earlier calculation.

* For $b\ge w+1$ the stable source dimension $A$ equals $S$. Its space injects into the one counted by $B$. In its image every mode has $t\ge1$, and if $t=1$ then $s=2$. Indeed for one source core letter the degree there is $1+t-s$, and the bidegrees $(1,0),(0,1),(1,1)$ are deleted. The binary injection preserves all bidegrees.
* For $w\le b$ one has $B-T=[z^L s_\sigma(Z)s_\theta(X)]R(z)$, using [the explicit series (11)](../binary-stability/Comparison.md#4-a-series-for-the-entire-correction).
* At $L\le0$ the comparison already holds.

Henceforth suppose $L>0$ and $\sigma_1\ge L+5$. Then $v\ge h\ge L+r+5$ and $b=2w-1-L\ge w+1$. Write $Z_0$ for the first letter of $Z$, $Z'$ for the others, and $\bar\sigma$ for $\sigma$ without its first row.

## 3. A different action on the modes

In $U$ omit the variables $[Z_0 Z_i]$ including $i=0$, and retain everything else. Call the resulting space $G$. We use the following space of polynomials, without the auxiliary tensor.
$$
                   \mathcal P=[\operatorname{Sym}(G)]_{\bar\sigma,\theta}.
$$
Brackets with subscripts take the joint highest space for $Z',X$. We do not prescribe the degree in $Z_0$. The space is finite because every variable has positive total degree in $Z',X$. Let the weight be the exponent of $x_1$ minus that of $x_2$.

Write $u$ for the number of primed $Z$ letters in a variable. At fixed $u,t$ there is a factor $\operatorname{Sym}^u Z'\otimes\operatorname{Sym}^t X$. We define an action on its multiplicity space, commuting with both smaller groups. Write $V_j=\operatorname{Sym}^{2j}\mathbb C^2$ for the spin $j$ representation, recording weights $-j,\ldots,j$ in unit steps.

* At $t=0$ the remaining variables have $u=2$ and give $V_0$.
* At $t=1$ put $m=3-u$. The multiplicity space is $V_m$. Indeed for every $k$ from $-m$ to $m$ there is exactly one mode of weight $k$ apart from the smaller letters. Its $Z_0$ exponent is $m-|k|$. At $u=0$ these are the two pure cubes, the two pure squares times $Z_0$, the two linear core letters times $Z_0^2$, and $Z_0^3$. Identify this list with the ordinary monomial basis of $V_m$ by weight.
* At $t\ge2$ put $m=2+t-u$. The multiplicity space is $\operatorname{Sym}^{m} V_1$ on the three letters $x_1,Z_0,x_2$ of weights $1,0,-1$. There are no deletions here.

Only nonnegative $m$ occur. In each case the core swap acts by reversing basis weights. More precisely, let $g$ be the matrix with diagonal entries zero and both off-diagonal entries $\sqrt{-1}$ in $SL_2$. On $V_m$ its action is $(-1)^m$ times the reversal. The same formula holds on $\operatorname{Sym}^m V_1$ for the swap of $x_1,x_2$ with $Z_0$ fixed. Thus on $\mathcal P$ the actual core swap is
$$
                            (-1)^{r+v}g.                            \tag{3}
$$
Here $m\equiv u+t$ modulo two for every type, including $m=0$ at $(2,0)$.

**Proposition 2.** Let $\mathcal P$ have $a_J$ copies of spin $J$ under this action. Set $D=r+3v-L=c+2-e-\sigma_1$. Then
$$
              B-T=\sum_{J\ge0}a_J\,
                 \#\{i:0\le i\le e,\ J\ge D+i,\quad
                                      J-D-i\text{ even}\}.          \tag{4}
$$
In particular the loss is a sum of nonnegative multiplicities.

**Proof.** Remove the free factor $\operatorname{Sym}(Z)$ of $R(z)$ and set $Z_0=1$ in the remaining character. Extract $\bar\sigma$ instead of $\sigma$, keeping the full $X$ alphabet. This is exact by Pieri and branching as in [the first-row calculation](../binary-correction/Comparison.md#3-removing-the-two-free-rows). The remaining $Z$ degree at cost $L$ is at most $L$, so the missing inequality in branching, that the intermediate first part is at most $\sigma_1$, holds automatically.

After canceling $[Z_0 Z_i]$ against the numerator $\prod_i(1-z^2Z_i)$ and one copy of each $Z_i X_j$ against the contraction numerator, the cost character at fixed $u,t$ is the weight character above times $z^{u+3t}$. At $t=0$ the cost is two. At $t=1$ the costs are all integers from $2u$ to six. The two free and linear $X$ factors with costs zero and one provide the start of this list for $u=0$. At $t\ge2$, if $l$ letters are $Z_0$, the possible costs are
$$
       2(u+l+t-1)+j,\qquad 0\le j\le m-l .
$$
After subtracting $u+3t$ these are $2l+j-m$. As $l,j$ vary, they give the weights of $\operatorname{Sym}^m V_1$ by assigning exponents $l,j,m-l-j$ to its three basis letters. This is equality of characters. It does not require the original cost and the new weight to match on a named variable.

Let $\chi_\mathcal P$ be the resulting Laurent character. It follows that
$$
                 B-T=[z^{-D}]\frac{1+z+\cdots+z^e}{1+z}
                                             \chi_\mathcal P(z).
$$
Since $\sigma_1\le c-e$, one has $D\ge2$. On a spin $J$ string the contribution of $z^i$ in the numerator is the alternating sum from weight $-J$ up to $-D-i$, empty if $J<D+i$. This proves (4).

## 4. Interpolation near the ends of chains

Consider the integer box $0\le y_i\le n_i$ with $1\le n_i\le6$. Put $N=\sum n_i$. On the slice $\sum_i y_i=k$ let
$$
                        p(y)=\sum_i\min(y_i,n_i-y_i).
$$

**Lemma 3.** A polynomial of total degree at most $d$ on the slice is determined by its values where $p(y)\le d+5$.

We give the degree-sensitive part of the argument first. Reduce polynomials modulo the univariate grid equations $\prod_{j=0}^{n_i}(y_i-j)=0$, without increasing degree. If $d\le\min(k,N-k)$ and a degree at most $d$ polynomial vanishes on the slice, it equals $(\sum y_i-k)Q$ on the box for some $Q$ of degree at most $d-1$.

To see this write $b_\alpha(y)=\prod_i\binom{y_i}{\alpha_i}$ with $0\le\alpha_i\le n_i$. Modulo multiples of the slice equation, replace terms of degree below $d$ by terms of successively higher degree using
$$
         \left(\sum y_i-|\alpha|\right)b_\alpha
                         =\sum_i(\alpha_i+1)b_{\alpha+\epsilon_i} ,
$$
omitting terms outside the box. The divisor $k-|\alpha|$ for this replacement is positive. All multiples of the slice equation used have cofactors of degree at most $d-1$.

The remaining degree-$d$ functions are independent on the slice. In a chain basis $v_j$, $0\le j\le n_i$, use the raising operator $E v_j=(j+1)v_{j+1}$, zero at the end, and lowering $Fv_j=(n_i-j+1)v_{j-1}$, zero at the start. These are the ordinary $\mathfrak{sl}_2$ operators on a rescaled monomial basis. In the tensor product take the sum of the raising operators. Its divided power $E^{k-d}/(k-d)!$ from degree $d$ to degree $k$ has entries $b_\alpha(y)$. It is injective since each irreducible string is centered at $N/2$ and $d\le k\le N-d$. This proves the assertion about multiples of the equation, including $d=0$ with zero cofactor.

**Proof of Lemma 3.** Induct on the number of coordinates, the empty box being immediate. Suppose the polynomial vanishes at the specified points. If $\min(k,N-k)\le d+5$, every point of the slice qualifies. Otherwise, fix the first coordinate at $a$, successively from zero to $n_1$. Each residual slice has distance at least $d$ from either end of the remaining box, since the original distance is at least $d+6$.

At stage $a$ write the polynomial on the original slice as
$$
               y_1(y_1-1)\cdots(y_1-a+1)\,P_a(y),\qquad
                         \deg P_a\le d-a .
$$
This holds initially for $a=0$. If $a>d$ the polynomial has already vanished. At $y_1=a$ the front factor is nonzero. Since $\min(a,n_1-a)\le a$, induction applied to $P_a(a,y')$ gives zero everywhere on that residual slice. On the remaining box the degree assertion above expresses this specialization as
$$
                \left(\sum_{i>1} y_i-(k-a)\right)Q(y'),
                           \qquad\deg Q\le d-a-1.
$$
On the original slice the factor in parentheses is $a-y_1$. Subtracting the specialization from $P_a$ also gives a multiple of $y_1-a$ with the same degree saving. This proves the next stage. At the end the whole slice has been exhausted.

**Corollary 4.** In $\bigotimes_i V_{j_i}$ with $1\le j_i\le3$, write $K=\sum j_i$. At weight $m$ with $|m|\le D\le K$, projection retaining just the tensor basis positions satisfying
$$
                 \sum_i(j_i-|m_i|)\le K-D+5                         \tag{5}
$$
is injective on the sum of the weight-$m$ spaces of all spins $J\ge D$. Here $m_i$ is the weight in the $i$th factor.

Indeed this sum is exactly the image of the divided raising operator from weight $-D$ to weight $m$. In the chain basis its vectors are evaluations of degree at most $K-D$ polynomials on the slice with $n_i=2j_i$, $k=K+m$, $y_i=j_i+m_i$. This follows from the same matrix formula. Apply Lemma 3. A diagonal change of normalization in any chain preserves which coefficients vanish. Trivial factors may be omitted.

## 5. From the top strings to the middle

Take one line for each pair consisting of a spin copy and an index $i$ counted by (4). Form their direct sum. We realize it inside the balanced, swap-invariant part of $\mathcal P\otimes\operatorname{Sym}^e H$. This step precedes prescribing the $Z_0$ degree.

On a spin $J$, weight zero has swap sign $(-1)^{r+v+J}$ by (3), and $D\equiv r+v$ modulo two since $L$ is even. To use a positive weight $m$ from a copy of spin $J$, tensor it with an auxiliary monomial of weight $-m$ and average with the swap. This is injective because its two weights in the first factor are distinct.

* For $e=0$, (4) selects the copies with $J\ge D$ and $J-D$ even. Use weight zero.
* For $e=1$, each $J\ge D$ contributes once. Use weight one and the auxiliary letter $x_2$.
* For $e=2$, when $J-D$ is even and nonnegative use weight zero with auxiliary $x_1x_2$. The other contribution, if any, is one for $J-D$ positive and odd or for $J-D$ even and at least two. Use weight two with auxiliary $x_2^2$.

This gives the stated dimension. All weights used have absolute value at most $D$. The construction can be made separately in each multidegree counting factors of the types $(u,t)$, since those spaces are stable under the new action.

Fix such a multidegree with $k$ factors and put
$$
                K=\sum(2+t-u)=2k+v-r,\qquad d=K-D .
$$
Here the sum is over factors with repetition. Omit multidegrees with $K<D$. Realize every factor at $t\ge2$ inside the tensor power of $V_1$ by symmetrization and leave the $t=1$ factors in their spin $3-u$ spaces. Symmetrizing among equal factors also embeds into ordered tensors. The smaller letter spaces are spectators. The quantity on the left of (5) is exactly the total exponent $p$ of $Z_0$. This uses the formula $3-u-|m_i|$ for a linear $X$ factor and one contribution from each weight-zero letter in a ternary symmetric power. The tensor embeddings preserve $p$ term by term.

Consequently truncation to $p\le d+5$ is injective on the space constructed above, by Corollary 4 applied at each weight. The truncation commutes with swap, the diagonal core torus and both smaller groups. In particular it preserves balance and both prescribed smaller highest types.

## 6. Restoring the first row

In a retained component let $m_0=\sum\lceil u/2\rceil$ over factors. For every allowed type one has $\lceil u/2\rceil\le t+u-1$ since the only type with $t=0$ has $u=2$. Thus
$$
 \begin{aligned}
             d &= L-2(v-k+r),\\
       p+2m_0 &\le d+5+2(v-k+r)=L+5\le\sigma_1.
 \end{aligned}                                                     \tag{6}
$$
Also $p\equiv\sigma_1$ modulo two. Indeed balance implies the total core degree $2k+v-r-p+e$ is even, and $v+e=h+2$.

We use the paired substitution from [the preceding correction paper](../binary-correction/Comparison.md#5-lifting-the-primed-highest-conditions). For clarity put $W_{ij}=[Z_i Z_j]$, $W=W_{00}$. Within each bracket pair up the $u$ primed positions and use
$$
 \begin{aligned}
 Z_i Z_j&\ \longmapsto\
    W Z_i Z_j-W_{0i} Z_0 Z_j-W_{0j}Z_iZ_0+W_{ij}Z_0^2,\\
 Z_i&\ \longmapsto\ W Z_i-W_{0i}Z_0\quad\text{for an unpaired position}.
 \end{aligned}
$$
Coefficients $W_{ij}$ are factors outside the bracket. Average over choices of pairs. For the initial generator $W_{ij}$ itself with both indices positive use $WW_{ij}-W_{0i}W_{0j}$, half the result of the first substitution. The expressions are invariant under $Z_i\mapsto Z_i+\alpha_i Z_0$ for $i>0$, as direct expansion shows. They respect the primed group action and add $2m_0$ first letters in all. Multiply by $W^{(\sigma_1-p-2m_0)/2}$, allowed by (6). This supplies the exact missing degree. The result is highest in the full $Z$ alphabet and keeps all the other conditions.

To check injectivity set $W_{0i}=0$ for $i>0$. Grade terms by the number of factors $W_{ij}$ with both indices positive. The part of unchanged count is the original monomial times $W^{(\sigma_1-p)/2}$. All corrections increase the count. Deleting $W$, which was absent before the lift, recovers the input monomial. Looking at the smallest count proves simultaneous injectivity over all the multidegrees and all $p$.

Finally let $n_1$ be the number of factors with $t=1$. Since $2k\le v+n_1+2n_0$ with $n_0$ the number at $t=0$, consider first a multidegree with $n_0>0$. It already has a $W_{ij}$ factor and its image has a factor with $t=0$ in every term. This excludes the earlier source image. If $n_0=0$, then
$$
       0\le p\le d+5\le L-v+n_1-2r+5\le n_1-3r.
$$
If $n_1>0$ and all the $t=1$ factors had $s=2$, they would require $p\ge2n_1-r$, impossible. Substitution preserves $(s,t)$ in the original brackets. In the remaining possibility $n_0=n_1=0$ one has $d\le L-v-2r<0$, so no spin was selected. This proves disjointness from the entire earlier source.

We have put $B-T$ independent vectors alongside the $A=S$ source vectors in the space counted by $B$. Thus $B\ge S+B-T$, proving Theorem 1.

## 7. A family beyond the earlier bound

For $n\ge8$ let $m=\lfloor n/2\rfloor$ and set
$$
       b=6n+9,\quad e=0,\quad \sigma=(2n),\qquad
            \theta=(2n+2-2m,2^m).
$$
These data define a partition by adding $\theta$ to the first $m+1$ rows of width $c$, taking the next-to-last row of length $c-2n$, the last row zero, and all other rows of width $c$. The size identity holds. Here $w=4n+2$, $L=2n-6$ and $\sigma_1=L+6$. Condition (1) applies while $4b<7w+16+e$.

The source is positive. In its stable algebra at one core letter take the determinant of the symmetric matrix with entries $[x_1 Z_0^2 X_i X_j]$ on the $m+1$ $X$ letters. This contributes type $(2^{m+1})$ by congruence. Multiply by the single bracket
$$
                         [x_1^3 Z_0^{2n-2m-2} X_0^{2n-2m}],
$$
where $X_0$ is the first $X$ letter. Both kinds of brackets survive the source deletions. The product is nonzero and has the prescribed highest types.

The loss itself is unbounded. In $\mathcal P$ take the determinant of the matrix $[x_1^4 X_i X_j]$ and multiply by
$$
                [x_1^3 X_0]^{2n-2m-2j}\,[x_1^4 X_0^2]^j
                  \qquad(0\le j\le n-m-4).
$$
Every factor is at the top of its new spin string. These are nonzero highest vectors of the required $X$ type and of spins $J=3v-2m-2-2j$. Thus $J-D=2(n-m-4-j)$ is nonnegative and even, giving $B-T\ge n-m-3$ by (4).

The proof still needs room in the first row of $\sigma$. When $\sigma_1<L$, the first-row substitution in Section 3 can include intermediate shapes excluded by Pieri. The lifting estimate (6) also depends on that row. Handling several deficit rows together would require further control of both steps.
