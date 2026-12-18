# The second row $a+2$ when the first two rows are close

Local ordinary Foulkes research draft, 13 December 2026. Independent review pending. Characteristic zero.

**Theorem 7.** Suppose $a\ge2$, $b=a+d$, $d=1$ or $2$, and $\lambda\vdash ab$ satisfies
\[
          \lambda_2=W=a+2,\qquad N=\lambda_1-W,\qquad 6N\le a .
                                                                    \tag{27}
\]
Then $[s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a]$. There is no height or parity condition. In particular the bound on $N$ grows linearly.

The proof gives positive stable expressions for the difference. For even $W$ we use ordinary two-dimensional orthogonal invariants. For odd $W$ the relevant large part of the complementary source is a column, and extracting it gives a different formula involving the Koszul complex.

## 1. Preparations

We may take $\ell(\lambda)\le a$ by Pieri, padding to $a$ parts. As in [Complement.md](Complement.md), put
\[
       \sigma=(W-\lambda_a,\ldots,W-\lambda_2),\quad
       \mu=(W^d,\sigma),\quad q=2-d.
\]
Discard zeros. In particular $|\sigma|=qa+N$, $|\mu|=2b+N$. Denote the source and target multiplicities by $S,T$. Use
\[
   \mathcal S[A]=\sum_{i\ge0}h_i[A],\quad
   \mathcal L[A]=\sum_{i\ge0}e_i[A],\quad E(X)=\prod_{x\in X}(1-x).
\]
Here $\mathcal L$ is the exterior algebra, with positive signs. Write $\mathcal P=\mathcal S$ if $W$ is even and $\mathcal P=\mathcal L$ if $W$ is odd. Use $v$ to count sites and $z$ to count excess degree over the minimum.

By (26) of [Corrections.md](Corrections.md), the two quantities are given by the same recipe
\[
 [s_\xi(X)v^j z^N]\ E(zX)
       \mathcal P\left[v\sum_{i\ge0} z^i h_{c+i}(X)\right],
 \quad (j,c,\xi)=(a,q,\sigma)\ \text{or}\ (b,2,\mu).              \tag{28}
\]
Each $h_{c+i}$ contributes $c+i$ boxes, so the stated excess degree follows by homogeneity. Use sufficiently many letters, with coefficient extraction in the degree completion.

At $d=1$, if $S>0$ then $\sigma$ contains a row of length at least $a-N$ for even $W$, or a column of height at least $a-N$ for odd $W$. Indeed every term of (28) has at least $a-N$ sites of degree one, giving $h_j$ or $e_j$ for some $j\ge a-N$ as a factor, and the other factors cannot remove any boxes. Hence, after removing the first row or column respectively, the remaining shape $\nu$ has size
\[
                            U=|\nu|\le 2N .                       \tag{29}
\]
We can assume (29), since otherwise the comparison is automatic. At $d=2$ take $\nu=\sigma$, $U=N$. Then for odd $W$ at least $a-N\ge2$ scalar sites would have to occur in the exterior algebra, so $S=0$.

When extracting the first $r$ rows of a shape $(\theta,\nu)$ with a separate $r$-letter alphabet $Y$ before the letters $X$, use the cross factor $E(XY^*)=\prod_{x,y}(1-x/y)$ and extract the $\mathrm{GL}(Y)$ label $\theta$ and the $X$ label $\nu$. This is the Weyl alternant split into three factors. In one letter $y$ one may set $y=1$ when the remaining exponents fix the degree. For removal of the first column use the same rule after the Schur involution $\omega$ and apply $\omega$ back on $X$ only. Equivalently split off one odd letter $u$, using
\[
                 \prod_{x\in X}(1+x/u)^{-1}                      \tag{30}
\]
as the cross factor. Under this splitting $h_j$ on the whole alphabet becomes $h_j(X)+u h_{j-1}(X)$ and $E(zX)$ acquires $(1+zu)^{-1}$. In the outer exterior algebra the summands involving $u$ now use the symmetric algebra. To check the rule, the extra power sum in degree $m$ is $(-1)^{m-1}u^m$. It changes the sign on exactly the odd-letter term in the exterior-algebra logarithm at even $m$. These rules also apply after removing an ordinary row first, treating the other letters as coefficients.

## 2. Even $W$, source

For $d=1$ write $\sigma=(W-t,\nu)$, where $t=U+2-N\ge0$. In (28) split off the first letter and set it to one. The scalar site in the degree-one group contributes $(1-v)^{-1}$. At fixed $z^N$ and $X$-degree $U$ every other term uses at most $N+U\le a$ sites, counting the positive-excess sites and the degree-one $X$ sites. Thus we can drop the scalar factor and set $v=1$. The cross factor $E(X)$ cancels $\mathcal S[X]$ from the other degree-one sites. The factor $(1-z)E(zX)$ cancels the scalar and linear terms in the alphabet $z h_2(1+X)$. It follows that
\[
 S=[s_\nu(X) z^N]\ \mathcal S\left[
           z h_2(X)+\sum_{i\ge2} z^i \sum_{j=0}^{i+1}h_j(X)
                                         \right].               \tag{31}
\]
For $d=2$ put $t=0$. There is a scalar site in degree zero, with at most $N$ nonscalar sites. Cancelling $E(zX)$ gives instead
\[
 S=[s_\nu(X)z^N]\ \mathcal S\left[\sum_{j\ge2} z^j h_j(X)\right].
                                                                    \tag{32}
\]

## 3. Even $W$, target

In both cases $\mu=(W,W-t,\nu)$. Split off two letters $Y$, so the cross factor is $E(XY^*)$. The pure binary degree-two sites have character
\[
       \mathcal S[v h_2(Y)]
          =\sum_{\beta\text{ even},\,\ell(\beta)\le2}
                       v^{|\beta|/2}s_\beta(Y).
\]
An even partition has all parts even. This identity follows by triangular elimination on symmetric matrices, as in Section 2 of Complement. We may omit $v$ everywhere in the binary extraction. Indeed the total weight in $Y,X$, counting any negative powers, is twice the site count plus the $z$ degree, with cross factors of degree zero. Thus the required coefficient automatically has site count $b$.

Let $R$ denote the remaining series, with the binary quadratic factor removed, including the cross factor. Extraction of $(W,W-t)$ in $\mathcal S[h_2(Y)] R$ equals extraction of $\det(Y)^W$ after tensoring with $h_t(Y)$, by duality since $\det^W\otimes(\operatorname{Sym}^tY)^*$ has label $(W,W-t)$. Equivalently one sums, in $h_t(Y)R$, all rational $\mathrm{GL}_2$ labels of two even parts whose largest part is at most $W$. Indeed these labels are exactly $(W-\beta_2,W-\beta_1)$.

The last bound is automatic at the coefficient sought. In $R$ the pure or mixed sites of positive excess have total positive $Y$ degree at most $3$ per unit of $z$ degree, also allowing for $E(zY)$. Mixed quadratic sites add at most $U$ more, since each carries an $X$ letter. The cross factor adds only inverse $Y$ letters. Including $h_t$, the first weight is thus at most $3N+U+t\le6N+2\le W$. This also bounds the highest weight of each constituent, by considering monomials before taking signed sums.

The sum of all these even-label multiplicities is exactly the dimension of the invariants under the complex orthogonal group $\mathrm O_2$ on $Y$. Indeed the rational label $(m,n)$ is $\det^n\operatorname{Sym}^{m-n}Y$. In isotropic coordinates the special orthogonal torus has weights $1,-1$, so a fixed line exists if $m-n$ is even. Reflection swaps the coordinates and acts on that line by $(-1)^n$. This verifies the identity also for negative $n$.

On restriction to $\mathrm O_2$ the mixed quadratic factor $\mathcal S[XY]$ cancels $E(XY^*)$. Write $V_i$ for the two-dimensional span of the pure isotropic powers of degree $i>0$. We have $\operatorname{Sym}^2Y=1+V_2$ and $\operatorname{Sym}^3Y=Y+V_3$. Thus $E(zY)E(zX)$ cancels $Y$ and $X$ in the $i=1$ alphabet. We conclude
\[
\begin{split}
 T&=[s_\nu(X)z^N]
       \left(h_t(Y)\,\mathcal S[\mathcal A]\right)^{\mathrm O_2},\\
 \mathcal A&=h_2(X)
     +z\left(V_3+V_2 X+Y h_2(X)+h_3(X)\right)\\
 &\hspace{20mm}+\sum_{i\ge2} z^i \sum_{j=0}^{i+2}
                         h_{i+2-j}(Y)h_j(X).                    \tag{33}
\end{split}
\]
The invariant functor here acts on the $Y$ factor alone. The computations with infinite series are finite at fixed $N,U$ after separating the pure quadratic factor.

## 4. The even comparison

For $d=1$, take a multidegree in the generator types of (31). In (33) there is a corresponding type for each, with extra factor $\operatorname{Sym}^{i+2-j}Y$ at $(i,j)$ including $(1,2)$. In this extra factor take a trivial line for $i+2-j$ even, or $Y$ for $i+2-j$ odd, by multiplication by powers of the invariant quadratic. If a type of the latter kind is used $m$ times, the Cauchy summand
\[
                  \operatorname{Sym}^m Y
                     \otimes\operatorname{Sym}^m(h_j(X))
              \ \subseteq\ \operatorname{Sym}^m(Y\otimes h_j(X))
\]
retains the desired $X$ representation. With the factor $h_t(Y)$, the total symmetric degree on these retained binary factors is even, since modulo two it is
\[
                    t+\sum_{i,j}m_{ij}(i+2-j)
                      \equiv t+N-U\equiv0 .
\]
Their tensor product therefore contains an orthogonal invariant. Indeed the product map onto the full symmetric power is onto, that power contains a power of the invariant quadratic, and the representations are semisimple. Distinct multidegrees remain distinct in (33). This proves the desired inclusion.

For $d=2$, the generator $h_2(X)$ of (32) is available at $z$ degree zero in (33), and each $h_j(X)$ for $j\ge3$ at $z$ degree $j-2$. For each generator used, multiply by one copy of the invariant in $z^2 h_4(Y)$. This restores the missing degree two. The resulting polynomial-algebra map is injective because the original generators occur in separate summands and the extra scalar generator records the number used. This proves the even case.


## 5. Odd $W$, adjacent case

Here $d=1$, since the other case has zero source. Let $\nu$ be obtained from $\sigma$ by **deleting its first column** and use (29). Split off the odd letter $u$ in the source, setting $u=1$ by homogeneity. The symmetric scalar from that odd letter contributes $(1-v)^{-1}$. The other sites use at most $N+U$ factors of $v$, so drop the scalar and set $v=1$. The exterior factor $\mathcal L[X]$ cancels (30). The factor $E(zX)$ cancels the symmetric algebra on $z X$ from the odd-letter part of the quadratic sites. We obtain
\[
  S=[z^N s_\nu(X)]\ \frac{1}{1+z}
         \mathcal L[\mathcal B_0]\mathcal S[z\mathcal B_0],
          \qquad
       \mathcal B_0=\sum_{i\ge1} z^i h_{i+1}(X).                 \tag{34}
\]

For the target first split off the ordinary letter $s$ for the row $W$, then the odd $u$ for the first column of $\sigma$, setting $u=1$. The required ordinary exponent is $W=b+1$. The two cross factors and the centering factor are
\[
        \frac{E(X/s)}{1+1/s}\prod_{x\in X}(1+x)^{-1},
        \qquad \frac{(1-zs)E(zX)}{1+z}.
\]
Here $(1+1/s)^{-1}$ is expanded in inverse powers of $s$. In degree two the letter $su$ supplies the symmetric scalar factor $(1-vs)^{-1}$. All remaining sites number at most $N+U+1$ since every other quadratic uses an $X$ letter except $s^2$, which can occur only once in the exterior algebra. This is at most $b$. Remove $(1-vs)^{-1}$, set $v=s^{-1}$ on the remaining sites, and extract exponent $W-b=1$ in $s$. This follows by using $b-m$ copies of $su$ for any term with $m$ other sites. The omitted $u$ exponent is forced by the required total degree. Only finitely many inverse powers of $s$ enter the extraction.

The remaining quadratic factors are
\[
                 (1+s)\mathcal L[X]\mathcal L[s^{-1}h_2(X)]
                                         \mathcal S[X/s].
\]
Their product with the cross factors is $s\mathcal L[s^{-1}h_2(X)]$. This uses $(1+s)/(1+1/s)=s$ as an identity of Laurent series at infinity. The ordinary exponent still to extract is zero. For $i\ge1$ the two site alphabets with excess $i$ are
\[
   \text{exterior: }\quad z^i\sum_{j=0}^{i+2} s^{i+1-j}h_j(X),
  \qquad
   \text{symmetric: }\quad z^i\sum_{j=0}^{i+1} s^{i-j}h_j(X).
\]
The factors $(1-zs)E(zX)$ cancel the $j=0,1$ terms of the $i=1$ symmetric alphabet. Its $j=2$ term is $z$ times the remaining quadratic alphabet $s^{-1}h_2(X)$. Every subsequent symmetric alphabet is $z$ times the preceding exterior one. Consequently
\[
\begin{split}
 T&=[z^N s^0 s_\nu(X)]\ \frac{1}{1+z}
                   \mathcal L[\mathcal B]\mathcal S[z\mathcal B],\\
 \mathcal B&=s^{-1} h_2(X)+
           \sum_{i\ge1}z^i\sum_{j=0}^{i+2}s^{i+1-j} h_j(X).     \tag{35}
\end{split}
\]
Its subalphabet of exponent zero in $s$ is precisely $\mathcal B_0$.

It remains to justify positivity after division by $1+z$. For a vector space $A$ the part of positive total multiplicity $m$ of $\mathcal L[A]\mathcal S[zA]$ is
\[
       \sum_{i=0}^m z^i\bigwedge^{m-i}A\otimes\operatorname{Sym}^i A .
\]
It is $1+z$ times a polynomial with genuine representation coefficients. Indeed these terms, in order, form the positive-degree strand of the exact Koszul complex. The image of each differential contributes once at each of two adjacent powers, by exactness. This can also be verified by the contraction homotopy using exterior multiplication and symmetric differentiation whose anticommutator with the Koszul differential is $m$ times the identity.

Split (35) by multiplicities for each individual alphabet $s^c z^i h_j(X)$. Those using only $\mathcal B_0$ give exactly (34). For every other multidegree choose one occupied type outside $\mathcal B_0$. Its positive multiplicity supplies $1+z$ by the preceding identity, with $s^c z^i$ contributing just its fixed total power on that strand. The remaining factors are genuine. Taking the constant term in $s$ and extracting $z^N s_\nu(X)$ preserves nonnegativity. This proves $T\ge S$ and finishes Theorem 7.


## 6. Consequence at every gap and tests

For $b>a+2$ one can first decrease $b$ to $a+2$ keeping the tail fixed, as in Section 2 of [Reduction.md](Reduction.md). Thus at any gap, (27) only needs to hold for the adjusted first row at $b'=\min(b,a+2)$. The reason is that the source is constant for $b\ge a+2$, while multiplication by the first pure generator keeps all target copies independent. The adjusted row is valid by the length bound.

Combining with Theorem 6 of [Complement.md](Complement.md) gives another consequence. For $a$ sufficiently large, $\lambda_2=a+2$ and arbitrary $b>a$, the comparison holds if the number $r$ of rows shorter than $a+2$ in positions $2,\ldots,a$ (including zero padding) satisfies
\[
                         r+2\le(\log(a/6))^{1/3}.
\]
Indeed reduce as above. For $N\le a/6$ use Theorem 7. Otherwise $p=r+d$ satisfies (19), since $d\le2$, $q\le1$ and $p\ge2$ (the case $r=0$ would force $N=0$). This does not address unboundedly many shorter rows outside the stated range when $N>a/6$.

[stable.py](stable.py) expands the positive formulas, including the reflection trace in the even case, and independently computes ordinary coefficients by (18). The 86 in-range comparisons in [stable.txt](stable.txt) all agree. For example at $(a,b)=(19,20)$, $N=3$ and $\nu=(3,3)$ in Section 5 the coefficients are $1$ and $12$. In the 175 deliberately out-of-range tests there are 83 mismatches. At $(a,b)=(4,5)$, $N=1$, $\nu=(2)$ the stable predictions are $1,2$ and the actual coefficients are $1,1$. Thus dropping the cutoff from the character identities is invalid. These mismatches are not counterexamples to the ordinary inequality.

