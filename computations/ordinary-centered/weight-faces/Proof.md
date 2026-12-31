# Can an extremal weight propagate a Foulkes counterexample?

Research draft of 31 December 2026, developed with OpenAI Codex.
Independent mathematical review and formal verification are pending.
See also the [original alphabet](Original.md) and the [embedding](Embedding.md).

In characteristic zero write
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],
 \qquad 2\le a<b,\qquad g=b-a.
$$
A possible way to exploit a theorem at large parameters is to recover a
fixed pair of multiplicities on a face at the larger parameters. For
example, in an exterior power one can force every monomial above some
price to enter, leaving a smaller plethysm on the tied monomials. Here is
an obstruction. At **any** potential violation of $S\le T$, the target
is in the interior in the weight coordinates below. This holds for all
determinant complements and all orders of the even and odd letters.

The statement concerns faces of the ambient weight polytope. It does
not turn membership in that polytope into a positive Schur coefficient.

## 1. Coordinates and statement

Assume $S>0$. The length of $\lambda$ is at most $a$. Pad to
length $a$, choose any integer $q\ge\lambda_1$, and set
$$
 t=q-b,\qquad s=q-a=t+g,\qquad
 \sigma=(q-\lambda_a,\ldots,q-\lambda_1),\qquad
 \theta=(q^g,\sigma).
$$
Thus $t\ge0$, $|\sigma|=at$ and $|\theta|=bs$.
Let $F_q^r$ mean $\operatorname{Sym}^r$ for even $q$ and
$\bigwedge^r$ for odd $q$. In the stable character notation
$$
 S=[s_\sigma]F_q^a(\operatorname{Sym}^t),\qquad
 T=[s_\theta]F_q^b(\operatorname{Sym}^s).                         \tag{1}
$$
Indeed, by the Cauchy decomposition of the polynomial algebra on a
matrix, the first coefficient before complementation is the dimension
of the permutation invariants in the weight $(b^a)$ part of
$\mathbf S_\lambda\mathbb C^a$. This also proves the length bound.
Dualizing and twisting by $\det^q$ gives $\mathbf S_\sigma\mathbb C^a$
and changes the required permutation character to $\operatorname{sgn}^q$
at weight $(t^a)$. The same argument in $b$ slots gives the second
formula.

Take finitely many even letters $x_i$ and odd letters $y_j$, in any
total order. Read a diagram from the northwest corner. For each even
letter record the length of the top remaining row and delete that row.
For each odd letter record the height of the leftmost remaining column
and delete it. Require that the diagram be exhausted. This is the hook
condition. Denote the resulting vector for $\theta$ by $v$.

A *slot* is a degree-$s$ monomial in the letters, with each odd
exponent at most one. A list of $b$ slots is legal if a monomial
containing $j$ odd letters can occur more than once only when $q+j$
is even. Let $P$ be the convex hull of the total exponent vectors of
legal lists. These are the usual monomial rules for the graded
symmetric or exterior power in (1). Equivalently, in the tensor
description one applies the row symmetrizers and then the trivial or
sign projector on the slots, with the Koszul sign when interchanging
odd letters. Within a slot a repeated odd letter is killed, and two
equal slots have transposition sign $(-1)^j$.

We will use the following elementary consequence of the hook Schur
character rule. If a Schur coefficient in (1) is positive, the vector
obtained by this reading of its diagram is a legal weight for that
side. Indeed, decomposing the tensor power by symmetric group types
keeps the same multiplicity spaces for the projectors. The character
of the type indexed by a diagram counts semistandard hook tableaux,
with repeats allowed along a row for even letters and down a column
for odd ones. This follows also by successive restriction of the
Specht module, taking a trivial character on an even letter's positions
and a sign character on an odd letter's positions. Pieri gives the
horizontal and vertical strips. Filling the deleted rows and columns
in order gives one such tableau. We use this implication on the
**source** only.

Zero coordinates may be removed by fixing their exponents to zero.
An odd coordinate equal to $b$ is forced in every slot. Remove it
from each slot, decrementing $q$ and $s$ by one. This preserves the
repetition rule. The only such coordinates are initial odd letters,
up to $q-\lambda_1$ of them. Deleting these columns simply changes
the complement parameter in (1). Call the resulting coordinates
reduced.

**Theorem.** If $S>0$, then in the reduced coordinates $v$ belongs
to the interior of $P$ relative to the full hyperplane of prescribed
total degree, with the following cases set aside. In each case
$S=T=1$.

* $\lambda=(b^a)$ and $g\in\{1,2\}$.
* $g=1$, $a$ even, and
  $\lambda=((a+2)^{a-1},2)$.

For the first claim on the exceptions, the source rectangle is a
determinant, so $b$ is even. Use $q=b$ in (1). The target has
inner degree one or two. For the second exception take $q=a+2$.
The source then has inner degree one and the target is the
coefficient at $(a+2,a)$ in
$\operatorname{Sym}^{a+1}(\operatorname{Sym}^2)$.
The degree-two claims follow already in two variables. The multiplicity
of $(2m-j,j)$, $j\le m$, in
$\operatorname{Sym}^m(\operatorname{Sym}^2)$ is one for even $j$
and zero otherwise, by differencing the counts
$\lfloor j/2\rfloor+1$ of the weights with second coordinate $j$.

The exceptions are attained. For the second family use $q=a+2$
and the reading $y,x_1,x_2$ with one odd letter followed by two
even letters. The target is $(a+2,a)$, and the only slots using
$y$ are $yx_1,yx_2$, each allowed once. The count two is
maximal. The rectangle with $g=2$ has the same witness for
$q=b$ and $\theta=(b,b)$. For the rectangle with $g=1$,
take $q=b+1$ and $b$ even letters. The target in (1) is
$(b+1,1^{b-1})$ in the exterior power of quadratics. At most one
slot can be $x_1^2$, so the first count $b+1$ is maximal.
All three faces are proper, since legal lists with smaller indicated
count exist.

## 2. Sorting prices

Assign real prices to the letters. It suffices to prove that for every
nonconstant price vector on the reduced letters some legal list has
strictly higher price than $v$. This is the separating hyperplane
criterion in the trace hyperplane.

For fixed prices the diagram reading has greatest price when the
letters are processed in decreasing price order. Adjacent interchanges
of two letters of one parity use monotonicity of row lengths or column
heights. Interchanging unlike letters changes only the assignment of
the northwest box of the remaining diagram. The higher price should
receive it.

We may therefore work with a price-sorted reading, trimming any new
zero coordinates and stripping any new initial full odd columns as
above. Any strict gain for this reading lifts to the original alphabet.
If the remaining active prices all equal $p$, the sorted score is
attained by every legal list on those letters, after restoration of the
full columns. Existence of a legal list will also follow from the
constructions below. Every discarded zero has price at most $p$,
and each full column has price at least $p$. In the original reduced
reading every letter has positive count and each of those full columns
has count strictly below $b$. Hence equality of the original and
sorted scores in this case forces every original price to equal $p$.

From now on the reading is sorted and trimmed. Reuse $q,t,s$ after
stripping. Whenever an odd letter comes first, $q=\lambda_1$, so
$\sigma'_j\le a-1$ for all $j$. If an even and an odd letter both
have maximum price then the maximum possible score is attained by
repeating $x^s$ for even $q$ or $x^{s-1}y$ for odd $q$.
Consequently equality requires every active price to be maximal.
The same is true with an even letter alone at the maximum when $q$
is even.

Let $f$ be the number of the first $g$ even letters that precede
the $s$-th odd letter. If there are fewer than $s$ odd letters,
the hook condition supplies at least $g$ even letters and we put
$f=g$. We treat the three possibilities separately.

## 3. All fresh rows early, $f=g$

Write $X=x_1\cdots x_g$, let $H_j=y_1\cdots y_j$, and let $h_i<s$
be the number of odd letters preceding $x_i$. Ignore these first
$g$ even letters when reading $\sigma$. The hook condition for
$\sigma$ holds on the remaining alphabet. The source in (1) supplies
a legal list $O_1,\ldots,O_a$ of degree $t$ there, of exactly the
weight read from $\sigma$.

Start with
$$
 XO_1,\ldots,XO_a,\qquad
 P_i=x_i^{s-h_i}H_{h_i}\quad(1\le i\le g).                        \tag{2}
$$
This has weight $v$. Each fresh $x_i$ gets $a+s-h_i=q-h_i$
copies. The extra copies of each odd letter count the fresh rows
following it. The list is legal unless $g=1$, $h_1=t$,
$b$ odd and an $O_j$ equals $H_t$. The repetitions among the
first $a$ slots obey exactly the source rule.

### The first even letter is most expensive

Only odd $q$ with all odd letters strictly cheaper need consideration.
Then $h_1=0$, and $t>0$ since $t=0$ would force the even
rectangle parameter $b=q$. The exceptional collision in (2) is
absent. Any old letter in any $O_j$ can be changed to $x_1$.
The result has one extra fresh occurrence and cannot be one of the
$P_i$ when $g\ge2$. For $g=1$ a collision requires $t=1$,
in which case odd $q$ forces $\sigma=(1^a)$ by (1), an excluded
rectangle. Also for $g\ge2$, replacing any $x_i$ with $i>1$
by $x_1$ in an old slot is legal. For $g=2$ the retained old
degree is positive, whereas $P_1=x_1^s$. Thus at a maximum all
old and fresh letters have the highest price. Any other active letter
occurs in a $P_i$ before its fresh letter, so must have that same
price.

### The first odd letter is strictly more expensive than $x_1$

Now $q=\lambda_1$. Some old slot lacks $y_1$ since
$\sigma'_1<a$. In a legal list (2) we can improve the score by
changing a fresh letter to $y_1$ in such a slot. For $g=1$
there is no fresh letter left in the changed slot. For $g\ge3$
at least two different fresh letters remain. Neither case can cause
a collision.

For $g=2$ the change can be blocked for both choices only if
$h_1=h_2=t+1$, the chosen old slot is $H_{t+1}/y_1$, and
$q+t+1=b+2t+1\equiv b+1\pmod 2$ is odd. Thus $b$ is even. In this case
$\sigma_1\ge t+2$. Otherwise $\lambda_a\ge b-1$, and removal
of $(b-1)^a$ from $\lambda$ in the slot description leaves a
degree-$a$ shape whose multilinear weight must contain the sign of
$S_a$. This forces the column $(1^a)$ and hence the excluded
rectangle. Since $\sigma_1\ge t+2$, some old slot uses a letter
$z$ outside $H_{t+1}$. It follows both fresh letters. Changing it
to $x_1$ is legal, so at a maximum it has the price of $x_1$.
Change $P_1$ to $zH_{t+1}$ at no cost. We can now change
$x_2$ to $y_1$ in the blocked old slot, gaining strictly.

### The collision in (2)

Here $g=1$, $h_1=t$, $b$ odd, and $H_t$ occurs once in
the source. Write $x=x_1$ and $H=H_t$. We are in the case
$y_1$ strictly more expensive than $x$, so $t\ge1$.
Every other source slot contains a letter outside $H$, called a
lower letter. For any such slot $O$ and lower letter $z$ in it,
replace the extra copy of $xH$ and the slot $xO$ by
$$
                         zH,\qquad x^2 O/z.
$$
This is legal and preserves weight. In particular legal lists exist
also when prices happen to tie.

Suppose first $a\ge3$. Reserve a nonfull source slot $A$
missing $y_1$ and use another nonfull slot for the repair. We can
change $xA$ to $y_1 A$ unless it collides with $zH$ and
repetition is forbidden. This requires $A=zH/y_1$ with $z$
even, since an odd $z$ makes $q+t+1=b+2t+1\equiv b+1\pmod 2$ even. If a different
lower letter occurs anywhere choose it for the repair. Such a letter
automatically occurs outside the reserved slot.

For $a=2$, the nonfull slot $O$ contains none of the letters
of $H$, since $\sigma'_j\le1$. For $t\ge2$ changing one
$x$ in $x^2O/z$ to $y_1$ is legal since $O/z$ retains a
lower letter. For $t=1$ formula (1) gives the second exception.

It remains to consider a single lower letter $z$, even. Write
$p$ for the price of $x$, $p_z$ for that of $z$ and
$w_j$ for the prices in $H$. Put
$d_j=a-\sigma'_j\ge1$ and $D=\sum_{j=1}^t d_j$.
The $a-1$ nonfull slots each lack at least one letter of $H$,
so $D\ge a-1$. The target uses $D$ copies of $z$.
The legal list consisting of $xH,zH$ and $a-1$ copies of
$x^2H/y_t$ gains
$$
 \sum_{j=1}^t d_j(w_j-p) -(a-1)(w_t-p)+(D-1)(p-p_z).
$$
This is strictly positive when $D>a-1$, using $w_1>p$.

If $D=a-1$, then $\sigma_1=t+a-1$ and $\sigma_2\le t$
by the reading with a single even letter after $H$. Hence
$\lambda=((b^{a-1})+\nu,2)$ with $|\nu|=a-1$.
For $E=\mathbb C^a$, the highest-weight summand
$\mathbf S_\lambda E\otimes\det^{-b}$ occurs in
$\mathbf S_\nu E\otimes\operatorname{Sym}^{a-1} E^*$.
Positivity of $S$ requires the sign of $S_a$ in its zero weight.
In the latter tensor product this weight is a sum over matched
contents $\alpha$ of size $a-1$. Two absent letters give a
transposition acting trivially on that content space. Thus the only
possible orbit has content $(1^{a-1},0)$. The stabilizer of the
missing letter acts by the Specht module of $\nu$ on the first
factor and trivially on the second. Sign requires $\nu=(1^{a-1})$,
which gives the second exception. This finishes the early case.

## 4. Some fresh rows early, $0<f<g$

Let $K\ge s$ be the number of odd letters before the next even
letter $z=x_{f+1}$. If there is no next even letter put $K=q$,
as required by the hook condition. The same convention applies when
$K=q$ and the next letter is inactive. Put
$$
 G=g-f,\quad B=b-f=a+G,\quad D=K-t,\quad
 N=\min(D,B),\quad E=B-N.
$$
In particular $g\le D\le b$, $N>G$ and $0\le D-N\le f$.
Write $H=y_1\cdots y_t$, $Y_j=y_{t+j}$ for $1\le j\le D$,
and $X=x_1\cdots x_f$. A set of letters in a product denotes the
product of those letters.

Keep the $f$ special slots
$P_i=x_i^{s-h_i}H_{h_i}$ of (2). On the cyclic list
$Y_1,\ldots,Y_N$ take all $N$ consecutive sets $C$ of size
$G$. Mark any $G$ of them including the prefix
$C_0=\{Y_1,\ldots,Y_G\}$. Use the slots
$$
 \begin{cases}
 HCX & C\text{ unmarked},\\
 HC\,Y_{N+1}\cdots Y_D z^{f-D+N} & C\text{ marked}.
 \end{cases}                                                       \tag{3}
$$
Finally take $E$ copies of
$HX Y_1^\epsilon z^{G-\epsilon}$, where
$\epsilon=b\bmod 2$. If $K=q$, then $D=b$, $E=0$
and no $z$ is used.

All slots have degree $s$. The cyclic slots are distinct.
No marked slot contains a fresh letter, and an unmarked slot could
equal a special slot only for $f=1$ and $C=C_0$, which was
marked. The extra $E$ slots permit repetition since
$q+t+\epsilon=b+2t+\epsilon$ is even.

Each $x_i$ occurs $a+s-h_i=q-h_i$ times. If $u_j$ early
even letters precede $y_j$, for $j\le K$ the target asks for
$g-u_j+\sigma'_j$ copies of $y_j$. The construction supplies
$$
          g-u_j+a\,\mathbf1_{j\le t}
             + E\epsilon\,\mathbf1_{j=t+1}.
$$
Indeed all $B$ nonspecial slots contain $H$, each $Y_j$
occurs $G$ times in the cyclic slots and $f-u_j$ specials
contain $y_j$. The cumulative excess through each odd index
$r\le K$ is nonnegative, by $0\le\sigma'_j\le a$ and
$\sum\sigma'_j=at$. Any remaining degree is placed at $z$,
the highest price after this prefix. Summation by parts therefore
gives score at least the score of the target. If $q=\lambda_1$
the cumulative excess through $r\le t$ is at least $r$, so
equality implies that the first $t+1$ odd prices coincide.

We check two small modifications of (3). The markings can be chosen
separately for each modification, since their price before modification
is independent of the marking. Slots permitting repeated use never
obstruct a change.

* Change $x_1$ to $Y_1$ in the unmarked interval
  $C=\{Y_{N-G+1},\ldots,Y_N\}$, choosing marks that omit it.
  The new cyclic count is $G+1$ on the first $N$ letters.
  If $f=2$, the only possible special-slot collision would require
  $C\cup\{Y_1\}$ to be a prefix. Here $N\ge G+2$, so it
  is not a prefix. For $f=1$ no fresh letter remains and for
  $f\ge3$ at least two different fresh letters remain.
* Change $Y_g=y_s$ to $x_1$. If $g>N$, then $f>a$
  and $Y_g$ occurs in a marked slot among its extra odd letters.
  After the change there remains either a $z$ or an extra odd
  letter beyond $N$ together with only $G<N$ of the first
  $N$. This prevents a special-slot collision, and the fresh
  letters distinguish the changed slot from the cyclic slots.
  If $g\le N$ and $G\ge2$, mark also an interval containing
  $Y_g$ and make the change there. Only $G-1$ of the first
  $N$ letters remain and either $z$ or an extra odd letter
  occurs, again ruling out collision. If $g\le N$ and $G=1$,
  use the unmarked singleton $\{Y_g\}$. The only possible
  special collision is $f=1$ and $h_1=t$. In that subcase
  mark $\{Y_g\}$ instead of $C_0$, which is safe since
  $h_1=t$. Make the change in the marked singleton.

At a maximum these two changes imply
$\operatorname{price}(Y_1)\le\operatorname{price}(x_1)
 \le\operatorname{price}(y_s)$.
Since $t+1\le s$, the prices are equal. For $q=\lambda_1$
the cumulative excess observation gives the same price for $y_1$.
Otherwise $x_1$ precedes $y_1$ and the same conclusion follows
from the order. An even and an odd letter now have maximum price,
which finishes this case by Section 2.

## 5. At least $s$ initial odd columns, $f=0$

Now $q=\lambda_1$. Let $K\ge s$ be the number of initial
odd letters, with $K=q$ if no active even letter follows. Their
target counts are $b-d_j$ with
$$
 d_j=a-\sigma'_j\ge1,\qquad
 \sum_{j\le r}d_j=a(r-t)+\sum_{j>r}\sigma'_j.                     \tag{4}
$$

### An even letter follows, $K<q$

Write $x$ for this letter and $p$ for its price. For even $a$
one may repeat the product of the first $s$ odd letters, reaching
the unconstrained maximum. For an explicit comparison, each initial
odd count is at most $b-1$ and the letter $x$ has positive count.
At each price drop among the first $K$ letters or between them
and $x$, the cumulative count of the repeated product is strictly
larger than that of the target. If there is no such drop the first
odd and even letters have the same maximum price.

Let $a$ be odd. We will choose slots using only the initial odds
and $x$. The number of omitted occurrences of the first $r$
odds will be strictly less than $\sum_{j\le r}d_j$ for every
$1\le r\le K$. This gives the same price conclusion by summation
by parts. Write
$$
 L=K-s,\qquad N=K-t=g+L,\qquad m=q-K=a-L>0.
$$
Call the first $t$ odds the head and the next $N$ the tail.

When $L=0$ take one slot containing every initial odd. In each
of the other $b-1$ slots omit one tail letter and insert $x$.
Such slots permit repetition since $q+s-1$ is even.
For $g\ge2$, distribute the omissions with at most $a$ per
tail letter and at most $a-1$ for the first tail letter. This is
possible because $ag\ge b$. The strict inequalities follow from
(4). For $g=1$ the single tail letter has $a$ omissions.
Here $b$ is even, so the sign argument of Section 3 gives
$\sigma_1\ge t+2$ outside the excluded rectangle. In particular
$\sum_{j>s}\sigma'_j>0$ and (4) suffices.

When $L>0$, first take $N$ odd-only slots omitting the cyclic
intervals of length $L$ on the tail. They are distinct since
$0<L<N$. For the other $m$ slots omit a fixed $L+1$
tail letters and insert $x$. If $g\ge2$, choose the omitted
set to avoid the first tail letter. Each tail letter is omitted
at most $L+m=a$ times and the first strictly fewer, giving the
required strict inequalities.

For $g=1$, the $m$ slots omit the entire tail. Here $t\ge2$
since $t=0$ gives the rectangle and $t=1$ gives odd $q$,
hence $\sigma=(1^a)$ and the same rectangle. Replace one of
these slots by an odd-only slot that omits the last head letter
and all tail letters except the first two. This slot is new. The
number of omissions through $r=t$ rises from zero to one, below
$\sum_{j\le t}d_j\ge t$. Through $r=t+1$ it stays at
$a$, strictly below (4) since $\sigma_1\ge t+2$. For all
longer prefixes it drops by one from $a(r-t)$. This proves
the claim in every case with $K<q$.

### Purely odd letters, $K=q$

Complement every slot in the $q$ letters and reverse the order.
We now select $b$ subsets of size $a$, distinct when $a$
is odd, with the comparison vector $d=\lambda'$ of sum $ab$
and entries between one and $a$. Negate and reverse the prices
accordingly. Normalize a nonconstant price vector to
$u_1=1\ge\cdots\ge u_q=0$. For even $a$ the first $a$
letters repeated $b$ times dominate strictly at every proper
prefix, as $0<d_i<b$.

Suppose $a$ is odd and put $A=a\sum_{i\le b}u_i$.
Then $A\ge u\cdot d$, with a gap at least $u_b$ if $q>b$,
since $d_q\ge1$. For $g\ge2$, take the $b-1$ distinct
cyclic intervals of length $a$ on the first $b-1$ letters,
then one subset containing $1,b$ and $a-2$ other letters
from the first $b$. The score is at least $A+1-u_b$,
strictly above the comparison value also when $q=b$.

For $g=1$ the excluded rectangle gives $q=b$, so we have
$q>b$. As $b$ is even, the same sign argument gives
$\lambda_a\le b-2$. Hence at least two of the first $b$
entries of $d$ are deficient relative to $a$. By monotonicity
these include positions $b-1,b$. Matched against the excess
beyond $b$, the deficiency at $b-1$ can be paired with one
unit at $q$, giving $A-u\cdot d\ge u_{b-1}$.
All $b$ subsets of size $a=b-1$ on the first $b$ letters
attain $A$. When $u_{b-1}=0$, improve by replacing $b-1,b$
in the subset omitting $1$ by $1,q$. The subset is new and
the gain is one. This proves strictness and completes the theorem.

## 6. Consequence and scope

For an exterior power, maximizing a letter price forces every slot
monomial above the cutoff and leaves only the tied monomials free.
The same principle with repetition bounds applies in the mixed
alphabet. No propagation of a violation to a larger ordinary Foulkes
pair can put the new target on such a proper face. Indeed a violation
requires positive source and lies outside both explicit exceptions.
The assertion is independent of how $a,b,g$ change and of the
choice of complement. In particular it covers the purely odd alphabet
of the original target by taking $q=\lambda_1$ and the
purely odd reading, followed by slot complementation. See the [separate argument](Original.md)
for all original alphabets, including purely even alphabets.

The argument concerns linear prices on the alphabet. It leaves open
exact stability at interior weights, joint filtrations with cancellation,
and comparisons of multiplicity spaces that use information beyond
the weight polytope. In particular it proves no implication from
an asymptotic inequality to the unrestricted conjecture.
