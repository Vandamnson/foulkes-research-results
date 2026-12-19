# Choosing two distinct profiles for each input

The construction here is combinatorial. It separates different inputs even if they have many occurrences of the same size. We use it in the [ordinary multiplicity comparison](Comparison.md).

Let $a\ge12$, $b>a$, $b<d\le2b-a-8$, and put

$$
 e=d-b-1,\quad R_0=b+1-a-e\ge10,\quad D=d-a,\quad
 s=\lfloor 2a/3\rfloor .
$$

An input is a multiset of $L$ sizes in $[2,a]$ with total excess $e$ over one per size. Write $m$ for the number of sizes equal to $a$. Then

$$
 E=e-L=\sum_{\text{input }j}(j-2),\qquad R=b+1-L-a=R_0+E .
$$

Assume

$$
 J=\lfloor D/s\rfloor,\qquad
 Q=\max\{q\ge0:q(q+1)/2\le D\},\qquad
 A=\lfloor(s-1)/2\rfloor-1-Q \ \ge\ 4J.                              \tag{1}
$$

**Lemma.** For every input we can make the following construction twice so that all the output multisets are distinct, including between different inputs.

* Keep all sizes smaller than $a$. Replace each original $a$ by a pair of distinct sizes summing to $a$.
* Add a new $a$. Put $k=\lceil 3R/(4a)\rceil$ and partition $R$ deterministically into $k$ sums as equal as possible, taking the smaller sums first. For each sum add a pair of sizes with that sum.
* All paired sizes are in $[2,a-1]$. They avoid all kept sizes and cannot repeat between pairs. Within one of the last $k$ pairs equality is allowed only in the small case below.

Each output has degree $d$. In particular the new $a$ and the last $k$ pairs have total size $r=b+1-L$. The output has $1+L+m+2k$ slots.

## 1. Small case $R\le 2a/3$

We have $k=1$ and $m=0$, since $E=R-R_0<a-2$. Choose an unordered pair $u,R-u$ with $2\le u\le\lfloor R/2\rfloor$. If $z$ distinct sizes occur among the originals, they cost at least $z(z-1)/2$ of $E$, and exclude at most $z$ pairs. At least two choices remain. Indeed if $z\ge\lfloor R/2\rfloor-2$, then $z(z-1)/2>R-10$ for $R\ge10$. For $n=\lfloor R/2\rfloor\ge5$ this follows from $(n-2)(n-3)/2>2n-9$.

In any output remove its new $a$ and compute the sum of the remaining sizes minus two per remaining slot. Here it is $2R-R_0-4$. Thus $R$ is determined, and the added pair is unique. Two different pairs with this sum would have disjoint sizes and require at least $2(R-4)$, greater than this total.

These outputs cannot occur from the large case. An alternative construction with $k=1,m=0$ would give the same $R$. For $k=1,m\ge1$ in the alternative construction the sum after removing $a$ is
$E-2m+R-4\ge(a-4)+(a-2+R_0)-4$, greater than the small-case upper bound $4a/3-R_0-4$. For $k\ge2$ it is $E-2m+R-4k$. Since $E\ge m(a-2)$ and $R>(k-1)4a/3$, this exceeds $4a/3-8$, again too large.

## 2. Large case $R>2a/3$

Process the $h=m+k$ pairs in order, first those replacing original sizes $a$ and then those for the prescribed sums. All pair sums $S$ lie between $s$ and $\lceil4a/3\rceil$. For $k\ge2$ the average $R/k$ exceeds $(1-1/k)4a/3$ and is at most $4a/3$, and for $k=1$ the bounds follow directly.

For a prescribed sum there are at least $\lfloor(s-1)/2\rfloor-1$ unordered distinct pairs in $[2,a-1]$. Indeed the smaller entry ranges from $\max(2,S-a+1)$ through $\lfloor(S-1)/2\rfloor$. The count is smallest at an endpoint of the allowed range, and $2a-\lceil4a/3\rceil=s$. At any step at most $Q$ sizes are already occupied by kept entries and earlier pairs, since their total size is at most $D$. Each occupied size forbids at most one choice. Thus there are at least $A$ choices per step, even when the previous choices are specified.

Give each input mass one and at each step choose uniformly from the available pairs. We bound the total mass arriving at any fixed output of length $n$. If $h$ is specified then

$$
                            n=1+L+k+h .
$$

There are at most two possible $L$ because $L+\lceil 3(b+1-L-a)/(4a)\rceil$ is nondecreasing and increases strictly over any two consecutive steps. For $h=1$ there is at most one since $k=1$ and $m=0$. Once $L$ is given, $k,m,R$ and the ordered sums are fixed.

In reversing one step with sum $S$, the distinct unordered pairs of this sum present in the remaining multiset use disjoint sizes. There are at most $\lfloor D/S\rfloor\le J$ of them. Reversing the ordered choices reconstructs the input by restoring $m$ copies of $a$. Thus for fixed $h,L$ there are at most $J^h$ contributing paths, each of mass at most $A^{-h}$. The total arriving mass is bounded by

$$
               \frac14+2\sum_{h\ge2}4^{-h}=\frac5{12}<\frac12 .
$$

Every subset of the inputs therefore has at least twice as many neighboring outputs. Duplicating each input and applying Hall's theorem gives the two choices required. The small outputs were separated in Section 1. This proves the lemma.

## 3. Reading the condition

At fixed $a$ the test (1) gets weaker as $d$ decreases. If $a\to\infty$ and $b=o(a^2)$ then uniformly for $b<d\le2b-a-8$ we have $Q=O(\sqrt b)=o(a)$ and $J=O(b/a)=o(a)$, while $A=a/3-o(a)$. Hence (1) holds eventually. The small-case argument is what permits a constant subtraction from $2b-a$ even when $e$ is large.
