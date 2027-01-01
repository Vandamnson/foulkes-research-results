# A binary inequality with one contracting factor

Work in complex binary special linear characters. Write
$$
 U_i=\operatorname{Sym}^i\mathbb C^2,\quad [j]=U_{j-1},\quad
 G(n,p)=\operatorname{Sym}^p U_n,\quad
 E_j^D=\bigwedge^j U_{D-1}=G(j,D-j).
$$
Use zero at negative indices in $U,G,E$, and $[-j]=-[j]$.
Write $\succeq$ for comparison of all multiplicities.

Take $s\ge50$, $1\le x<y$ with $D=x+y$ odd. Set
$$
 D_h=G(s+x,y)G(s,x+h)-G(s+y,x)G(s,y+h).
$$

**Proposition.** For $1\le v<h\le s-5$, and also for $v=2$ with $h=s-4,s-3$,
$$
                        [s+v]D_{h-1}\succeq[v]D_h .                       \tag{1}
$$

This includes the comparison for a second syzygy of scalars when
$v=1$. For $v=2$ the larger factor $[s+2]$ is the kernel of contraction
$U_s\otimes U_1\to U_{s-1}$.

## 1. Moving one Gaussian index

Gaussian factorial cancellation gives
$$
 [s+v]G(s,r-1)-[v]G(s,r)=[r-v]G(s-1,r),
$$
since $[s+v][r]-[v][s+r]=[s][r-v]$. Apply the
[common-root expansion (3)](../common-roots/Binary.md#1-the-calculation-with-free-coefficients)
with parameters $(s-1,x+h,x+1,y)$ and $(s-1,y+h,y+1,x)$.
Thus (1) is the sum over $0\le i\le h-1$ of
$$
        G(s-1-i,D+h)\,G(i,h-1-i)\,C_i ,
$$
where $N=D+1$, $d=h-v\ge1$, and
$$
         C_i=[x+d]E_{x+1+i}^N-[y+d]E_{x-i}^N.
$$
If $i>x$ this is already genuine.

Put $F=G(s-1-i,D+h)$. Except possibly when $i\ge d$ in the
extra range, its indices are at least five and their
sum is at least $s+D\ge53$, so the
[symmetric shift theorem](../folded-products/Proof.md#1-claims)
applies with $Z=1$ in decreasing index order.

## 2. Each index separately

Write $T_i=E_{x+i}^D-E_{x-i}^D$. At $i\le d-1$ use the reflection
$$
      [j+t] E_j^N=[t] E_j^{N-1}+[N+t] E_{j-1}^{N-1},
$$
verified by factorials. Taking $j=x+1+i$ and $j=y+1+i$ with
$t=d-i-1$ gives
$$
                C_i=[d-i-1]T_{i+1}+[D+d-i]T_i .                          \tag{2}
$$
For a nonzero summand in (2) with exterior index $l\ge2$ we have
$D+h\ge D+l+2$ whenever $l\le x$.
Thus $FT_l$ is genuine by
[the Gaussian sign estimate (7)](../two-above-mean/Omega.md#2-signs-at-the-earlier-indices).
At $l>x$ there is no subtraction.
At $l=1$ the first index $s-1-i$ is at least $48$ and the second
is at least $D+2$.
Here $T_1$ telescopes into consecutive exterior differences from
$x-1$ through $\min(x+1,y-1)$, so $FT_1$ is genuine by the same
symmetric shift theorem, now with $Z$ the consecutive differences
in the displayed order. Also $T_0=0$.

For $d\le i\le x$ put $j=x-i+1$ and $w=N-j+1=y+i+1$.
Then $E_{x+1+i}^N=E_{j+2i}^N\succeq E_j^N$ by the invariant
symplectic bivector in even dimension $N$, since
$j+(j+2i)=2x+2\le N$. Thus it suffices to prove the sign after
multiplication by $F$ for
$$
          [j+i+d-1]E_j^N-[w-i+d-1]E_{j-1}^N.
$$

Use $[j]E_j^N=[w]E_{j-1}^N$ and
$[j+I][w]-[w-I][j]=[I][N+1]$ with $I=i-d+1$.
Our expression becomes exactly
$$
             [I] E_j^{N+1}
                 +[d-1](z^{x+1}+z^{-x-1}) E_j^N .                          \tag{3}
$$
The shift theorem with $Z=1$ applied to $F$ suffices whenever
$s-1-i\ge5$, since $x+1\le s+D$. This proves (1) in the main
range.

## 3. Two smaller indices

Assume $v=2$, $h=s-3$ or $s-4$ and $n=s-1-i$ equals three or four.
Put $P=D+h$, $H=x+1$. Then
$$
             d=h-2\ge44,\qquad P\ge2H+h-1 .
$$
For (3) we claim that the multiplicities in $[d-1]G(n,P)$
are nondecreasing in steps of two through index $2H$.
This suffices by the [symmetric shift test](../folded-products/Proof.md#2-the-shift-test).

Write $\mu_k$ for the multiplicity at $U_k$ in $G(n,P)$.
By Clebsch–Gordan the multiplicity at $U_t$ in the product sums
$\mu_k$ from $|t-d+2|$ to $t+d-2$ in steps of two.
When $t+2\le2H$ this sum cannot decrease on replacing $t$ by
$t+2$ unless $t\ge d-2$. In that case we need
$\mu_{k+2(d-1)}\ge\mu_k$ with $k=t-d+2$, and both indices are at
most $2H+d-2\le P-3$.

For $0\le k\le P-3$ on the supported parity put $L=(nP-k)/2$.
Let $P_j(t)$ count partitions of $t$ into parts from $1$ through
$j$, and $F_j(t)$ those using $2$ through $j$. Then
$$
                       \mu_k=F_n(L)-P_{n-1}(L-P-1).
$$
Indeed in the Gaussian numerator only single terms enter, and their
geometric sum cancels the last denominator after weight subtraction.

For $n=3$ use $|F_3(t)-t/6|\le1$ and $P_2(t)=\lfloor t/2\rfloor+1$.
Thus $|\mu_k-k/6|\le2$, enough since $2(d-1)\ge86$.
For $n=4$ use
$$
 P_3(t)=\left\lfloor\frac{(t+3)^2+3}{12}\right\rfloor,\qquad
 F_4(t)=P_3\big((t-3(t\bmod 2))/2\big).
$$
The first follows by checking residues modulo six using
$P_3(t)-P_3(t-3)=P_2(t)$, the second by fixing the parity of
the number of threes. In particular
$$
           t^2/48-1\ \le F_4(t)\le t^2/48+t/4+1 .
$$

Consequently
$$
 f(k)-2\le\mu_k\le f(k)+P/2+2,\qquad
 f(k)=\frac{(2P-k/2)^2}{48}-\frac{(P+2-k/2)^2}{12}.
$$
Since $f'(k)\ge P/96$ throughout this interval and $86P/96>P/2+4$,
the claim follows for four as well. This completes (1). $\square$

The [supplementary check](marked_string.py) compares these expansions
with direct two-product calculations. It is independent of the proof.
