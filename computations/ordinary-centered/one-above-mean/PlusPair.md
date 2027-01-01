# The extra row in the consecutive-twist comparison

This is a supplement to [GeneralPair](../mean-two/GeneralPair.md). Its proposition remains true in the additional range
$$
             m\ge3,\qquad R=m+1,\qquad 2\le r<M\le R,
$$
with all other parameters unchanged. In particular $B=s-M+1\ge r+1$. We give the changes to that proof. All tests in this supplement are in [plus_pair.py](plus_pair.py) with [exact outputs](plus_pair.txt).

## 1. Cancellation and the product estimates

For $r=2$, $K\le B$, both terms in (1) of GeneralPair are genuine just as before, since $s=m+3\ge6$. For $K\ge r-1$ use (3) there and its product estimate. We may now have $M=n$ with $n=s-i-j\ge m+1$, in the notation of that formula.

When $n\ge5$ use [the calculation in the boundary proof](../boundary-generators/Proof.md#4-signs-of-the-occupied-terms). With $v=M-1$ the required endpoint inequality is still $0<v<nP$ since $v\le n-1$. If $n\le8$ and $D\le257$ we still have $n+P\le 8+257+7<280$. For the forty exceptional Gaussian pairs the attached script checks the extra $v=n-1$ at $2\le r\le v$, $P=2x+1+r$, $x\ge2$, $1\le i\le\min(x,r)$, in both orientations. This gives 211 products. For $r=2$ the previous [supplement](../mean-two/general_pair.py) handled $n\ge6$ and $M<n$. If $n=5,r=2$ then $R\le5$, hence $B\le R+3-M\le R$ and $K\le B$, already settled.

In fact this last argument applies to every $r=2$ here. If $n=4$ remains, then $r=3$, $M=4$. For $i>x$ there is no subtraction. At $i\le x$ and odd gap at least three the [small-index proof](../odd-exterior/Proof.md#2-reduction-to-small-gaussian-indices) works without change, since $P=D+3$ and $P+4\le31(D+1)/20$ at $D\ge259$. The only extra string needed there is at $i=1$, where $[4]$ suffices. At adjacent gap and $x\ge129$, use the same Lemma 3 directly with exterior index $x+1-i\ge127$. At $x=1$ use $[4](U_2-U_0)\succeq0$. The script verifies the remaining 380 products at $2\le x\le128$.

## 2. Pairing the remaining twists

Now $r\ge3$, $K\le r-2$, so
$$
  R\ge r(B-2)+2,\qquad B\ge r+1,\qquad\delta=-1.
$$
The script evaluates the comparison directly for $D\le11$, $s+D<54$. The same bounds on $R$ and $s$ imply $r,B,R<54$ in this test, which covers 5,768 comparisons.

For the rest, use the pairs and symbols of GeneralPair §§2–4. The first Gaussian index is $S=s-i$ for $1\le i<h\le r-1$. At $r\ge4$, $S-2\ge m+1\ge14$. At $r=3$, $m\ge7$, $i=1$ and $S-1\ge9$ suffice since then there is no two-step comparison. Thus all the shifts used in the proof are available under the same total-index test. For an isolated positive term at $i=h$ or at the top twist only the product sign of §1 above is needed.

The new numerical estimates are
$$
 k\ge B-r+2\ge3,\quad k+B=M-(h-2)B-1<S,\quad
 n\ge(r-1)B-r-i+3 .
$$
For large lengths $k\ge B+2d-2$, the shifted copies in §3 of GeneralPair still overlap since $e-t\ge (r-2)B-3r+8+i-\epsilon>0$. The $r=3$, $K=1$ endpoint has $n=2B-1$ odd, where the same proof uses the $U_2$ in $E_2^n$. This settles $r=3$.

Keep $k<B+2d-2$ and $r\ge4$. Again $h\ge3$. We have $m_*\le 2B+2r-i-6$. If $k\ge d$ then with $u=1,2$ as prescribed by parity,
$$
 q_0-m_*\ge (r-4)B-4r+15-u,\qquad
 S-1-2m_*\ge(r-4)B-5r+i+13.
$$
Both are at least one at $r\ge7$ or at $r\ge5,B\ge13$, as required for one step. At $r=4,B\ge13$ take $u=4,5$ for $i=1$ or $u=3,4$ for $i=2$. We have $n\ge3B-i-1$, $q_0\ge2B-5$ and $S-1-m_*\ge2B-5$. Thus $q=2B-6,2B-5$ as prescribed by parity works since $c\ge2$ and $m_*\le2B+1$.

If $k<d$ then $h=r-1$, $r\ge6$. Choose $u=2,3$ of the required parity, possible since $K=B-k\ge i+3$. Then
$$
        q_2\ge(r-3)B-5r+3i+14-u\ge r^2-7r+11.
$$
At $r\ge9$ this implies $u q_2\ge(r-2)(r-1)\ge d(d+1)$. It also suffices at $6\le r\le8$ with $B\ge13$ by the first inequality. The remaining inequalities for two steps follow as in GeneralPair.

Finally the script uses the earlier [certificate routine](../all-occupied/ranges.py) at $4\le r\le8$, $r+1\le B\le12$ for all the paired values of $h,i$ and all $(r-h)B-r+2\le k<B+2d-2$. All but one have one-step or two-step certificates. The remaining tuple
$$
             (r,B,h,i,d,k,n,S)=(6,7,5,1,4,3,31,37)
$$
passes the [fixed-parameter Pascal test](../all-occupied/Proof.md#8-the-160-fixed-parameters) starting at $N=37+8$. Since $P=D+h\ge8$ and the required shifts are available, this proves the last comparison.
