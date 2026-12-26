# Three groups of binary columns

Companion to the [consecutive comparison](Proof.md). Write a binary monomial $u^d v^h$ as a column $(d,h)$. Multiplication adds columns. An order-$j$ transvectant of two columns subtracts $(j,j)$ from their sum and multiplies the result by the scalar in [the binary operations](../bounded-exceptions/Monomials.md#1-columns-and-projections). We only use operations with nonzero scalar. These operations respect the diagonal $\mathrm{SL}_2$ action.

## 1. Orders on three columns

Consider three columns, each of degree at least $c\ge1$, and with exponent sums $D,H$ both at least $c$. We can reduce the exponent sums by $(c,c)$ through binary operations under any of the following conditions.

1. $c=1$ and the three columns are not all proportional.
2. $c$ is even.
3. $c\ge3$ is odd and at least one column is off the diagonal $d=h$.

**Proof.** The first assertion follows from the determinant for order one. Now take $c\ge2$. Consider a pair $(d,h),(e,g)$. If $d+e<c$, apply order $d+e$ to it. There is just one nonzero term since $h\ge c-d>e$ and $g\ge c-e>d$. The result is pure in the second letter and has degree at least $2(c-d-e)$. Apply order $c-d-e$ against the third column, which has at least $c-d-e$ first letters. This succeeds. Interchange the letters if $h+g<c$.

Otherwise every pair admits orders $c-1,c$ in its Clebsch–Gordan range. A nonzero order $c$ on any pair finishes by multiplication. If every such scalar is zero, order $c-1$ on every pair is nonzero by [the adjacent-order lemma](../bounded-exceptions/Monomials.md#2-adjacent-orders). Attempt order one between the result and the third column. Failure for all choices means that each third column is proportional to
$$
                           (D-c+1,H-c+1),
$$
by adding it back to the reduced pair. Summing gives that $(D,H)$ is proportional to this same vector. Since $c>1$ we have $D=H$, and each column is diagonal. Even order $c$ on a diagonal pair in range is nonzero by the adjacent-order lemma. Thus this last possibility is excluded under either remaining condition. $\square$

## 2. The first exponent list

Take integers $a\ge24$ and $5\le N<a/2$. We choose $N$ positive exponents $d_i$ summing to $a$ with
$$
       M=\max_i d_i,\qquad 4M\le a,\qquad
       \min_i d_i\ge\max(1,M-2),\qquad
       \gcd(d_i:i\ne j)=1\quad\text{for every }j .                      \tag{1}
$$
Start with the balanced list of floor and ceiling values. If both occur at least twice, keep it. Otherwise it has a repeated value $m$ at least $N-1$ times, with at most one further value at distance one. Replace two copies of $m$ by $m-1,m+1$. At least two copies of $m$ remain, and at least one adjacent value survives any deletion. This proves the last two conditions since $m\ge2$. Also $M\le a/N+1+1/N\le a/5+6/5\le a/4$.

## 3. The projection criterion

Fix this first list and take any nonnegative second list $h_i$ with sum $a$. Order positions by decreasing degree $n_i=d_i+h_i$. Consider the projection of the tensor of these monomials onto the binary invariant space.

**Lemma.** The projection is nonzero exactly when
$$
                 n_1\le a,\qquad a\text{ even or } h\ne d .              \tag{2}
$$
As in [the earlier criterion](../bounded-exceptions/Monomials.md#1-columns-and-projections), this is the Pieri projection at column multidegree $(n_i)$. Excessive concentration forces a repeated column in every determinant matching. Interchanging the two exponent lists negates the projection for odd $a$. These prove necessity.

Assume (2). If a subset of degrees sums to $a$, multiply within that subset and its complement and apply the full contraction. The two resulting columns are complementary so its scalar is nonzero. Thus assume no such subset exists, in particular $n_1<a$.

We seek a subset $I$ of sum $a+c$, $c>0$, admitting a reduction by $(c,c)$. After multiplication inside the reduced subset and its complement the two columns are complementary of degree $a-c$, which gives the required scalar. Both exponent sums on $I$ are at least $c$ by the overall totals.

### When $n_2+n_3\le a$

If $h\ne d$, the columns after the first cannot all be proportional. Otherwise the common ratio $h_i/d_i$ is an integer by (1). It is positive since $h_1<a$, and is less than two since $\sum_{i>1}d_i\ge3a/4$. Hence the ratio is one and then $h=d$ by the totals. Among positions after the first choose a nonproportional pair. If there is a diagonal column there, choose one diagonal and one off the diagonal. When $h=d$, instead choose any pair after the first.

Begin the complement of $I$ with position one. Set aside the chosen pair for $I$. In any order add other positions to the complement whenever the sum stays at most $a$. At the end the unused capacity is $c>0$, so the degrees in $I$ sum to $a+c$. Every member of $I$ outside the chosen pair has degree greater than $c$, since it failed to fit at an earlier step. Moreover any two members of $I$ have degree sum at most $a$, so there are at least three members and removing any two leaves degree at least $c$.

* With three members use the three singletons. With $c=1$ use the chosen pair as two singletons and the rest as a third group. In this case $h=d$ is impossible by even degrees and (2).
* With at least four members and $c\ge2$, take two positions outside the chosen pair as singletons and put all remaining members in the third group. If $h\ne d$ and any position outside the pair in $I$ is off the diagonal, use it as one singleton. Otherwise, when $h\ne d$, all positions outside the pair in $I$ are diagonal, so by the rule for choosing the pair, its sum is off the diagonal. Thus one group is off the diagonal whenever needed. If $h=d$, then $c$ is even.

Multiplication inside the groups followed by Section 1 gives the required reduction.

### When $n_2+n_3>a$

The first three degrees have sum greater than $3a/2$, while their first exponents sum to at most $3M\le3a/4$. Thus the remaining positions have more first than second letters. Choose $s>3$ with $d_s>h_s$. Take $I=\{2,3,s\}$ and $c=n_2+n_3+n_s-a$. Write $D=d_2+d_3$, $H=h_2+h_3$. Then
$$
                         H>D,\qquad D>c .
$$
Indeed $D\le a/2$ while $D+H>a$. Also $D-c=h_1+\sum_{i>3,\,i\ne s}h_i-d_s>0$ since $n_1>a/2$ and $h_1>a/2-M\ge M$. We have $n_2+n_s\le a$, since the disjoint pair $1,3$ has at least its sum. Thus $n_2,n_3\ge c$.

Orders $c-1,c$ on positions two and three are in range. Either order $c$ works directly, or order $c-1$ works. In the latter case the output has strictly more second letters than first letters, whereas position $s$ has strictly more first letters. Order one between them works. This proves the lemma. $\square$
