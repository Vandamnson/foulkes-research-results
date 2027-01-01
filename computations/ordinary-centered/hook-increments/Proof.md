# Exact first and mixed differences with one two below the first two rows

Research draft of 1 January 2027, developed with OpenAI Codex. Work in characteristic zero. The proposed comparison here is stronger than the ordinary comparison for these shapes. We derive the factorial formula through its last nonzero coefficient and use the ordinary sign from the earlier hook recurrence at the boundary. Independent mathematical review is pending. It does not decide the unrestricted conjecture.

## 1. Statement

Fix integers $B\ge2$ and $k\ge1$. Write $\mu=(B,2,1^{k-1})$, $p=k+1$, and
$$
 D(a,b)=[s_{(ab-B-p,\mu)}](h_b[h_a]-h_a[h_b]).
$$
Use zero for a nonpositive order or an illegal label. Legality is $2B+p\le ab$. For $b>a\ge1$ put
$$
 I(a,b)=D(a,b)-D(a,b-1),\qquad
 M(a,b)=I(a,b)-I(a-1,b).
$$
These are the increments and mixed increments of the [earlier project note](../mixed-layers/Proof.md#1-two-increments). The first increment is the difference between positive-slot and top-degree contributions used in [M. Liu, §4.1](https://hexagonmath.org/pdf/2612.06971v1#page=7) when both labels are legal.

**Theorem.** For every $b>a\ge1$,
$$
                   M(a,b)\ge0,\qquad I(a,b)\ge0.
$$
In particular the multiplicity difference grows weakly with $b$ at a fixed tail and this gain grows weakly with $a$ at fixed $b$. No size threshold or restriction on the first two rows is required.

Write $[u]=(1-q^u)/(1-q)$, $[u]!=\prod_{j=1}^u[j]$ and
$$
 G(u,v)=\frac{[u+v]!}{[u]![v]!}
$$
for $u,v\ge0$, with $G(u,v)=0$ when either index is negative. For $1\le k\le a-1$ put
$$
    L=a-k-1,\qquad r=b-k-1,\qquad g=b-a,\qquad t=\binom{k}{2}.
$$
If the labels at $(a,b)$ and $(a,b-1)$ are legal, then
$$
 I(a,b)=[q^B](1-q)\,q^{b-1+t}G(k-1,r)
             \left(G(L,b)+q^{L+1}[g-1]G(L,b-1)\right).                 \tag{1}
$$
If all four labels are legal,
$$
 M(a,b)=[q^B](1-q)\,q^{2a+b-2k-3+t}[g]\,G(k-1,r)\,G(L,b-2).            \tag{2}
$$
Thus the last two Gaussians in (2) combine to the Gaussian multinomial for the three parts $L,r,k-1$. When all four labels are legal this gives the first possible nonzero mixed difference exactly. It vanishes below $B=2a+b-2k-3+t$ and equals one there if that index is legal at all four corners. The formula also gives a lower bound when only $(a-1,b-1)$ is illegal. The other endpoints are treated in §4.

## 2. The polynomial at one corner

The legal coefficients are given by
$$
 W_{a,b}(q)=q^{a+t}\frac{[g][L+b]!}{[a][b][L]![r]![k-1]!},\qquad
 D(a,b)=[q^B](1-q) W_{a,b}(q).                                      \tag{3}
$$
Here $W_{a,a}=0$, and we set $W_{a,b}=0$ for every $k\ge a$. This is the factorial formula in [One-two §§1–2](../super-characters/One-two.md) or [the hook recurrence §1](../hook-recurrence/Proof.md) in their range $1\le k\le a-2$. We give details that also prove the two endpoint conventions and cover all larger heights.

Keep two letters $z,z^{-1}$ and apply the involution $\omega$ on the remaining alphabet, then specialize it to $x,y$. The type $(2,1^{k-1})$ there becomes $(k,1)$. To compute the two binary weights, one must first include the Weyl denominator factors between the two groups of letters. After $\omega$ these contribute
$$
      \frac1{(1+\langle2\rangle x+x^2)(1+\langle2\rangle y+y^2)},
      \qquad \langle j\rangle=\frac{z^j-z^{-j}}{z-z^{-1}} .
$$
Indeed a factor $\sum_i(-1)^i e_i z^i$ becomes $\sum_i(-1)^i h_i z^i$ and likewise at $z^{-1}$. We use $\langle j\rangle!$ for the corresponding centered factorial.

In the transformed $h_n[h_c]$ before these cross factors, the $x^i y^0$ coefficient is
$$
 C_i(n,c)=\frac{\langle n+c-i\rangle!}
       {\langle n-i\rangle!\langle c-i\rangle!\langle i\rangle!},
$$
zero for $i>\min(n,c)$. The $i$ slots carrying $x$ use an exterior power of the binary form of degree $c-1$ and the remaining $n-i$ slots use a symmetric power of degree-$c$ forms. The product of their Gaussian characters gives $C_i$. For the coefficient of $x^k y$, the slot carrying $y$ either contains $x$ or does not. This gives
$$
       \langle c\rangle C_k(n-1,c)
                +\langle c-1\rangle C_{k-1}(n-1,c).
$$
These rules also follow by expanding the products in [One-two (2)](../super-characters/One-two.md). The pure $x$ coefficient cancels under swapping $n,c$. Hence the subtraction of $x^{k+1}y^0$ for Schur extraction and the denominator factor involving $y$ make no contribution. It suffices to divide the difference of the last displays at $(n,c)=(b,a)$ and $(a,b)$ by $1+\langle2\rangle x+x^2$.

Write $N=a+b$, assume $b>a\ge2$ and denote the difference before division by $B_k$. For $1\le k\le a$, substitution gives
$$
 B_k=\frac{\langle g\rangle\langle a-1\rangle\langle b-1\rangle
                         \langle N-k-1\rangle!}
          {\langle a-k+1\rangle!\langle b-k+1\rangle!\langle k-1\rangle!}.
$$
For example the two terms combine using
$\langle a-k+1\rangle\langle b-k+1\rangle+\langle N-k\rangle\langle k-2\rangle
=\langle a-1\rangle\langle b-1\rangle$.
The missing $C_a(a-1,b)$ is represented by the numerator $\langle a-k\rangle$ when the denominators are cleared.

Set
$$
 T_k=\frac{\langle g\rangle\langle N-k-1\rangle!}
    {\langle a\rangle\langle b\rangle
     \langle a-k-1\rangle!\langle b-k-1\rangle!\langle k-1\rangle!}
 \qquad(1\le k\le a-1)
$$
and zero otherwise. Then $B_k=T_k+\langle2\rangle T_{k-1}+T_{k-2}$, including the endpoints. In fact for $1\le k\le a$, putting $i=k-1$ and suppressing the angle brackets by writing $(j)=\langle j\rangle$, this is exactly
$$
\begin{aligned}
 (a)(a-1)(b)(b-1)
   ={}&(a-i)(a-i-1)(b-i)(b-i-1)\\
   &+(2)(i)(N-i-1)(a-i)(b-i)\\
   &+(i)(i-1)(N-i)(N-i-1).
\end{aligned}
$$
It follows by multiplying both sides by $(z-z^{-1})^4$ and expanding, with $(2)=z+z^{-1}$. The endpoint $k=a$ uses $(a-i-1)=0$. At $k=a+1$ the only term is
$\langle a-1\rangle C_a(b-1,a)=T_{a-1}$, and beyond that all terms vanish. At $a=1$ the initial plethysms agree. In particular the entire series after division stops at $k=a-1$.

For $1\le k\le a-1$ use $q=z^{-2}$ and multiply $T_k$ by $z^{-(ab-p)}$. The largest exponent of $z$ before the shift is $ab-2a-k^2-1$, giving initial power $q^{a+t}$ and precisely the polynomial in (3). In the legal region the remaining binary Weyl factor $1-q$ extracts the required multiplicity difference. At $k=a-1$, the quotient after removal of the initial power simplifies to $[k]G(a,b-a-1)$.

The polynomial $W_{a,b}$ is symmetric about $(ab-p)/2$, counting the initial shift. Let
$$
              d_{a,b}(B)=[q^B](1-q)W_{a,b}(q)
$$
even for illegal labels. Then
$$
           d_{a,b}(B)=-d_{a,b}(ab-k-B).                                   \tag{4}
$$
Indeed reflection about the center of $W_{a,b}$ interchanges the two consecutive coefficients. In particular $d_{a,b}(B)\le0$ on the illegal side for $k\le a-1$. If the reflected index is below two then both coefficients vanish because the support starts at $a+t$. If it equals its own reflection the difference is zero. Otherwise apply ordinary positivity at the legal reflected label by the [hook recurrence](../hook-recurrence/Proof.md), or directly by the endpoint product above when $k=a-1$.

## 3. Two exact differences of polynomials

Take $b>a$, $k\le a-1$, and set $W_{k,b}=0$ as the boundary value for the smaller first order. With the notation of §1,
$$
 W_{a,b}-W_{a,b-1}
 =q^{b-1+t}G(k-1,r)
             \left(G(L,b)+q^{L+1}[g-1]G(L,b-1)\right).                   \tag{5}
$$

For a direct verification divide the left side by $q^{a+t}G(k-1,r)G(L,b-1)$. The result is
$$
       \frac{[g][L+b][b-1]-[g-1][r][b]}{[a][b]}.
$$
Use $[g][b-1]-[g-1][b]=q^{g-1}[a]$ and $[L+b]-[r]=q^r[a]$. Since $r=L+g$, multiplying back gives (5).

Decreasing $a$ by one replaces $L$ by $L-1$ and $g$ by $g+1$. Subtract (5) at these two orders. After removing the common factor $q^{b-1+t}G(k-1,r)$ the result is
$$
\begin{aligned}
 &G(L,b)-G(L-1,b)+q^{L+1}[g-1]G(L,b-1)-q^L[g]G(L-1,b-1)\\
 &\hspace{12mm}=q^L[g]\bigl(G(L,b-1)-G(L-1,b-1)\bigr)\\
 &\hspace{12mm}=q^{2L}[g]G(L,b-2).
\end{aligned}
$$
Here $G(L,j)-G(L-1,j)=q^L G(L,j-1)$ also at $L=0$. This proves the polynomials behind (1) and (2).

Each Gaussian is symmetric unimodal by its binary character, and products have the same property by the binary tensor rule. The centers of the two terms, when present, on the right of (5), including the shifts, are respectively
$$
                   (ab-p)/2,\qquad (ab-p+r)/2.
$$
The center for the mixed polynomial in (2) is
$$
                     (ab-p+a+b-2k-3)/2 .
$$

All three centers are at least $(ab-p)/2$, since $a+b-2k-3\ge0$. A symmetric unimodal polynomial with a nonnegative shift has nonnegative consecutive differences through its center. Thus the right sides of (1) and (2) are nonnegative at every legal current label.

## 4. Legality at all four corners

Suppose first $1\le k\le a-1$. When the current label is illegal every multiplicity in the increments is zero. If only the current label is legal, both increments equal $D(a,b)$, which is nonnegative by §2. If $(a,b-1)$ is illegal then $(a-1,b)$ is also illegal, since $b>a$. Otherwise use (1) to obtain $I(a,b)\ge0$. If $(a-1,b)$ is illegal we have $M=I$. If both predecessors are legal, use (2) when the smallest label is legal. When $(a-1,b-1)$ alone is illegal, the formal right side of (2) includes its polynomial contribution $d_{a-1,b-1}(B)$ with a plus sign. This contribution is nonpositive by (4), and is zero for $k=a-1$ by the boundary calculation of §2. Deleting it leaves the actual mixed difference at least as large as (2).

For $k\ge a$ all four differences vanish by the termination in §2. This includes the case $a=1$ with our axis convention.

## 5. Reproduction

Run `python3 -B hook_mixed.py | diff -u hook_mixed.txt -` with assertions enabled. The script tests both polynomial factorizations and the legality cases up to $b=22$. It independently extracts ordinary coefficients by the full Weyl determinant on both plethysms up to $b=8$. The saved output gives the exact counts. A separate [exterior check](exterior_check.py) builds the binary characters by choosing slots directly, then divides by the cross factors through and beyond the terminal coefficient. Both computations check conventions and arithmetic.
