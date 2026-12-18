# Three rows with third part three

Research draft, 13 December 2026. Independent review pending. All representations are over the complex numbers.

**Theorem.** Let $A\ge B\ge3$ and $A+B+3=ab$, $1\le a\le b$. Then
\[
           [s_{(A,B,3)}]h_a[h_b]\le [s_{(A,B,3)}]h_b[h_a].
\]
This is an individual ordinary comparison for every gap. It places no restriction on the difference between the first two rows.

The cases $a\le2$ follow from the horizontal strip rule for the tensor power, and $a=b$ gives equality. Assume $3\le a<b$. Write $p=a-1$, $r=b-1$, $d=b-a$, $N=a+b$. For the binary special linear group use
\[
 [j]=\frac{z^j-z^{-j}}{z-z^{-1}},\qquad
 U_j=\operatorname{Sym}^j\mathbb C^2,\qquad
 G(i,j)=\operatorname{Sym}^j U_i=\frac{[i+j]!}{[i]![j]!}.
\]
Here we use the same symbol for a representation and its character, with $[j]=U_{j-1}$ for positive $j$ and $[-j]=-[j]$. Factorials are products of consecutive positive brackets beginning at one. The Gaussian formula for $G$ follows from the weights of $U_i$.

## 1. Exact difference

Use the binary letters $z,z^{-1}$ and an ordinary third letter $x$. Take the coefficient of $x^3$ after multiplying by the two cross factors $(1-zx)(1-x/z)$ of the Weyl denominator. For $h_l[h_c]$ with $c,l\ge3$ the result is
\[
\begin{split}
 V(l,c)={}&G(c,l-1)\big([c-2]-[2][c-1]+[c]\big)\\
          &+G(c,l-2)\big([c][c-1]-[2]G(c-1,2)\big)
             +G(c,l-3)G(c-1,3)\\
         ={}& G(c,l-3)G(c-1,3)-[2c]G(c,l-2).
\end{split}
\]
Indeed the inner symmetric power splits into $x^j U_{c-j}$, and the first three positive degrees distribute among one, two or three factors. The first parenthesis vanishes and the second equals $[c]([c-1]-[c+1])=-[2c]$.

The ordinary difference is the multiplicity of $U_{A-B}$ in $V(b,a)-V(a,b)$, by the remaining binary factor of the Weyl denominator. Homogeneity fixes $A+B$. It suffices to prove that this entire binary character is genuine.

Use temporarily the rational expression
\[
                   R=\frac{[N-3]!}{[a-1]![b-1]!}.
\]
After division by $R$, the contribution from the terms with three factors is
\[
 \frac{[b-1][a+1][b-2][a+2]-[a-1][b+1][a-2][b+2]}{[2][3]}.
\]
For $j=1,2$ the difference
$[b-j][a+j]-[a-j][b+j]$ equals $[d][2j]$. Subtract the two products one pair at a time and use
$[b-2][a+2]-[a-1][b+1]=[3][d-1]$ and $1+[4]/[2]=[3]$.
The last display becomes $[d]([a-1][b+1]+[d-1])$.

The two-factor terms after division by $R$ contribute
\[
 -[N-2]\big((z^a+z^{-a})[b-1]-(z^b+z^{-b})[a-1]\big)
                       =-[N-2][2][d].
\]
Using $[a-1][b+1]-[2][N-2]=[a-3][b-1]$ gives
\[
 \boxed{\displaystyle V(b,a)-V(a,b)=
                 [d]\big([p-2][r]+[d-1]\big)R.}                     \tag{1}
\]
All the bracket identities here follow by expanding the two monomials of each numerator.

## 2. Eliminate the denominator

We have $[r]R=G(p,r-1)$ and $[p]R=G(p-1,r)$. Thus at $d=1$ the first term alone gives the claim, and at $d=p$ the second term of (1) is $[d-1]G(p-1,r)$.

For the other gaps use the elementary identity
\[
 [r-p][t]=[r][t-p]+[p][r-t]
\]
at $t=d-1$. Then (1) is exactly
\[
 \boxed{\displaystyle
      \big([d][p-2]+[d-p-1]\big)G(p,r-1)+[p+1]G(p-1,r).}          \tag{2}
\]
For $d\ge p+1$ both terms are genuine. For $2\le d\le p-1$, the first parenthesis removes one copy of $[p+1-d]$ from $[d][p-2]$. That copy exists by Clebsch–Gordan. In detail, the string lengths are $d+p-3-2j$ for $0\le j<\min(d,p-2)$, and $j=d-2$ is in range. This proves the theorem.

Neither coprimality nor any unimodality statement about $R$ is required. Formula (2) only treats a single three below the first two rows, with no ones or twos after it.


## 3. Reproduction

Run `python3 -B three.py` with this directory and its neighbors as supplied in the review archive. [three.py](three.py) checks the cleared Laurent identities for (1) and (2) with $z,z^a,z^b$ represented by independent indeterminates. It then checks 528 binary comparisons with $3\le a\le24$, $1\le b-a\le24$. Of those, 132 are also checked via transverse involution and 42 by an ordinary cycle computation. See [three.txt](three.txt).

