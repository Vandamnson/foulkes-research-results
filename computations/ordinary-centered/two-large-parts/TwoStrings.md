# Two contracting factors in the binary comparison

Use the [binary notation](../three-above-mean/MarkedString.md) with $s\ge50$,
$1\le x<y$, $D=x+y$ odd. Let $5\le a<b<h\le s-9$ or
$5\le a<h\le s-9$ in the second case below. Write
$$
 \Gamma(t)=[t+a][t+b]\quad\text{or}\quad
 \Gamma(t)=\frac{[t+a][t+a+1]}{[2]}=G(2,t+a-1).
$$
Then
$$
 G(s+x,y)G(s-2,x+h)\Gamma(x)
          \succeq G(s+y,x)G(s-2,y+h)\Gamma(y).                              \tag{1}
$$
Here $a,b$ are bracket offsets, independent of any plethysm
parameters. The second formula covers both symmetric and exterior
squares since $\bigwedge^2 U_n=G(2,n-1)$.

## 1. Separating the exterior indices

Use the [common-root identity](../common-roots/Binary.md#1-the-calculation-with-free-coefficients)
with parameters $(s-2,x+h,x+2,y)$ and their swap in $x,y$.
The difference in (1) is the sum for $0\le i\le h-2$ of
$$
        F\, G(i,h-2-i)
           \left(\Gamma(x) E_{x+2+i}^{D+2}
                         -\Gamma(y)E_{x-i}^{D+2}\right),                    \tag{2}
$$
where $F=G(s-2-i,D+h)$. We may assume $i\le x$. Both
indices of $F$ exceed or equal nine except possibly the second,
which is at least eight. Their sum
$H=s+D+h-2-i\ge s+D$ is at least 53.

By the [symmetric shift theorem](../folded-products/Proof.md#1-claims),
$F$ times any symmetric Laurent polynomial with nonnegative
coefficients supported through radius $H$ is genuine.
Also $FE_j^n$ is increasing in character order for
$0\le j\le n/2$ at $n=D,D+2$, since $D+2<D+h$.
We will use the elementary reflection
$$
          [j+t] E_j^n=[t]E_j^{n-1}+[n+t]E_{j-1}^{n-1},                      \tag{3}
$$
a Gaussian factorial identity. Set $T_l=E_{x+l}^D-E_{x-l}^D$,
so $FT_l$ is genuine for all $l\ge0$.

First take distinct offsets $a<b$. When $i\le b-2$ use (3)
on the larger bracket at $j=x+2+i$ and $j=y+2+i$, with
$t=b-i-2$. The difference in parentheses in (2) becomes
$$
 [t]C_{i+1}+[D+2+t]C_i,\qquad
 C_l=[x+a]E_{x+1+l}^{D+1}-[y+a]E_{x-l}^{D+1}.
$$
When $l\le a-1$ a second reflection expresses $C_l$
as $[a-l-1]T_{l+1}+[D+a-l]T_l$.
For $a\le l\le x$ apply the symplectic argument of
[the single-factor comparison §2](../three-above-mean/MarkedString.md#2-each-index-separately)
with its parameter $d=a$. The resulting formula (3) there
requires just shifts through $x+1$ on $F$. When $l>x$ there
is no subtraction. This proves the sign in the stated range.

For $\Gamma(t)=G(2,t+a-1)$ and $i\le a-2$ apply (3)
twice, setting $u=a-i-2$, $N=D+2$. The same difference is
$$
 \frac{[u][u+1]}{[2]}T_{i+2}
     +[u+1][N+u]T_{i+1}
     +\frac{[N+u][N+u+1]}{[2]}T_i .
$$
The middle coefficient uses $[u]+[u+2]=[2][u+1]$.
All three coefficients are genuine, as required.

## 2. A gap of at least three

Write $N=D+2$, $j=x-i$. Suppose $y\ge x+3$.
The two exterior indices on the left, allowing reflection,
are $x+i+2$ and $y-i$. Both are at least $j+3$ in the
remaining cases. In particular, for $j_0=j$ or $j+1$
we may lower the first exterior power to $E_{j_0+2}^N$
and raise the second to $E_{j_0}^N$, by the monotonicity
after multiplication by $F$. Use the exact equality
$$
 [j_0+1][j_0+2] E_{j_0+2}^N
              =[N-j_0][N-j_0-1] E_{j_0}^N .                               \tag{4}
$$

For distinct offsets we now have $i\ge b-1$. Take $j_0=j$.
We use consecutive exterior steps here. Put $S_x=z^{x+1}+z^{-x-1}$.
Then
$$
 \begin{aligned}
 [x+a]E_{j+2}^N-[y+a+1]E_{j+1}^N
         &=[i-a]E_{j+2}^{N+1}+[a-1]S_x E_{j+2}^N,\\
 [x+b]E_{j+1}^N-[y+b+1]E_j^N
         &=[i-b+1]E_{j+1}^{N+1}+[b-1]S_x E_{j+1}^N.
 \end{aligned}
$$
Both follow from the bracket identity in (5) below with
$(l,I)=(j+2,i-a)$ and $(j+1,i-b+1)$, respectively.
The right sides are genuine after multiplication by $F$.
Use the first inequality and then the second, noting
$[y+a+1][y+b+1]-[y+a][y+b]=[2y+a+b+1]$.

For $\Gamma(t)=G(2,t+a-1)$ we have $i\ge a-1$.
Choose $j_0=j$ or $j+1$ so that
$$
              x+a-1-j_0,\qquad N-j_0-2-(y+a-1)
$$
are even. Both are nonnegative since $i-a+1\ge0$.
Now $G(2,n)\succeq G(2,n-2)$ by the decomposition of a
symmetric square. Hence after dividing (4) by $[2]$ we get
the desired comparison.

## 3. Adjacent indices

Suppose $y=x+1$, so $N=2x+3$.
Set $l=j+1=x-i+1$.
The difference in (2) uses $E_l^N$ and $E_{l-1}^N$.
The key identity for $i\ge a-1$ is
$$
 [x+a]E_l^N-[x+a+2]E_{l-1}^N
           =[i-a+1]E_l^{N+1}+[a-1](z^{x+1}+z^{-x-1})E_l^N.                \tag{5}
$$
Indeed put $w=N-l+1=x+i+3$, $I=i-a+1$. Then
$w-I=x+a+2$ and
$[l+I][w]-[w-I][l]=[I][N+1]$.
Use $[l]E_l^N=[w]E_{l-1}^N$ and
$[x+a]-[l+I]=[a-1](z^{x+1}+z^{-x-1})$.

For distinct offsets $a<b$ multiply (5) by $[x+b]$ and add
$[b-a-1]E_{l-1}^N$, using
$$
     [x+b][x+a+2]-[x+a+1][x+b+1]=[b-a-1].
$$
The result is precisely the required difference and is genuine
with $F$.

For the second case put $B=x+a+1$.
Use (5) with the same $a$ and multiply by $[B]/[2]$.
Thus there are two expressions to check after multiplying by $F$,
$$
 \frac{[B][I]}{[2]}E_l^{N+1},\qquad
 \frac{[B][a-1]}{[2]}(z^{x+1}+z^{-x-1}) E_l^N,\qquad I=i-a+1 .
$$
For every positive even $n$ the ratio $[n]/[2]$ is a symmetric
Laurent polynomial with nonnegative coefficients of radius $n-2$.

For the second expression, if $a-1$ or $B$ is even, divide the
even bracket and use the shifts through at most
$2x+a\le H$. Otherwise both $a$ and $x$ are even. Use
$$
            [B](z^{x+1}+z^{-x-1})=[2x+a+2]+[a].
$$
Both resulting brackets are even and the same shift bound applies.

For the first expression $I=0$ is trivial. If either bracket is even, divide it
and use the shift estimate. Otherwise $l$ is odd as both $B,I$
are odd. Choose $p=l$ or $l+2$ so that $B-p$ is divisible by
four. This gives $p\le B$. Now
$$
  \frac{[B]E_l^{N+1}}{[2]}
   =\frac{[B]-[p]}{[2]} E_l^{N+1}
      +\frac{[p-l]}{[2]}E_l^N
      +\frac{[N+1+p-l]}{[2]}E_{l-1}^N
$$
by (3). The first coefficient is nonnegative on weights by
$[B]-[p]=(z^{(B+p)/2}+z^{-(B+p)/2})[(B-p)/2]$.
The other two divide even brackets. All required shifts are
through at most $\max(B,N+1)\le H$, finishing the proof.
$\square$

The [supplementary check](two_strings.py) verifies (1) and (2)
by independent Gaussian expansion on a sample including the
odd division in §3. Reproduce the [output](two_strings.txt) with
`python3 -B two_strings.py | diff -u two_strings.txt -`.
