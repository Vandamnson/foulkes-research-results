# The original alphabet and the exceptional faces

Companion to [the complement argument](Proof.md). Research draft of
31 December 2026, developed with OpenAI Codex. Independent mathematical
review and formal verification are pending.

Here is a separate argument for mixed alphabets **without** taking
a determinant complement. It gives a positive result where genuine
proper faces occur. At every such target face attainable by the
source, the two Schur multiplicities coincide.

Write
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],
 \qquad 2\le a<b,\qquad g=b-a.
$$
On an ordered alphabet of even and odd letters, use the same reading
as in Section 1 of the companion. An even letter removes the top row
and an odd letter the leftmost column. Assume the reading exhausts
$\lambda$, and delete zero coordinates. Write $v$ for the vector
of counts. The weight polytope of $h_b[h_a]$ is the convex hull
of total exponents of $b$ degree-$a$ slots. Each odd exponent
within a slot is at most one. A slot containing an odd number of odd
letters may occur at most once. The rules for $h_a[h_b]$ simply
interchange the degrees and the slot counts.

**Theorem.** Suppose $S>0$. If any nonconstant linear price vector
on the active letters gives $v$ a score at least the maximum score
of a legal target list, then $S=T$ and the score is exactly the
maximum. Consequently every potential violation lies in the interior
of the original target weight polytope relative to the trace
hyperplane, in every ordered mixed alphabet.

## 1. Comparing ordered weights

Sort the alphabet by decreasing price, placing evens first in a tie.
The sorted reading increases or preserves the score by Section 2 of
the companion. Remove trailing inactive letters. If all remaining
prices coincide, the maximum is achieved by every legal target list
on those letters. Such lists exist. With an even letter one may
repeat its pure power. With only odd letters there are at least
$\lambda_1\ge b$ letters and one can take the $b$ distinct
cyclic intervals of length $a$ on the first $b$. A nonconstant
price on the original active letters would then give the original
reading strictly lower score, since the dropped letters cost less.
We thus work with a nonconstant sorted reading. In what follows
$v$ denotes this sorted vector. Positivity of the source ensures
$\ell(\lambda)\le a$ and that $v$ is a legal source weight.

We recall a triangularity fact for the later coefficient comparison.
In a hook tableau of any shape $\mu$ the first $r$ letters,
of which $e$ are even and $o$ odd, occupy at most
$$
                  |\mu|-\sum_{i>e}(\mu_i-o)_+
$$
boxes. Their subdiagram satisfies the $(e,o)$ hook condition.
The sorted row and column reading attains every one of these bounds.
Thus its weight is the leading monomial in lexicographic order, with
coefficient one. These leading vectors distinguish diagrams, by
reversing the row and column deletions. The score of any term of the
character is bounded by the score of this leading vector, by summation
by parts. Equality forces equality of prefix counts at each strict
drop in price.

## 2. At least $a$ initial odd letters

Let $K$ be the number of odd letters strictly more expensive than
the highest even letter. With no even letter put $K=\lambda_1$.
Write the initial odd letters as $y_1,\ldots,y_K$ in decreasing
price order. Their counts are $\lambda'_j\le a$. If $K=0$,
repeating a highest even letter's pure power gives a strict gain,
so assume $K\ge1$.

First let $K\ge b$, with prices $w_j$. The bound
$A=a\sum_{j\le b}w_j$ dominates the score of $v$, since each
of the first $b$ counts is at most $a$.
For $g\ge2$ take all $b-1$ cyclic intervals of size $a$
on the first $b-1$ letters and one subset of size $a$ containing
$1,b$ in the first $b$. They give at least $A+w_1-w_b$.
If $w_1=w_b$, this is the absolute maximum and some active
letter costs strictly less.

For $g=1$ and even $a$, one may repeat the first $a$
odd letters. The score is strictly above $v$ since the cumulative
counts through each of the first $a$ positions are larger and
any active letter below that block is omitted. For $g=1$ and
odd $a$, we can set aside the rectangle $(b^a)$, where
$S=T=1$ by the companion. Since $b$ is even, the determinant
and sign argument of its Section 3 gives $\lambda_a\le b-2$.
Thus both counts at positions $b-1,b$ fall short of $a$
and there is some active letter $z$ beyond position $b$.
All $b$ subsets of size $b-1$ on the first $b$ letters
attain $A$. A deficiency at $b-1$ paired with a unit at
$z$ gives a gain of at least $w_{b-1}-\operatorname{price}(z)$
over $v$. Unless this is already strict, replace $y_{b-1},y_b$
in the subset missing $y_1$ by $y_1,z$, taking $z$ to
be a cheapest active letter. The new slot is distinct and the gain
over $A$ is strictly positive.

Now suppose $a\le K<b$. There is an even letter $x$ of
highest even price. Subtract that price from every letter, so
$w_1\ge\cdots\ge w_K>0$ and other prices are nonpositive.
For even $a$, repeating the first $a$ odds gives strict gain
as before. For odd $a$ and $K>a$, all $K$ cyclic intervals
of size $a$ attain $a\sum_{j\le K} w_j$, already at least
the target reading's score. Fill the remaining slots with
$xy_1\cdots y_{a-1}$, each of strictly positive price and
permitted to repeat. For $K=a$, use one slot with all $a$
odds and $b-1$ copies of $xy_1\cdots y_{a-1}$. Its excess
over $a\sum_{j\le a} w_j$ is
$$
                 g\sum_{j<a}w_j-(a-1)w_a\ge0.
$$
Equality requires $g=1$, when equality with $v$ would further
require $\lambda_a\ge a=b-1$. We have already handled the only
possibility, the rectangle. In that rectangle case, equality of
source and target gives the claimed equality of scores under the
theorem's hypothesis.

## 3. Fewer than $a$ initial odd letters

Assume $1\le K<a$, with the same normalization of prices.
Write $A=\sum_{j\le K}w_j$, $H=y_1\cdots y_K$,
and let $x=x_1$ be the first even letter. For even $K$,
$b$ copies of $Hx^{a-K}$ score $bA>aA$, so only odd
$K$ need be considered. Put
$$
 d=a-K,\quad
 \delta=\min(w_K,-\operatorname{price}(y_{K+1})),
$$
taking the second entry as infinity if there is no later odd letter.
If $\delta=0$, adding a zero-priced odd letter to $H$
and filling with $x$ again attains $bA$.

For $\delta>0$, consider the best score for $m$ slots of
degree $c$ in either plethysm. A repeatable slot achieves
$A-\delta$, by omitting the cheapest high odd or including the
most expensive low odd, and filling with $x$. A slot scoring
strictly more must use exactly the odd letters of $H$.
It is specified by a vector $\alpha$ of exponents of the even
letters other than $x$, with $|\alpha|\le c-K$, and may
occur only once. Write $C(\alpha)\ge0$ for minus the price
of this even part. Let $B_m(n)$ denote the sum of the $m$
largest numbers
$$
          (\delta-C(\alpha))_+\quad (|\alpha|\le n)
$$
padded by zeros. The exact support values of the two plethysms are
$$
 H_T=b(A-\delta)+B_b(d),\qquad
 H_S=a(A-\delta)+B_a(d+g).                                      \tag{1}
$$

The first $d+1$ largest numbers are unchanged on increasing
the degree cutoff from $d$ to $d+g$. Every added vector
has $d+1$ distinct coordinatewise predecessors of degrees
$0,1,\ldots,d$, each worth at least as much. Therefore
$$
 H_T-H_S\ \ge\ g(A-\delta)-(K-1)\delta
              \ \ge\ (g-1)(K-1)\delta.                          \tag{2}
$$
For $K\ge3$ this is strict even if $g=1$. Indeed equality
would require all top $a$ source numbers to be $\delta$,
and exactly $d+1$ target numbers to be $\delta$, with
no further positive target number. If there are $r$ even
letters of price zero then the number of zero-cost even monomials
of degree $d$ is $\binom{r+d-1}{d}$. Equality forces $r=2$.
But two even letters give only $d+2<a=d+K$ zero-cost monomials
of degree $d+1$, a contradiction.

We are left with $K=1$. By (1) and (2) any possible face under
the theorem's hypothesis must satisfy
$$
              H_T=H_S=\operatorname{price}(v),\qquad
              \delta=A=w_1>0.                                  \tag{3}
$$

## 4. Recovering the Schur coefficient on the remaining faces

Write $L=\ell(\lambda)\le a$. The first odd letter $y=y_1$
is strictly above all other letters. By the triangularity observation,
in the highest-price part of either character, the exponent of $y$
for a contributing diagram $\mu$ is necessarily $\ell(\mu)$.
For a fixed $y$-exponent the highest-price parts of the contributing
hook Schur characters remain linearly independent, because their
distinct leading terms survive.

### A unique even letter of price zero

Here $x$ is that letter. Since the repeatable baseline in (1) is
zero, all slots of a maximizing list have nonnegative price. A slot
without $y$ must be the pure power of $x$. A slot containing
$y$ either has only even letters besides $y$, with
$C(\alpha)\le A$, or contains one further odd letter of price
$-A$ and is filled out with $x$.

In a maximizing source list, a slot of the first kind cannot have
$|\alpha|\ge a$. It would have $a$ strictly cheaper even
contents of degrees $0,\ldots,a-1$, hence $a$ distinct strictly
better slots, one necessarily unused. Thus every slot containing
$y$ in a maximizing source list contains at least $g$ copies of
$x$, also for the two-odd case since $b-2\ge g$.

Delete $g$ copies of $x$ from each of the $L$ slots using
$y$. Replace the remaining $a-L$ pure powers $x^b$ by
$b-L$ pure powers $x^a$. This gives a weight-preserving
bijection to the maximizing target lists of $y$-exponent $L$,
using (3). The repetition rule is unchanged and the inverse restores
the deleted copies. Hence the highest-price characters with this
$y$-exponent agree. Triangularity gives $S=T$.

We can localize these faces further. Let $r$ be the number of
slots using $y$ and otherwise only even letters. Their $r$
distinct vectors $\alpha$ form a downward closed set. Each proper
predecessor gives a strictly better slot and so must occur.
In particular $r\ge1$ since $yx^{b-1}$ has strictly positive
price and all slots with any other odd letter score at most zero.
In increasing order of degree the $i$-th vector has degree at
most $i-1$, by the predecessor chain. Each of the other $L-r$
slots using $y$ contributes exactly one lower letter. At the
sorted leading weight, after deleting the first column and first
row, this gives
$$
 \sum_{i=2}^L(\lambda_i-1)
    \le \binom{r}{2}+L-r\le \binom{L}{2}.
$$
Thus the entire tail has size at most $L(L+1)/2-1$, independently
of $b$. An [explicit embedding](Embedding.md) shows how large
the equal multiplicities on these faces can be.

### Two or more even letters of price zero

There are at least $a$ distinct degree-$a-1$ monomials in the
zero-priced even letters. If there are more than $a$, (1) gives
$H_T>aA$, impossible in (3). Thus exactly two even letters
$x_1,x_2$ have price zero. A maximizing source list has $a$
copies of $y$ and uses only $y,x_1,x_2$. It follows that
$L=a$ and $\lambda=(\lambda_1,\lambda_2,1^{a-2})$.

In fact equality holds on that entire family. The earlier
[two-row calculation](../super-characters/One-two.md), Section 1,
also gives equality on all the shapes $(A,B,1^j)$ for
$0\le j\le a-2$. Here is a direct proof for $j=a-2$. On the alphabet
$y,x_1,x_2$ take the coefficient of $y^a$, writing $U$
for the two-dimensional even space. The source and target give
$$
 \bigwedge^a\operatorname{Sym}^{b-1} U,\qquad
 \bigwedge^a\operatorname{Sym}^{a-1}U\otimes
                  \operatorname{Sym}^g(\operatorname{Sym}^a U).
$$
The two characters agree. For the first choose $a$ distinct
second-coordinate exponents from $0,\ldots,b-1$ in ascending
order. Subtract $0,1,\ldots,a-1$ respectively, giving a partition
in an $a$-by-$g$ rectangle. In the second character the exterior
factor contributes that same staircase sum. The other factor counts
partitions in the transposed rectangle. Conjugation preserves size.
Neither full character has higher $y$-degree, since the source
has only $a$ slots and the target has only $a$ distinct slots
containing $y$. Thus only diagrams of height $a$ contribute
to $y^a$, and deleting their first column distinguishes them.
This proves the coefficient equality and the theorem.

## 5. A consequence for Newton polytopes

On any fixed mixed alphabet, with its ordinary trace character,
$$
       \operatorname{Newt}(h_a[h_b])\subseteq
       \operatorname{Newt}(h_b[h_a]).
$$
Here the Newton polytope of an empty support is taken to be empty.
Indeed one may choose a price-maximizing source monomial, then
choose a contributing diagram $\lambda$ of positive source
coefficient. The sorted reading attains that maximum by Section 1.
Trim the unused coordinates. If the remaining prices are constant
the target achieves that price by the initial observation of Section 1.
Otherwise the theorem shows that the target score is at least as
large. This proves the inclusion by the support function criterion.
It makes no assertion of coefficientwise domination in the interior.

The proof applies to letter prices in the original alphabet. Together
with the companion it obstructs propagation by an extremal weight on
either side of determinant complementation. It does not exclude
stability phenomena inside the polytope.
