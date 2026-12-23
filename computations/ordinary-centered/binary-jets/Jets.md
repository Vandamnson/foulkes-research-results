# A sharp rectangle inequality for distinct parts above a threshold

Research draft of 23 December 2026. Independent review is pending. This proves a polynomial comparison for the alternating sums that arise when the first allowed exterior power of the binary variable changes. Its application to simultaneous shear corrections requires further information about the differentials. The ordinary Foulkes conjecture remains open in this work.

## 1. The comparison

Let $c_k(\mu)$ count the distinct part sizes of $\mu$ that are at least $k$. For $r,k\ge1$ put
$$
 F_{r,k}(H,W)=\sum_{\substack{\ell(\mu)\le H,\ \mu_1\le W\\ c_k(\mu)\ge r}}
                   \binom{c_k(\mu)-1}{r-1}x^{|\mu|}.
$$
Take $F=0$ for a negative side. We write $\succeq$ for coefficientwise comparison. The Gaussian polynomial $G(u,v)$ counts partitions in a rectangle with sides $u,v$ by area, with value zero for a negative side. Thus
$$
 G(u,v)=\frac{(x)_{u+v}}{(x)_u(x)_v},\qquad (x)_u=\prod_{i=1}^u(1-x^i)
 \qquad (u,v\ge0).
$$

**Theorem 1.** Fix nonnegative $H,W$ and a positive integer $d$. If $F_{r,k}(H,W+d)$ is nonzero, then
$$
 \boxed{\quad F_{r,k}(H+d,W)\succeq F_{r,k}(H,W+d)
                         \quad\Longleftrightarrow\quad W-H\ge k-1.\quad}        \tag{1}
$$
In fact the same comparison holds separately for the extra diagrams of height exactly $H+j$ on the left and width exactly $W+j$ on the right, for every $1\le j\le d$, under the sufficient condition in (1). If the right side of the comparison is zero, the inequality is automatic.

For $k=1$ the comparison of whole rectangles follows from [the preceding tableau identity](../binary-tableaux/Tableaux.md#3-corners-in-consecutive-rectangles) and conjugation. For $k>1$, conjugating the partition can change the count. As a small example, $(3)$ has one distinct part at least three and its conjugate has none. The proof below pairs terms using the largest part and works for arbitrary $d$.

**Necessity.** Nonvanishing amounts to $H\ge r$ and $W+d\ge k+r-1$. If $W<k+r-1$, the left side is zero. Otherwise subtract the common rectangle $(H,W)$. On the right the smallest possible area is
$$
                  W+1+(r-1)k+\binom{r-1}{2}.
$$
There is exactly one such diagram, with largest part $W+1$ and the $r-1$ smallest allowed distinct sizes below it. Its weight is one. On the left the minimum is $H+1-r+rk+\binom r2$, achieved using $r$ allowed sizes and filling all other rows with ones. The difference of these minima is $H+k-1-W$. If this is positive, the coefficient of the difference at the first displayed area is $-1$.

## 2. Moving a Gaussian polynomial

We will use the following form of the elementary rectangle comparison.

**Lemma 2.** Suppose $A,B,C,D\ge0$, $A+B=C+D$, $C\ge\max(A,B)$ and $D\le\min(A,B)$. For every integer $0\le z\le AB-CD$,
$$
                       G(A,B)\succeq x^zG(C,D).                               \tag{2}
$$

**Proof.** The coefficients of $G(u,v)$ are symmetric and unimodal. Indeed they are the weight multiplicities in $\operatorname{Sym}^u(\operatorname{Sym}^v\mathbb C^2)$ in steps of two from the largest weight $uv$, by the monomial basis. The decomposition into irreducible $\mathrm{SL}_2$ strings gives intervals centered at $uv/2$ in the exponent.

For $1\le u\le v$ one has
$$
 G(u,v)-G(u-1,v+1)=x^u\frac{1-x^{v+1-u}}{1-x^{v+1}}G(u,v).
$$
After removing $x^u$ the right hand side is a polynomial reciprocal about degree $(uv-u)/2$, as follows by substitution $x\mapsto x^{-1}$. Through that midpoint expand the denominator geometrically. Each coefficient is a sum of nonnegative differences of coefficients of $G(u,v)$ on its increasing half, using zeros below degree zero. Reciprocity gives the other half. Repetition gives (2) at $z=0$. Reversing both polynomials about degree $AB/2$ gives the other endpoint. For each coefficient $[x^l]G(C,D)$ the two coefficients of $G(A,B)$ at $l$ and $l+AB-CD$ therefore dominate it. Unimodality gives every intermediate shift. $\square$

## 3. Splitting at the largest part

Assume $H\ge r$ and $W-H\ge k-1$. Put
$$
       R=r-1,\qquad t=k-1,\qquad h=H-r,\qquad w=W-k-r+1 .
$$
Then $w\ge h\ge0$. Write $C_0=rk+\binom r2$. For a diagram of largest part $k+r-1+i$, mark $R$ distinct allowed part sizes strictly below that largest part. This gives precisely the binomial weight in $F$. Remove one copy of the largest part and one of each marked size. The selected sizes below the largest give $G(i,R)$ after removing their minimum total weight. The remaining diagram is arbitrary, since repetitions of the removed sizes are allowed. Thus
$$
           F_{r,k}(H,W)=x^{C_0}\sum_{i=0}^w x^i G(i,R)G(t+R+1+i,h).             \tag{3}
$$

For fixed $R,w,j$ with $j\ge1$ define
$$
 P_{t,e}(h)=\sum_{i=0}^w x^{ei}G(i,R)G(t+R+i,h+j)
             -x^{e(w+j)-j-h}G(w+j,R)G(t+R+w+j+1,h).                            \tag{4}
$$
Take $e\ge1$. The excess of the height-$H+j$ term over the width-$W+j$ term described in Theorem 1 is precisely
$$
                         x^{C_0+h+j}P_{t,1}(h).                               \tag{5}
$$
Indeed in (3) the height increment forces exactly $h+j$ positive rows after removal. Subtracting one from each gives the first summand in (4) with the stated shift. The width increment just sets $i=w+j$.

We prove $P_{t,e}(h)\succeq0$ whenever $1\le e\le w-h+1$. For $h=-1$ the negative term vanishes. For $h\ge0$ and $t\ge1$ the Gaussian identity
$G(a,b)-G(a-1,b)=x^aG(a,b-1)$ gives
$$
                  P_{t,e}(h)=P_{t-1,e}(h)+x^{t+R}P_{t,e+1}(h-1).                \tag{6}
$$
In the second product in (4), the new exponent after factoring out $x^{t+R}$ is $(e+1)(w+j)-j-(h-1)$. The upper bound on $e$ is preserved for both terms. This reduces the proof by induction on $t+h$ to $t=0$ or $h=-1$.

## 4. Pairing after reversal

At $t=0$, set
$$
    M=ew+w(R+h+j)+R(h+j),\qquad a_0=e+R+h+j,\qquad g=w-h+1-e.
$$
Then
$$
 \begin{aligned}
 x^M P_{0,e}(h)(x^{-1})=\sum_{\ell=0}^w &x^{a_0\ell}G(w+h+j-\ell,R)\\
 &{}\cdot\bigl(G(w-\ell,h+j)-x^{g(j+\ell)}G(w+j,h-\ell)\bigr).                 \tag{7}
 \end{aligned}
$$
Here the second Gaussian inside the parentheses is zero for $\ell>h$.

To check (7), use reciprocity on each summand of (4). In the first sum put $i=w-\ell$. The shift becomes $a_0\ell$, and the factorial formula gives
$$
             G(i,R)G(R+i,h+j)=G(i+h+j,R)G(i,h+j).
$$
After reversal the subtracted product starts at degree $jg$. In its second factor count copies of the largest allowed part $R+w+j+1$, obtaining
$$
 G(R+w+j+1,h)=\sum_{\ell=0}^h x^{(R+w+j+1)\ell}G(R+w+j,h-\ell).
$$
Multiplying by $G(w+j,R)$ gives the common factor of (7) and $G(w+j,h-\ell)$. Since $R+w+j+1=a_0+g$, the relative shift in the parentheses is $g(j+\ell)$.

For $\ell\le h$, the side sums agree and $w+j$ is at least both $w-\ell$ and $h+j$. The area difference is
$$
                  (w-\ell)(h+j)-(w+j)(h-\ell)=(w-h)(j+\ell).
$$
Now $0\le g\le w-h$. Lemma 2 proves positivity of each parenthesis. This proves (7) has nonnegative coefficients, hence so does (4). Equations (5) and (6) finish the proof of Theorem 1. $\square$

## 5. The alternating sums in the ordinary comparison

Marking any $J$ distinct allowed parts and removing one of each gives
$$
 F_{r,k}(u,c)=\sum_{J=r}^{\min(u,c-k+1)}
      (-1)^{J-r} x^{kJ+\binom J2}G(c-k+1-J,J)G(c,u-J).                         \tag{8}
$$
This uses $\sum_{J=r}^n(-1)^{J-r}\binom nJ=\binom{n-1}{r-1}$ for $n\ge r$. The marked sizes are exactly a $J$-subset of $k,\ldots,c$.

**Corollary 3.** For $b>a\ge1$ and $0\le m\le b$ one has
$$
                   F_{r,k}(b-m,a)\succeq F_{r,k}(a-m,b)                         \tag{9}
$$
if $m\ge k-1$. When the right side is nonzero, this is necessary as well. Apply Theorem 1 with $H=a-m$, $W=a$, $d=b-a$ when $m\le a$. Otherwise the right side is zero.

In [the tableau comparison, Section 7](../binary-tableaux/Tableaux.md#7-restoring-the-signed-terms) the exterior factor selects $J$ distinct exponents in $1,\ldots,c$. Corollary 3 covers every initial segment deleted from this list up to $k-1=m$. In particular it applies coefficient by coefficient after any common monomial shift, and to nonnegative sums of such differences. The signs and lower cutoff $J=r$ in (8) matter.

Here is the geometric source of the shifted expression. Write $U_c$ for binary forms of degree $c$. On the projective line the subspace of forms divisible by the $k$th power of the bracket with the variable point is the image of
$$
                    U_{c-k}\mathcal O(-k)\longrightarrow U_c\mathcal O
$$
for $c\ge k$, by multiplication by that bracket power. These are precisely the sections vanishing through derivative order $k-1$. After taking $J$ exterior powers and twisting by $\mathcal O(mc-P)$, the section space for $mc-P-kJ\ge0$ is
$$
                       U_{mc-P-kJ}\otimes\bigwedge^J U_{c-k}.
$$
Multiplying by $\operatorname{Sym}^{u-J}U_c$, the loss of highest weight from $(m+u)c-P$ is $2kJ+J(J-1)$. In steps of two, after taking highest-weight differences the character is
$$
 x^{kJ+\binom J2}(1-x^{mc-P-kJ+1})G(c-k+1-J,J)G(c,u-J).
$$
Thus (8) controls the alternating sum in any range where the second monomial cannot contribute and the first string exists for all contributing indices.

**Limit of this calculation.** A decomposition of the simultaneous shear corrections into terms of this kind has not been established. The [nonzero differential](../binary-interaction/Interaction.md#3-a-forced-rank-one-differential) prevents adding the individual corrections as if independent. Also, division by the brackets and the exterior Vandermonde leaves degree $c-k-J+1$ on each of the $J$ free sites. This differs from the $c-J$ twist used for incidence in [the single evaluation calculation](../binary-tableaux/Tableaux.md#6-the-incidence-and-the-correction). If the divisor takes $l>0$ of the free roots, the old twist $-l$ there becomes $-l-k+1$ on $\mathbf P^l$. Its top cohomology can be nonzero for $k\ge2$. This is a second issue to address in applying (9).
