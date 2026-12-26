# Finite steps and checks

Companion to [the hook projection](Proof.md). Sections 1–3 specify the finite steps in the proof. Section 4 gives additional verification. Run the [reproduction commands](README.md) from this directory with assertions enabled.

## 1. Binary words on a tall determinant

Use [the notation of the coalesced lemma](Words.md#1-extracting-one-tall-determinant). Take $b=18,20,\ldots,36$, $N=b/2-1$, $d=(2^{N-2},3,3)$ and $1\le t\le3$. We are in the case $h_i\ge1$ for every $i$, with $|h|=b+t$. We need the consequences of equations (1) and (2) there.

**The scalar projector.** For columns $(x_i,y_i)$ with each exponent sum $W$, write $E$ for the binary transfer from the second letter to the first and $F$ for its adjoint. The projector on the invariant subspace at weight zero is
$$
              \Pi_W=\sum_{j=0}^W\frac{(-1)^j}{j+1} F^{(j)} E^{(j)}
$$
in divided powers. Indeed on the zero weight of binary highest weight $2s$ the product acts by $\binom{s}{j}\binom{s+j}{j}$. The resulting sum is one at $s=0$ and zero otherwise, by the binomial identity obtained by integrating
$\frac1{s!}(d/dz)^s(z^s(1-z)^s)$ from zero to one.

For a word with target first exponents $x'_i$ at the same column degrees, the coefficient of that word in the projection of $(x_i,y_i)$ is
$$
 \sum_j\frac{(-1)^j}{j+1}[z^j]\prod_i
      \left(\sum_{k=0}^{y_i}\binom{y_i}{k}\binom{x_i+k}{x'_i}z^k\right).     \tag{5}
$$
The first binomial selects the raise and the second selects the surviving first letters after lowering. All computations scale by $\operatorname{lcm}(1,\ldots,W+1)$. The diagonal coefficient is nonnegative and vanishes precisely when the projection is zero, by orthogonality.

**The outside lists.** For a set $K$ of $t+2$ positions let $O$ be the list of pairs $(d_i,h_i)$ outside $K$. Its length is $L=N-t-2$. Enumerate each possible count of threes outside from zero through two with $0\le L-\#3\le N-2$. For the second entries use every sum $m=L,\ldots,b-2$ and all positive lists increasing weakly within each first class. These are exactly the possibilities up to order, since at least $t+2$ second letters must remain inside. In [outside.py](outside.py) compute (5) on the diagonal for the outside list with one additional pair
$$
             \left(b-1-e-\sum_O d_i,\ b-1-e-m\right),
                            \quad W=b-1-e,\quad e=0,1.
$$
The projection with $e=1$ is needed in every case. The one with $e=0$ is needed only if some outside position is off the diagonal. The [counts](outside.txt) give 498,818 outside lists, of which 411 need further tests.

**Full tests for those 411 lists.** Allocate the remaining $b+t-m$ second letters positively inside $K$, again ordering within first classes. In [local.py](local.py) use one unknown $g_{K\setminus i}$ for each $i\in K$. Use the row $(\epsilon_i h_i)_i$ and $|K|$ further rows, one for each of the words in [equation (2)](Words.md#1-extracting-one-tall-determinant). Entry $j,i$ of the latter matrix is $\epsilon_i d_i$ times (5) from word $i$ to word $j$. All these are necessary zero equations. Full column rank modulo $1\,000\,003$ therefore proves vanishing of all face coordinates in characteristic zero. The integer elimination in Section 4 also checks every such rank.

Within a class of first entries the orbit size of a list is its class factorial divided by the product of second-entry multiplicity factorials. The scripts restore these orders and the choices of which first entries lie inside. For each $b,t$ the outside sum including all inside assignments is checked against
$$
                 \binom{N}{t+2}\binom{b+t-1}{N-1}.
$$
For each list requiring the full tests the restored inside count is checked against $\binom{b+t-m-1}{t+1}$. Permuting positions preserves the test equations up to permutation and determinant signs. The [rank output](local.txt) gives 57,509 full ranks out of 57,511 matrices. It lists both exceptions and checks the pattern used in [the last step of the coalesced lemma](Words.md#4-the-shorter-full-support-lists).

## 2. Four or more exact rows at small odd height

Suppose $a=13,15,\ldots,23$ and $t\ge4$. We claim that the [four-row proof](../three-groups/Proof.md#3-recovering-the-kernel-character) applies. Put $N'=t+1$. For $N'\ge a/2$ use [the earlier alternating comparison](../split-quadratic/Proof.md#1-a-one-sided-comparison), which only requires odd $a\ge11$ in this range. For $5\le N'<a/2$ take the [adjusted balanced list](../three-groups/Three.md#2-the-first-exponent-list) of size $N'$ and sum $a$. All list requirements hold except possibly $4M\le a$ for the largest first entry $M$. There are just two exceptions, verified in [odd_height.py](odd_height.py). Formula (5) checks all second lists up to order within first classes as follows.

| $a$ | First entries | Lists | Positive projections |
|---:|:---|---:|---:|
|15|$2,3,3,3,4$|885|856|
|19|$3,3,4,4,5$|2,640|2,574|

In both, the positive lists are exactly those with no total exceeding $a$ and with second list unequal to the first. For the [first variation](../three-groups/Proof.md#2-a-projection-in-dimension-five-and-higher), if the second largest entry is $M'$ we have $3M+M'\le a$. At a center $j$ the weight tested is at least $a-d_j+1$. Another center $k$ gives at most $d_j+2d_k-1$ and the variation on the product itself gives at most $2d_j+d_k$ for $k\ne j$. Both are strictly below the tested weight. This replaces the only further use of $4M\le a$. The two groups of edges in [the recovery of the kernel character](../three-groups/Proof.md#3-recovering-the-kernel-character) fit because $(a-1)/2\ge6$. The other steps apply with no change.

## 3. Remaining small even widths

Take $\delta=0,1$ and $t\ge1$. For $4\le b\le10$ even all such $t$ through $b-3$ are included. There is at least one row above $b$ by the positive moved mass. At $b=12$ take $t\le4$, since $t\ge5$ gives $N'=t+1\ge a/2$. At $b=14,16$ take $t\le3$ by Section 2. For each pair $(t,\delta)$ put
$$
      M=b+t-\delta,\qquad \beta=(b-\delta,1^t).
$$
Enumerate all $\alpha\vdash M$ of length at most $\min(\lfloor M/2\rfloor,b-2-t)$, sufficient by [source restriction](Proof.md#3-adding-a-site-before-projection). The shape is $(b+\alpha_i)_i$ followed by $b-2-t-\ell(\alpha)$ copies of $b$, then $t$ copies of $a$ and the last row $\delta$.

The [calculation](small.py) uses the [mixed formula](../mixed-center/Mixed.md#1-rational-cauchy-identity) in the symmetric convention at width $b$. With $(n,q,\gamma)=(b-1,0,\beta)$ or $(b,1,(b,\beta))$ take the coefficient of $s_\alpha(X)s_\gamma(Y)$ in
$$
       \prod_{i,j}(1-X_iY_j)\,
             h_n\left[\sum_{j\ge0}h_j(X)h_{j+q}(Y)\right].
$$
Use the Newton recursion for $h_n$ in the Schur basis. The matching minors for the power sums are as in [the preceding calculation](../linear-output/REVIEW.md#3-ordinary-character-checks). The first factor contributes signs $(-1)^{|\rho|}$ and skewings by $\rho'$ in $X$, $\rho$ in $Y$ by dual Cauchy. The script also checks both ordinary one-alphabet coefficients directly at $b\le8$. The two calculations use the same Schur transition routine.

| $b$ | Maximum $t$ | Labels | Positive $S$ | Ties | $S>T$ |
|---:|---:|---:|---:|---:|---:|
|4|1|2|1|2|0|
|6|3|26|18|3|0|
|8|5|119|93|1|0|
|10|7|422|338|4|0|
|12|4|787|689|1|0|
|14|3|969|810|0|0|
|16|3|1,675|1,401|0|0|

These [4,000 labels](small.txt), the cases in Section 2, and [the previously covered widths and shapes](Proof.md#3-adding-a-site-before-projection) leave exactly the range in which the main argument invokes Theorem 2.

## 4. Further checks

There is a second way to compute (5). Average the substitution
$$
           u\mapsto s u+z v,\qquad v\mapsto-\bar z u+\bar s v,
                    \qquad |s|^2+|z|^2=1
$$
over $\mathrm{SU}(2)$. For the chosen input and output let $k_i$ count first letters going to the second letter at site $i$. Then $k_i+x'_i-x_i$ go the other way. Both totals equal $j=\sum k_i$. The coefficient after averaging is
$$
 \frac1{(W+1)!}\sum_j(-1)^j j!(W-j)!\,[p^j]\prod_i
       \sum_k\binom{x_i}{k}\binom{y_i}{k+x'_i-x_i}p^k .
$$
Indeed $|z|^2$ is uniform on $[0,1]$ for a uniform complex unit vector in dimension two, giving the beta integral. The formula uses only integer arithmetic after multiplication by $(W+1)!$.

The [rotation check](rotations.py) redoes every full matrix using this formula and integer elimination, also checking agreement of the two coefficient formulas. It uses the same enumeration and checks both scalar projections for every outside list passed to the full test and a deterministic sample of the others. The [results](rotations.txt) reproduce both exceptions.

The [variation check](variation.py) uses the same two formulas on the projections of the two words in [the first variation](Projection.md#2-a-first-variation-in-dimension-n_0). It tests widths $18,20,24,38,52$, including every type of adjacent pair of first entries and the residual second lists of sizes zero through $d_j-1$. It checks the positive diagonal of the variation and the strict two-by-two determinant whenever separation is required. The [counts](variation.txt) are 22,550 tests including 21,940 required separations. These checks supplement the argument in all widths.
