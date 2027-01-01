# Consecutive twists with growing excess

Use the notation of [the binary comparison](../mean-two/GeneralPair.md).
In this calculation write $\alpha$ for the excess called $d$
in the [main proof](Arbitrary.md), and use $d=h-i$ when pairing.
We prove the same inequality (1) of the binary comparison for
$$
 \alpha\ge2,\qquad R=m+\alpha,\qquad m\ge48,\qquad
                  2\le r<M\le R-2\alpha .
$$
Keep $s=m+1+r$, $B=s-M+1$, $K=r(B-1)-R$ and odd $D=x+y$
with $1\le x<y$. In particular
$$
                         B\ge r+2+\alpha .
$$

## 1. The longer lengths

At $r=2$ we have $K\le B$, so use the separate signs.
For $r\ge3$ all required Gaussian shifts in (3) and §§2–4
of the binary comparison are available by the
[symmetric shift theorem](../folded-products/Proof.md#1-claims).
In fact the first index is at least $m+1$, the second at least
$D+2$ when needed, and their sum at least $s+D-1\ge54$.
Use the same telescope of the exterior differences for $Z_i$
or multiply by it directly for $i>x$.

For $K\ge r-1$ the cancellation in (3) now suffices.
Otherwise use the pairs $h,h-1$ for $h=r-1,r-3,\ldots$
through $h\ge2$, keeping the top contribution at $h=r-1$.
An unpaired first twist works separately.
For $1\le i<h$ use the variables of that argument,
$d=h-i$, $n=M-i$, $S=n+B-1$ and
$$
 k=R+r-hB\ge(r-h)B-r+2\ge\alpha+4 .
$$

Then
$$
 n=(h-1)B+k-i+2-\alpha,\qquad
 k+B=M-(h-2)B+\alpha-2<S ,
$$
the last inequality by $i\le h-1$ and $B\ge r+2+\alpha$.
When $k\ge B+2d-2$ the long-length argument applies, since
the translated strings overlap by
$$
 e-t=(h-2)B+k+i-2h+5-\alpha-\epsilon
            \ge (h-1)B-i+3-\alpha-\epsilon>0 .
$$
Here $e,t,\epsilon$ are as in §3 of that comparison.
At $r=3$ the only remaining case has $h=2$, $i=d=1$,
$K=1$, $k=B-1$, and $n=2B-\alpha$. The endpoint argument
there applies since $n\ge3$, using $U_0$ or $U_2$ in $E_2^n$
by parity.

## 2. The shorter lengths

We have $r\ge4$, $k<B+2d-2$ and necessarily $h\ge3$,
since $h=2$ would require $r\ge5$ and $k\ge3B-r+2>B$.
Put $m_*=k+B+i-1$ as before.

When $k\ge d$, use [criterion (12)](../all-occupied/Proof.md#5-a-comparison-using-one-step).
For $h\ge4$ choose $u=1,2$ by the stated parity. Thus
$$
 \begin{aligned}
 q_0-m_*&=(h-3)B-2i-h+8-\alpha-u
                 \ge(h-3)B-3h+8-\alpha,\\
 S-1-2m_*&=(h-2)B-k-3i+2-\alpha
                 \ge(h-3)B-3h+6-\alpha .
 \end{aligned}
$$

Both are at least one since $B\ge h+3+\alpha$.
Use $q=m_*$ or $m_*+1$. The other conditions $k\le S$,
$e\ge2$ and $L>0$ follow from the formulas above.

At $h=3$ we must have $r=4$ since $r\ge6$ would force
$k\ge3B-r+2$. Thus $B-2\le k\le B+1$.
Use $u=4,5$ at $i=1$ or $u=3,4$ at $i=2$, by parity.
Since $B\ge6+\alpha$ we have $k\ge d+u-1$, $e\ge u$,
$L>0$, and
$$
 q_0\ge2B-4-\alpha,\qquad S-1-m_*\ge2B-3-\alpha,\qquad m_*\le2B+1 .
$$
Therefore one of $q=2B-5-\alpha,2B-4-\alpha$ suffices,
since $u/d\ge2$.

Finally let $k<d$. Then $h=r-1$ by the same bound if $h\le r-3$.
Now $h\ge\alpha+6$ and $K=B-k\ge i+4$.
Use [criterion (14)](../all-occupied/Proof.md#6-a-comparison-using-two-steps)
with $u=2,3$ by parity. Thus $i+u-1\le K$ and
$$
 q_2=(h-3)B+k-4h+3i+9-\alpha-u
       \ge h^2-4h+1+(h-4)\alpha .
$$
We used $B\ge h+3+\alpha$. Consequently
$u q_2\ge h(h-1)\ge d(d+1)$.

The same formulas as in §4 of the binary comparison give
$1\le e\le S-1$, $q_2\le S-4$ and $q_2<q_1\le S-1$.
Both lengths $A,J$ are at most $S$ and positive since their
sum exceeds $S$. Finally $K\le r-2<S$ and
$S-1-m_*=(h-1)B-2i+1-\alpha\ge0$.
This proves the last criterion and finishes the comparison. $\square$
