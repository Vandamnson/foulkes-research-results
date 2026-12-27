# Recovering a polynomial by moving a subset of its factors

Companion to [the order bound](Proof.md). All vector coordinates may be used. The argument is over $\mathbb C$.

## 1. Recovery lemma

Use $r\ge5$ odd, $a=r+2k$, $k\ge2$, $m=a-2$, $d=a-1$ and $\alpha=(k+1)/(2k+1)\le3/5$. Let $H$ be symmetric in $m$ vector arguments, homogeneous of degree $r$. Use the moment expansion of (5) in [Section 3](Proof.md#3-isolating-one-receiver), including both coefficients in $\xi$. Set the pure linear vector moments to zero. A moment of vector degree $n$ and scalar degree $l$ will be indicated by its pair $(n,l)$.

**Recovery lemma.** Assume the resulting equations hold formally in products of the remaining moments, and $J+r-1\le m$ for the maximum number $J$ of higher factors in the input as defined below. Then $H=0$.

The input has a unique expansion in products of power sums, since $r\le m$. Group the moments of degree one into the vector variable $Z$. For the moments of higher degrees $d_i\ge2$ use separate vector variables $Y_i$. Thus an input part is a polynomial
$$
          P(Z,Y_1,\ldots,Y_J),\qquad z+\sum_{i=1}^J d_i=r
$$
of respective degrees $z,d_1,\ldots,d_J$, symmetric in variables of the same higher degree. In the frame, $Z$ before perturbation stands for $[Xw]$ and $Y_i^\beta$ stands for $[X^\beta w^{d_i}]$. Use $J$ maximal in the nonzero input.

For a subset $A$ of the higher factors, put
$$
                  Q_A=\prod_{i\in A}(W\cdot\partial_{Y_i})P .           \tag{1}
$$
We will use a largest possible subset giving a nonzero polynomial, allowing the full product itself to be zero. The simple injectivity test used below follows from the factorial inner product on monomials. For $D=W\cdot\partial_V$ on degrees $(s,n)$ in $(W,V)$,
$$
                   \|Df\|^2=\|D^*f\|^2+(n-s)\|f\|^2,\qquad
                   D^*=V\cdot\partial_W .                             \tag{2}
$$
In particular a further transfer from a remaining variable of degree greater than $|A|$ is injective on $Q_A$.

## 2. Coefficients

We recall the [coefficient calculation](../maximal-moments/Proof.md#4-keeping-the-vector-factors-separate) with the second equation made explicit. Normalize by dividing by $(-1)^m a!/2$. A counted moment has positive vector degree and differs from $(1,1)$. Until the last step use products with $J+1$ counted moments, no pure scalar moment and any number of $(1,1)$ factors. Each higher factor and the common receiver must give one counted moment separately. The undifferentiated linear moments remain $(1,1)$ because their substitution is $T Z$ after dropping the linear sums. No input with fewer higher factors contributes.

Let the derivative order be $j=1,2$, and let $t$ derivatives fall on linear moments. At each of a set $A$ of $s$ higher labels a vector letter moves to the receiver, contributing the corresponding scalar variable from the extraction. No second move from the same label is possible. Write
$$
        g=j-t,\qquad b=s+t,\qquad h=2+s-g=2+b-j .
$$
The vector part is $(W\cdot\partial_Z)^t Q_A$, with receiver degree $b>0$. At higher label $i$ call a scalar a loss if it does not use the term $w_i T$ of its perturbed scalar. Write $e_i$ for their counts and $e=\sum e_i$. Exactly $g$ losses are differentiated. Of the others let $l$ end at the receiver, and fix how the remaining $e-g-l$ are distributed back to moving labels. A stationary label cannot gain a scalar. Its output pair is $(d_i,d_i-e_i)$, and a moving label getting $v_i$ scalars back has pair $(d_i-1,d_i-e_i+v_i)$.

For the constant equation take $c_1=1,c_2=-\alpha$ and receiver scalar degree $l+j-1$. For the coefficient of $\xi$ take only $j=2$, $c_2=-\alpha$ and receiver scalar degree $l$. In both equations the multiplier for feasible counts is
$$
  2 c_j\binom jt (-1)^{s+g+l}
      \frac{\binom{h-1}{l}}{h!}\,
               \frac{\prod_i\binom{d_i}{e_i}}{\binom ae}.              \tag{3}
$$
All labels of equal output pair use the symmetric representative. Equivalently assign the outputs to named positions, sum all possibilities and divide by the permutations of like positions. For a fixed input list and output pattern one can also sum over all bijections from its labelled factors and receiver to the positions and divide by the same common factor. This convention includes the multiplicities for choosing which identical donor moves.

To verify (3), if $c$ of the $l$ losses at the receiver are direct terms, $v=e-g-c$ losses use additional labels from $\sum q_iw_i$. We have $s+v$ prescribed distinct scalar variables. The normalized extraction from $T^{a-e}$ gives
$$
           \frac{2(-1)^{s+v}}{(a)_{\underline e}(2+s+v-e)!},
$$
where the factorial in the denominator gives a zero term if its argument is negative. Impose distinctness among the receiver, moving labels and additional labels by signed permutations, identifying indices in each cycle. This works by summing signs over the stabilizer of an assignment. The other labels are independently summed away from the receiver, and their exclusion corrections would merge vector factors. To keep $J+1$ counted moments and no pure scalar moment, each additional label must join a cycle with exactly one receiver or moving label. The cycle sign is $(-1)^v$. Ordering these labels gives $v!$ choices at prescribed counts. Including the differentiated and direct losses gives $(e)_{\underline g}\binom{e-g}c v!=e!/c!$. Summing the signed factorials over $c$ gives $(-1)^l\binom{h-1}l/h!$. There are enough labels since $s+v\le J+r-1$ if $g\ge1$, and $s+v\le J+r-z$ if $g=0$ when $z\ge1$, provided these bounds are at most $m$.

The size bound $J+r-1\le m$ used here is checked in [Section 6 of the main proof](Proof.md#6-when-the-products-of-moments-are-independent).

In particular the receiver has scalar degree at most $b$ in the constant equation and at most $b-1$ in the $\xi$ equation. **Every output of scalar degree strictly above vector degree must be a moving higher factor.** For the sums in (3) we repeatedly use
$$
       \binom ae^{-1}=(a+1)\int_0^1 x^e(1-x)^{a-e}\,dx .              \tag{4}
$$
Summing freely over losses at a moving label restores all its scalars at that label when we request $(d_i-1,d_i)$. In (4) this sum removes its degree from the exponent of $1-x$ by the binomial theorem.

## 3. If some factors stay

Take $s$ largest over all nonzero $Q_A$ at maximal $J$. Suppose $s<J$. A stationary factor of degree greater than $s$ would contradict maximality by (2). Thus $s\ge2$ and every remaining degree is at most $s$.

We give a calculation that will also apply when $s=J-1$ and just one remaining degree is at most $s$, without any maximality requirement on $s$. In each use **all** remaining degrees are at most $s$. Request the $s$ pairs $(d_i-1,d_i)$ for $i\in A$, and $z$ copies of $(1,1)$. For the remaining counted positions we use degrees $s$ for the receiver and $d_i$ for stationary labels. They are all at most $s$. Thus at least $s$ higher movers are forced, the receiver has degree exactly $s$, and $t=0$. These pairs fix the input list, since one removes a degree $s$ and adds one back to each forced mover. The only freedom is which degree $s$ position receives. The vector expressions for those choices are permutations of $Q_A$ of equal norm. Their scalar coefficients have a common positive counting factor, since the assignments of the remaining stationary labels of a given degree can be permuted freely, and likewise for movers with identical pairs. Put
$$
                N=a-\sum_{i\in A}d_i=2k+z+\sum_{i\notin A}d_i .
$$

**If $s\ge3$**, use the $\xi$ equation. Choose one stationary degree $n$, give it scalar degree $n-2$, give the receiver scalar degree zero, and keep every other stationary position balanced. The coefficient with the indicated receiver is nonzero by (3), with $j=2$, $l=0$ and two stationary losses. A balanced position cannot receive in this equation. The only possible exchange has $n=s$, with $s$ stationary losses on the now pure position and $l=s-2$. By (3) and (4) the absolute ratio is
$$
     \frac{s-1}{\binom{s}2}
       \frac{\int_0^1 x^s(1-x)^{N-s}dx}{\int_0^1 x^2(1-x)^{N-2}dx}
            =\frac{s-1}{\binom{N-2}{s-2}}<1,
$$
since $N\ge s+4$ in the exchange case. The two terms cannot cancel.

**If $s=2$**, all $v=J-s\ge1$ stationary degrees are two. Use the constant equation, with the receiver pure, one stationary position of scalar degree one and all others balanced. Relative to the pure receiver contribution, the absolute exchange ratios for the position of scalar degree one and for each balanced position are
$$
             \frac{2|1-3\alpha/2|}{N-1},\qquad
             \frac{3|1-3\alpha|}{\binom{N-1}2}.
$$
Indeed a receiver of scalar degree $q=0,1,2$ has combined derivative factor proportional to $(-1)^q\binom2q(1-3\alpha q/2)$ by (3). The stationary losses total $1+q$. Their binomial factors are $2,1,2$ respectively, and the integral is proportional to $(1+q)!(N-1-q)!$. The sum of all exchange ratios is below one, since $N\ge2v+4$ and it is at most
$$
                     \frac{1}{2(N-1)}+\frac{3(v-1)}{\binom{N-1}2}<1.
$$
Thus again $Q_A=0$.

This contradiction shows that for $J\ge2$ some full transfer $Q=Q_{\{1,\ldots,J\}}$ is nonzero. In any such part every $d_i\ge J$. Otherwise leave that factor stationary and apply this same calculation to the other $J-1$ factors. Their partial transfer is nonzero because the full one is.

## 4. When every higher factor moves

For $z\ge1$, request $(J+1,0)$, all $J$ pairs $(d_i-1,d_i)$ and $z-1$ linear moments in the constant equation. Only $j=t=1$ and the specified list are possible. All loss counts on the moving factors are freely summed with a common nonzero sign in (3). Thus
$$
                        (W\cdot\partial_Z)Q=0 .                       \tag{5}
$$
For $J\ge2$, a nonzero $Q$ has all degrees at least $J$ by Section 3. If $z>0$ and one degree exceeds $J$, the whole input part vanishes. Indeed transfer from $Z$ first, the other $J-1$ factors next and the largest degree last, using (2) at every step. The same applies if $z>J$ by transferring from $Z$ last. This reasoning also kills **any** input part to which the indicated sorted transfers apply, whether or not its full $Q$ was chosen.

Suppose $J\ge2$ and $Q\ne0$. Distinguish a degree $D\ge3$, write $n=D-1$ and use positions $U,V$ for two outputs. Request the other $J-1$ pairs $(d_i-1,d_i)$ and $z$ linear moments. The two further pairs in the constant and $\xi$ equations respectively are
$$
        (J,0),\ (n,n)\qquad\text{and}\qquad (J,0),\ (n,n-1).           \tag{6}
$$
The $J-1$ forced moving positions fix their original degrees. Define $u=a-r+z\ge4$. To compute the possible contributions with receiver $U$, put
$$
 \begin{aligned}
 A_l&=(a+1)\int_0^1(1-x)^u
             \sum_{q=l}^D\binom Dq x^q(1-x)^{D-q}\,dx,\\
 B_l&=(a+1)\binom nl\int_0^1 x^l(1-x)^{u+D-l}\,dx .
 \end{aligned}
$$
Here $A_l$ sums a moving distinguished donor's losses starting at $l$. The $B_l$ are for a stationary donor of degree $n$ with exactly $l$ losses and an input with $z+1$ linear letters. In each case all forced movers have freely restored losses. Formula (4) gives these expressions. Direct integration gives
$$
          A_{l+1}=\frac{D}{u+1}B_l\quad(0\le l\le n),\qquad
          \frac{A_D}{A_l}=\binom{u+D-l+1}{D-l}^{-1}\quad(1\le l\le D).
                                                                         \tag{7}
$$
For instance in the sum for $A_l$ the factorials reduce to a common factor times $\sum_{t=0}^{D-l}(u+t)!/t!$.

With receiver $U$, either all $J$ factors move giving $Q$ with $W=U$ and residual distinguished variable $V$, or only the forced $J-1$ move and one derivative hits $Z$. Call the latter tensor $R$, including the ratio of its multiplicity of labelled choices to that for $Q$. This ratio is the same in the two equations since the assignments of vector positions are the same. The stationary donor then has degree $n$ and the input has $z+1$ linear letters. In either case $l=0$ at the receiver in (3). Dividing by the common counting factor of $Q$, the two rows of coefficients are
$$
 \begin{array}{c|cc}
           & Q & R\\ \hline
 \text{constant} &2(-1)^{J+1}A_1/(J+1)!&2(-1)^{J+1} B_0/(J+1)!\\
 \xi             &2(-1)^{J+1}\alpha A_2/J!&4(-1)^{J+1}\alpha B_1/J!
 \end{array}                                                          \tag{8}
$$
In the first column the moving distinguished donor needs at least one or two losses to provide the indicated scalar degree after restoration. In the second column the stationary donor loses zero or one. The factor two in the lower right is $\binom21$. Dividing each row by its first entry gives
$$
                       Q+R',\qquad Q+2R',\qquad R'=B_0 R/A_1.         \tag{9}
$$
One must still add the possible terms with receiver $V$.

## 5. The exchanges in the two equations

**One degree equal to $J\ge3$.** Take $D=J$. If $V$ receives then $n=J-1$ forces exactly the $J-1$ designated movers and $t=0$. The pure position is a stationary donor of degree $J$ losing all scalars. Thus the original input list is unchanged. Write
$$
        Q_0(U,V)=\left(\prod_{i\ne 1}U\cdot\partial_{Y_i}\right)
                         P(Z,V,Y_2,\ldots,Y_J)
$$
with $D=d_1$. The two contributions are multiples of $Q_0(V,U)$ with the same multiplicity of choices as the $Q$ column. Before dividing the rows in (8), these coefficients are
$$
                   \frac{2(\alpha J-1)A_D}{J!},\qquad
                   \frac{2\alpha A_D}{(J-1)!}.                        \tag{10}
$$
Indeed in the constant equation $l=J-1,J-2$ for $j=1,2$ and in the $\xi$ equation $l=J-2$. The binomial in (3) is one in all three cases.

Take twice the first normalized row minus the second. This eliminates $R'$ and leaves $Q$ plus a multiple of $Q_0(V,U)$ of absolute coefficient at most
$$
 \frac{2(J+1)|\alpha J-1|}{\binom{u+J}{J-1}}+
 \frac{J}{\binom{u+J-1}{J-2}}
 \ \le\
 \frac{2(J+1)(3J/5-1)}{\binom{J+4}5}+
 \frac{J}{\binom{J+3}5}<1.                                           \tag{11}
$$
At $J=3$ the last sum is $32/105+1/2$ and both terms decrease thereafter by the ratio of consecutive terms. By (2), $\|Q\|=\|(U\cdot\partial_V)Q_0\|\ge\|Q_0\|$. This rules out this case for every $z$.

**All degrees strictly above $J$, or $J=2$ with some degree above two.** Here $z=0$ by (5). Choose $D>J$. If $J=2$ and the other degree is two, $D$ is odd since $r$ is odd.

When $n>J$, the possible stationary term $R$ has a linear letter and higher degrees at least $J$ with one strictly greater, so vanishes by (5) and (2). For $V$ to receive, at most $J+1$ letters can arrive, since $J$ movers with one or two linear derivatives vanish by (5). The case $n=J+1$ therefore requires $J-1$ movers and two linear derivatives. The stationary degree would be $J$ and there would be two linear letters. At least one forced degree exceeds $J$ in this case, since for $J=2$ the alternative $D=4$ with the other degree two has even total. Thus this input also vanishes by the sorted transfers. This leaves just $Q$ in the first equation, a contradiction.

It remains to deal with $n=J$ or $D=J+1$. The following calculation works even if the part providing $Q$ is absent. Both receivers have vector degree $J$. Swapping $U,V$ in the tensors will be denoted by a star. For receiver $V$, the pure position either moves and loses all $D$ scalars or stays and loses all $n$. Thus both input lists are exactly those in (8), with their respective original counts of choices. Set
$$
             t_0=A_D/A_1=B_n/B_0,\qquad t_1=A_D/A_2=B_n/B_1 .
$$
By (7) both are strictly below one. The normalized equations become
$$
 \begin{aligned}
 0&=Q+R'+(-1)^J t_0\big((1-\alpha(J+1))Q^*
                              +(1-2\alpha(J+1))(R')^*\big),\\
 0&=Q+2R'+(-1)^{J-1}t_1\big(Q^*+2(R')^*\big).
 \end{aligned}                                                       \tag{12}
$$
For the first equation $l=J$ or $J-1$ when $V$ receives, with the factor $\binom21$ in the second derivative on the stationary input. For the second equation $l=J-1$ when $V$ receives. These values in (3) give (12). By the isometry of the swap the second line forces $Q+2R'=0$. Substitution in the first gives $R'+(-1)^J t_0(R')^*=0$, hence $R'=Q=0$.

**Two quadratic factors.** When $J=2$ and both degrees are two, a nonzero full transfer requires $1\le z\le2$ by parity and (5), hence $z=1$. Apply (12) to the two possible lists $(3,2)$ with no linear letter and $(2,2)$ with one. The second list gives $R'$ there. Its transfer from $Z$ and one quadratic is injective by (2) in that order. Consequently this part is zero as well. This finishes all $J\ge2$. This is where our argument uses the second equation in (12) at total degree five.

## 6. The last factors

For $J=1$ and $z\ge1$, (5) gives zero on a transfer that is injective by taking the linear moments first, then the single higher factor. For $J=1,z=0$, the coefficient of $(r,0),(0,1)^{r-1}$ in the constant equation is the input with its variable renamed, times
$$
         \frac{-2r}{(a)_{\underline r}}
                    \left(d-1+\frac r2-\alpha(r-1)\right).
$$
This is the [single-factor calculation](../maximal-moments/Proof.md#5-recovering-a-part-of-maximal-size), which permits pure scalar factors. It uses $r-1\le m$ additional labels, and the parenthesis is positive since $d\ge r+1$. The part $J=0$ has at least $r-2$ untouched linear moments and cannot enter this coefficient. With $J=0$ alone, the $\xi$ equation is $-\alpha$ times the second derivative in $Z$ paired with the pure second vector moment. Its vanishing forces the homogeneous polynomial of degree $r\ge5$ to be zero. This proves the recovery lemma. $\square$
