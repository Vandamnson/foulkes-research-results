# Exact maximum at two extra boxes, even inner degree

Companion to [first-row branching](Proof.md). Work in characteristic
zero and take $n\ge4$ and even $c\ge2$.
For $\lambda\vdash nc$ of length at most $n$ impose
$$
           \lambda_1=c+3,\qquad \lambda_2=c+2.
$$
Set $q=c+2$, pad $\lambda$ with zeros, and define
$\theta=(q-\lambda_n,\ldots,q-\lambda_2)$.
These are exactly the partitions of $2n+1$ with length at most
$n-2$ and width at most $q$, since complementing again recovers
the unique $\lambda$.

**Theorem.** With an empty maximum defined to be zero,
$$
 \max_\lambda [s_\lambda]h_n[h_c]
       =\min\left(\left\lfloor
           \frac{\sqrt{8n+1}-1}{2}\right\rfloor,\frac c2\right)-1 .
                                                                    \tag{1}
$$
We also compute the coefficient of each individual $\lambda$.

## 1. Two horizontal strips

We have $k=2$, $e=1$ in (4) of the main note. Therefore
$$
          [s_\lambda]h_n[h_c]
     =[s_\theta]\left(h_{n-1}[h_2] h_3-h_n[h_2] h_1\right).         \tag{2}
$$
Recall that $h_v[h_2]$ contains once each partition of $2v$ with
all parts even and no others. One proof uses the symmetric matrix
of degree-one generators of $\operatorname{Sym}(\operatorname{Sym}^2 V)$.
On the open set of nonzero leading principal minors, triangular
elimination by unitriangular congruence diagonalizes the matrix.
Thus a highest vector is determined by restriction to diagonal
matrices, where each weight is even and each weight space has
dimension at most one. Products of leading principal minors realize
every dominant even weight, since a minor of size $t$ has weight
$(2^t)$. This proves the identity by taking homogeneous parts.

Pieri now gives the following rule.

* With at least five odd parts the coefficient is zero.
* With three odd parts the coefficient is one if all three are
  distinct, and zero otherwise. The only candidate removes the
  last box in each of the three odd rows. The result is a partition,
  and the removed boxes are horizontal precisely in the stated case.
* With one odd part $v$, decrease it by one to obtain an even
  diagram $E$. Write $l$ for the number of distinct positive
  parts in $E$. The answer is
  $$
                        l-1-\mathbf1_{\{v+1\in E\}} .             \tag{3}
  $$

Indeed the negative term of (2) counts $E$ once. To obtain a
three-strip leaving all parts even one must also remove two boxes
from one row of $E$. Each distinct positive size in $E$ gives
one option at its last row of that size. The pair intersects the
column of the first box removed exactly for size $v+1$, proving (3).

## 2. Maximum

Put $m=\lfloor(\sqrt{8n+1}-1)/2\rfloor$ and
$h=\min(m,c/2)$. In (3), halving $E$ gives a partition of $n$
with $l$ distinct sizes, so $l\le m$. Also $l\le q/2$. If $l=q/2$,
every allowed even size occurs, including $v+1$. Thus (3) is at
most $h-1$. The other cases also satisfy this bound, since three
distinct positive odd sizes require $q\ge6$ and $m\ge2$.

When $h\ge3$ take
$$
 E=(2h,2h-2,\ldots,4,2^{\,1+n-h(h+1)/2}).
$$
Increase its first part by one to form $\theta$. Its length
$n-h(h-1)/2$ is at most $n-2$, and its width $2h+1$ is at most
$q$. The indicator in (3) is zero, attaining $h-1$.
When $h=2$ and $n\ge5$, use $E=(4,4,2^{n-4})$ and increase
the first part by one. For $h=2$ and $n=4$ take
$\theta=(6,3)$, with $E=(6,2)$. These choices again attain the
bound. The case $h=1$ already follows by nonnegativity.
