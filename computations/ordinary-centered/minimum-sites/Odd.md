# The sharp first-gap remainder at odd width

Research draft developed with OpenAI Codex, in characteristic zero. In the notation of
[Proof.md](Proof.md) take $q=\lambda_2$ odd,
$c=q-2\ge1$, $\lambda_1=q+1$, and $\ell(\lambda)\le n$.
The coefficient is in $h_n[h_c]$. The gap of one makes the
branching remainder equal to the whole coefficient. Set
$$
 \theta=(q-\lambda_n,\ldots,q-\lambda_2).
$$
Equivalently, $|\theta|=2n+1$, $\ell(\theta)\le n-2$ and
$\theta_1\le q$. Each such $\theta$ gives a legal $\lambda$ by
reversing this construction. By the alternating version of
[Decomposition.md, (8)](Decomposition.md) and
[Proof.md, §2](Proof.md) the coefficient is
$$
 R(\theta)=[s_\theta]\left(e_{n-1}[h_2]h_3-e_n[h_2]h_1\right).
                                                                  \tag{1}
$$
Indeed the outer site character is sign. The column-shifted
correction of length $n+1$ cannot enter. At $q=3$, $c=1$,
the same expression follows by the complemented kernel, or
the original multiplicity is zero directly.

## 1. Maximum

**Theorem.** For $n\ge5$ and odd $q\ge5$, set $T=\binom q2$.
The sharp maximum over the indicated shapes is
$$
 \boxed{
 \max R=
 \begin{cases}
 0,& n>T+1,\\
 1,& T-1\le n\le T+1,\\
 \displaystyle\min\left\{\lfloor\sqrt n\rfloor-1, \left\lfloor\frac{\sqrt{1+4(T-n)}-1}{2}\right\rfloor\right\},
                                           &n\le T-2 .
 \end{cases}}                                                     \tag{2}
$$
For $n=4$ the maximum is zero at $q=5$ and one at odd $q\ge7$.
At $n=3$ or $q=3$ it is zero whenever the indicated shapes exist.
In particular, at sufficiently large odd width the answer is
$\lfloor\sqrt n\rfloor-1$ for every $n\ge4$.

## 2. Horizontal strips above strict doubles

For a strict partition $\beta$ write $D\beta$ for the partition
of Frobenius arms $\beta_i$ and legs $\beta_i-1$. We use
$$
                         e_m[h_2]=\sum_{\beta\text{ strict},\ |\beta|=m}
                                           s_{D\beta}.            \tag{3}
$$
Here is a determinant proof. In $N$ variables divide the determinant
with columns $x_i^{N-j}+(-1)^{j-1}x_i^{N+j}$, $1\le j\le N$,
by the determinant with columns $x_i^{N-j}$. The quotient equals
$\prod_{i\le j}(1+x_i x_j)$. Indeed when $x_i^2=-1$ its numerator
has a zero row, and replacing a variable $x$ by $-1/x$ rescales its
row by $(-1)^{N-1}x^{-2N}$. This gives all factors, using alternation
for the Vandermonde. Total degree and the constant term fix the
remaining scalar. On expanding the columns, choosing the high powers
at a subset of indices replaces the exponents $N-j$ by $N+j$ at
those indices. Reordering contributes the same signs as the selected
columns, since each chosen exponent exceeds every preceding one.
The selected indices in decreasing order are the arms, and the
deleted exponents give legs one smaller. This follows from the
alternant list $\rho_i+N-i$, whose missing exponents below $N$ are
$N-1-(\rho'_j-j)$ for diagonal indices $j$. Homogeneous extraction
gives (3).

For a partition $\theta$ write $(a_1,\ldots,a_d\mid b_1,\ldots,b_d)$
for its Frobenius coordinates and set $a_{d+1}=-1$. Define
$$
 F_\theta(z)=\sum_{2m\le|\theta|}
   [s_\theta]\big(e_m[h_2]h_{|\theta|-2m}\big)z^{|\theta|-2m}.
$$
It vanishes unless $a_i\ge b_i\ge a_{i+1}$ for every $i$.
Subject to these inequalities,
$$
 \boxed{F_\theta(z)=z^s(1+z^2)^h,\quad
 h=\#\{i:a_i>b_i>a_{i+1}\},\quad
 s=\sum_i\begin{cases}1,&a_i=b_i,\\a_i-b_i-1,&a_i>b_i.\end{cases}}  \tag{4}
$$
The empty partition gives $1$.

To see this, remove a horizontal strip leaving a strict double.
The diagonal size drops by at most one since two missing diagonal
cells would force two missing boxes in a common column. Permit a
last zero in $\beta$ if the diagonal drops. In columns $1,\ldots,d$
the strict double has height $i+\beta_i-1$, also for this terminal
zero. The column constraint gives
$\beta_i\in\{b_i,b_i+1\}$. For $i<d$, row interlacing gives
$a_{i+1}+1\le\beta_i\le a_i$. In the last position it gives
$0\le\beta_d\le a_d$. These conditions are also sufficient.
They force strict decrease before a possible terminal zero. The row
inequalities give containment and the strip condition to the right
of column $d$, while the column checks give the remaining conditions.
Thus the choices are independent. Their contributions to
$|\theta|-2|\beta|$ are $a_i+b_i+1-2\beta_i$. Taking the larger
allowed part gives the stated baseline $s$, and each free choice of
the smaller part adds two. This proves (4).

At $|\theta|=2n+1$ the desired difference is $[z^3-z^1]F_\theta$,
meaning the coefficient of $z^3$ minus that of $z$. It is $h-1$ at
$s=1$, one at $s=3$, and zero otherwise. When $s=1$, taking the
largest allowed parts gives a strict partition of $n$. Every free
position is a part that can be decreased by one while keeping a
strict partition, deleting a terminal zero if necessary. Hence
$h$ is bounded by the number of maximal blocks of consecutive parts
in this strict partition.

## 3. Packing consecutive blocks

Let $T_M=M(M+1)/2$. A strict partition of $n$ with parts at most
$M$ and at least $h\ge1$ blocks exists precisely when
$$
                    h^2\le n\le T_M-h(h-1).                     \tag{5}
$$
In particular $M\ge2h-1$ is forced. To prove the criterion,
fix the number of parts $r$, and list them increasingly as
$x_i=i+y_i$. Then $0\le y_1\le\cdots\le y_r\le M-r$ and the
number of distinct $y_i$ is the number of blocks. For
$h\le r\le M-h+1$ choose $h$ distinct values and then $r-h$
arbitrary values, allowing repetition. The sums of the $h$ distinct
values form the full integer interval from $T_{h-1}$ to
$h(M-r)-T_{h-1}$. Indeed subtracting $0,1,\ldots,h-1$ from these
values in order leaves an arbitrary weakly increasing list in
$[0,M-r-h+1]$, whose possible sums have no gap. The same is true
for the additional values. Thus $n$ ranges over
$$
             [T_r+T_{h-1},\ r(M+1)-T_r-T_{h-1}].
$$
Consecutive intervals overlap or touch because
$r(M-r-1)\ge h(h-1)$ on $h\le r\le M-h$ by concavity.
The two end values give (5).

In the last range of (2), write
$$
 H=\min\left(\lfloor\sqrt n\rfloor,
     \left\lfloor(1+\sqrt{1+4(T-n)})/2\right\rfloor\right).
$$
Here $H\ge2$. Equation (5) with $M=q-1$ and the result after (4)
give the upper bound $H-1$. For $n\ge6$ we may also require the
largest part to be at most $n-2$. Indeed
$T_{n-2}-n\ge H(H-1)$ holds at $n=6$, and for $n\ge7$ its left
side is at least $n$. Take a strict partition $\beta$ satisfying
both bounds and having $H$ blocks.

We add one cell to $D\beta$ so that every block end remains free
in (4). If $\beta_1<q-1$, add to row one. Otherwise $\beta_1=q-1$
is even. Here are the alternatives.

1. If the last part is at least two, add a new diagonal cell.
   It has arms and legs zero and the previous last leg is positive.
2. If a gap between consecutive parts is at least three, add to the
   row of the smaller of those two parts. The preceding leg remains
   strictly larger than the increased arm.
3. If a block has at least two parts, increase the leg at the first
   part of that block by one. This is a valid addition since there
   is a gap of at least two before the block, unless it is the first.
   The altered index was already forced, and stays forced. If the
   operation increases the number of rows, that number is still
   at most $n-2$. Indeed $\beta_1=n-2$ would force the only other
   part to be two, covered in the first alternative.

These operations are read directly in the Frobenius coordinates
$(\beta_i\mid\beta_i-1)$. If none applies the parts are the odd
staircase ending in one, contradicting the parity of $\beta_1$.
This proves attainability. At $n=5$ use $\theta=(5,3,3)$.

For $n>T+1$ there is no strict predecessor of size $n-1$ in
width $q$. At $n=T-1,T,T+1$, (5) excludes two blocks in any
predecessor of size $n$, so (4) gives an upper bound of one.
Set $M=q-1\ge4$. The following shapes attain it, respectively:
$$
 ((M+1)^{M-2},M,M,1),\qquad ((M+1)^{M-1},M,2),\qquad
 ((M+1)^M,3).
$$
Substitution in (4) gives $s=3$ for each, and their lengths are
at most $n-2$. At $n=4$ the only possible predecessor of size
three in two rows is $(3,3)$ from the strict partition $(2,1)$.
The three new boxes in at most two rows force $(6,3)$. At $n=3$
a strict double of size four cannot fit in one row. The remaining
case $q=3$ follows from $h_n[h_1]=h_n$. This completes the proof.

The standard-library [odd.py](odd.py) compares (4) at the first two
odd powers with direct horizontal-strip enumeration, and checks the
sharp maxima in (2). The [recorded output](odd.txt) includes 54,570
strip calculations and 454 feasible pairs through $n=29$.
