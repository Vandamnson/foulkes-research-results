# Binary monomials with a prescribed first exponent list

Companion to [the projection theorem](Projection.md). Let $a\ge11$ be odd, $N\le a$ and $M=\lceil a/N\rceil$. Take positive $d_i$ summing to $a$ differing by at most one, and nonnegative $h_i$ also summing to $a$, on $N$ positions. Put $n_i=d_i+h_i$.

**Lemma.** Suppose $N\ge a/2$ or $N\ge256M$. The tensor
$$
                  \bigotimes_{i=1}^N u^{d_i}v^{h_i}
                  \quad\text{in}\quad
                  \bigotimes_{i=1}^N\operatorname{Sym}^{n_i}\mathbb C^2
$$
has nonzero projection to the binary invariant space precisely when $\max_i n_i\le a$ and $h\ne d$.

By [matrix Cauchy](../one-deficit/Comparison.md#4-coalescing-the-linear-forms) this is equivalent to the nonvanishing of $L_{x^d,a}(x^h)$. Both necessary conditions follow from the determinant evaluation in the [projection theorem](Projection.md). We prove sufficiency.

## 1. Operations

A column means an exponent pair $(d,h)$. Apply the order-$j$ transvectant on two columns $(d,h),(e,g)$, then identify the variables. This is an equivariant operation replacing the pair by $(d+e-j,h+g-j)$ with scalar
$$
   \sum_{i=0}^j(-1)^i
    \binom d{j-i}\binom h i\binom e i\binom g{j-i}i!(j-i)! .
$$
We use only operations with nonzero scalar. Order zero multiplies. Order one works for any two nonproportional columns. For proportional positive columns, order two works since its scalar is
$$
             d(d-1)g(g-1)-2dheg+e(e-1)h(h-1)<0 ,
$$
using $dg=eh$. If the two degrees equal $q$ and exponents are complementary, order $q$ works because exactly one summand survives. In particular a subset of degrees with sum $a$ finishes the proof by multiplying within each group and coupling the results.

## 2. The range with singles and doubles

Suppose $N\ge a/2$. Every $d_i$ is one or two and some $d_j=1$ by oddness. We may take $n_i\le a-1$ for every $i$. Find $i\ne j$ with $h_i/d_i\ne h_j$ and $n_i+n_j\le a+1$ as follows.

* If $h_j\le1$, any different ratio works, and one exists because $h\ne d$ with equal totals.
* If $h_j\ge2$ and $n_j\le a-2$, choose $h_i<d_i$ by the totals. Then $n_i\le3$.
* If $n_j=a-1$, the sum of the other $h$ entries is two, so some other entry is zero.

Apply order one to this pair. The new first exponent is $d_i$, and the new total degree at that column is at most $a-1$. Both exponent sums are now $a-1$, even and at least ten, with $N-1\ge(a-1)/2$ columns. The [even monomial lemma](../one-deficit/Comparison.md#4-coalescing-the-linear-forms) applies. Its finite initial values are part of the dependency for this range.

## 3. A reduction of prescribed order

In any list of nonzero columns, now permitting either entry zero, suppose the two exponent sums are each at least $c$, there are at least $c+2$ columns, and they are not all proportional. We can perform operations reducing both sums by exactly $c$ in total, and then multiply all the resulting factors.

Induct on $c$. At zero multiply. At one take any nonproportional pair. For $c\ge2$ there are at least four columns. Suppose there are two disjoint nonproportional pairs. Apply order one to one of them with nonscalar output, so the untouched pair permits induction. The only pair giving a scalar consists of $(1,0),(0,1)$. If both pairs are of this kind, any additional column different from these units can replace a member of one pair while retaining nonproportionality and giving nonscalar output. If all columns are such units, contract $c$ opposite pairs directly using the two sum bounds.

Otherwise all but one column are proportional. Indeed two distinct ratio classes of size at least two would give disjoint pairs, as would a largest class of size at least two with two columns outside it. If all classes are singletons, use any four columns. Call the exceptional column $P$ and a regular one $Q$. Try order one on $P,Q$. The result $P+Q-(1,1)$ fails to be nonzero and nonproportional to the regular class only if $P-(1,1)$ lies on its line. If that line is a coordinate axis the corresponding opposite exponent sum would be one, impossible. If it is the diagonal then $P$ was regular. Otherwise the regular columns have positive unequal entries. Apply order two to two of them. There is a regular column left along with $P$, and even discarding a scalar would leave at least $(c-2)+2$ columns. This completes the induction.

We will also use the conclusion for a proportional list of positive columns with unequal entries if $c\ge2$. Start by applying order two to two columns. The resulting column is nonzero and off their line because subtracting $(2,2)$ changes the ratio. Apply the preceding result to the remainder.

## 4. A subset with controlled excess

It remains to treat $N\ge256M$, and we can take $M\ge2$. Then $d_i\ge M/2$, $a\ge128M^2$. We may assume there is no subset of degrees summing to $a$. We seek a set $I$ of degrees summing to $a+c$ with at least $c+2$ members to which Section 3 applies. The exponent sums within $I$ are automatically at least $c$ since each total is $a$. Having reduced the sums there by $c$, multiply the complementary group. The two resulting columns have equal degrees $a-c$ and complementary exponents, finishing by Section 1.

Call $n_i>4M$ large. Their ratios $h_i/d_i$ are above three. The sum $W$ of the large degrees is at most $4a/3$ since on them $d_i<n_i/4$ and $\sum h_i=a$. At least one small position has ratio below one, by $h\ne d$ and the equal totals.

**At least two large positions.** Select a nonempty subset of the large positions of total $B$ with
$$
                       W-a\le B\le5a/6 .
$$
If $W\le a$ take the smallest. Otherwise add large degrees in increasing order up to the first partial sum reaching $W-a$. The last selected degree cannot be the very last available since the largest is at most $a$. The preceding sum $P<W-a$ thus increases by at most $(W-P)/2$, giving $B<W-a/2\le5a/6$.

Include the small position of ratio below one and continue adding small degrees until the sum first exceeds $a$. This is possible since $B\ge W-a$ and equality at $a$ was excluded. The excess $c$ is less than $4M$. Since $a-B\ge a/6\ge4M(4M+2)$, there are enough positions. The set has two different ratios.

**No large position.** Start with two different ratios and fill in the same manner. The sum of the initial two degrees is below $a$, and the same length estimate applies.

**Exactly one large position.** If its degree is at most $5a/6$, start with it and fill as in the first case. Otherwise use only small positions. Their sum is $a+u$, where $u$ is $a$ minus the large degree and $u\ge1$. If two small ratios differ, start with them and fill as before. If all small ratios coincide, their common value is below one and positive, since their $h$ sum is $u+d_{\rm large}>0$. In particular $u\ge N-1-M>1$. Fill until the first excess as before. In case of excess one, add one further small position, available by $u>1$. This gives $2\le c\le4M+1$, with at least $c+2$ positions since $a\ge128M^2$. Apply the proportional case in Section 3. This proves the lemma. $\square$
