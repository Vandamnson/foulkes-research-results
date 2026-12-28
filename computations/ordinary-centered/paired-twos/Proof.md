# Two twos and arbitrarily many ones at every gap

Research draft of 28 December 2026, developed with OpenAI Codex. Work over the complex numbers. Independent mathematical review is pending.

## 1. Result

**Theorem 1.** For $1\le a\le b$ and
$$
             \lambda=(A,B,2,2,1^{m-2})\vdash ab,\qquad A\ge B\ge2,\quad m\ge2,
$$
one has
$$
                      [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
$$

Write $D_{m,l}$ for the binary character of the differences at tails $(2^l,1^{m-l})$. Thus a pair $A\ge B\ge2$ with $A+B=ab-m-l$ records its difference as the coefficient of $U_{A-B}$, where $U_j=\operatorname{Sym}^j\mathbb C^2$. Write $V\succeq W$ if $V-W$ is a genuine character, meaning that its irreducible multiplicities are nonnegative. We use the following strengthening for the gaps at issue.

**Theorem 2.** If $2\le m\le a-2$ and $d=b-a\ge3$ is odd, then
$$
                         D_{m,2}\succeq D_{m-1,1}.                            \tag{1}
$$
The highest weight of the difference in (1) is $ab-2a-(m-1)^2-3$, with multiplicity one. At fixed $A-B$ the top pair for $D_{m-1,1}$ is $(A+1,B+1)$.

Theorem 1 follows. At $m>a-2$ the source vanishes by horizontal Pieri. The diagonal gives equality. Use [the gap-one comparison](../super-characters/Adjacent.md) at $d=1$ and [the even-gap transfer](../even-gap-transfer/Proof.md) at positive even $d$. At the remaining gaps combine (1) with [the single-two comparison](../hook-recurrence/Proof.md). Together these results cover all ordinary partitions of third part at most two containing at most two twos below the top pair. The empty tail and single columns give equality by [the binary calculation](../even-gap-transfer/Proof.md#6-comparison-at-even-gaps). The unrestricted conjecture remains open here.

The proof of (1) uses a multiplicity estimate for products of Gaussian polynomials. We prove it by differentiating highest vectors at a lowest-weight variable. This moves a prescribed family of low weights far enough apart to supply the terms missing in a Clebsch–Gordan difference.

## 2. Removing the single-two term

Set
$$
 \begin{gathered}
   [j]=\frac{z^j-z^{-j}}{z-z^{-1}},\qquad [s]!=\prod_{i=1}^s[i],\qquad
   G(v,w)=\frac{[v+w]!}{[v]![w]!}=\operatorname{Sym}^w U_v,\\
   X=a-m,\qquad Y=b-m=X+d,\qquad p=m+2,\qquad
   N=X+Y+m-2,\qquad T=\frac{[N]!}{[X]![Y]![m]!}.
 \end{gathered}
$$
In particular $X\ge2$, $[j]=U_{j-1}$ for $j>0$, and $[0]=0$. Take $G(v,w)=0$ for $w<0$. We use $T$ only as a rational function.

For $W>H\ge r\ge1$ let
$$
       C(H,W,r)=\frac{[W-H][H+W-r]!}{[H][W][H-r]![W-r]![r-1]!}.
$$
At even $W-H$ this is a genuine character by [the symplectic restriction](../hook-recurrence/Proof.md#3-the-classical-group-behind-the-even-gap).

The [two-column decomposition, (7)](../even-gap-transfer/Proof.md#5-a-single-hook-beyond-the-area) gives
$$
 \begin{aligned}
 D_{m,2}={}&[m-1]C(a,b,m+2)\\
     &+G(2,m-2)\big(G(a,Y-2)G(p,X)-G(b,X-2)G(p,Y)\big),\\
 D_{m-1,1}={}&[m-1]C(a,b,m).
 \end{aligned}                                                               \tag{2}
$$
To see the occupied term in the first line of this comparison, the only allowed site count is $s=m+2=p$. At degree $c\ge p$ its character is
$$
     P_{p,c}=\mathbf S_{(2,2,1^{m-2})} U_{c-1}
                       -[m-1]\bigwedge^p U_c.
$$
Indeed, in [equations (8) and (9) of the decomposition](../even-gap-transfer/Proof.md#5-a-single-hook-beyond-the-area), the coefficient at the highest possible power $u^p$ uses only transverse degree one at each occupied site. Exterior Cauchy gives the Schur character. The binary hook-content formula, or the two-column determinant, gives
$$
       P_{p,c}=\frac{[m-1][c+1]!}{[c-m]![m+2]![2]}
                     \big([c][m+2]-[2][c-m]\big)
                =G(2,m-2)G(p,c-m),
$$
using $[c][m+2]-[2][c-m]=[m][c+2]$. This gives (2).

Put $Z=D_{m,2}-D_{m-1,1}$. The cancellation in (2) is
$$
           \boxed{\quad Z=\frac{[d][m-1]}{[2]}
                    \big([b][X-1]+[a-1][Y-2]\big)\,T.\quad}                   \tag{3}
$$
For verification the difference of Gaussian products in (2) divided by $T$ is
$$
     \frac{[d]}{[m+1]}\big([b+2][X]+[a+1][Y-1]\big).
$$
In fact subtract $[b+1][b+2][X-1][X]$ from $[a+1][a+2][Y-1][Y]$ one pair at a time. Each pair difference $[a+j][Y-2+j]-[b+j][X-2+j]$ for $j=1,2$ is $[d][m+2]$.
The remaining identity, after multiplying by $[2][m+1][a][b]/([d][m-1]T)$, is
$$
 \begin{aligned}
 &[2][X][X-1][Y][Y-1]+[m][a][b]\big([X][b+2]+[Y-1][a+1]\big)\\
 &\quad=[2][m][m+1][N+2][N+1]+[m+1][a][b]\big([b][X-1]+[a-1][Y-2]\big).
 \end{aligned}
$$
One can verify this by multiplying out the two-term bracket numerators. [The symbolic check](identities.py) does this in independent variables $z,z^X,z^m,z^d$, also for the identities in Section 3. In (3) the two products inside the sum have degrees differing by two. Counting degrees gives the top weight and coefficient in Theorem 2.

## 3. Two expansions

Here are the characters needed for the first expansion. The last column gives each ratio to $T$ by factorial cancellation.

| Symbol | Character | Ratio |
|---|---|---|
| $V$ | $G(X,Y)G(X+Y,m-2)$ | $[m][m-1]$ |
| $W$ | $G(X,Y-2)G(X+Y-2,m)$ | $[Y][Y-1]$ |
| $L$ | $G(Y,m-1)G(b-2,X)$ | $[m][b-1]$ |
| $P$ | $C(X-1,Y,1)G(X+Y-2,m)$ | $[X][d+1]$ |

In particular $P$ is genuine since $d+1$ is even. We claim
$$
 \begin{aligned}
       Z={}&\frac{[d-2][d+1]}{[2]}V + W\\
           &+\frac{[d-1][X-2]}{[2]}L
            +\frac{[m-2][b-1]}{[2]}P.
 \end{aligned}                                                               \tag{4}
$$
An alternate expansion, to be used for odd $X$ and $d\ge m$, is
$$
 \begin{aligned}
       Z={}&\frac{[X-1][X+2d]}{[2]}V +G(2,m-3) W\\
           &+[d-m][m-1]\, G(X-1,Y-1)G(X+Y-2,m)\\
           &+[m-1]\,G(X-1,m)G(a-2,Y).
 \end{aligned}                                                               \tag{5}
$$
The two products of Gaussians in the last lines have ratios $[X][Y]$ and $[X][a-1]$ to $T$. Equations (4) and (5) follow from (3) by inserting the ratios and clearing $[2]$. These are identities of at most five brackets per term, verified in [identities.py](identities.py) by multiplying the numerators and padding shorter products by $[1]$.

A convenient form at $m=2,d=3$ is
$$
              Z=[3]V+\frac{[3][X-1][X+4]}{[2]}V.                             \tag{6}
$$
Indeed the bracket sum in (3) equals $[2][b-1][X-1]+[m][d-1]$.

## 4. Dividing a string product by the standard representation

We record the precise tests used below. For even $R\ge2$ and positive $S$,
$$
                \frac{[R][S]}{[2]}
                    =\sum_{i=0}^{R/2-1}[S+R-2-4i].                          \tag{7}
$$
This follows by expanding $[R]/[2]$ as the sum of the powers from $z^{R-2}$ down to $z^{2-R}$ in steps of four. The quotient is genuine when $S\ge R-1$, or when both lengths are even by choosing the shorter as $R$. In particular any two genuine factors supported entirely on odd weights allow division by $[2]$ in their product, by decomposing both into even-length strings.

**Lemma 3.** Suppose $R\ge2$ is even, $S$ is positive and odd, and $M$ is a genuine character with even weights. Write $c_j$ for its multiplicity of $U_j$. If
$$
                c_{j+2}\ge c_j \qquad(0\le j\le R-S-3,\ j\ \text{even}),
                                                                                \tag{8}
$$
then $[R][S]M/[2]$ is genuine.

**Proof.** Pair copies of $U_j$ with copies of $U_{j+2}$ in increasing even order through the indicated range, using all still unpaired copies at $j$. This is possible by (8). Each pair sums to $[2][j+2]$. Every remaining $j$ satisfies $j\ge R-S-1$. In $[S]U_j$ the consecutive Clebsch–Gordan strings have odd lengths decreasing by two, with an odd number of terms. Pair all except the longest, again giving multiples of $[2]$. The longest has length $S+j\ge R-1$ so (7) applies to it. $\square$

## 5. Controlling the lowest weights of Gaussian products

For a character $M$ let $c_j(M)$ stand for the multiplicity of $U_j$.

**Lemma 4.** Take $G(n,q)=\operatorname{Sym}^q U_n$ with $n,q\ge1$.

1. For $i\ge1$ and $j\ge0$ satisfying $q-j>(i-1)(n+1)$,
$$
                   c_{j+in}(G(n,q-i))\ \ge\ c_j(G(n,q)).
                                                                                \tag{9}
$$
If $U_h$ occurs in $G(n,i)$, then $c_{j+in+h}(G(n,q))\ge c_j(G(n,q))$.
2. If $n\ge2$ then $c_4(G(n,q))\ge c_0(G(n,q))$. If $n\ge3$ is odd then also $c_6(G(n,q))\ge c_0(G(n,q))$.

**Proof.** Choose generators $u_0,\ldots,u_n$ of the symmetric algebra with weights $n-2s$ at $u_s$, and raising operator $E u_s=s u_{s-1}$. Differentiation by $u_n$ commutes with $E$ and raises weight by $n$. On a highest vector of degree $q$ and weight $j<q$ this differentiation is injective. Indeed a vector in its kernel belongs to the algebra on $u_0,\ldots,u_{n-1}$. With the same raising operator and weights decreased by one on the generators this is the algebra on $U_{n-1}$. The vector would be highest of weight $j-q<0$. Iterating the injection proves (9), since the final step requires $j+(i-1)n<q-i+1$. Multiplication by a fixed nonzero highest vector of degree $i$ and weight $h$ is injective in the polynomial algebra, proving the second assertion of part 1.

For part 2 let $F$ be the lowering operator. Write $D_s$ for the derivation induced on the algebra by the single endomorphism $E^s$ of $U_n$. Thus $D_s$ applies the matrix power to one generator at a time. It raises weights by $2s$ and commutes with $E$. We claim $D_2$ is injective on the invariants, as is $D_3$ for odd $n\ge3$. Indeed the matrix identity
$$
                    [E^s,[F,E^j]]=2sj\,E^{s+j-1}
$$
uses $[E,F]=H$ and $[H,E]=2E$, with square brackets here denoting commutators. The identity holds for the corresponding derivations since the infinitesimal action preserves brackets. An invariant killed by $D_s$ is therefore killed by $D_{1+h(s-1)}$ up to index $n$, starting at $j=1$. For $s=2$, and for $s=3$ with $n$ odd, this reaches $D_n=n!\,u_0\partial_{u_n}$. The first derivative argument at weight zero proves the claim. $\square$

**Proposition 5.** Suppose $3\le X<d<m$, with $X,d$ odd and $m$ even. Then $M=L$ satisfies (8) with $R=d-1$, $S=X-2$.

**Proof.** Put $V_1=G(X,b-2)$, $V_2=G(Y,m-1)$, so $L=V_1 V_2$. Both factors have even weights. Fix even $0\le j\le d-X-2$. Clebsch–Gordan gives
$$
  c_{j+2}(L)-c_j(L)
   =\sum_{|t-u|=j+2} c_t(V_1)c_u(V_2)-
                         \sum_{t+u=j}c_t(V_1)c_u(V_2),
$$
where indices are nonnegative and even. For each pair on the right in the second sum we exhibit a distinct pair in the first of at least the same multiplicity.

Set $r=Y-t-1$, an odd integer with $2X+1\le r\le X+d-1$. Use the pair
$$
                       (t+2r,\ u+2Y).
$$
Its second entry exceeds its first by $j+2$. The second entry recovers $u$, hence the pairs are distinct. For $V_2$, Lemma 4 with $i=1$ and $h=Y$ gives the required inequality since $u<m-1$.

For $V_1$ take the least odd $i$ with $iX\ge r$. Thus $i\ge3$ and $i\le d-X+1$, since $(d-X+1)X\ge X+d-1$ for $d\ge X+2$, $X\ge3$. As $r\ge(i-2)X+2$,
$$
     b-2-t=r+m-1\ge(i-2)X+m+1>(i-1)(X+1).
$$
We can use (9). Put $h=(iX-r)/2$, so $0\le h\le X-1$. We need weight $iX-4h$ in $G(X,i)$. The symmetric square $G(X,2)$ has highest weights $2X-4e$ for $0\le e\le (X-1)/2$, by Clebsch–Gordan with the interchange sign. If $i=3$, then $r\ge2X+1$ gives $h\le(X-1)/2$. Use one such vector with $e=h$ and a highest generator. For $i\ge5$ write $h$ as the sum of two indices in the permitted range. Multiply the corresponding two quadratic highest vectors and $i-4$ highest generators. These products are nonzero. Thus Lemma 4 gives
$$
               c_{t+2r}(V_1)=c_{t+iX+(iX-4h)}(V_1)\ge c_t(V_1).
$$
This proves the desired comparison of the two sums. $\square$

## 6. Proof of Theorem 2

First suppose $m$ is odd. In (4), $G(X+Y,m-2)$ has odd weights, so together with $[d+1]$ it allows division by $[2]$. In the third term, $[d-1]$ is even in length. When $X$ is even, $[X-2]$ has even length too, or vanishes. When $X$ is odd, $G(b-2,X)$ has odd weights since $b=Y+m$ is odd. In the last term, $G(X+Y-2,m)$ has odd weights. When $X$ is odd the length $b-1$ is even. When $X$ is even, both $X-1$ and $Y$ are odd, so $C(X-1,Y,1)$ has odd weights, as is also seen directly in the Gaussian difference defining it. This proves all required divisions.

Now let $m$ be even. For odd $X$ with $d\ge m$, use (5). In its first term the length $X-1$ is even and smaller than $X+2d$. All four terms are genuine.

For $m=2$, $d=3$ we may use (6) when $X$ is even. In (7) with $R=X+4$, $S=X-1$ the last three terms are $[5]+[1]-[3]$. All earlier terms are genuine. On multiplying these three by $[3]$ we obtain
$$
                           U_6+U_2-U_0.
$$
For a genuine even-weight character $Q$ with $c_6(Q)\ge c_0(Q)$ this virtual factor times $Q$ is genuine. Indeed $U_2 U_j$ contains $U_j$ for all $j\ge1$, and $U_6 U_6$ supplies the trivial copies. Here $V=G(X,Y)$, and we can take its odd side $Y$ as $n$ in Lemma 4.

In every remaining even-$m$ case use (4). The last term is genuine by (7), since $m-2$ is even and at most $b-1$, with zero allowed. The third term is immediate for even $X$. If $X$ is odd and $d\le X$ we have $X-2\ge(d-1)-1$, again sufficient. If $X$ is odd and $X<d<m$, Proposition 5 and Lemma 3 apply.

It remains to justify the first term. For $d\ge5$ the expansion (7) with $R=d+1$, $S=d-2$ ends in $[7]+[3]-[1]$ with all earlier terms positive. The preceding argument applies to $G(X,Y)$, which has an odd side at least three and a positive other side. Multiply afterwards by $G(X+Y,m-2)$.

For $d=3$ the factor in front of $V$ is $U_2-U_0$. We may suppose $m\ge4$. Write $V=Q Q'$ with $Q=G(X,Y)$, $Q'=G(X+Y,m-2)$. For $j>0$, $U_j U_j$ contains both $U_0$ and $U_2$. The missing contribution to $c_2(V)$ from the product of the two trivial components is at most $c_0(Q)c_0(Q')$. But the separate term $U_4 U_6$ provides at least that many copies of $U_2$ by Lemma 4, since $X+Y$ is odd and $m-2>0$. Thus $c_2(V)\ge c_0(V)$ and $U_2 V\succeq V$. This finishes the proof. $\square$
