# The first site in the hook calculation

Research draft, 28 December 2026. Work over the complex numbers. The proposed proof includes finite exact checks. Independent mathematical review and formal verification are pending.

## 1. The ordinary comparison

Let $\lambda=(A,B,3^\ell,2^w)\vdash ab$ with $A\ge B\ge3$, $\ell\ge1$, $w\ge2$, $1\le a\le b$. Put
$$
 M=\ell+w+2,\qquad X=a-M,\quad Y=b-M .
$$
We compare
$$
                      [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].               \tag{1}
$$

**Theorem 1.** Put $t=w-2$, $D=X+Y$. The comparison (1) holds under any of the following conditions.

1. $w=2$.
2. $\ell$ is odd, except possibly when $b=a+1$, $X=t$ and $A-B<t$ all hold.
3. $w\ge4$ and $X\ge t+10$. If $D\ge45$ it suffices that $w\ge4$ and $X\ge t+4$.
4. $w\ge8$ and $b-a\ge3$, except possibly when $X=t$ and either $t$ is odd with $b-a=3$ or $(t,b-a)=(7,5)$.

The first statement settles every gap for threes ending in two twos. The proof gives a uniform comparison for the alternating part of the first site in every case, including the exceptions. The remaining question in this approach concerns only the first $t$ section spaces in (3). The unrestricted conjecture remains open here.

Use the [two-site reduction](../two-sites/Proof.md#1-the-ordinary-comparison). We need only handle $1\le X<Y$ and $D=X+Y$ odd. Write $[j]=U_{j-1}$ with $U_i=\operatorname{Sym}^i\mathbb C^2$, $G(m,p)=\operatorname{Sym}^p U_m$, $E_j^m=G(j,m-j)$ and use zero for a negative argument of $G$. Also write $[j]=(z^j-z^{-j})/(z-z^{-1})$ for arbitrary integer $j$. Write $F\succeq0$ for a genuine binary character, i.e. all irreducible multiplicities nonnegative.

By that reduction a sufficient condition for (1) is
$$
 R_0=\sum_{j=0}^w (-1)^{w-j}[w+1-j]E_j^M D_{j-2}\succeq0,\qquad
 D_h=G(M+X,Y)G(M,X+h)-G(M+Y,X)G(M,Y+h).                                    \tag{2}
$$
Put
$$
 t=w-2,\qquad k=t+3,\qquad r=M-t-1=\ell+3,\qquad N=r+D,\qquad
 T_i=E_{X+i}^D-E_{X-i}^D .
$$
By the [common-root calculation](../common-roots/Binary.md#1-the-calculation-with-free-coefficients),
$$
 R_0=\sum_{i=1}^{\min(M,Y)} W_i T_i,\qquad
 W_i=\sum_{j=0}^w(-1)^{w-j}[w+1-j]E_j^M G(M-i,D+j-2)\overline G(i,j-2-i).
                                                                            \tag{3}
$$
The Euler factor at $j\ge2$ is $E_i^{j-2}$ and its values at $j=1,0$ are $(-1)^i,(-1)^i[i+1]$ respectively. In (2) the lowest power allowed is $-1$ and its Euler characteristic is zero, as required.

### The alternating part

For $i>t$ only $j=0,1$ survive. By the Gaussian product formula
$$
 [M+1]G(M-i,D-1)-[i+1]G(M-i,D-2)=[M+D]G(M-i-1,D-1),
$$
including $i=M$. Also $[w][M]-[w+1][M+1]=-[M+w+1]$. Thus the contribution of $i>t$ is
$$
 [k][N+k-2] H_t(M-1;X,Y)-[r+2k-2] H_t(M;X,Y),                                \tag{4}
$$
using [formulas (7) and (8) of the hook calculation](../two-sites/Proof.md#3-a-hook-comparison). Explicitly,
$$
 \begin{split}
 H_t(M;X,Y)&=\sum_{i=t+1}^{\min(M,Y)}
               (-1)^{i-t-1}G(M-i,D-1) T_i=A_{Y-t-1}(r)-A_{X-t-1}(r),\\
 A_j(r)&=E_j^N G(r,D-j-1)\quad (0\le j<D),\qquad A_j(r)=0\quad (j<0).
 \end{split}
$$
For $H_t(M-1;X,Y)$ replace $r$ by $r-1$ throughout, including in $N$.

**Theorem 2 (hook comparison).** For $r\ge4$, $D\ge3$ odd, $N=r+D$, use any of the following rows. In the first two set $v=D-u$.

| Type | $F_r$ | Range | Bracket length |
|---|---|---|---|
| Single | $A_u(r)$ | $0\le u\le D-2$ | $3\le k\le v+1$ |
| Step | $A_u(r)-A_{u-1}(r)$ | $1\le u\le(D-3)/2$ | $3\le k\le v+1$ |
| Reflection | $A_{Q-1}(r)-A_{P-1}(r)$ | $1\le P<Q,\ P+Q=D$ | $3\le k\le P+2$ |

Then
$$
           B_k=[k][N+k-2]F_{r-1}-[r+2k-2]F_r\succeq0 .                        \tag{5}
$$

To apply this to (4), if $Y\le t$ both terms vanish. If $X\le t<Y$ take the single with $u=Y-t-1$, $v=X+t+1\ge t+2$. Otherwise telescope from $X-t-1$ to $\min(Y-t-1,X+t-1)$ by steps. At each upper index $u$ one has $v\ge t+2$ and $v-u\ge3$ since $D$ is odd. If $Y-X>2t$ add the reflection with $P=X+t$ and $Q=Y-t$. This proves nonnegativity of (4) given (5).

## 2. A decomposition into shifted terms

Write
$$
 Z_j=E_{j-1}^{N-1}G(r-1,D-j-1)=[N-1]A_j(r-1)-[r]A_j(r)
$$
by the Gaussian product formula and $[N-1][N-j]-[N][N-j-1]=[j]$. Let $Z$ be the combination corresponding to $F_r$. Write $P_k=(z^{2k}-z^{-2k})/(z^2-z^{-2})$ and $c_a=z^a+z^{-a}$. Then
$$
        B_k=P_k Z + \big([r]P_k-[r+2k-2]\big)F_r
                      +c_{N-2} G(2,k-2) F_{r-1}.                              \tag{6}
$$
Indeed $[2]P_k=[2k]$ and
$$
 [k][N+k-2]-P_k[N-1]=c_{N-2}[k][k-1]/[2],
 \qquad [r]P_k-[r+2k-2]=[r-2]P_{k-1}.
$$
All multipliers in (6) have nonnegative Laurent coefficients. Say that $F$ allows shifts through $H$ if $c_a F\succeq0$ for $0\le a\le H$. By pairing opposite exponents it then permits multiplication by any symmetric Laurent polynomial with nonnegative coefficients supported on $[-H,H]$. Thus it suffices to allow shifts of $Z,F_r,F_{r-1}$ through
$$
                 2k-2,\qquad r+2k-3,\qquad N-2,                               \tag{7}
$$
respectively. In the third term we use genuineness of $G(2,k-2)$ after shifting.

Use $S=N-\max(r,u,v)$ for singles and steps, and $S=N-\max(r,P,Q)$ for reflections.

### The range $N\ge503,\ S\ge42$

For a single with $u\ge16$, each of $E_u^N,E_u^{N-1},E_{u-1}^{N-1}$ has lower index and complementary index at least 15. Apply [Lemma 4 on Gaussian shifts](../two-sites/Proof.md#3-a-hook-comparison) to allow shifts through twice the upper index, more than sufficient for (7). For $u\le15$ we have $\min(r,v)\ge27$. Use $G(r,v-1)$ and $G(r-1,v-1)$ in the same way. Indeed $N-2\le2(r+v-2)$ and $r+2k-3\le r+2v-1\le2(r+v-1)$.

For a step set $p=r+v$ and $g=(v-u+1)/2\ge2$. By cancellation and Clebsch–Gordan,
$$
 \begin{split}
 F_r&=\frac{[N]!}{[r]![u]![v]![p][p+1]}
               \big([v][p+1]-[u][p]\big),\\
 [v][p+1]-[u][p]&=[g][v+p-g+1]+[g-1][r+g].
 \end{split}
$$
Here $[n]!=\prod_{i=1}^n[i]$. The same formula applies at $r-1$. If $u\ge2$ then
$$
 \begin{split}
 Z&=\frac{[N-1]!}{[r-1]![u-1]![v]![p-1][p][p+1]}
                \big([v][p+1]-[u-1][p-1]\big),\\
 [v][p+1]-[u-1][p-1]&=[g+1][v+p-g]+[g-1][r+g].
 \end{split}
$$
Apply the [product estimate](Products.md#1-statement) to each sum, using the largest factorial parameter in the denominator as $L$. The numerator factorial parameter $n$ is $N$ or $N-1$, so $n-L\ge S-1$. All additional denominator brackets are at most $n$, and the two numerator lengths sum to at most $2n+2$ in each term. There is a bracket of length at least two in every product. The estimate gives shifts through $2n$, sufficient for (7). For $u=1$ we have $Z=G(r-1,v-1)$ and the previous Gaussian argument applies.

For a reflection set $a'=r+P+1,\ b'=r+Q+1,\ d'=Q-P$. We have
$$
 \begin{split}
 F_r&=\frac{[N+1]![d']}{[P]![Q]![r]![a'][b']},\\
 Z&=\frac{[N]![d']\big([Q-1][b']+[a'-1][P]\big)}
             {[P]![Q]![r-1]![a'][b'][a'-1][b'-1]} .
 \end{split}
$$
For the second formula use
$$
 [Q][b'-1]-[P][a'-1]=[Q-1][b']-[P-1][a']=[N][d'] .
$$
In $Z$ cancel $[b']$ or $[a'-1]$ in the respective summand. For $F_r$ and $F_{r-1}$ insert an extra $[1]$ in numerator and denominator. These two polynomials are genuine by [Theorem 4 of the hook classification](../hook-classification/Proof.md#3-classification-of-the-drops), using $x=P,\ y=Q,\ t=r$ or $r-1$ and $S\ge42$. For $Z$ each summand after cancellation has a numerator bracket of length at least two. Indeed $Q\ge21$ and $a'-1\ge5$. Again the product estimate applies with three additional denominator brackets, numerator factorial parameter $n\in\{N,N+1\}$ and $n-L\ge S$. This proves (7).

### The range $96\le N\le502,\ S\ge21$

The [finite calculation](finite.cpp) takes a running $r'\ge3$ and $N'=r'+D$ through 502. At $N'\ge95$ with the corresponding smaller sum $S'\ge20$ it checks shifts through $2N'$ for the combinations of $A_j(r')$ and of $Z_j$ taken at $r=r'+1$. Take $r'=r,r-1$ for the two $F$ terms and $r'=r-1$ for $Z$. These bounds give (7), since $k\le D+1$.

Here are the details. Starting at $G(r',D)$ form $T=G(r',D)E_j^D$. Compute
$$
                  A_j(r')=\frac{[D-j]}{[N'-j]} T,\qquad
                  Z_j(r'+1)=\frac{[j]}{[N'-j+1]} A_j(r').
$$
Use duality $E_j^D=E_{D-j}^D$ on the high side. Work with $q=z^{-2}$ after removing the top weight monomial. For a polynomial of degree $d$ store coefficients of its product with $1-q$ through $\lfloor d/2\rfloor$. The rest follow by antisymmetry in degree $d+1$. To multiply by $[a]/[b]$ at a nonzero numerator use the recurrence $y_i=x_i-x_{i-a}+y_{i-b}$ with negative indices zero. Every completed ratio is polynomial. Each single factor is genuine. For differences check genuineness by comparing the arrays aligned at their centers, except for reflected $F_{r'}$, where genuineness follows from the same classification with $S'\ge20$. Then use the [shift criterion](../folded-products/Proof.md#2-the-shift-test). Check that multiplicities are nondecreasing in steps of two through $2N'-1$ and that $\mu_j\le\mu_{4N'-2-j}$ for $0\le j<2N'-1$.

Arithmetic is modulo $2^{64h}$ with $64h>8N'/5$. The dimensions for $T,A_j,Z_j$ are bounded by $3^{N'}$. For $T$ this is a multinomial coefficient bound, both ratios for $A_j$ and then $Z_j$ can also be checked by the two Gaussian factors. In detail, $Z_j(r'+1)$ has dimension
$\binom{N'}{j-1}\binom{N'-j-1}{r'}\le\binom{N'}{j-1}\binom{N'-j+1}{r'}$. Since $3^5<2^8$, comparisons of the constituent multiplicities and the subsequent nonnegative differences are exact.

## 3. A second test using differences of coefficients

This test avoids large shifts when two parameters are small. Write
$$
      F_r=z^d f(q),\qquad F_{r-1}=z^{d-D+1}g(q),\qquad q=z^{-2}.
$$
Here $d=r(D-1)+u(D-u)$ with $u=Q-1$ in a reflection. This is even, and in a difference the subtracted term has strictly smaller degree. Take coefficients outside the polynomial range to be zero. Define
$$
          C_j=f_j-f_{j-1}+g_{j-D},\qquad
          H_j=g_j-f_j+f_{j-1}=C_{d+1-j}.                                   \tag{8}
$$
The second equality follows by reciprocity of both polynomials.

**Lemma.** It suffices to check
$$
 \begin{gathered}
      Z\succeq0,\qquad [r-2]F_r\succeq0,\\
      C_j\ge C_{j-2}\qquad (0\le 2j\le d+2-r),                                \tag{9}\\
      C_j\ge C_{j-1}\qquad (d+5-r-2k\le 2j\le d+2-r,\quad r\text{ odd}).
 \end{gathered}
$$
In the last line one can use the largest allowed $k$.

**Proof.** Use the expansion
$$
 \begin{split}
   B_k&=Z+\sum_{l=1}^{k-1}J_l,\qquad
   J_l=[D+s]F_{r-1}-c_s F_r,\qquad s=r+2l-1.
 \end{split}                                                                  \tag{10}
$$
This follows by Clebsch–Gordan, or by taking consecutive differences in $k$. At $l=0$ we have $J_0=Z+[r-2]F_r\succeq0$. For $l\ge0$ and $0\le2i\le d+s$, the multiplicity of $U_{d+s-2i}$ in $J_l$ is
$$
      g_i-g_{i-D-s}-(f_i-f_{i-1})-(f_{i-s}-f_{i-s-1})
                    =H_i-H_{d+r+2l-i}.
$$
If $2i<d+r$, first use $J_0$ to compare $H_i$ to $H_{d+r-i}$. From any index $a$ with $2a\ge d+r$, stepping forward by two weakly decreases $H_a$ by (8)–(9), including beyond $d+1$ where it is zero. This gives the comparison. If $2i\ge d+r$, step forward from $i$ itself. For odd $r$ first make one step of size one. This is permitted since $2i\le d+r+2l-1\le d+r+2k-3$. In either case this gives the sign of $J_l$ and proves the lemma.

For singles the second character in (9) is genuine. For reflections this follows from [Theorem 2 on hooks](../hook-classification/Proof.md#2-the-criterion-at-every-gap), with third argument $r+1\ge5$. For steps with $N\le150$ or $S\le30$ it follows from [Lemma 3 for steps](../two-sites/Proof.md#3-a-hook-comparison), since $r-2\ge2$. We check $F_r$ itself for the remaining steps that use (9).

### Completion in the finite range

For $7\le N\le95$ or $96\le N\le502$ with $S\le20$ the [small-parameter calculation](bounded.cpp) checks (9). It uses the same arrays as in Section 2, with $T=G(r,D)E_j^D$ and $T_0=[r]T/[N]=G(r-1,D)E_j^D$. Apply the formulas of Section 2 at $r$ and $r-1$. Recover $g_{j-D}$ for (8) by summing its first differences. Only the first half of each array is needed. In the single case and for a vanishing subtrahend of $Z$, genuineness of $Z$ is automatic.

For $N>95$ one needs only $\min(r,D)\le20$. When $D>20$ the loop for the lower index $j$ of $E_j^D$ need go only through $r+j=21$, including the case $j=P+1$ for reflections. Each final constituent dimension is at most $N^{21}$. When $D\le20$ take the indices $u,v-1$ for $A_u$, and $u-1,v-1$ for $Z_u$. When $D>20$ and $u=j$, bound the first binomial by $N^j$ and the second by $N^r$. When $u=D-j$ the first binomial has complementary index $a\le r+j$ and hence is bounded by $N^a/a!$. The second binomial has top at most $a$, so is at most $a!$. For $N\le95$ the previous $3^N$ bound applies. The width condition in the program reserves three further bits, so signs and comparisons are exact for (8), involving at most four such constituent values.

The [output](bounded.txt) records one exception to the difference test, at $r=5,D=3$ in the single with $u=0$. Direct substitution in (5) gives the following multiplicities in order $U_0,U_2,\ldots$ through the last nonzero entry.
$$
 \begin{array}{c|rrrrrrrrrr}
 k=3&1&2&3&4&4&4&3&2&1\\
 k=4&0&3&4&6&6&6&5&4&2&1
 \end{array}
$$
Both satisfy (5).

## 4. Two small parameters

It remains to take $N\ge503,\ S\le41$. Put $L=N-S\ge462$. If $u=L$ in a single, use [the shift theorem with $Z=1$](../folded-products/Proof.md#1-claims) on each exterior factor of Section 2. The complementary indices are $r+v$ or $r+v-1$, at least five, and the other indices are at least $L-1$. We can therefore shift through the upper index, which suffices in (7).

In the rest of this section use (9). For $D=3$ necessarily $r=L$. The three cases are $A_0,A_1,A_1-A_0$, and $Z$ is zero or $[r]$. Through $2j\le d+2-r$ the generating functions for $C_j$ for the two singles are
$$
       C^{(0)}=\frac{1-q+q^3}{(1-q)(1-q^2)},\qquad
       C^{(1)}=\frac{1-q+q^3}{(1-q)^2}.
$$
Indeed the numerator factors of the Gaussian polynomials have not yet entered. The reflection uses $C^{(1)}-qC^{(0)}$. After multiplication by $1-q$ the singles give $1/(1-q^2)-q$ and $1+q^3/(1-q)$. These and their reflected difference have nonnegative coefficients from degree two onward. After multiplication by $1+q$ as well they have only nonnegative coefficients. This suffices for (9).

There is one further direct calculation. In a reflection at $D=5$, $P=2$, $Q=3$,
$$
          Z=[r+4]G(r-1,2)-G(r-1,3)
                    =\frac{[r+5][r+1][r]}{[3]} .
$$
Here $r=L$. Through the midpoint $2j\le3r+1$, the multiplicity is
$$
             h(j)-h(j-r)-h(j-r-1)-h(j-r-5)
$$
with $h(m)=\lfloor m/3\rfloor+1$ for $m\ge0$ and zero otherwise. This is nonnegative for $j<r+5$ since $r\ge462$ and the subtraction there is bounded by four. At $j\ge r+5$ the three subtracted arguments run over all residues modulo three, giving total $j-r$. Thus the difference is at least $(3r+1-2j)/3$.

### The list of inequalities

For $4\le S\le41$ the [profiles](profiles.py) use the following list. Put $x+b=S$.

| Mode | Parameters | Cases |
|---|---|---|
| 0 | $v=L,\ u=x,\ r=b$ | Single, and step if $x>0$ |
| 1 | $r=L,\ u=x,\ v=b$ | Single, step or reflection as allowed in Section 1 |
| 2 | $Q=L,\ P=x,\ r=b$ | Reflection |

For a reflection in mode 1 use $x=Q-1,\ b=P+1$. The program indexes singles, steps and reflections by $0,1,2$ respectively. In each case check the inequalities for $Z$ if there is a nonzero subtracted term, except for the direct calculation just given. Check the sign of $F_r$ for steps at $S>30$. Always check $C_j-C_{j-2}$, and check $C_j-C_{j-1}$ when $r$ can be odd. The degrees to be checked satisfy
$$
     0\le2j\le nL+\alpha,\qquad
     nL+\alpha=
       \begin{cases}
          \deg Z &\text{for }Z,\\
          d &\text{for }F_r,\\
          d+2-r &\text{for the differences of }C .
       \end{cases}                                                           \tag{11}
$$
For the first difference of $C$ it suffices to start at $2j\ge L-S$. Indeed $d+5-r-2k\ge L-S$ in all three modes. In mode 0 use $d\ge r(L-1)$, $k\le L+1$, $r\ge4$. In mode 1 use $D=S\ge5,\ k\le S+1$. In mode 2 use $d\ge r(L-1)$, $k\le S+2$.

After removing the top monomial, each $A_u(r)$ or $Z_u$ is
$$
       \frac{\prod_{i\in I}(1-q^{L+i})}{\prod_{a\in J}(1-q^a)}
$$
with $I,J$ given by canceling the longest factorial and the large single brackets in
$$
 A_u(r)=\frac{[r+D]!}{[r]![u]![v-1]![r+v]},\qquad
 Z_u=\frac{[r+D-1]!}{[r-1]![u-1]![v-1]![r+v][r+v-1]}.
$$
For $F_{r-1}$ substitute $r-1$ for $r$. The longest factorial has argument $L$ plus a bounded integer. The degree before aligning the two terms is $|I|L+\sum I-\sum J$. Thus for a difference we shift the second polynomial in $q$ by half the difference of the degrees. The same shift applies to $g$ as to $f$.

The requested coefficient is a sum of terms of the form
$$
     \pm q^{(sL+c)/2}\frac{(1-q)\prod_{i\in I}(1-q^{L+i})}
                                   {\prod_{a\in J}(1-q^a)}.                    \tag{12}
$$
For $Z$ and $F_r$ take the aligned difference and multiply by $1-q$. For $C_j-C_{j-h}$, $h=1,2$, use
$$
           (1-q^h)(1-q) f+q^D (1-q)(1+\cdots+q^{h-1})g .
$$
Cancel $1-q^h$ in the first term by removing one part $h$ in its denominator list. For $h=2$ there is such a part since we excluded $D=3$. For the second term expand the short sum. In all cases the slopes and offsets are obtained by evaluating affine expressions at two consecutive large inputs. The formulas use integral shifts for admissible $L$.

### Before $2j=L-S$

Here no factor with exponent $L+i$ contributes, and terms with $s>0$ do not contribute either. This follows from the lists, also checked in the program. In modes 0 and 2 only the leading term of each difference survives, and $q^Dg$ is absent. For $Z$ and $F_r$ cancel one part 1, for the second difference of $C$ cancel parts 1 and 2. This leaves only nonnegative coefficients.

In mode 1 the short denominators for $f$ and $g$ agree, with parts
$$
                     [1,u]_{\mathbb Z}\sqcup[1,v-1]_{\mathbb Z}
$$
for the first term. The notation means two lists of consecutive integers, with repeated parts distinguished. For $Z$ use $u-1$ in place of $u$. For $C_j-C_{j-2}$ compare the terms containing $f$ and $g$ separately, canceling parts 1 and 2 for $f$, and part 1 for $g$ while keeping its nonnegative factor $q^D(1+q)$. For $F_r$ and $Z$ cancel one part 1.

For a step the second denominator replaces $u$ by $v$, or $u-1$ by $v$ for $Z$. For a reflection the lists for $f,g$ have $P$ replaced by $Q$, and for $Z$ the parts $P-1,P$ are replaced by $Q-1,Q$. These replacements are before cancellation. Use a common part 1 for cancellation and, where needed, a common part 2. The latter is available in $[1,v-1]_{\mathbb Z}$ for steps and $[1,Q-1]_{\mathbb Z}$ for reflections.

The coefficient comparison follows by an injection on partitions. Replace each occurrence of the larger distinguished part by the designated smaller one, and fill the remaining weight, including the shift of the subtracted term, with ones. If no replaced part becomes a one, its multiplicity is recorded by its color and the added ones can be removed. If one becomes a one, there is no part 1 left on the subtracted side after cancellation. The number of uses of that last replaced part is recovered from the original total weight. This proves the required inequalities in the initial range.

### Polynomial bounds for all subsequent coefficients

We detail the [calculation](bounds.py) to make the infinite range reproducible. Let $L_0=503-S$, $U=nL_0+\alpha$ and $V=nL+\alpha=Uy$, with $y\ge1$. Take $2j=\tau V/(8n)$ and the closed intervals in $\tau$
$$
             [7,8],\ [8,16],\ \ldots,\ [8n-8,8n].
$$
They cover the remaining range since $7U\le8n(L_0-S)$, checked for every profile and hence also for $L\ge L_0$ with $V$ in place of $U$. All bounds are applied only at the admissible integers.

Write $H(z)$ for the coefficient at $q^z$ of $(1-q)/\prod_{a\in J}(1-q^a)$, zero at negative indices. Use [the partial fraction routine](../hook-coefficients/narrow.py), which gives integer polynomials $p,e$ and a positive integer $Q_0$ such that
$$
             |Q_0 H(z)-p(z)|\le e(z)\qquad(z\ge0),
$$
where $e$ has nonnegative coefficients. To recall the argument, at a root $\omega$ of order $a'$ set $q=\omega(1-v)$. For a part $a$ divisible by $a'$ remove a factor $v$ in $1-q^a$, leaving constant $a$. For the other parts the constant has absolute value at least $4\operatorname{dist}(a\arg(\omega)/(2\pi),\mathbb Z)$ by the chord bound for sine. At one also remove the factor $v$ of the numerator. Compute the inverse series recursively through the pole order minus one, exactly at one and with absolute upper bounds elsewhere. The coefficient contribution of $(1-q/\omega)^{-b}$ is $\omega^{-z}\binom{z+b-1}{b-1}$. This gives the two polynomials after clearing denominators. All rational functions used here are proper. In particular $\deg p,\deg e\le |J|-2$.

For a subset of $I$ of size $i$ and sum $a$ put $m=s+2i$. The argument in its contribution to (12) is
$$
  z=j-(mL+c)/2-a
    =\frac{(\tau-8m)Uy+B_a}{16n},\qquad
                    B_a=8(m\alpha-nc)-16na .                                 \tag{13}
$$
The sign includes $(-1)^i$. The program groups subsets by size and sum. Take an interval $[l,h]$ in $\tau$.

* If $8m>l$ then $8m\ge h$. The argument is at most
$z_*=\lfloor((h-8m)U+B_a)/(16n)\rfloor$. Use zero when $z_*<0$, as always happens for $m>n$. Otherwise bound the absolute value of $H$ by the coefficient at $z_*$ of $1/\prod_{a'\in J}(1-q^{a'})$. Here either the denominator has a part 1 so its coefficients are nondecreasing, or the upper index is zero. The program checks this condition.
* If $8m\le l$, insert the signed polynomial $p(z)$ with the denominator $Q_0$. For the error at nonnegative arguments use
$$
          e\left(\frac{(h-8m)U+\max(0,B_{\min a})}{16n}y\right).
$$
Here the minimum is over subsets of that size. For possible negative arguments add the constant penalty
$$
         \max_{1\le i'\le-\lfloor((l-8m)U+B_a)/(16n)\rfloor}|p(-i')|
$$
with empty maximum zero. This covers unwanted polynomial contributions at negative indices.

Let $b_0$ be the maximum of $|J|-2$ over the lists in (12). All terms are put over a common denominator using $(16n)^{b_0}$ and the least common multiple of the $Q_0$. In the second case the program sums the powers of $B_a$ with their multiplicities, then uses the binomial theorem to group the principal polynomial by $m$ and power of $y$. The result is a polynomial lower bound in $\tau,y$. Substitute $\tau=(l+hx)/(1+x)$ and multiply by $(1+x)^{b_0}$. At each power of $x$ the code checks all descending partial sums of coefficients in $y$ are nonnegative. This suffices by Horner evaluation for $y\ge1$, and the right endpoint follows by continuity. No floating point sign decisions are involved.

This completes the hook comparison given the polynomial and finite checks.

## 5. The first $t$ terms

We finish Theorem 1. The contribution of $i>t$ is genuine by Theorem 2. This proves part 1 immediately. In the rest take $t\ge1$.

### Section spaces

Use [resolution (4) of the syzygy construction](../two-sites/Proof.md#the-modules-for-both-expressions) at $k=w,c=2$ there. Its generating degree is $g=M-t$. For $1\le i\le\min(Y,t)$ pull the sheaf of this module back by multiplication on $\mathbb P^{M-i}\times\mathbb P^i$ and twist by $(M+D,M-i)$. By the same argument as [in the shifted second site](../two-sites/Proof.md#2-shifting-the-second-site), the Euler characteristic is the genuine space of sections. Indeed multiplication is finite flat. At resolution position $p$ the line twists are at least $-p$ on both factors, so cohomology in positive degrees at least $p$ vanishes. Consequently the sections are spanned by the free generators. The Euler sum is precisely $W_i$ in (3). Its weight parity is $\ell$ by (3), since $D$ is odd.

If $i<t$, the second twist leaves at least one factor of $U_i$ in the presentation by generators. Thus $W_i$ is a quotient of some $L U_i$ and contains the top product $U_{s+i}$ for each copy of $U_s$ in $L$. As in the [last factor argument](../exterior-drops/Proof.md#4-applying-the-classification), multiply by the highest coordinate using torsion-freeness. This gives $W_i U_{2i}\succeq W_i$. Moreover for $1<i<t$, $X>i$, the argument there using this property alone gives
$$
            W_i T_i\succeq0
           \quad\text{except possibly at the scalar for }Y=X+1 .
$$
At $D\ge45$ the only possible scalar exception here has $i=X-1$ by that proof. At $D\le43$ all the possible exceptions have $X-i\le4$ by its [finite list](../exterior-drops/layers.txt).

At $i=1$ we need a bound at both ends of the splitting on the line. Push forward to the second factor with twists $(M+D,g)$. This is a generated torsion-free sheaf by the [line argument](../two-sites/Proof.md#2-shifting-the-second-site). It also embeds in a sum of copies of $\mathcal O(2)$. Indeed the module used is the $l$th syzygy with $l=M-w-1$, with all shifts increased by two. Before increasing shifts the free terms in positions $l$ and $l-1$ of the original resolution have shifts $l+1$ and $l-1$. The syzygy embeds into that latter free term. After the increase its shift is $g-2$. Flat pullback and left exactness of direct image give the claimed embedding. Consequently the line degrees are between zero and two. Filtering by the maximal degrees and restoring the remaining twist $t-1$ gives genuine multiplicity spaces $L_e$ with
$$
                        W_1=\sum_{e=t-1}^{t+1} L_e U_e .                      \tag{14}
$$

### Applying the exterior signs

We can ignore $i>X$ as then $T_i$ is genuine. At $i=X$ we have $T_i=G(2i,Y-X)-1$. It dominates $U_{2i}-1$ by multiplication with powers of a quadratic invariant, so $i<t$ is settled. At $i=t=X$ and gap one only weights below $t$ can lose, by Clebsch–Gordan. At any odd gap at least three the positive term contains the scalar for even $i$, and contains $U_2$ for odd $i$. For the first statement take the symmetric bracket product
$$
                 (12)^i(23)^i(31)^i
$$
on three binary letters, where $(jk)$ denotes the determinant of letters $j,k$. For odd $i$ use exponents $i+1,i-1,i-1$, multiply by the square of a highest coordinate of the third letter and symmetrize. The result is nonzero since all exponents are even, and is highest of weight two. Extend to larger odd gaps using the quadratic invariant. Furthermore $G(2i,5)$ has an invariant for every odd $i\ge9$ by reciprocity and the invariants in $G(5,18)$ and $G(5,4)$. At $i=7$ one can start at gap seven by the invariant in $G(14,7)$. The required initial multiplicities are [checked directly](exterior.txt).

Suppose $i<X$ and put $J=\min(X+i,Y-i)$, $K=X-i$. Then $T_i=E_J^D-E_K^D$. Use [the exterior classification and its Lemma 4](../exterior-drops/Proof.md#3-the-exterior-differences). At $D\ge45$ an individual loss is covered by a piece
$$
                  U_{R-2}-U_R+U_{R+2},\qquad R\ge2\text{ even},
$$
with genuine remainder. A product of such a piece with $U_e$ for $e\ge1$ is genuine unless $e=R$, by Clebsch–Gordan. For gap one a loss requires $J\in\{2,3,4,(D-1)/2\}$. At $i=1$ its weight is $R=X(X+1)-2$. At gaps at least three a loss requires $i=1,\ X=3$ and has $R=2$.

For $D\le43$ the [short check](exterior.py) verifies the following facts directly from the two Gaussians. It uses nonnegative weights and tests $U_e T_i$ for $e$ below the top weight of $T_i$. At greater or equal $e$, multiplicities are weights or zero by the weight subtraction rule. The check gives these conclusions.

* Every odd $e$ gives $U_eT_i\succeq0$.
* At $i\ge2$ we have $T_i\succeq0$ for $X\ge i+10$, or for $i\ge6$ with gap at least three.
* At $i=1$, $e\ge1$, any failure requires $X-\max(2,e-1)\le9$, and at gaps at least three also $e\le4$.

Part 2 now follows since $W_i$ has odd weights for odd $\ell$ and $(U_2-1)U_e$ is genuine for every $e\ge1$. For part 3, at $i=1$ use (14) with $t\ge2$. In the short range $X-\max(2,e-1)\ge10$, and in the large range neither loss is possible since $X\ge t+4$ and $e\le t+1$. At $1<i<t$ the scalar exceptions are excluded. At $i=t$ the individual difference is genuine, using $5\le J<(D-1)/2$ for gap one in the large range. For part 4, (14) has $e\ge5$, and the only remaining issue is $i=t=X$, already treated up to the two stated possibilities. This finishes the proof. $\square$
