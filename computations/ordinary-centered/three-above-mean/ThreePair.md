# A further range for the comparison of consecutive twists

Use the notation and equations of [the binary comparison](../mean-two/GeneralPair.md).

**Proposition.** The same inequality (1) holds under the hypotheses
$$
       R=m+3,\qquad m\ge48,\qquad 2\le r<M\le R-2 .
$$
Here $s=R+r-2$, $B=s-M+1\ge r+1$, $K=r(B-1)-R$ and $D=x+y$
is odd with $1\le x<y$. We verify the changes to the cited proof.
The key is to express $n=M-i$ in terms of the current $h,k$
before using either of the criteria for paired twists.

## 1. Gaussian shifts and long lengths

At $r=2$ one has $K\le B$, so both terms are genuine.
At $r\ge3$ all required shifts in (3) and §§2–4 of the binary
comparison are available by
[the symmetric shift theorem](../folded-products/Proof.md#1-claims).
Indeed the first Gaussian index is at least $m+1$, the second is
at least $D+2$ whenever shifts are needed, and the sum is at
least $s+D-1\ge54$. As there use the telescope for $Z_i$ or
simply multiply by it if $i>x$.

Thus for $K\ge r-1$ use (3) there. Otherwise pair $h$ with $h-1$
for $h=r-1,r-3,\ldots$ through $h\ge2$, keeping the top term
available at $h=r-1$. Any unpaired twist one works separately.
At $1\le i<h$ put $d=h-i$, $n=M-i$, $S=n+B-1$. Then
$$
 k=R+r-hB\ge (r-h)B-r+2\ge3,\qquad
 n=(h-1)B+k-i-1,\qquad k+B=M-(h-2)B+1<S .
$$
For the last inequality use $B\ge h+2$.

When $k\ge B+2d-2$ the long-length argument applies, since
the two translated strings overlap by
$$
                e-t=(h-2)B+k+i-2h+2-\epsilon
                         \ \ge (h-1)B-i-\epsilon>0 .
$$
At $r=3$ the remaining case $h=2$, $i=d=1$, $K=1$
has $n=2B-3$. Use the $U_2$ in $E_2^n$ in the endpoint
argument of the same proof.

Hence take $r\ge4$, $k<B+2d-2$. We have $h\ge3$
since $h=2$ requires $r\ge5$ and would give $k\ge3B-r+2>B$.

## 2. One step

For $k\ge d$, put $m_*=k+B+i-1$.
Use [criterion (12)](../all-occupied/Proof.md#5-a-comparison-using-one-step).
If $h\ge4$ take $u=1,2$ as prescribed by parity. Then
$$
 \begin{aligned}
 q_0-m_*&=(h-3)B-2i-h+5-u\ge (h-3)B-3h+5,\\
 S-1-2m_*&=(h-2)B-k-3i-1\ge (h-3)B-3h+3 .
 \end{aligned}
$$
Both are at least one for $h\ge5$ by $B\ge h+2$.
At $h=4$ we have $R=4B+k-r\le5B-2$ so $B\ge11$, also
sufficient. Thus $q=m_*$ or $m_*+1$ works. The bounds
$k\le S$, $e\ge2$ and $L>0$ are immediate from $n$ and $q_0>0$.

At $h=3$, $r=4$ since $r\ge6$ would force $k\ge3B-r+2$.
Then $B-2\le k\le B+1$ and $R\le4B-3$, so $B\ge14$.
Take $u=4,5$ at $i=1$ or $u=3,4$ at $i=2$ by parity.
We have $q_0\ge2B-7$, $S-1-m_*\ge2B-6$ and $m_*\le2B+1$.
Thus $q=2B-8$ or $2B-7$ works since $u/d\ge2$.
All other conditions follow at once from $k\ge B-2$ and
$n=2B+k-i-1$.

## 3. Two steps

If $k<d$, we must have $h=r-1$ since otherwise $k\ge3B-r+2>d$.
Now $h\ge5$ and $K=B-k\ge i+3$. Take $u=4,5$ by parity as in
[criterion (14)](../all-occupied/Proof.md#6-a-comparison-using-two-steps).
Then $i+u-1\le K$ and
$$
             q_2=(h-3)B+k-4h+3i+6-u\ge h^2-5h+1 .
$$
Thus $u q_2\ge h(h-1)\ge d(d+1)$ for $h\ge7$.
At $h=6$ we have $R\le6B-3$ so $B\ge9$, giving $q_2\ge10$.
At $h=5$ similarly $R\le5B-3$ gives $B\ge11$ and $q_2\ge9$.
These suffice.

The formulas of §4 of the binary comparison now give
$1\le q_2\le S-4$, $q_2<q_1\le S-1$ and $1\le e\le S-1$.
The lengths $A,J$ are at most $S$ and their sum exceeds $S$,
so both are positive. Finally $K\le r-2<S$ and
$S-1-m_*=(h-1)B-2i-2\ge0$.
This verifies the last criterion and proves the proposition. $\square$
