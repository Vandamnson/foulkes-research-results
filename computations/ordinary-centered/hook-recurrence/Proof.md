# A single two and arbitrarily many ones at every gap

Research draft of 28 December 2026, developed with OpenAI Codex. Work over the complex numbers. Independent mathematical review is pending.

**Theorem 1.** Let $1\le a\le b$ and let
$$
                  \lambda=(A,B,2,1^{k-1})\vdash ab,\qquad A\ge B\ge2,\quad k\ge1.
$$
Then
$$
                      [s_\lambda]h_a[h_b]\ \le\ [s_\lambda]h_b[h_a].
$$
There is no restriction on the first two rows besides dominance and size. In the range $a<b$ and $k\le a-2$ the first nonzero difference occurs at $B=a+\binom{k}{2}$ and equals one.

The proof uses the factor $[k]$ in the exact binary character. At an odd gap this factor turns the expression into a product of two Gaussian polynomials plus a multiple of a symplectic character at the preceding gap. The character before multiplication can have negative irreducible coefficients. The proof concerns ordinary multiplicities and requires no rank assertion for the canonical map.

## 1. The binary character

Use $U_i=\operatorname{Sym}^i\mathbb C^2$ and write
$$
    [j]=\frac{z^j-z^{-j}}{z-z^{-1}},\qquad
    G(v,w)=\frac{[v+w]!}{[v]![w]!},\qquad [n]!=\prod_{i=1}^n[i].
$$
Thus $[j]=U_{j-1}$ for $j>0$, $[0]=0$ and $G(v,w)=\operatorname{Sym}^w U_v$ for $v,w\ge0$. Set $G(v,w)=0$ for $w<0$. A genuine character has nonnegative irreducible multiplicities, including the case of the zero character.

For $W\ge H\ge r\ge1$ let
$$
 \begin{gathered}
       x=H-r,\quad y=W-r,\quad d=W-H,\quad t=r-1,\quad N=H+W-r,\\
       C(H,W,r)=\frac{[d][N]!}{[H][W][x]![y]![t]!}.
 \end{gathered}                                                             \tag{1}
$$
Equivalently,
$$
           C(H,W,r)=G(W,x)G(r,y-1)-G(H,y)G(r,x-1).
$$
This follows from $[H][y]-[W][x]=[r][d]$. In particular $C(H,H,r)=0$.

We recall the exact reduction for this tail. When $a<b$ and $1\le k\le a-2$, the character whose $U_{A-B}$ multiplicities are the target minus source differences is
$$
                       D_k=[k]\,C(a,b,k+1).                                \tag{2}
$$
Indeed, in [the two-column decomposition, (7)](../even-gap-transfer/Proof.md#5-a-single-hook-beyond-the-area) put $m=k$, $l=1$, $p=k+1$. The sum over occupied sites starts at $k+2$ and ends at most at $k+1$, so it is empty. The two hooks give exactly the displayed Gaussian difference times $[k]$. A separate proof by transverse Schur extraction and a two-step recurrence is in [One-two, Sections 1 and 2](../super-characters/One-two.md). The first two rows are retained as a binary representation, so the comparison requires irreducible positivity.

For orientation, at $a=4,b=7,k=2$ the coefficients of $C(4,7,3)$, from the highest weight through the middle in steps of two, are
$$
                    1,\ 2,\ 4,\ 5,\ 8,\ 9,\ 11,\ 10.
$$
Its trivial multiplicity is $10-11=-1$. The ordinary difference uses twice as much dimension here, with the tensor factor $[2]$.

## 2. Reducing the gap by one

**Lemma 2.** For $W>H\ge r\ge2$,
$$
  \boxed{\quad
       [r-1]\,C(H,W,r)
       =[H-r+1]\,C(H,W-1,r-1)+G(W,H-r)\,G(r-2,W-r).
        \quad}                                                              \tag{3}
$$

**Proof.** The elementary identity
$$
         [d][W-1]-[d-1][W]=[H]
$$
gives
$$
   \frac{[d]}{[H][W]}
       = \frac{[d-1]}{[H][W-1]}+\frac{1}{[W][W-1]}.
$$
Multiply by $[N]!/([x]![y]![t-1]!)$. In the first term the new parameters are $x+1,y,t-1$ with the same $N$. This accounts for $[x+1]$. In the second term use $N=W+x$ and $W-1=y+t$ to obtain the two Gaussians. This also works for $t=1$ and $d=1$. $\square$

**Proof of Theorem 1.** Equality holds at $a=b$. If $k>a-2$, the source vanishes by the horizontal strip rule applied to the tensor power with $a$ factors. In the remaining range use (2). For even $b-a$, $C(a,b,k+1)$ is genuine by [the exterior transfer, (4)](../even-gap-transfer/Proof.md#3-one-map-at-all-twists), or by the direct proof in Section 3 below. For odd $b-a$, (3) gives
$$
      D_k=[a-k]\,C(a,b-1,k)
                +G(b,a-k-1)\,G(k-1,b-k-1).                                \tag{4}
$$
Now $b-1-a$ is even, so the first term is genuine and is zero at gap one. The product is genuine as well. No division of a positive character is needed.

Finally (1) and (2) have leading coefficient one at weight $ab-2a-k^2-1$, by adding numerator degrees and subtracting denominator degrees. The product in (4) has highest weight $ab-2b-k^2+1\ge0$, so the leading weight is nonnegative. Since $A+B=ab-k-1$, this gives the indicated first value of $B$. $\square$

For instance the two summands in (4) at $(4,7,2)$ have dimensions $140$ and $40$. In order of increasing second row starting at $B=5$, the ordinary differences are $1,2,3,3,4,4,3,1$.

## 3. The classical group behind the even gap

Here is a second proof of the even-gap input. It also gives a longer multiplier that works at either parity.

**Proposition 3.** With (1) and $W>H$, let $\eta=(r,1^x)$.

* If $x+y=2n$, the restriction of the symplectic character of highest weight $\eta$ along the action on $U_{2n-1}$ is $C(H,W,r)$.
* If $x+y=2n-1$, let $V$ be the restriction of the odd orthogonal character of highest weight $\eta$ along the action on $U_{2n}$. Then
$$
                       [H+W]\, C(H,W,r)=[d]\,V.                             \tag{5}
$$

The actions preserve the alternating and symmetric forms on the indicated irreducibles, respectively. Both cases have $x+1\le n$ by $x<y$. The parity of $x+y$ is that of $d$.

**Proof.** Use the [Weyl determinant formulas for types C and B, equations (2.11) and (2.20) of Bisi and Zygouras](https://arxiv.org/pdf/1905.09756#page=12). Write $\rho$ in decreasing order, with entries $n,\ldots,1$ in type C and $n-1/2,\ldots,1/2$ in type B. Put $\mu=\eta+\rho$, padding $\eta$ to $n$ entries. The determinant for $\mu$ divided by that for $\rho$ has entries
$$
           z^{e_j\mu_i}-z^{-e_j\mu_i},\qquad
           e_j=2j-1\ \text{in type C},\quad e_j=2j\ \text{in type B}.
$$
Take $1\le i,j\le n$. Removing the first-column factor from each row leaves monic polynomials of degrees $j-1$ in $z^{2\mu_i}+z^{-2\mu_i}$ by the two-term Chebyshev recurrence. Factoring the Vandermonde gives the ratio $F(\mu)/F(\rho)$ where
$$
   F(\mu)=\prod_i [e_1\mu_i]\prod_{i<j}[\mu_i-\mu_j][\mu_i+\mu_j].
$$
All bracket arguments are integers. The same overall constants and signs occur in numerator and denominator.

The hook replaces a single entry $u=d/2$ of $\rho$ by $v=(H+W)/2$, followed by reordering. Indeed the leg moves each of the next $x$ entries up by one. In type C the entries removed and added are $n-x$ and $n+r$, and in type B they are $n-x-1/2$ and $n+r-1/2$. The unchanged factors cancel. For either type the contribution of the removed entry to the denominator is
$$
    [e_1u]\prod_{j\in\rho,\ j\ne u}[|u-j|][u+j]
       =
      \begin{cases}
        [y]![x]!/[d],&\text{type C},\\
        [y]![x]!,&\text{type B}.
      \end{cases}
$$
For example in type C the differences supply $[u-1]![n-u]!$ and the sums give $[n+u]!/([u]![2u])$. In type B the differences give $[u-1/2]![n-u-1/2]!$ and the sums give $[u+n-1/2]!/([u-1/2]![2u])$.

The added entry contributes
$$
    [e_1v]\prod_{j\in\rho,\ j\ne u}[v-j][v+j]
      =\frac{[N]!}{[t]![H][W]}
      \begin{cases}
              1,&\text{type C},\\
              [H+W],&\text{type B}.
      \end{cases}
$$
Indeed omitting $j=u$ removes $[H][W]$. In type C the two ranges with $[v]$ fill the consecutive indices from $v-n$ through $v+n$. In type B the two ranges already fill the indices from $v-n+1/2$ through $v+n-1/2$, leaving $[2v]$. Dividing gives the assertions. $\square$

## 4. Additional multipliers

For $W>H\ge r\ge1$, $[E]C(H,W,r)$ is genuine for the following lengths:
$$
        E\in\{r-1,\ y,\ N+1,\ H+W\}\quad\text{or}\quad H\le E\le W.             \tag{6}
$$
Here the length zero gives the zero character. By Proposition 3 all lengths are allowed for even $d$. For odd $d$ the first and fourth lengths follow from (3) and (5). To obtain the others, use
$$
 \begin{aligned}
 [y]C(H,W,r)
       &=[N]C(H,W-1,r)+G(W,x)G(y-1,t)\\
       &=[r]C(H+1,W,r+1)+G(H+1,y-1)G(t,x),\\
 [N+1]C(H,W,r)
       &=[x+1]C(H+1,W,r)+G(H+1,y)G(t,x).
 \end{aligned}
$$
The first line follows by multiplying the split fraction of Lemma 2 by $[N]!/([x]![y-1]![t]!)$. The second and third use
$$
       \frac{[d]}{[H][W]}=\frac{[d-1]}{[H+1][W]}+\frac{1}{[H][H+1]}
$$
multiplied by $[N]!/([x]![y-1]![t]!)$ and $[N+1]!/([x]![y]![t]!)$ respectively. Each new gap is even. For $H\le E\le W$ the bracket identity $[E][d]=[W][E-H]+[H][W-E]$ gives
$$
        [E]C=[E-H]G(H,y)G(t,x)+[W-E]G(W,x)G(t,y).
$$
These tests apply to the individual strings in [the higher-width correction, (7)](../third-width-transfer/Proof.md#2-the-criterion). For other odd-gap lengths positivity of the bare expression is not automatic. The unrestricted ordinary conjecture remains open in this work.
