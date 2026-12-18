# Three rows with third part four

Research draft, 13 December 2026. Characteristic zero. Independent review pending. The argument uses exact identities of binary characters. It concerns three rows, a different condition from the full-length hypothesis of [Width-four.md](../root-contraction/Width-four.md).

**Theorem.** For $1\le a\le b$ and $A\ge B\ge4$ with $A+B+4=ab$,
\[
               [s_{(A,B,4)}]h_a[h_b]\le [s_{(A,B,4)}]h_b[h_a].
\]

For $a\le4$ use the known theorem summarized by [Ikenmeyer, introduction and Corollary 1.4](https://arxiv.org/pdf/1509.04957#page=2). Equality holds at $a=b$. Assume $5\le a<b$ and set
\[
        p=a-1,\qquad r=b-1,\qquad d=b-a,\qquad N=a+b.
\]
Use the bracket $[j]=(z^j-z^{-j})/(z-z^{-1})$ and the centered Gaussian character $G(i,j)=[i+j]!/([i]![j]!)$ of [Three.md](Three.md). In particular $[0]=0$. Write $H(j)=G(2,j-1)=[j][j+1]/[2]$ for $j\ge1$.

## 1. The third-letter coefficient

As in [Three.md](Three.md), use $z,z^{-1},x$ and multiply by $1-[2]x+x^2$. For $h_l[h_c]$ the coefficient of $x^4$ is
\[
 V(l,c)=G(c,l-4)G(c-1,4)
       +G(c,l-3)\big([c-1]G(c-1,2)-[2]G(c-1,3)\big).
\]
Indeed, grouping according to the number of factors of positive $x$ degree, the one-factor part vanishes by $[c-3]-[2][c-2]+[c-1]=0$. The two-factor part vanishes by
\[
 [c][c-2]+G(c-2,2)-[2][c][c-1]+G(c-1,2)=0,
\]
using $G(c-2,2)+G(c-1,2)=[c]^2$. The remaining two parts are the displayed terms. The desired multiplicity difference is the multiplicity of $U_{A-B}$ in $D=V(b,a)-V(a,b)$.

## 2. Positive identities

Put
\[
 X=G(p-1,r-1),\quad Y=G(p-2,r),\quad Z=G(p,r-2),
 \qquad W=G(p-1,p+1).
\]
All four are genuine binary characters. The following identities are checked in Section 3.

**For $d\ge4$ and $p\ge4$**, the identity is $4D=XF+YJ+ZK$, where
\[
\begin{split}
 F={}&2[2][p-4][p+2d+1]+4H(d-3)+2H(d)[3]+2H(d+3),\\
 J={}&[d-2]+[d-1][2r-2]+2[d][2r-1]+H(p)[d-4]+H(d-3)[p+r],\\
 K={}&[d-2]+3[p-4][r-3]+[p-2][r-1]+3H(p-3)[d-4].
\end{split}
\]
All terms are genuine. Nonnegativity of the multiplicities in $4D$ implies the same in $D$.

**For $d=3$ and $p\ge7$** use
\[
 D=X\big([p-7][p+3]+H(p-1)\big)+Y[3][2p+5]
                     +Z\big([3][2p-3]+H(3)\big).
\]

**For $d=2$ and $p\ge7$** use
\[
 D=X\big([p-5][p+3]+H(3)\big)+Y[2][2p+3]+Z[2p-2].
\]

**For $d=1$ and $p\ge7$** there are two identities. When $p$ is even use
\[
 D=X\big([2p-3]+[2p-7]\big)+Y\big(H(p-4)-[3]-[7]\big)+W[p].
\]
When $p$ is odd use
\[
 D=X[2p-1]+Y\big(H(p-4)-[1]\big)+W\big([p-2]+[p-6]\big).
\]
The differences multiplying $Y$ are genuine by the decomposition
\[
                  H(p-4)=\sum_{j\ge0,\ 2p-9-4j>0}[2p-9-4j].
\]
This follows by expanding the quotient $[p-4][p-3]/[2]$, or by taking the symmetric square of $U_{p-5}$ and using Clebsch–Gordan. For even $p\ge8$ the last two lengths are $7,3$, and for odd $p\ge7$ the last is $1$.

## 3. Identity verification and the nine small cases

Take $R=[N-4]!/([p]![r]!)$. By the Gaussian factorial formula,
\[
 \frac{V(b,a)}{R}
   =\frac{[b-1][b-2][a+1]}{[2][3][4]}
    \left([b-3][a+2][a+3]
           +[N-3][4]\big([3][a-1]-[2][a+2]\big)\right).
\]
Interchange $a,b$ to get the other term of $D/R$. The ratios of $X,Y,Z$ to $R$ are respectively $[p][r],[p][p-1],[r][r-1]$. For $d=1$, $W/R=[p][2p]$.

These substitutions reduce all five identities to finite Laurent polynomial identities. More explicitly, let $J_i=z^i-z^{-i}$, substitute $[i]=J_i/J_1$ and clear the common denominator $J_1^5 J_2 J_3 J_4$ after dividing by $R$ and scaling both sides to $4D$. In the first identity use independent indeterminates $v,u$ for $z^p,z^d$. In the other four use $v$ for $z^p$ and specialize $z^d$ at the indicated gap. The function **verify** in [four.py](four.py) expands both sides in the integer Laurent ring and checks equality of all coefficients. The numbers of nonzero monomials on either side are, in order, 112, 84, 71, 62 and 62. Both adjacent identities hold formally before restricting parity. Parity is used for the positivity argument.

The remaining pairs have $5\le a\le7$ and $1\le d\le3$. The function **finite** computes $D$ from Section 1 for these nine cases, and checks that its coefficients at weights $i$ minus those at $i+2$ are nonnegative for all $i\ge0$. For reproducibility the Gaussian routine uses $G(i,j)$ as a centered coefficient list in descending weights by steps of two. In uncentered notation its recursion is $g(i,j)=g(i-1,j)+q^i g(i,j-1)$ with boundary value one. Tensor product is convolution. The dimensions of the nine differences, with rows in increasing $a$ and columns in increasing $d$, are
\[
 \begin{pmatrix}
 224&980&2790\\
 1554&6396&17919\\
 8910&35970&100815
 \end{pmatrix}.
\]
This completes the verification.

The candidate decompositions were found by searching positive combinations of products on samples. The proof uses only the exact identities, the elementary positivity checks and the nine finite comparisons. Run `python3 -B four.py` from this directory with its neighbors from the archive. [four.txt](four.txt) includes an additional 331 specializations, 80 comparisons with transverse involution and 25 comparisons by ordinary cycle traces independent of the displayed formulas.

