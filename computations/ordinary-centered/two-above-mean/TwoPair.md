# Two more boxes in the binary relation comparison

The proposition of [the binary comparison](../mean-two/GeneralPair.md#1-the-binary-comparison)
also holds when
$$
               R=m+2,\qquad m\ge24,\qquad 2\le r<M\le R,
$$
with all other parameters unchanged. Use the notation and equations
of that proof. Here $s=R+r-1$, $B=s-M+1\ge r$,
$K=r(B-1)-R$, $\delta=-2$ and $D=x+y$ is odd, with $1\le x<y$.
The [finite tests](two_pair.py) use the same Gaussian and Pascal
routines as [the one-box supplement](../one-above-mean/PlusPair.md).
Run them from this directory with the ordinary project root as an
optional argument. The [recorded output](two_pair.txt) is exact.

## 1. The long Gaussian factors

The [shift theorem](../folded-products/Proof.md#1-claims) allows all
symmetric shifts through the sum of the two Gaussian indices when
the first index is at least 25 and the second is at least seven,
with the usual requirement that the second exceeds $D$ when an
exterior difference is present. Indeed none of its
[147 exceptions](../folded-products/finite.txt) meet these two
bounds. As in the binary comparison, $Z_i$ for $i\le x$ telescopes
into successive exterior differences, and for $i>x$ we can simply
multiply by the genuine $Z_i$.

At $r=2$ we have $K\le B$, so the two terms are separately genuine.
At $r\ge3$ and $K\ge r-1$ apply the cancellation (3) there.
The first index $s-i-j$ is at least $m+1\ge25$ and the second is
$D+r$, so $D\ge5$ gives the product sign. For $D=3$ use the
factor $[M]$ at $i=1$ with $Z_1=U_2-U_0$, while $Z_2=1$.

Now $r\ge3$, $K\le r-2$, so $R\ge r(B-2)+2$.
At $D=3$ and $s+D<54$ the script checks (1) of the binary comparison
directly by oriented weight subtraction for all such parameters.
Indeed $r,B,R<54$ here, giving 566 checks.

In the remaining cases follow the pairing in §§2–4 there.
For the paired $1\le i<h\le r-1$ the first Gaussian indices
are at least $S-2=s-i-2\ge m+1$. The second indices are at least
$D+2$, since $V$ needs shifts only for $h\ge3$.
Hence all shifts follow for $D\ge5$ by the preceding observation
and at $D=3$ by the sum of indices being at least $s+D-1\ge53$.
The same applies to isolated positive terms at $i=h$ and at the
top twist.

## 2. Bounds for the pairs

For the pair $h,h-1$ we have
$$
 k=R+r-hB\ge B-r+2\ge2,\quad
 k+B=M-(h-2)B<S,\quad
 n=M-i\ge(r-1)B-r-i+2.
$$
The large-length proof at $k\ge B+2d-2$ applies since the shifted copies
overlap by $e-t\ge(r-2)B-3r+7+i-\epsilon>0$.
The $r=3$, $K=1$ endpoint has $h=2,\ i=d=1,\ k=B-1,\ n=2B-2$,
so it uses the $U_0$ in $E_2^n$. This finishes $r=3$.

At $r\ge4$ and $k<B+2d-2$ we necessarily have $h\ge3$, since
$h=2$ would require $r\ge5$ and give $k\ge3B-r+2$.
We still have $m_*\le2B+2r-i-6$.

If $k\ge d$ choose $u=1,2$ as prescribed by parity in the one-step
criterion. We have
$$
 q_0-m_*\ge(r-4)B-4r+14-u,\qquad
 S-1-2m_*\ge(r-4)B-5r+i+12.
$$
For $r\ge11$ or $r\ge5,\ B\ge17$, both are at least one.
Thus $q=m_*$ or $m_*+1$ works. The other conditions, in particular
$k\le S$, $L>0$ and $e\ge2$, follow immediately from the displayed
bounds on $k,n$. At $r=4,\ B\ge17$ take $u=4,5$ for $i=1$
or $u=3,4$ for $i=2$ by parity. Then
$k\ge B-2$, $n\ge3B-2-i$ and both $q_0,S-1-m_*$ are at
least $2B-6$. Thus one of $q=2B-7,2B-6$ works since $c\ge2$ and
$m_*\le2B+1$.

If $k<d$ then $h=r-1$ and $r\ge5$. Choose $u=2,3$ by parity
in the two-step criterion, possible since $K=B-k\ge i+2$.
We have
$$
       q_2=n-4d+7-u-2B\ge(r-3)B-5r+3i+13-u.
$$
Thus $q_2\ge r^2-8r+13$ at $r\ge11$ and $q_2\ge12r-38$ at
$5\le r\le10,\ B\ge17$. In each range
$u q_2\ge(r-2)(r-1)\ge d(d+1)$. The other two-step inequalities
follow from the same bounds as in the binary comparison.

## 3. The finite certificates

For $4\le r\le10$, $r\le B\le16$, the script runs the
[certificate routine](../all-occupied/ranges.py) at all paired $h,i$
and $(r-h)B-r+2\le k<B+2d-2$, retaining $R=hB+k-r\ge26$.
Six tuples remain after the one-step and two-step tests. At each,
$h=r-1$, so the top term at this index is available.
Use the [fixed-parameter Pascal test](../all-occupied/Proof.md#8-the-160-fixed-parameters)
at $N=S+P_0$ for the following thresholds.
$$
\begin{array}{c|c|c}
      (r,B,h,i,d,k,n,S)&P_0&\text{shorter products tested}\\\hline
      (6,6,5,1,4,2,25,30)&10&0\\
      (6,6,5,1,4,3,26,31)&11&2\\
      (6,7,5,1,4,3,30,36)&8&0\\
      (7,7,6,1,5,2,36,42)&9&0\\
      (7,7,6,1,5,3,37,43)&10&0\\
      (7,7,6,1,5,4,38,44)&14&5
\end{array}
$$
This covers all $P\ge P_0$ by the available shifts.
At each tuple $s=S+i\le45$ so $D=3$ was checked in §1.
The script uses [the same direct multiplication](../all-occupied/exceptions.py)
on the pair and its top term at each $5\le D<P_0-h$ odd
and each $1\le x<D/2$, with $y=D-x$. All pass, completing
the comparison. $\square$
