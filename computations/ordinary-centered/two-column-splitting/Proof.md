# A positive splitting in both degrees for two-column tails

Research draft, 28 December 2026. Work in characteristic zero over the complex numbers. The finite part of the comparison uses exact computation. Independent review is pending.

## 1. Two results

Let $\nu=(2^l,1^{m-l})$ with $m\ge l\ge2$ and $p=m+l$. Write
$$
 K_{n,c}=\sum_{\substack{A+B=nc-p\\A\ge B\ge2}}
           \big\langle s_{(A,B,\nu)},h_n[h_c]\big\rangle U_{A-B},
 \qquad U_j=\operatorname{Sym}^j\mathbb C^2.
$$
Use binary $\mathrm{SL}_2$ characters, with products denoting tensor products. Put $G(j,k)=\operatorname{Sym}^k U_j$ for $j,k\ge0$, zero if either index is negative. Set
$$
 [j]=\frac{z^j-z^{-j}}{z-z^{-1}},\quad
 [n]!=\prod_{j=1}^n[j],\quad
 H=[m-l+1].
$$
Thus $[j]=U_{j-1}$ for $j\ge1$ and $G(j,k)=[j+k]!/([j]![k]!)$ for nonnegative indices. A genuine character has nonnegative irreducible multiplicities.

**Theorem 1.** For $n,c\ge1$,
$$
 K_{n,c}
 =\sum_{s=m+2}^{\min(p,n)}\ \sum_{t=p-s+2}^l
       W_{s,t}\,G(s,c-s+t)\,G(c,n-s)
   +H\,G(n,c-p)\,G(p,n-p-1),                                                 \tag{1}
$$
where the factors independent of both $n$ and $c$ are
$$
              W_{s,t}=G(p-s,t-p+s-2)\,\mathbf S_{(m-t,l-t)} U_t.              \tag{2}
$$
This is an identity of characters. It makes no assertion that the associated modules are free.

**Theorem 2.** Let $b>a$ with $d=b-a\ge3$ odd and $m\le a-2$. Write $L_0=a+b-2m-4$. In the difference of (1) at $(b,a)$ and $(a,b)$, the part from the double sum is genuine if
$$
                       L_0\le257\qquad\text{or}\qquad m\ge L_0^2.             \tag{3}
$$
Without (3), that part has nonnegative multiplicity at every $U_j$ with
$$
                          j\ge\lfloor L_0^2/4\rfloor-1.                      \tag{4}
$$
In each assertion the conclusion holds separately at every pair $s,t$.

**Ordinary comparison.** If also $p\ge a$, it follows that
$$
    [s_\lambda]h_b[h_a]\ \ge\ [s_\lambda]h_a[h_b],\qquad
    \lambda=(A,B,\nu)\vdash ab,
$$
under (3) for all $A\ge B\ge2$, and always under (4) for $j=A-B$. Indeed the last term of (1) then vanishes on the source. At $m>a-2$ the entire source vanishes by Pieri. [Even gaps](../even-gap-transfer/Proof.md) and [gap one](../super-characters/Adjacent.md) have separate proofs. For $p<a$ the last term leaves the difference $H C(a,b,p)$ of [the hook recurrence](../hook-recurrence/Proof.md#1-the-binary-character). Theorem 2 makes no sign assertion on that term.

For instance, taking $b=a+3$ and $a-129\le m\le a-2$, (3) holds for every $a$. There is no bound on the number of twos except the shape constraints and $m+l\ge a$ for the ordinary conclusion.

## 2. A terminating transformation

Use $(v)_j=\prod_{r=0}^{j-1}[v+r]$. For $d+e+f=a+b+c+1-n$ set
$$
 F_n(a,b,c;d,e,f)=
     \sum_{i=0}^n\frac{(-n)_i(a)_i(b)_i(c)_i}{[i]!(d)_i(e)_i(f)_i}.
$$
The centered Sears transformation is
$$
 F_n(a,b,c;d,e,f)=
 \frac{(e-a)_n(f-a)_n}{(e)_n(f)_n}
 F_n(a,d-b,d-c;d,a-e+1-n,a-f+1-n).                                         \tag{5}
$$
For clarity, start at generic parameters with the single balance condition. In centered notation the [terminating $q$-Pfaff–Saalschütz identity](https://dlmf.nist.gov/17.7.E4) reads, for $g=d-b-c$,
$$
 \sum_{i=0}^k\frac{(-k)_i(b)_i(c)_i}{[i]!(d)_i(1-k-g)_i}
     =\frac{(d-b)_k(d-c)_k}{(d)_k(g)_k}.                                      \tag{6}
$$
Indeed $q=z^{-2}$ and $[u]=z^{u-1}(1-q^u)/(1-q)$. Balance gives the factor $q^i$ in the ordinary series.

Apply (6) to expand $(d-b)_k(d-c)_k/(d)_k$ in the $k$th term on the right of (5). Use
$$
 \frac{(-k)_i}{(1-k-g)_i}=\frac{[k]!}{[k-i]!}\frac{(g)_{k-i}}{(g)_k}.
$$
Reverse the finite sums, writing $k=i+j$, $D=a-e+1-n$, $E=a-f+1-n$. Besides the prefactor in (5) the result is the sum over $i$ of
$$
 \frac{(-n)_i(a)_i(b)_i(c)_i}{[i]!(d)_i(D)_i(E)_i}
 \sum_{j=0}^{n-i}
   \frac{(-n+i)_j(a+i)_j(g)_j}{[j]!(D+i)_j(E+i)_j}.
$$
Balance gives $D-g=f$. The inner sum by (6) is
$$
 \frac{(1-n-e)_{n-i}(f+i)_{n-i}}{(D+i)_{n-i}(f-a)_{n-i}}.
$$
Multiplication by the prefactor and division by $(D)_i(E)_i$ reduce this to $1/((e)_i(f)_i)$, by reversing the products of negative brackets. This gives (5) as a rational identity and allows any specialization with nonzero displayed denominators in (5).

## 3. The two-column expansion

We use the [occupied-site identity, (6) and (7)](../even-gap-transfer/Proof.md#5-a-single-hook-beyond-the-area). It gives
$$
 K_{n,c}=\sum_{s=m+2}^{\min(p,n)} P_{s,c}\,G(c,n-s)+H\,G(n,c-p)\,G(p,n-p-1).
$$
Here the hook on the right is evaluated by the hook-content formula. The character $P_{s,c}$ on this range is the coefficient of $u^s$ in
$$
             \prod_{j=0}^c(1-uz^{c-2j})\sum_{n\ge1}u^n K_{n,c}.
$$
Equivalently $P_{s,c}$ is the image keeping only monomials that use at least one transverse letter on each of the $s$ sites.

Fix $m+2\le s\le p$ and put
$$
        r=p-s,\qquad X=c-s,\qquad M=s-m-2=l-r-2,\qquad N=s-l-1=m-r-1.
$$
Use [the collision formula, (6) and (7)](../collision-interpolation/Proof.md#3-grouping-by-the-number-of-clusters) at length $k=s-i$. After removal of the factor $\sum_{j\ge0}u^jG(c,j)$ it gives
$$
      P_{s,c}=\sum_{i=0}^M(-1)^i
             G(i,X+1)\,G(s-i,X+r+i+2)\ \mathbf S_\nu U_{s-i-3}.              \tag{7}
$$
In this equation alone use $G(h,v)=\prod_{j=1}^h[v+j]/[j]$ also for $v<0$. In fact the collision parameter $R=c+p-2k+2$ satisfies $R-i=X+r+i+2$ and the binomial with upper argument $c+1-k$ gives $G(i,X+1)$. If $R<i$, then $-k\le R-i<0$, so the factor $G(k,R-i)$ vanishes. This also handles omitted negative $R$.

First suppose $c\ge s$. Exterior Jacobi–Trudi or the hook-content formula gives
$$
  \mathbf S_\nu U_{k-3}
    = H\,\frac{[k-2]![k-1]!}{[l]![m+1]![k-2-m]![k-1-l]!}.
$$
The ratio of successive terms in (7) is
$$
 -\frac{[X+i+2][s-i][M-i][N-i]}
       {[i+1][X+r+i+3][s-i-1][s-i-2]}.
$$
Thus (7) divided by its term at zero is $F_M(-N,X+2,-s;X+r+3,1-s,2-s)$. By (5) this becomes
$$
 \frac{[l]![l-1]![m+1]![m]!}{[r+2]![r+1]![s-1]![s-2]!}
 F_M(-N,r+1,X+p+3;X+r+3,r+3,r+2).
$$
The series now has successive ratios
$$
   \frac{[M-i][N-i][r+1+i][X+p+3+i]}
        {[i+1][X+r+3+i][r+3+i][r+2+i]}.
$$
Restoring the original term at zero, the transformed term at $i$ is therefore
$$
  G(s,X+t)\,
   H\frac{[l-1]![m]![r+i]!}
            {[r]![i]![M-i]![N-i]![r+i+2]![r+i+1]!},
                 \qquad t=r+2+i.
$$
The factor after $G$ is (2), by two-row Jacobi–Trudi. Both expansions are Laurent polynomials in $z^X$ over $\mathbb Q(z)$ for fixed $m,l,s$. Interpolation proves equality at every $c\ge1$. The transformed $X+t$ is always greater than $-s$, so usual vanishing at negative degrees suffices there. This proves (1).

## 4. An odd-width Gaussian difference

Fix $s\le a$ in (1) and write $x=a-s$, $y=b-s$, $L=x+y$ and $t$ as in (1). Thus $L\le L_0$, $t\ge2$ and $s\ge t+2$. Apart from (2), the difference at this pair is
$$
 \begin{aligned}
  D_t&=G(a,y)\,G(s,x+t)-G(b,x)\,G(s,y+t)\\
     &=\sum_{i=1}^{\min(t,y)}G(s-i,L+t)\,G(i,t-i)\,Z_i,\\
  Z_i&=G(x+i,y-i)-G(y+i,x-i).                                               \tag{8}
 \end{aligned}
$$
This follows by using [the common-root product formula (3)](../common-roots/Binary.md#1-the-calculation-with-free-coefficients) twice, with $(n,p,v,w)=(s,x+t,x,y)$ and $(s,y+t,y,x)$. Index zero cancels. If $i>x$, the subtracted term in $Z_i$ is zero. For $s>a$ only the target occurs.

Hence take $1\le i\le x$. Now $L\ge5$ is odd. Write $h=(L+1)/2$, $B_j=G(j,L-j)$ and
$$
                  K=x-i,\qquad J=\min(x+i,y-i).
$$
Then $Z_i=B_J-B_K$, where $J\le h-1$ and $J-K=\min(2i,d)\ge2$.

**Lemma 3.** The weights of $Z_i$ are nonnegative. Moreover $[h] Z_i$ is genuine.

**Proof.** For $1\le j\le h-1$ direct cancellation gives
$$
                 [h]\,(B_j-B_{j-1})=[h-j]\,G(j,2h-j),
$$
using $[2h-j]-[j]=(z^h+z^{-h})[h-j]$. Summing proves the second assertion. If $w_u$ is the coefficient of $z^u$ in $Z_i$, the multiplicity of $U_{u+h-1}$ in $[h]Z_i$ is $w_u-w_{u+2h}$ for $u\ge0$. Iteration and reflection prove the first assertion. $\square$

For any genuine character $V$ with multiplicities $c_j$, multiplication by $z^u+z^{-u}$ for $u>0$ gives, at $U_j$ for $j\ge0$,
$$
              c_{j+u}+
              \begin{cases}
                 c_{j-u},&j\ge u,\\
                 0,&j=u-1,\\
                 -c_{u-j-2},&j\le u-2 .
              \end{cases}                                                   \tag{9}
$$
This follows by taking the coefficient at $z^{j+1}$ after multiplying by $z-z^{-1}$. Thus $VZ_i$ has nonnegative multiplicities for $j\ge J(L-J)-1$. This proves (4), including all other factors in $V$.

Suppose now $m\ge L_0^2$. Use $V=G(s-i,L+t)$. Its smaller index is at least five and its larger at least 25, since $s-i\ge m+2-(L-3)/2$ and $L+t\ge7$. By [central concavity](../binary-concavity/Proof.md) one has $c_{v+2}\ge c_v$ for $2v+4\le s-i+L+t$ on the supporting parity. The unsupported parity gives zero. In (9), for $j\le u-2$ the last needed step has $v=j+u-2\le2u-4$. Since $4u\le L^2-1$ and $s-i+L+t\ge s+L$, all such steps are covered. Thus $VZ_i$ is genuine. Multiplying by the remaining genuine factors proves this part of (3).

## 5. Two small shifts of an invariant

**Lemma 4.** In $G(n,q)$ for $n\ge4$, $q\ge1$, one has $c_4\ge c_0$ and $c_8\ge c_0$.

**Proof.** In $U_n$ use the basis $u_r$ with $Eu_r=r u_{r-1}$, $Fu_r=(n-r)u_{r+1}$. Let the matrix power $E^j$ act as a derivation on the symmetric algebra. It sends degree-$q$ invariants to highest vectors of weight $2j$ since it commutes with $E$ and has weight $2j$. We prove injectivity for $j=2,4$.

If an invariant $v$ is killed by this derivation, its Lie algebra stabilizer in $\operatorname{End}(U_n)$ contains $\mathfrak{sl}_2$ and $E^j$. Use the identity
$$
                    [E^i,[F,E^j]]=2ij E^{i+j-1}.                             \tag{10}
$$
For $j=2$ this gives all powers through $E^n$. For $j=4$ the stabilizer also contains
$$
       T=[E^4,(\operatorname{ad} F)^5 E^4],\qquad
       11\,\operatorname{tr}(TF^3)=1658880(3n^2+6n-94)\binom{n+5}{9}.          \tag{11}
$$
Here is an exact finite verification of the formula. Each word in the trace has 16 letters and equally many $E,F$. Its diagonal entry at $u_r$ is a polynomial in $r,n$ of degree at most 16 by the two displayed actions. An excursion outside $0,\ldots,n$ already has a zero factor at the first exit. Summation over $0\le r\le n$ gives a polynomial of degree at most 17. On the right the binomial denotes the polynomial falling factorial divided by $9!$. [The trace check](comparison.py) expands the commutator with coefficients $(-1)^i\binom5i$ on $F^{5-i}E^4 F^i$ and verifies (11) for $0\le n\le17$. This proves the identity.

The trace in (11) is nonzero for every $n\ge4$, since the quadratic increases from $-22$ at four to $11$ at five. Under the adjoint action $\operatorname{End}(U_n)$ contains each $U_{2i}$ once for $0\le i\le n$, with highest and lowest vectors $E^i,F^i$. The invariant trace pairing pairs only equal types. Thus $T$ has nonzero projection to $U_6$ and the stable subspace containing $T$ contains $E^3$. Starting from $E^3,E^4$, (10) now reaches $E^n$ in steps of two.

Finally $E^n$ induces $n!\,u_0\partial_{u_n}$. Its kernel has no variable $u_n$. On the first $n$ variables the raising operator is that of $U_{n-1}$ and each weight has dropped by one in this smaller representation. The vector $v$ would have weight $-q<0$ there and be killed by the raising operator, so $v=0$. This proves both injections. $\square$

It follows that if a virtual character $Z$ has only a negative trivial multiplicity $-h'<0$ and contains at least $h'$ copies each of $U_2,U_e$ for $e=4$ or $8$, then
$$
                             G(n,q)Z\succeq0                               \tag{12}
$$
for $n\ge4$, $q\ge1$. In fact $U_2 U_j$ contains $U_j$ when $j>0$, and the copies of $U_e$ in $G(n,q)$ supply the missing trivial multiplicities via $U_e U_e$.

## 6. Uniform verification through width 257

This step is finite in $L$ even though $s,t$ can be arbitrarily large. Use [binomial.py](binomial.py) with the [recorded counts](binomial.txt). At each odd $L$ from 5 to 257, it computes the multiplicities of $U_0,U_2,\ldots$ in $B_j$, $0\le j\le(L-1)/2$. The ordinary polynomial at index $j$ is obtained from the preceding one by multiplication by $(1-q^{L-j+1})/(1-q^j)$, through degree $j(L-j)$. Consecutive differences through the center give the multiplicities.

1. For $K\ge9$ the 13,924 comparisons at distances two and three all pass. Every distance at least two is a sum of twos and threes. For $K<9$ and $J\ge13$, we have $L\ge27$, and $B_{11}$ dominates $B_K$ by the next set of tests. The first set then applies from 11 to $J$.
2. For $K<9$, $J\le12$, $J-K\ge2$, there are 7,590 tests. Of these, 343 raw differences have some negative multiplicity. Recover $i$ as $(J-K)/2$ at even distance and $(L-K-J)/2$ at odd distance. This is unique since $d$ is odd. Put $x=K+i$.
3. When $i=1$, first multiply by $G(1,t-1)=[t]$. The test takes every $2\le t\le J(L-J)+1$ by Clebsch–Gordan. For larger $t$, Lemma 3 and (9) with $V=U_{t-1}$ rule out any negative multiplicity. The 128 failures after multiplication all have odd $t$ and satisfy the hypothesis of (12) with $e=4$.
4. When $i\ge2$, the raw difference itself satisfies the hypothesis of (12) with $e=4$ in 11 cases and $e=8$ in 63 others. These tests work for **all** $t\ge i$. The displayed sample tuples in the log use the least such $t$.

Apply (12) with $n=L+t$, $q=s-i$. These satisfy $n\ge7$, $q\ge2$. For $i\ge2$ the unused factor $G(i,t-i)$ is genuine. This proves the remaining part of (3), and hence Theorem 2.

The check of the finite range and the polynomial verification of (11) are parts of the proof. The tests of (1), (8) and the ordinary differences in the [reproduction notes](README.md) are separate consistency checks.
