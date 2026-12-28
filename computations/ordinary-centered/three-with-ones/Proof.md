# A three followed by arbitrarily many ones at every gap

Research draft, 28 December 2026. We work over the complex numbers. This is a proposed proof with finite exact calculations. Independent mathematical review is pending.

**Theorem.** For $1\le a\le b$ and
$$
                 \lambda=(P,Q,3,1^{k-1})\vdash ab,\qquad P\ge Q\ge3,\quad k\ge1,
$$
the ordinary Foulkes difference
$$
                         [s_\lambda]\big(h_b[h_a]-h_a[h_b]\big)
$$
is nonnegative. For $a<b$ and $2\le k\le a-2$, the first positive difference as $Q$ increases occurs at
$$
                              Q=a+\binom{k-1}{2},
$$
and is one there.

The argument keeps the first two rows as a binary character. We express the product of this character with the standard representation as a sum in several ways. The main issue is to divide out that representation while preserving nonnegative multiplicities. A second-difference bound for Gaussian polynomials supplies the required divisions over the whole parameter range.

The diagonal gives equality. If $k>a-2$ the source vanishes by horizontal Pieri applied to the tensor power with $a$ factors. The case $k=1$ follows from [Three rows with third part three](../super-characters/Three.md). Henceforth put
$$
        d=b-a\ge1,\qquad 2\le k\le a-2,\qquad X=a-k,\quad Y=b-k=X+d.
$$

## 1. Keeping both top rows

Write $U_j=\operatorname{Sym}^j\mathbb C^2$ and use the binary special linear group. The character notation is
$$
 [s]=\frac{z^s-z^{-s}}{z-z^{-1}},\qquad [s]!=\prod_{i=1}^s[i],\qquad
 G(m,n)=\frac{[m+n]!}{[m]![n]!}.
$$
For $s\ge1$ we have $[s]=U_{s-1}$, with $[0]=0$ and $[-s]=-[s]$. For $m,n\ge0$ the Gaussian is the character of $\operatorname{Sym}^n U_m$ by counting weights. Set a Gaussian with a negative index to zero. A genuine character has nonnegative integer multiplicities.

Use the binary letters $z,z^{-1}$ and transverse letters $W$. Multiply the plethysm difference by $\prod_{w\in W}(1-zw)(1-w/z)$ and extract a transverse Schur coefficient. Denote the result at $(2,1^{j-1})$ by $T_j$ and at $(3,1^{j-1})$ by $D_j$. The multiplicity of $U_{P-Q}$ in $D_k$ gives exactly the ordinary difference in the theorem. Indeed the displayed factors account for the cross roots of the Weyl denominator. Transverse Schur extraction accounts for the roots within $W$. Taking weight $P-Q$ minus weight $P-Q+2$ handles the one binary root. Homogeneity fixes $P+Q$, and we use this extraction for dominant tuples.

For purposes of calculation make the substitution
$$
                 p_i(W)\longmapsto y^i+(-1)^{i-1}x^i.
$$
A nonempty transverse Schur function vanishes unless its diagram is a hook $(r,1^{j-1})$, when it becomes $(x+y)x^{j-1}y^{r-1}$. Indeed the ordinary one-letter subshape must be a row and the skew complement a vertical strip. The two possible subshape lengths are $r$ and $r-1$. The cross factors become $(1-[2]y+y^2)/Q_0(x)$ with $Q_0=1+[2]x+x^2$.

For inner degree $c$ the outer generating series after this substitution, before cross multiplication, is
$$
 \prod_{i=0}^{c}\prod_{\alpha\text{ weight of }[c-i+1]}(1-s y^i z^\alpha)^{-1}
 \cdot
 \prod_{i=0}^{c-1}\prod_{\alpha\text{ weight of }[c-i]}(1+s x y^i z^\alpha).
$$
This follows by expanding the power-sum logarithm. A term involving the odd letter acquires $(-1)^{h-1}$ at the $h$th power sum, giving the exterior factors. The coefficient at $s^n x^j y^0$ is
$$
 B(c,n,j)=\frac{[c+n-j]!}{[c-j]![n-j]![j]!}
$$
for $0\le j\le\min(c,n)$, zero otherwise. This is $G(c,n-j)$ times the $j$th exterior power of $[c]$, computed by picking $j$ weights in the string. It is symmetric in $c,n$. Thus the difference at $y^0$ vanishes, including all one-column tails.

The coefficients at $s^n x^k y$ and $s^n x^k y^2$ are respectively
$$
\begin{aligned}
 L(c,n,k)&=[c]B(c,n-1,k)+[c-1]B(c,n-1,k-1),\\
 F(c,n,k)&=\frac{[c][c+1]}{[2]}B(c,n-2,k)+[c-1]B(c,n-1,k)\\
          &\quad+[c][c-1]B(c,n-2,k-1)+[c-2]B(c,n-1,k-1)\\
          &\quad+\frac{[c-1][c-2]}{[2]}B(c,n-2,k-2).
\end{aligned}                                                                 \tag{1}
$$
For example, the last term takes two exterior factors with $i=1$. Put $\Delta L=L(a,b,k)-L(b,a,k)$, and similarly for $F$. Use $w_0=w_2=1,w_1=[2]$ and put $T_j=D_j=0$ for $j\le0$. Then
$$
 \begin{aligned}
  \Delta L&=\sum_{i=0}^2 w_i T_{k-i},\\
  [2]\Delta F&=\sum_{i=0}^2 w_i\big([2]D_{k-i}+[2]^2T_{k-i}+[2]T_{k+1-i}\big).
 \end{aligned}                                                                 \tag{2}
$$
Here $T_{k+1-i}$ comes from the other monomial of the same hook. In particular it is needed at the initial coefficient $k=0$.

## 2. Character formulas

We use the following additional character for $W>H\ge r\ge1$,
$$
 C(H,W,r)=\frac{[W-H][H+W-r]!}{[H][W][H-r]![W-r]![r-1]!}.
$$
It is genuine at even $W-H$ by the [exterior transfer](../even-gap-transfer/Proof.md#3-one-map-at-all-twists). Equivalently it is the restriction of a symplectic character in this range, as shown in [the hook recurrence](../hook-recurrence/Proof.md#3-the-classical-group-behind-the-even-gap).

The first equation of (2) gives
$$
              T_k=\frac{[d][a+b-k-1]!}{[a][b][X-1]![Y-1]![k-1]!}
                      \qquad(1\le k\le a-1).
$$
Our first expansion for the second equation is
$$
\begin{aligned}
 [2]D_k={}&[Y][d-3]G(b-1,X-1)G(Y-1,k-1)\\
 &+[k-3][d-1]G(b-1,X)G(Y-1,k-1)\\
 &+[2][k-1]G(b,X-1)G(Y,k-1)\\
 &+[X-2][d+1]G(a-1,Y-1)G(X-1,k-1)\\
 &+[2][X+1]G(a,Y-2)G(X,k-1)\\
 &+[k-1][d-1]G(a-1,Y)G(X-1,k-1).
\end{aligned}                                                                 \tag{3}
$$
One can change expansions to make individual terms divisible in the character ring. The appendix gives all the expansions, with (3) as Table 1. Each table gives exactly $[2]D_k$ on its own. Tables 1 through 8 are identities at every $d\ge1$. Tables 9 and 10 specialize to $d=1$ and $d=2$ respectively.

### Verification as Laurent identities

Here are details for repeating the calculation without any interpolation in $a,b,k$. Put $M=a+b-k-2$ and divide by $[M]!/([X]![Y]![k]!)$. Write
$$
 B_0(t,e)=\frac{[t+e]!}{[t]!},\qquad
 R(m,l,r,j)=\frac{B_0(M,m)}{B_0(X,l)B_0(Y,r)B_0(k,j)} .
$$
Each $B_0$ is expanded first into consecutive brackets or their reciprocals. A reciprocal factorial at a negative index contributes zero through the factor $[0]$. After normalization, $B(a,b-h,k-j)$ and $B(b,a-h,k-j)$ are $R(2-h+j,j,j-h,-j)$ and $R(2-h+j,j-h,j,-j)$. The formula for $T_{k+e}$ becomes
$$
                    \frac{[d]}{[a][b]}R(1-e,-1-e,-1-e,e-1).
$$
For a Gaussian row $(\epsilon,h,t,i,j,L_1,L_2)$ as in the appendix, its contribution to $[2]D_{k+e}$ becomes
$$
 [L'_1][L'_2]B_0(y+k+t,i+j-t)
 \begin{cases}
 R(h-e,h-2-t-e,i-e,j+e),&\epsilon=0,\\
 R(h-e,i-e,h-2-t-e,j+e),&\epsilon=1.
 \end{cases}
$$
The primes denote $X\mapsto X-e$, $k\mapsto k+e$, with $d$ unchanged. The two Gaussian numerators and denominators cancel to these ratios. For the special rows $C_-,C_0,W_0$ at $e=0$, the factors before the two explicit strings normalize respectively to
$$
 \frac{[d][k][M+1][k-1]}{[a-1][b-1]},\qquad
 \frac{[d][k][X][Y]}{[a-1][b-1]},\qquad [d][k].
$$

In [expansions.py](expansions.py) each bracket index is a four-tuple for the affine form in $X,k,d,1$. The check clears the bracket denominators, pads the number of brackets with $[1]$ and convolves the two monomials of every bracket numerator in four independent Laurent variables. In (2) the two sides give 151 and 1,355 common terms respectively, using Table 1. The calculation holds from $k=0$ to $a-1$ for the first identity and from $k=0$ to $a-2$ for the second. Denominator brackets have positive indices throughout. In particular the factors coming from $1/[k+e-1]!$ make the nonpositive hook indices zero. The equations are triangular with newest unknowns $T_k$ and $[2]D_k$ of coefficient one. This verifies (3). Comparison with Table 1 at $e=0$ verifies each remaining table, first setting $d=1,2$ for Tables 9,10. The counts are in [expansions.txt](expansions.txt).

## 3. Dividing the expansions

For an even positive length $R$,
$$
                     \frac{[R][S]}{[2]}=\sum_{i=0}^{R/2-1}[S+R-2-4i].        \tag{4}
$$
Indeed $[R]/[2]$ is a step-four string of powers of $z$. This gives a genuine quotient when $S\ge R-1$. In particular any two even lengths suffice by taking the shorter for $R$. More generally, two factors supported entirely on odd weights suffice, by splitting each into even lengths. A Gaussian has odd weights if both its sides are odd.

If $R$ is positive even and $S$ positive odd, put $J=R-S-3$. An additional test from [central concavity, Section 1](../binary-concavity/Proof.md#1-a-division-consequence) is
$$
   \frac{[R][S]}{[2]}G(m,n)\ \text{is genuine if }\
             c_{j+2}\ge c_j\quad(0\le j\le J,\ j\ \text{even}),               \tag{5}
$$
where $mn$ is even and $c_j$ denotes the multiplicity of $U_j$ in $G(m,n)$. The proof pairs $U_j$ with $U_{j+2}$ up through the indicated range. Among the remaining strings in $[S]U_j$ one can pair all but the longest, whose length is at least $R-1$. The cited theorem supplies (5) when the smaller side is at least five, the larger at least 25, and $2J+4\le m+n$.

### The two smallest gaps

At $d=1$ use Table 9. After division it gives
$$
        D_k=[X-2]G(a-1,X)G(X-1,k-1)+[a]G(a+1,X-1)G(X+1,k-2).
$$
At $d=2$ use Table 10. Every row is immediate except the second when $X=2$. Group the first two rows in this case. After factoring out $G(1,k-1)$ the remaining character is
$$
\begin{aligned}
 [a]G(a-2,4)-G(a-1,3)
   ={}&[a-3][2a-6]+[a+2][2a-5]\\
     &+[8]G(a-4,3)+[a+8]G(a-4,4).
\end{aligned}
$$
This identity follows by multiplying by $[4]!$ and expanding the bracket numerators, as checked in [expansions.py](expansions.py). We have $a\ge4$.

### Choice at the remaining gaps

Assume $d\ge3$. Use the following disjoint choices.

| Gap | Further conditions | Table |
|---|---|---|
| odd | $k$ odd | 1 |
| odd | $k$ even, $d\ge a-1$, $X$ even | 4 |
| odd | $k$ even, $d\ge a-1$, $X$ odd | 5 |
| odd | $d\le a-2$, $k=2$ | 5 |
| odd | $d\le a-2$, $k\ge4$ even | 1 |
| even | $X$ odd, $k$ even | 2 |
| even | $X$ odd, $k$ odd | 3 |
| even | $X,k$ even, $d\ge a-1$ | 6 |
| even | $X,k$ even, $d\le a-2$ | 7 |
| even | $X$ even, $k$ odd, $k>d$ | 7 |
| even | $X$ even, $k$ odd, $k<d$ | 8 |

All explicit lengths are nonnegative on the chosen domains. Here are the checks for the rows that use only (4), literal factors $[2]$ and the odd-weight test. In the next table $G,H$ refer to the first and second Gaussian of a row. Digits 1 and 2 denote the first and second lengths. A two-symbol product uses two odd-weight factors. The letter $p_i$ takes the $i$th length as $R$ in (4), with the other length at least $R-1$. A star indicates a literal $[2]$. Zero strings always give zero. A circle marks a row treated below.

| Table and conditions | Witnesses in row order |
|---|---|
| 1, $k$ odd, $X$ even | $G2,12,*,12,*,12$ |
| 1, $k$ odd, $X$ odd | $12,12,*,G2,*,12$ |
| 1, $k$ even, $X$ even | $p_2,\circ,*,12,*,H2$ |
| 1, $k$ even, $X$ odd | $12,G2,*,\circ,*,\circ$ |
| 2 | $GH,G1,12,*,12,12,*,12$ |
| 3 | $*,H2,G1,H1,12,12,*$ |
| 4 | $12,p_1,p_2,*,p_1,GH$ |
| 5, $d\ge a-1$ | $p_1,*,*,p_2,p_2,p_2$ |
| 5, $k=2$, $d\le a-2$ | $p_1,*,*,\circ,\text{adjacent},*$ |
| 6 | $p_2,p_1,*,p_1,*$ |
| 7, $k$ even | $GH,*,*,*,GH,*,\circ,12$ |
| 7, $k$ odd | $\circ,*,*,*,\circ,*,\circ,p_1$ |
| 8 | $p_1,*,*,*,p_2,p_2,p_1$ |

The witnesses follow by substitution in the appendix. For Table 4 the third row uses $b\ge2a-1$ and for Table 6 the first row uses $X-2\le d+2$. In Table 7 the last row for odd $k$ uses $a-2\ge Y-1$ because $k>d$. In Table 8 use $k\le d-1$ and $b>X-2$. In Tables 7 and 8 all the $C$ factors have even gap. Consecutive lengths always work by (4). The function `printed()` in [witnesses.py](witnesses.py) also checks the length inequalities and parity witnesses on affine domains. For instance, Table 8 uses the base $(2,3,4)$ plus nonnegative even multiples of $(1,0,0),(0,1,1),(0,0,1)$. The check tests each inequality at the base and its slope in every direction.

For Table 5 with $k=2$ and $d\le a-2$ we have $X\ge3$. Its fourth row contains the factors $[d][X-3][X]$ because $G(X-1,1)=[X]$. At odd $X$ pair $[X-3]$ with $[X]$. At even $X\ge4$ the last two terms of $[X][X-3]/[2]$ in (4) are $[3]-[1]$ and the others are positive. Multiplication by $[d]$ absorbs the subtraction since $[3][d]$ contains $[d]$.

### The six rows using the multiplicity bound

In every remaining row let $R$ be the even length and $S$ the odd one. If $J<0$ then (4) suffices. Otherwise apply (5), using the following factors. The second column records the actual parity constraints, in addition to the table choice above.

| Table, row | Parities | $R$ | $S$ | $J$ | Gaussian |
|---|---|---|---|---|---|
| 1, 2 | $X,k$ even | $d-1$ | $k-3$ | $d-k-1$ | $G(b-1,X)$ |
| 1, 4 | $X$ odd, $k$ even | $d+1$ | $X-2$ | $d-X$ | $G(a-1,Y-1)$ |
| 1, 6 | $X$ odd, $k$ even | $d-1$ | $k-1$ | $d-k-3$ | $G(a-1,Y)$ |
| 7, 1 | $X$ even, $k$ odd | $Y$ | $d-3$ | $X$ | $G(b-1,X-1)$ |
| 7, 5 | $X$ even, $k$ odd | $X-2$ | $d+1$ | $X-d-6$ | $G(a-1,Y-1)$ |
| 7, 7 | $X$ even | $d-2$ | $X-1$ | $d-X-4$ | $G(a-1,Y)$ |

All six Gaussians have even weights. In these cases $d\le a-2$, including the odd-$k$ entries of Table 7 where $k>d$. The condition $2J+4\le m+n$ follows directly in all six rows by substituting $a=X+k$, $Y=X+d$ and $b=Y+k$. For instance in Table 7 row 1 it says $2X+4\le 2X+k+d-2$.

Suppose first that at least one of $X,k,d$ exceeds 25. The larger side of each displayed Gaussian is then at least 25. For Table 1 rows 4 and 6 we have $X\ge3$, $k\ge4$ and $Y\ge6$. For Table 7 row 5 we have $X\ge d+6$, and for row 7 we have $d\ge X+4$ and $a\ge d+2$. Thus the smaller side is at least five in each of these four rows. The remaining two need the following qualifications.

- In Table 1 row 2, $J\ge0$ implies $d\ge k+1$, hence $X\ge4$. At $X=4$ the odd gap must be $d=k+1$. Here $J=0$ and we use the other factor $G(Y-1,k-1)$, both of whose sides are sufficiently large. For $X\ge6$ use the displayed factor.
- In Table 7 row 1, if $X=2$ the first Gaussian is $[b]$ and it pairs directly with $[Y]$ in (4). If $X=4$, use $G(Y-1,k-1)$, since $k>d$ forces $k>25$ in the range at hand, $Y-1\ge7$ and $J=4$. For $X\ge6$ use the displayed factor.

This proves genuineness outside the finite box. Inside $2\le X,k\le25$, $3\le d\le25$, [witnesses.py](witnesses.py) runs the same tests, allowing either Gaussian and checking the multiplicity hypothesis directly at small sides. It leaves precisely 16 rows in the [output](witnesses.txt). Here are their $(X,k,d)$ values.

| Table, row | Triples |
|---|---|
| 1, 2 | $(4,4,5),(6,4,5),(6,4,7),(6,6,7)$ |
| 1, 4 | $(3,4,5),(3,6,3),(3,6,5),(3,10,3)$ |
| 7, 1 | $(4,5,4),(4,7,4),(4,7,6),(4,9,4),(6,5,4)$ |
| 7, 7 | $(2,6,6),(2,7,6),(2,9,6)$ |

For each of these the script multiplies the Gaussian polynomials and the two strings. On their coefficient list $a_i$ it performs division by $1+q$ using $b_i=a_i-b_{i-1}$ from $b_{-1}=0$, checking zero remainder, symmetry and nondecrease through the middle. This proves genuine division for the final terms. Hence $D_k$ is genuine throughout.

## 4. First positive difference

Set $Q_*=a+\binom{k-1}{2}$. A row of $[2]D_k$ of degree $h$ has formal starting point $Q=(ab-k-2-(h-1))/2$ after division at the highest power of $z$. Use the degree $mn$ of $G(m,n)$ and degree $s-1$ of a positive length $s$. For $d\ge3$ use Table 2 for all $k$ with no divisibility requirement on individual rows. Their starting offsets from $Q_*$ in order are
$$
                      d+k,\quad d+k+1,\quad 0,\quad d-1,\quad
                      k,\quad k-2,\quad X+k-2,\quad 1 .
$$
A vanished row is skipped. When $k=2$ row 3 vanishes and row 6 starts at zero offset. When $k\ge3$ only row 3 starts there. Its two lengths are positive. Thus exactly one leading monomial occurs with coefficient one. The same holds in Tables 9 and 10, in the second and first rows respectively. The negative string in Table 10 at $X=2$ lies strictly lower even after allowing for its sign. Consequently $D_k$ has highest weight $ab-k-2-2Q_*$ with multiplicity one. This weight is nonnegative since at $b=a+1$ it equals $a(a-1)-(k-1)^2-3$ and $a\ge k+2$. As $Q_*\ge3$, the assertion concerns a dominant shape and proves the last part of the theorem. $\square$

## Appendix. The ten expansions

For an ordinary row set $(x,y)=(X,Y)$ at $\epsilon=0$ and $(x,y)=(Y,X)$ at $\epsilon=1$. Its contribution is
$$
          [L_1][L_2]\, G(y+k+t,x+h-2-t)\,G(y+i,k+j).
$$
The lengths are always in the original variables. For a special row replace the two Gaussians together by the indicated expression
$$
   C_-=C(a-1,b-1,k-1),\qquad C_0=C(a-1,b-1,k),\qquad
   W_0=C(X,Y,1)G(X+Y-1,k-1).
$$
Sum the rows within just one table. The result is $[2]D_k$. A length of one is included explicitly.

| Table | Row | $(\epsilon,h,t,i,j)$ or special factor | $L_1$ | $L_2$ |
|---|---|---|---|---|
| 1 | 1 | $(0,0,-1,-1,-1)$ | $Y$ | $d-3$ |
| 1 | 2 | $(0,1,-1,-1,-1)$ | $k-3$ | $d-1$ |
| 1 | 3 | $(0,1,0,0,-1)$ | $2$ | $k-1$ |
| 1 | 4 | $(1,0,-1,-1,-1)$ | $X-2$ | $d+1$ |
| 1 | 5 | $(1,0,0,0,-1)$ | $2$ | $X+1$ |
| 1 | 6 | $(1,1,-1,-1,-1)$ | $k-1$ | $d-1$ |
| 2 | 1 | $(0,0,0,0,-1)$ | $Y-2$ | $1$ |
| 2 | 2 | $(0,0,0,-1,-1)$ | $a-1$ | $d-3$ |
| 2 | 3 | $(0,1,-1,-1,-1)$ | $k-2$ | $d$ |
| 2 | 4 | $(0,1,-1,0,-2)$ | $2$ | $X-1$ |
| 2 | 5 | $(0,1,0,-1,-1)$ | $d-2$ | $d$ |
| 2 | 6 | $(1,0,-1,-1,-1)$ | $X-1$ | $d+2$ |
| 2 | 7 | $(1,0,0,0,-2)$ | $2$ | $1$ |
| 2 | 8 | $(1,1,-1,0,-2)$ | $X-1$ | $d-2$ |
| 3 | 1 | $(0,0,-1,0,-2)$ | $2$ | $X+Y+k$ |
| 3 | 2 | $(0,0,-1,0,-2)$ | $k$ | $d-2$ |
| 3 | 3 | $(0,1,-1,-1,-1)$ | $k-3$ | $d-1$ |
| 3 | 4 | $(0,1,0,0,-2)$ | $b-2$ | $1$ |
| 3 | 5 | $(1,0,-1,-1,-1)$ | $X-1$ | $d+2$ |
| 3 | 6 | $(1,0,-1,-1,-1)$ | $d-2$ | $a+k-1$ |
| 3 | 7 | $(1,0,0,0,-2)$ | $2$ | $1$ |
| 4 | 1 | $(0,0,-1,0,-1)$ | $X-2$ | $X+a-2$ |
| 4 | 2 | $(0,0,-1,-1,-1)$ | $d-a+1$ | $X+Y+k-4$ |
| 4 | 3 | $(0,0,0,-1,-1)$ | $b$ | $2a-4$ |
| 4 | 4 | $(0,1,0,0,-1)$ | $2$ | $k-1$ |
| 4 | 5 | $(1,0,0,0,-2)$ | $a-2$ | $a-1$ |
| 4 | 6 | $(1,1,-1,-1,-1)$ | $d-X+1$ | $a-3$ |
| 5 | 1 | $(0,0,-1,0,-1)$ | $d-k-1$ | $Y-1$ |
| 5 | 2 | $(0,0,-1,-1,-1)$ | $2$ | $a+k-1$ |
| 5 | 3 | $(0,1,0,0,-1)$ | $2$ | $k-1$ |
| 5 | 4 | $(1,0,-1,-1,-1)$ | $d$ | $X-3$ |
| 5 | 5 | $(1,0,0,0,-2)$ | $a-2$ | $a-1$ |
| 5 | 6 | $(1,1,-1,-1,-1)$ | $d-2$ | $k$ |
| 6 | 1 | $(0,0,-2,0,-1)$ | $d+1$ | $X-2$ |
| 6 | 2 | $(0,0,-1,-1,-1)$ | $d-k$ | $b-3$ |
| 6 | 3 | $(0,1,0,0,-1)$ | $2$ | $k-1$ |
| 6 | 4 | $(1,0,0,0,-2)$ | $a-2$ | $a-1$ |
| 6 | 5 | $(1,1,-1,0,-2)$ | $d-X+1$ | $2$ |
| 7 | 1 | $(0,0,-1,-1,-1)$ | $d-3$ | $Y$ |
| 7 | 2 | $(0,0,0,0,-1)$ | $2$ | $Y-1$ |
| 7 | 3 | $(0,1,-1,0,-2)$ | $2$ | $X-1$ |
| 7 | 4 | $(0,1,0,-1,-1)$ | $2$ | $2$ |
| 7 | 5 | $(1,0,-1,-1,-1)$ | $d+1$ | $X-2$ |
| 7 | 6 | $(1,0,0,0,-2)$ | $2$ | $1$ |
| 7 | 7 | $(1,1,-1,0,-2)$ | $d-2$ | $X-1$ |
| 7 | 8 | $C_-$ | $Y$ | $a-2$ |
| 8 | 1 | $(0,0,-1,0,-1)$ | $d-2$ | $b-2$ |
| 8 | 2 | $(0,0,0,0,-1)$ | $2$ | $b+k-1$ |
| 8 | 3 | $(1,0,-1,0,-2)$ | $2$ | $d+k$ |
| 8 | 4 | $(1,0,0,0,-2)$ | $2$ | $1$ |
| 8 | 5 | $C_-$ | $d-1$ | $k-3$ |
| 8 | 6 | $C_0$ | $d-3$ | $k-1$ |
| 8 | 7 | $W_0$ | $X-2$ | $b$ |
| 9 | 1 | $(1,0,-1,-1,-1)$ | $2$ | $X-2$ |
| 9 | 2 | $(0,1,0,0,-2)$ | $2$ | $a$ |
| 10 | 1 | $(1,0,-2,-1,-1)$ | $2$ | $a$ |
| 10 | 2 | $(1,0,-1,-1,-1)$ | $2$ | $X-3$ |
| 10 | 3 | $(0,1,0,-1,-2)$ | $2$ | $X+3$ |
| 10 | 4 | $(0,2,0,0,-3)$ | $2$ | $X+1$ |
