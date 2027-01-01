# Three legal corners for an arbitrary two-column transverse tail

Research draft in characteristic zero. The proof uses earlier project drafts, including the exterior difference classification with its finite calculations. Independent review is pending.

Fix $\nu=(2^l,1^{m-l})$ with $m\ge l\ge1$ and fix $B\ge2$. Write $p=m+l$ and
$$
 D(a,b)=[s_{(ab-B-p,B,\nu)}](h_b[h_a]-h_a[h_b]),\qquad
 M(a,b)=D(a,b)-D(a,b-1)-D(a-1,b)+D(a-1,b-1).
$$
Take zero for an illegal label or a nonpositive degree.

**Theorem.** For $1\le a<b$, put $v=ab-p-2B$. Then
$$
                     M(a,b)\ge0\qquad\text{if}\qquad v\notin[a,b).
$$
In particular this holds whenever $(a-1,b)$ is legal, even when $(a-1,b-1)$ is illegal. At $b=a+1$ the only missing case is $v=a$, where $M=D\ge0$ by the ordinary comparison. Missing cases at larger gaps reduce to the single step $D(a,b)\ge D(a,b-1)$ when $a\le v<b$. These remaining cases are treated for all $l$ in the [band calculation](Proof.md).

The proof concerns the two-column condition on $\nu$, or equivalently third part two. A single column gives equality by the [binary specialization](../even-gap-transfer/Proof.md#6-comparison-at-even-gaps).

## 1. An exterior estimate for high weights

Use centered binary characters for $\mathrm{SL}_2$, with $U_j=\operatorname{Sym}^j\mathbb C^2$, $[j]=U_{j-1}$ for $j\ge1$, $[0]=0$ and $G(i,j)=[i+j]!/([i]![j]!)=\operatorname{Sym}^j U_i$. Set $G(i,j)=0$ for a negative entry. An expression has **nonnegative multiplicities above $d$** if multiplication by any genuine binary character gives nonnegative coefficients of $U_u$ at every $u\ge d$, including equality.

Suppose $n=2h-1$ is odd and
$$
             B_j=\bigwedge^j U_{n-1}=G(j,n-j),\qquad
             Z=B_J-B_K,\qquad 0\le K<J\le h-1.
$$
The exterior formula is the usual staircase subtraction.

**Lemma.** $Z$ has nonnegative multiplicities above $n+1$, except possibly at $(J,K)=(h-1,h-2)$. In the exceptional case, $U_eZ$ for every $e\ge1$ and $(U_0+U_4)Z$ have nonnegative multiplicities above $n+1$ in the same sense.

For $h\ge23$ use [the exterior classification, Theorem 3](../exterior-drops/Proof.md#3-the-exterior-differences). We give the deductions to specify the scope of this input precisely. Write $Q_R=U_{R-2}-U_R+U_{R+2}$ at $R\ge2$.

By the binary tensor rule, $U_e Q_R$ is genuine for $e\ge1$ except when $e=R$. At equality the only loss is one scalar, with a copy of $U_2$ available. Indeed the intervals from $U_{R-2}$ and $U_{R+2}$ cover the middle interval in steps of two except at the scalar endpoint. Also $(U_2-U_0)U_e$ is genuine at $e\ge1$. Thus $U_e Q_R$ has nonnegative multiplicities above one in the sense of the lemma for $e\ge1$. Further, $(U_0+U_4)Q_R$ is genuine at $R>4$, since both neighbors contribute at $R$ in the product with $U_4$.

For a single step $K=J-1$ below the top step, the classification gives either a genuine character, $U_{n-1}-U_0$, or a genuine character plus $Q_R$ with $R\le n-1$. The latter two have nonnegative multiplicities above $n+1$. For the first difference $U_{n-1}-U_0$, a factor $U_e$ can lose only at $e$, where the positive product already contributes if $e\ge n+1$. For $Q_R$, the scalar multiplier can lose only at $R$, and the non-scalar multipliers were handled above.

The top step is a genuine character plus $Q_R$ at $R=h(h-1)-2$. This proves the exceptional assertion. If at least two steps are taken ending at the top, the preceding step is genuine and has leading constituent $U_R$. This cancels the negative term, leaving the earlier steps to which the proof already applies.

For $2\le h\le22$ the lemma follows by a finite integer calculation in [column_high.py](column_high.py). Here is the exact criterion used. For a symmetric Laurent character $P=z^D\sum_{j=0}^D p_j z^{-2j}$ extend $p_j$ by zero. The coefficient of $U_u$ in $PU_e$ is the weight difference
$$
                    w_{u-e}(P)-w_{u+e+2}(P).
$$
Thus nonnegative multiplicities above $d$ are equivalent to $p_j\ge0$ and $p_j\ge p_i$ whenever $0\le i<j$ and $i+j\le D-d-1$. These are precisely the two indices of the displayed difference on the supporting parity, with a negative first index allowed for the nonnegativity test. For the exceptional family first check that $Z$ has nonnegative weights. At $e+1\ge\deg Z$, where $\deg Z$ is its top exponent, $U_eZ$ is already genuine by the same weight difference. Only the shorter multipliers remain to test. The saved output checks 1,750 other pairs, 21 top pairs and 3,500 short multipliers.

## 2. The polynomial with two parameters

For $s\ge t\ge2$ and $0\le x<y$, define
$$
 F_{s,t}(x,y)=G(s+x,y)G(s,x+t)-G(s+y,x)G(s,y+t),\qquad n=x+y.
$$
We claim that $F_{s,t}(x,y)$ has nonnegative multiplicities above $n+1$.

Use the [common-root product identity, (8)](../two-column-splitting/Proof.md#4-an-odd-width-gaussian-difference),
$$
 F_{s,t}(x,y)=\sum_{i=1}^{\min(t,y)}
       G(s-i,n+t)G(i,t-i)\big(G(x+i,y-i)-G(y+i,x-i)\big).                   \tag{1}
$$

The [underlying product rule](../common-roots/Binary.md#1-the-calculation-with-free-coefficients) applies also at $s=t,t+1$, by putting its parameters $(n,p,v,w)$ equal to $(s,x+t,x,y)$ and $(s,y+t,y,x)$.

For $i>x$ the parenthesis is genuine. Otherwise set $J=\min(x+i,y-i)$ and $K=x-i$. Then $J-K=\min(2i,y-x)>0$ and the parenthesis equals $B_J-B_K$ at dimension $n$. For even $n$ the jump is even. The form on $U_{n-1}$ is symplectic and wedge multiplication by powers of its inverse gives the required injection from degree $K$ to $J\le n/2$. For odd $n$ use §1. The exceptional step requires $y-x=1$ and $i=1$, by solving $K=(n-3)/2$. In this case the factor $G(i,t-i)=U_{t-1}$ gives exactly the required positive multiplier. This proves the claim.

We next use **uncentered** Gaussian polynomials. The character $G(i,j)$ becomes the polynomial in $q=z^{-2}$ obtained by multiplying by $z^{-ij}$. This is the standard Gaussian, with the same factorial formula using $[i]_q=(1-q^i)/(1-q)$. Both products of $F_{s,t}$ have the same total degree
$$
                            d=s(n+t)+xy .
$$
Thus the same formula with ordinary Gaussian polynomials is the normalized $q$-polynomial of $F_{s,t}$.

**Mixed Pascal identity.** Use backward differences in both variables and allow $x-1=-1$ by the vanishing conventions. If $s\ge t+1$, then
$$
 \boxed{\displaystyle \Delta_x\Delta_y F_{s,t}(x,y)
      =q^{n+t}F_{s-1,t}(x,y)+q^{s+n-1}F_{s,t}(x-1,y-1).}                      \tag{2}
$$
For the first product take the difference in $y$ to get $q^yG(s+x-1,y)G(s,x+t)$. Differencing in $x$ then gives
$$
       q^{n+t}G(s+x-1,y)G(s-1,x+t)
               +q^{s+n-1}G(s+x-1,y-1)G(s,x+t-1)
$$
by Pascal. Interchanging $x$ and $y$ proves (2), since the second product of $F_{s,t}$ is the interchange of the first.

The two terms in (2), including their shifts, have centers above $d/2$ by $(n+t)/2$ and $(n-1)/2$. Thus, after any common genuine binary factor is included, the right side has nonnegative consecutive differences through the legal midpoint. Indeed the first requires multiplicities at weights at least $n+t$, where §2 applies in dimension $n$. For $x\ge1$ the second requires weights at least $n-1$, where §2 applies in dimension $n-2$. At $x=0$ the second involves a genuine product only.

## 3. Applying the comparison on each occupied degree

Take $l\ge2$ since $l=1$ is already covered by [the single-two comparison](../hook-increments/Proof.md). For $r,c\ge1$, denote by $K_{r,c}$ the sum of the binary characters $U_{A-B'}$ weighted by the multiplicities at $(A,B',\nu)$ in $h_r[h_c]$ over $A+B'=rc-p$ and $A\ge B'\ge2$. In centered binary characters the [two-column splitting, Theorem 1](../two-column-splitting/Proof.md#1-two-results) gives
$$
 K_{r,c}=\sum_{s=m+2}^{p} P_{s,c}\,G(c,r-s)
           + H G(r,c-p)G(p,r-p-1),\qquad H=[m-l+1],
$$
where
$$
 P_{s,c}=\sum_{t=p-s+2}^l W_{s,t}G(s,c-s+t),\qquad
 W_{s,t}=G(p-s,t-p+s-2)\,\mathbf S_{(m-t,l-t)} U_t .
$$
These are genuine characters. The index $s$ counts sites of positive transverse degree. Our comparison is the difference between orders $(r,c)=(b,a)$ and $(a,b)$, then the mixed difference in $a,b$.

For $s\le a$ set $x=a-s$, $y=b-s$. At this fixed $s,t$ the order difference is precisely $W_{s,t}F_{s,t}(x,y)$, with $2\le t\le s-2$. Normalize to $q$-weights by multiplying the centered expression by $z^{-(ab-p)}$, where $q=z^{-2}$. The degree $d=s(x+y+t)+xy=ab-s^2+st$ in §2 differs from $ab-p$ by a constant independent of $a,b$. Thus the same normalized multiplier $z^{-(s^2-st-p)}W_{s,t}(z)$ can be used on the four polynomials in (2), including at $x=0$ when one of the four arguments has $x-1=-1$. It follows that taking $[q^B](1-q)$ on the resulting mixed expression gives a nonnegative number at every $v\ge0$. This uses formal weight differences even at an illegal smaller corner, whose treatment is specified in §5.

For $s>a$, apply an argument at the level of the whole $P_{s,c}$, using actual highest weights at all four corners. The source is zero throughout. We show the mixed difference on the target is nonnegative. If the target is nonzero, then $b\ge s$. By [the occupied projection description](../even-gap-transfer/Proof.md#4-the-modules-obtained-by-keeping-occupied-sites), $P_{s,c}$ is the image of $K_{s,c}$ under projection keeping every site occupied. Here the polynomial realization is taken before imposing binary highest weight, after transverse highest weight and invariance under the binary-to-transverse shears.

Multiplying by the first binary letter at every site carries $P_{s,c-1}$ injectively into $P_{s,c}$. Indeed it commutes with the shears and with binary raising, and projection commutes with this multiplication. Dehomogenize by setting the first binary letter to one at each site, so this becomes inclusion.

On the remaining factor $G(c,r-s)$ use symmetric polynomials in $r-s$ scalar variables of degree at most $c$ per variable. Here the cap increase is inclusion, and increasing $r$ is averaging over injections. Both preserve the degree in the second binary variable and commute with the binary raising operator, given there by simultaneous differentiation. The two predecessor images intersect in $G(c-1,r-s-1)$, as one sees on monomial orbits. In the tensor product the intersection is therefore
$$
 (P_{s,c-1}\otimes G(c-1,r-s))\cap(P_{s,c}\otimes G(c,r-s-1))
                 =P_{s,c-1}\otimes G(c-1,r-s-1).
$$
Use zero when a site count is negative. Taking the kernel of binary raising at second degree $B$ preserves the intersection because the maps intertwine raising and are injective. This proves the actual mixed sign for each $s>a$.

## 4. The hook term

Set $x=a-p$, $y=b-p$. If $x<0$, the hook term is zero throughout. If $x\ge0$, its centered order difference is
$$
      H \frac{[b-a][x+y+p]!}{[a][b][x]![y]![p-1]!}
$$
by the hook formula in [the even-gap transfer, (10)](../even-gap-transfer/Proof.md#6-comparison-at-even-gaps).

This is the single-two expression at $k=p-1$ multiplied by $H/[p-1]$, independent of $a,b$. Consequently [the single-two mixed identity, (2)](../hook-increments/Proof.md#1-statement), including its auxiliary zero boundary, gives, after centering the mixed polynomial,
$$
       H\,G(x+y-1,p-1)\,R(x,y),\qquad
       R(x,y)=\frac{[y-x][x+y-1]!}{[x]![y]!}.                           \tag{3}
$$
Indeed the centered multinomial divided by $[p-1]$ gives the displayed factorization by factorial cancellation. The center before recentering is $(ab-p+x+y-1)/2$ in the normalized $q$-weights, since the multiplier $H/[p-1]$ is centered. Thus one needs nonnegative multiplicities at $v+x+y-1$.

When $x=0$ or $1$ the expression is genuine, since $R(0,y)=1$ and $R(1,y)=[y-1]$. For $x\ge2$ let $n=x+y-2$. Then
$$
                         R(x,y)=G(x,y-2)-G(x-2,y).
$$
This is an exterior difference at dimension $n$. The even case follows by the symplectic injection. For odd $n$ the required threshold is $n+1$ and we apply §1. In the exceptional case we must check the multiplier. Here $n\ge3$, so $x+y-1\ge4$. The Gaussian $G(x+y-1,p-1)$ contains at least as many $U_4$ as scalars, by [the invariant shift, Lemma 4](../two-column-splitting/Proof.md#5-two-small-shifts-of-an-invariant). Group each scalar with a $U_4$ and apply §1 to every group and to the remaining nonscalars. This proves the formal sign on (3).

## 5. Illegal labels

At $v<0$ every label is illegal. At $0\le v<a$ only the current label is legal and ordinary positivity follows from [the two-column comparison](../hook-reflection/Proof.md). When $b=a+1$ and $v=a$ the other legal corner is diagonal and contributes zero. If $a<m+2$, the source is zero at every corner and mixed nonnegativity follows directly from [the intersection argument](../polarized-quotient/Comparison.md#1-two-increasing-bounds).

It remains to consider $a\ge m+2$ and $v\ge b$. At least three corners are legal. All previous formal signs then agree with actual signs except possibly at $(a-1,b-1)$, with a plus sign. Suppose this smallest corner is illegal. By symmetry of the weights the formal contribution there is minus the ordinary contribution at the reflected second row
$$
                B'=(a-1)(b-1)-p+1-B.
$$
At a fixed point the contribution is zero. Below the allowed range $B'\ge2$ it vanishes as well, since every summand of the splitting of each $K_{r,c}$ is genuine and this character has no weights beyond the span of the allowed first two rows.

The reflection must be applied only to the terms handled formally, namely $s\le a$ and the hook in §4. We check that their reflected sum is nonnegative, so replacing the formal contribution by zero cannot decrease the comparison.

* If $p\le a$ or $b=a+1$, the reflected sum is the full ordinary comparison at the smaller corner. Indeed there are no terms $s>a$ there.
* Otherwise $p>a$ and $b-a\ge2$. The hook vanishes there. At $s=a$ only the target contributes. For every $s\le a-1$ and every twist in §3, the reflected order difference is genuine by [the positive-twist theorem, Theorem 1](../odd-exterior/Proof.md#1-the-comparison) applied to $s\ge t+2$, $t\ge2$, $x=a-1-s\ge0$ and $y=b-1-s$.

This proves the theorem.

## 6. Checks

Run here with assertions enabled. The script imports [the Gaussian routines](../hook-increments/hook_mixed.py).

```sh
python3 -B column_high.py | diff -u column_high.txt -
```

The finite part of §1 uses the full ranges described there. The script also tests the mixed Pascal identity and the corresponding signs on 4,290 tuples through $s,y=12$. The latter checks are supplementary.
