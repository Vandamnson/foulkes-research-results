# Sorting scalar exponents into batches

Use the notation of the [main paper](Proof.md) through its reduction to the scalar estimate. In particular
$$
 \kappa=\frac{K}{aE},\qquad Q=\lfloor19a/20\rfloor,\qquad
 L=\max(1,\#\{i\le a-2:\nu_i\le Q\}),
$$
where $\nu$ is padded with zeros. Assume along a sequence
$$
 \begin{gathered}
 a\to\infty,\quad E=o(a),\quad a/4\le K\le aE/2,
 \qquad L^2(1+\log a)=o(E),\\
 D=\begin{cases}
 K+1-\lfloor E/2\rfloor &\kappa<1/500,\\
 K &\kappa\ge1/500 .
 \end{cases}
 \end{gathered}                                                       \tag{1}
$$
Set
$$
 T=\lfloor E/10^5\rfloor,\qquad d=\lceil 3K/(2a)\rceil +20T,\qquad
 t=d-2T,\qquad c=d+6T .
$$
Thus $T\to\infty$, $20T\le d=O(T)$ and $D\le K$. Write $P_j^{\le c}(a)$ for the degree-$j$ scalar polynomials on $a$ labels of degree at most $c$ at each one.

**Proposition.** For every fixed $M>0$ the following holds eventually.
$$
 \sum_{j=0}^{K-2}\langle P_j^{\le c}(a),W_a\rangle_a
 \ \ge\ K^M\langle U_N\otimes P_D(N),W_N\rangle_N,\qquad N=a-1 .
 \tag{2}
$$
The [chain lemma](Stages.md) is part of the proof. The two sides involve different groups of permutations, so the argument keeps track of stabilizers throughout.

## 1. Orbits and the complementary diagram

On the right of (2) a scalar monomial of degree $D$ on $N$ positions
has a marked position. The data of an orbit are its exponent at
the mark and multiplicities $b_i$ for the scalar exponents $i$ of
the other $a-2$ positions. Its contribution is
$\dim W_N^H$ for $H=\prod_i\mathfrak S_{b_i}$. The target orbits
will have $a$ positions, no mark, exponents at most $c$, and
total degree at most $K-2$. For fixed exponent multiplicities their
contribution is $\dim W_a^{H'}$ for the analogous stabilizer $H'$.

Use the complementary diagram
$$
     \omega=(q-\nu_{a-2},\ldots,q-\nu_1),\qquad
     W_N\simeq\operatorname{sgn}^q S_\omega V_N,\quad
     W_a\simeq\operatorname{sgn}^q S_{(q,\omega)}V_a.
$$
This follows by complementing in the $q$-wide rectangles of the two
centered ranks. The representations are self-dual upon restriction
to permutations as these are real representations. With the old
mark and the new position fixed separately, $V_N$ is the direct sum
of the permutation spaces on the $a-2$ unmarked labels, and $V_a$
is that sum plus a trivial line. One can for instance use differences
with the old mark.

Write $h$ for the number of distinct unmarked exponents. They have sum at most $K$ even counting repetitions, so $h\le\sqrt{2K}+1=o(a)$.

## 2. Fewer than $d+2T$ distinct unmarked exponents

Each construction here keeps all old classes distinct, possibly splitting some off as singletons. The old mark and the new label receive two separate fresh exponents. For a choice producing $m$ unmarked classes this gives the following dimension gain.

Use the subgroup $H_0\subseteq H$ acting on the unmarked classes
after peeling. For the comparison $H'=H_0$. Under $H_0$, the
two centered spaces are $Y\oplus\mathbb C^m$ and
$Y\oplus\mathbb C^{m+1}$ with $Y$ the sum of the centered spaces
of the unmarked classes. In the Littlewood--Richardson expansion
a source term $S_\theta Y\otimes S_\eta\mathbb C^m$ in $S_\omega$
has a corresponding target term
$S_\theta Y\otimes S_{(q,\eta)}\mathbb C^{m+1}$ of the same
multiplicity, by equality of the two skew shapes after deletion
of $\eta$ and $(q,\eta)$. Since $\eta\subseteq\omega$, the Weyl
dimension gain is at least
$$
      \prod_{j=1}^m(1+(q-\eta_j)/j)
                    \ \ge\ (1+a/(2m))^{m-L}.                       \tag{3}
$$
In both constructions $m\gtrsim\sqrt T$, so $L=o(m)$ by (1). For $j>L$ we used $q-\eta_j\ge Q$.

For later counting, the logarithm of the number of lists of $r$ distinct, increasing nonnegative integers of sum at most $K$ is at most
$$
               r\log(1+K/r^2)+O(r).
$$
For $r=0$ take this cost to be zero. Otherwise add one to each part, allow permutations, count positive compositions of sum at most $K+r$ and divide by $r!$. This gives $\binom{K+r}r/r!\le(e^2(K+r)/r^2)^r$.

### When $\kappa\ge1/500$

Assign the $h$ classes in order of increasing exponent to $0,\ldots,h-1$,
up to a cyclic rotation minimizing the weighted sum of the assigned
exponents. Averaging over rotations shows this costs at most
$(a-2)(h-1)/2$. Split off $T$ individual labels, leaving each class
nonempty, and give these and the two extra labels fresh exponents
$h,\ldots,h+T+1$. The cap is respected. The added cost $O(T^2)$ is
$o(K)$, since $E=o(a)$ and $K\ge aE/500$. As
$h\le 3K/(2a)+22T+1\le 1.62K/a$ eventually, the cost is at most $K-2$.

Here $m=h+T$. From any output, the rotation, the original marked
exponent and the counts needed to restore the split labels cost
$\exp(O(m+\log K))$ possibilities. The sorted old exponents have
logarithmic cost at most
$$
 h\log(1+K/h^2)+O(h)\le h\log(a/T)+O(T)
$$
by $K=O(aT)$ and $h\log(T/h)=O(T)$ for $h\le C T$. Thus (3) leaves
a surplus in logarithm of at least $(1-o(1))T\log(a/T)$, larger than
any fixed multiple of $\log K$.

### When $\kappa<1/500$

Keep exponents below $c$ unchanged. Let $l$ be their number of distinct
values and $r=h-l$. Set
$$
             s=\min(T,\lfloor\sqrt{T(r+1)}\rfloor).
$$
If $l<s$, split off $s$ labels from these low classes, leaving
each class nonempty, and assign them singly to the smallest unused
exponents. There are enough labels because the number of positions
with exponents at least $c$ is at most $K/c\le2a/3$. The added cost
is at most $s(l+s)\le2T(r+1)$. Otherwise split off none. Let $s'$
be the actual number split off. Place the $r$ higher classes in
increasing order on the first $r$ further unused exponents below $d+4T$.
Reserve two more unused exponents below $d+4T$ for the mark and the
new label. These choices fit because $h<d+2T$. The degree is at most
$$
       D-2Tr+2T(r+1)+2(d+4T)\le K-2 ,
$$
since $d\le322T$ eventually and $\lfloor E/2\rfloor\ge50000T$.
Here $m=h+s'\ge r+s$.

For fixed $l,r,s'$ and output the choices of which positions played
which roles and the restoration counts for the split labels cost
$\exp(O(m))$ by subsets and weak compositions. The marked exponent
costs at most $K+1$ choices. The sorted old higher exponents have
logarithmic cost at most $r\log(1+K/r^2)+O(r)$. For $0<r<T$,
$$
 r\log(1+K/r^2)
    \le r\log(1+K/T^2)+2r\log(T/r)
    \le r\log(a/T)+O(m),
$$
since $m\ge\lfloor\sqrt{T(r+1)}\rfloor$ and $K=O(aT)$. The final
bound also holds for $r\ge T$. As $r<324T$ and $m\ge r+s$,
$r\le (1-c_0)m$ for an absolute $c_0>0$. Since $m=O(T)$,
(3) thus pays all costs with logarithmic surplus at least a constant
times $m\log(a/m)$. This absorbs any polynomial in $K$, including
the choices of $l,r,s'$. Indeed $m\to\infty$, $m=o(a)$ and
$\log K=O(\log a)=o(m\log(a/m))$.

## 3. At least $d+2T$ distinct unmarked exponents

Take $\delta=10^{-3}$. Since $22T\le h\le\sqrt{2K}+1$, we have $4T\le\sqrt K$ eventually.
If there are fewer than $T/2$ distinct occupied exponents below
$T$, peel off $\lfloor T/4\rfloor$ individual labels, leaving
each original class nonempty. Assign the peeled labels singly
to different unused exponents below $T$. This adds at most $T^2/4$
to the cost. The labels may come from **any** of the old classes.
Take them in order of decreasing class size, breaking ties by
increasing exponent. This uses at most
$$
       z=\left\lceil Th/(a-2-h)\right\rceil=o(T)
$$
donor classes, by averaging the number of removable labels per
class. All choices of this kind are made deterministically.

Let $I$ be the occupied indices of the resulting classes, including
the peeled ones. Then
$$
   |I|\le \sqrt{2K}+1+T/4\le2\sqrt K,\qquad
         |I\cap[0,T)|\ge\lfloor T/4\rfloor .
$$
Write $c_i$ for the resulting multiplicities and $Z_i$ for their
permutation spaces. Replace $H$ by the subgroup
$\widetilde H=\prod_{i\in I}\mathfrak S_{c_i}$, which can only
increase the source contribution. Use
$$
    Z=V_N=\bigoplus_{i\in I} Z_i,\qquad
    w_i=c_i(1+\lfloor (i-d)/t\rfloor)\quad(i\ge d).
$$
The other weights are zero. Even after peeling,
$$
        W=\sum_i w_i\le \sum_{i\ge d}c_i i/t\le K/t\le 2a/3,
$$
since the new singleton classes are below $T$. All hypotheses for
the [chain lemma](Stages.md) hold. In particular $\omega$ has at
most $L$ rows longer than $q-Q$.

For each set $F$ of at most $\delta T$ exceptional classes and each
assignment allowed by that lemma, give classes outside $F$ their
assigned positions as exponents, ignoring colors for now.
Each member of $F$ below $d+T$ keeps its exponent. Members of $F$
at $i\ge d+T$ are put in increasing order at the first unused
exponents in $[d,d+T)$. Use $d+T,d+T+1$ for the two extra labels.
No class outside $F$ uses the position of an exceptional class.
Every class at $i\ge d$ has moved weakly down. At least $T$ old
indices satisfy $i\ge d+T$ and all but at most $\delta T$ of them
move down by at least $T$. The resulting degree is at most
$$
        D+T^2/4-(1-\delta)T^2+2(d+T)+1\le K-2
$$
eventually since $d=O(T)$.

For a fixed output keep the following additional information.

1. Record the old marked exponent, the positions of the peeled labels, the sorted original indices of the donor classes and the count to be restored to each.
2. Record the positions of members of $F$ and indicate which moved from $i\ge d+T$. Record the old indices of the latter in increasing order. This determines $F$.
3. Record the assignment from the polynomial list for $F$ in the chain lemma.

The logarithm of the number of records per output is at most
$$
           (\delta+o(1))T\log(a/T)+O(T+\log K).                     \tag{4}
$$
Indeed the subsets of positions and weak compositions cost
$\exp(O(T))$. For any $u=O(T)$, a sorted list of $u$ original
indices costs at most
$u\log(1+K/u^2)+O(u)\le u\log(a/T)+O(T)$ in logarithm by Section 2.
Apply this twice, with at most $z=o(T)$ donors and at most
$\delta T$ moved exceptional classes. The other costs are polynomial.

## 4. The first row carries the colors

Fix an output and a record. The permutation space $Z$ now has a
decomposition into the positions of $F$, then the $J+1$ successive
batches, then the terminal positions. Use $Y,X_1,\ldots,X_{J+1},A$
for their respective sums of permutation spaces. Their permutation
groups will be the products of the full symmetric groups on the
individual output positions, meaning here the sets of labels carrying
one exponent. These products give $H'$. The spaces $X_s$ do not
depend on the input completing the record. In fact all classes using
one exponent in $[T,d)$ belong to the same assigned batch.
The prescribed subgroup $\widetilde H$ refines the groups in these
batches by specifying one old class per color at each exponent. The
groups on $Y,A$ are unchanged. Across the inputs for this record
the color multisets at all batch positions determine the input
uniquely by the decoding property. Positions below $T$ have only
one class and use color zero.

For the source start with a Littlewood--Richardson term
$S_\theta Y\otimes S_{\mu_0}(Z/Y)$ in $S_\omega Z$ using the
displayed direct sum as quotient. In the target
$S_{(q,\omega)}(Z\oplus\mathbf1)$ there is a term of the same
multiplicity with the second factor replaced by
$S_{(q,\mu_0)}((Z/Y)\oplus\mathbf1)$, as in Section 2.
Now expand by successively separating the batches. Put $b=J+1$
within this section only. For any nested chain
$\mu_0\supseteq\mu_1\supseteq\cdots\supseteq\mu_b$
the source contribution after $S_\theta Y$ is
$$
             \bigotimes_{s=1}^b S_{\mu_{s-1}/\mu_s}X_s
                       \ \otimes\ S_{\mu_b} A .                      \tag{5}
$$
All factors are subject to the common sign twist of power $q$ on
permutation groups. Restrict to chains satisfying (3) of the chain
lemma. In particular these conditions apply through $\mu_{b-1}$.

For a given input let $d_s$ be the sum of the colors on individual
labels in batch $s$, and put $D_0=0$, $D_s=\sum_{j\le s} d_j$.
For $s\le J$ the lemma gives $D_s\le1.1 f_s W$. Since
$f_s\le1.1\gamma_{s-1}$, we have
$$
     D_s\le 1.21\gamma_{s-1}(2a/3)
            \le0.9\gamma_{s-1}Q\le q-(\mu_{s-1})_1
$$
eventually. At $s=b$ the total cost is at most $W\le 2a/3$,
and $\gamma_{b-1}=0.9$. Thus
$$
      q-D_b\ge(\mu_{b-1})_1+Q/12\ge(\mu_b)_1+Q/12
$$
since $0.81Q-2a/3\ge Q/12$ eventually.

Follow the target chain $(q-D_s,\mu_s)$ at these same restrictions.
Its skew factor in batch $s$ has a top strip of length $d_s$ in
columns strictly to the right of the entire lower shape
$\mu_{s-1}$. Consequently the factor is
$$
                 S_{\mu_{s-1}/\mu_s} X_s
                                  \ \otimes\ \operatorname{Sym}^{d_s}X_s .
$$
At the end $S_{(q-D_b,\mu_b)}(A\oplus\mathbf1)$ contains, upon
restriction to $A$, the direct sum
$$
              \bigoplus_{j=0}^{\lfloor Q/12\rfloor}
                        S_{\mu_b} A\otimes\operatorname{Sym}^j A .
$$
Indeed one-variable branching gives precisely the horizontal strips
added to $\mu_b$ with resulting first row at most $q-D_b$, so Pieri
gives the inclusion. Distinct source chains and distinct sequences
$(D_s)$ give distinct target chains, since deletion of each first
row recovers the old chain. The same initial multiplicities for
$(\theta,\mu_0)$ are used on both sides.

In the symmetric power for each batch use the orbit of the monomial
whose degree at every label is its color. This orbit has stabilizer
exactly the refinement from the old classes at that position. The
product of these orbits along the chain therefore recovers, by
Frobenius reciprocity, the source invariant dimension on (5) for
$\widetilde H$ including its sign twist and $Y$ factor. Different
inputs with the same chain and color degrees give disjoint products
of monomial orbits. Hence the sum of all these source contributions
is paid simultaneously.

In the final symmetric powers on $A$ the sums of the individual
label variables at distinct terminal positions supply at least
$T/100$ independent invariant linear forms. Thus the final factor
provides an additional multiplicative gain of at least
$$
                \binom{\lfloor Q/12\rfloor+\lceil T/100\rceil}
                      {\lceil T/100\rceil}
                \ \ge\ \exp((T/100)\log(a/T)-O(T)).                   \tag{6}
$$
This dominates the entire record count (4) times any fixed power of
$K$, since $\delta<1/100$ and $\log(a/T)\to\infty$.

## 5. Assembly

For one input the chain lemma bounds its invariant dimension by
the sum over all the admissible $F$ and assignments of its dimensions
on the good chains. The appropriate projections commute with
$\widetilde H$, which acts inside the classes. For each fixed output
and record, Section 4 pays the corresponding sum over all inputs
and all good chains with gain (6). Summing over records costs only
(4). Thus the total source contribution in the many-class case is
smaller than the output sum times any fixed negative power of $K$.
The same was proved in Section 2 in the few-class case. These estimates may use the same outputs in the two cases since both gains beat every fixed polynomial. This proves (2). $\square$
