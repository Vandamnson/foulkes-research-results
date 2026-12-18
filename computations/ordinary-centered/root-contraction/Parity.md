# Successive exterior powers at odd gaps

Local proof draft. Independent review pending. We work over characteristic zero. This result concerns the ordinary comparison and is independent of the rational Catalan argument.

Use [the hypotheses (1) and notation of Mixed.md](../common-roots/Mixed.md). Thus $L=a-h\ge4$, $\nu=(\lambda_3,\ldots,\lambda_L)$, $q=\lambda_3$, and
\[
 2\le r\le q \text{ is even},\qquad w=q-r,\quad
 t=\sum_{j=3}^L(\lambda_j-r)_+,\quad D=\sum_{j=3}^L(r-\lambda_j)_+ .
\]
Assume $E=a-(h+1)r-2w-t-D\ge2\mathbf1_{r=2}$ and at least $h$ tail entries equal $q$.

**Theorem (finite arithmetic part).** Suppose $m=|\nu|$ is odd. Then for every odd $d=b-a\ge1$ satisfying
\[
                       h+(d-1)/2\ \le\ 128
\]
the ordinary Foulkes comparison holds at every valid choice of the top two parts. The size of $a$ is unrestricted. There is no coprimality condition. For instance this includes the adjacent comparison through 128 missing rows. The bound 128 is an explicit calculation limit.

## 1. A sufficient sequence of inequalities

Put $U_v=\mathrm{Sym}^v\mathbb C^2$ and $G(i,j)=\mathrm{Sym}^j U_i$. Fix a positive integer $H$. Consider the following finite test for $2\le v\le H$ and $2\le l\le v$,
\[
 U_1\left(\bigwedge^l U_{2v}-\bigwedge^{l-1}U_{2v}\right)\succeq0.
                                                               \tag{1}
\]
A product is a tensor product and $\succeq0$ means nonnegative multiplicity at each highest weight. We show that passing this test suffices for the theorem with $H$ replacing 128.

For a symmetric virtual character $D$ of even weights represented by coefficients $c_i$ in weights $T-2i$ with $T$ even, extend the coefficients by zero. The multiplicity at weight $T+t-2i\ge0$ of $D U_t$ is
\[
                              c_i-c_{i-t-1}.
\]
For $t=1$, nonnegativity says that within each parity the coefficients are nonnegative and weakly increasing through the center. By symmetry this implies the same multiplicity inequality for every odd $t$, since $i$ and $i-t-1$ have the same parity and $i$ is closer to the center. In particular (1) is enough after tensoring by **any** genuine odd-weight binary representation.

## 2. Passage to Foulkes

By [Many.md, Sections 2–3](../common-roots/Many.md) and [Mixed.md](../common-roots/Mixed.md), it suffices to prove for $L\le n\le a$ and $N=P_n$, with $u=a-n,\ k=u+d$,
\[
                         N_a G(a,k)\succeq N_b G(b,u).
\]
Here $P_{n,c}$ is the image of the transverse highest and shear-invariant space on $n$ sites of degree $c$ per site upon retaining the terms with positive transverse degree everywhere. The case $u=0$ follows from generation. Otherwise $c_n=a-ru-E\le a-2u-1$, and [Binary.md, (2)](../common-roots/Binary.md) reduces this to comparisons of
\[
               Z_i\left(G(u+i,k-i)-G(k+i,u-i)\right),\quad 1\le i\le u .
\]
The $Z_i$ are genuine. By the generation assertion of Section 2 of that draft they are spanned by products from generators of degree $c$ of $N$ and the two factors $G(n-i,a+k-c),G(i,a-u-i-c)$. A generator has binary parity $nc-m$, so $Z_i$ has parity
\[
 nc-m+(n-i)(a+k-c)+i(a-u-i-c)
              \equiv n(a+k)-m-i(k+u+i)\equiv m\pmod 2 .
\]
Indeed $k+u$ is odd and $a+k=b+u$ has parity opposite to $n=a-u$. Thus every irreducible in $Z_i$ has odd highest weight.

Write $v=u+(d-1)/2$. Binary Vandermonde and reciprocity identify the two Gaussian terms, in order, with exterior powers of $U_{2v}$ of orders $u+i$ and $u-i$. By exterior duality we can replace the first order by
\[
                    l_*=\min(u+i,\,u+d-i)\le v .
\]
When $i<u$, the difference telescopes over the successive differences of exterior powers for $u-i+1\le l\le l_*$. Every index is at least two. As $v\le H$, (1) and the odd parity of $Z_i$ prove the comparison.

For $i=u$ we use [Odd.md, Sections 1–2](../common-roots/Odd.md). The expression is $Z_u(G(2u,d)-1)$. The quadratic invariant of $U_{2u}$ and odd $d$ give an inclusion of $U_{2u}$ in $G(2u,d)$. The multiplication estimate $Z_u U_{2u}\succeq Z_u$ applies since $a-2u-c_n\ge1$. The separation of this endpoint is necessary. For instance $U_1(U_{2v}-1)$ fails to be genuine for $v\ge2$.

## 3. Integer certificate

With $x$ counting two downward weight steps in the sense that $x=z^{-2}$, let $B_l$ be the Gaussian polynomial for the $l$ by $2v+1-l$ rectangle. For (1) the centered difference has coefficient list
\[
             B_l(x)-x^{v+1-l} B_{l-1}(x).
\]
The shift is half the difference of the degrees. [parity.py](parity.py) computes $B_l$ successively, multiplying by $1-x^{2v+2-l}$ and dividing by $1-x^l$ by the coefficient recursion. Symmetry and the required parity inequalities are checked through the center with exact integers. The run through $v=128$ checks 8,128 differences and 23,075,392 coefficients through their centers. A second calculation by the Gaussian Pascal recurrence and direct string convolution checks the translation for $v\le12$. See [parity.txt](parity.txt).

Equation (1) for all $v,l$ would suffice to remove the cutoff in this theorem. That implication alone would still require the hypotheses on the tail and its parity.
