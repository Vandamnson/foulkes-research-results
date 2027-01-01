# Mixed increments in the free occupied decomposition

Use the notation of [ColumnMixed](../column-increments/ColumnMixed.md) and [ColumnBand](../column-increments/Proof.md), allowing transverse partitions $\nu$ of size $p$ and width $q=\nu_1\ge3$. Fix $B\ge q$ and write
$$
 D(a,b)=[s_{(ab-B-p,B,\nu)}](h_b[h_a]-h_a[h_b]),\qquad
 M(a,b)=D(a,b)-D(a,b-1)-D(a-1,b)+D(a-1,b-1).
$$
Illegal labels and nonpositive orders give zero coefficients. Put $m=\ell(\nu)$, $L=m+2$.

**Theorem.** For $1\le a<b$ one has $M(a,b)\ge0$ in each family below. Write
$$
              \nu=(\sigma,2^w,1^f),\qquad w,f\ge1,
$$
where the $v\ge1$ parts of $\sigma$ are all at least three. Set $e=|\sigma|-3v$, $N=v+e$ and take $B_v(w)$ to be the minimum sum of degrees of $w$ distinct monomials of degree at least two in $v$ variables.

1. $q=3$.
2. $q=4$ and $w+f\ge e$.
3. $q\ge5$, $B_v(w)>e$ and $f\ge N$.

In particular we obtain mixed increments at arbitrarily large third parts, for instance at $\nu=(q,2^w,1^f)$, $q\ge5$, $w(w+3)/2>q-3$, $f\ge q-2$.

Summing the mixed inequality over $a$ gives $D(a,b)\ge D(a,b-1)$ under the same hypotheses.

## 1. Inputs

The ordinary comparison holds throughout these families by the [width-four theorem](../four-threes/Proof.md) for $q\le4$ and the [mean-two comparison](EqualMean.md) for $q\ge5$, since $2m-p=f-N$ in the last family. By [the free decomposition](../occupied-splitting/Proof.md#1-ordinary-comparison) and [the neighboring-tail splitting](../neighboring-tails/Proof.md#1-the-result) the binary multiplicity character at $n$ sites of degree $c$ is
$$
    K_{n,c}=\sum_{s=L}^{\min(p,n)}\sum_{h=2}^s
                 M_{s,h}G(s,c-h)G(c,n-s),\qquad c\ge q-1.                   \tag{1}
$$
Here $M_{s,h}$ are genuine, independent of $n,c$. By definition, $K_{n,c}$ has one $U_{A-B'}$ for each copy of $(A,B',\nu)$ in $h_n[h_c]$ with $A\ge B'\ge q$.

When $a<L$ the source vanishes everywhere. The target comparison follows directly from [the intersection argument](../polarized-quotient/Comparison.md#1-two-increasing-bounds). For $a\ge L$ we have $a-1\ge q-1$. Indeed $L\ge5$ in families 1 and 2, and $N\ge q-2$ in family 3. Thus (1) applies on all four corners.

For $s\le a$ write $x=a-s$, $y=b-s$, $t=s-h$, and $n=x+y$. The order difference in (1) at this index has factor
$$
                 F_{s,t}(x,y)=G(s+x,y)G(s,x+t)-G(s+y,x)G(s,y+t)
$$
times $M_{s,h}$. At gaps $b-a\ge2$ this product is genuine at each such index. For $t\ge2$ this follows by [positive twists](../odd-exterior/Proof.md#1-the-comparison), and $t=0$ gives zero. At $t=1$, $s\ge6$ use [the first positive twist](../occupied-splitting/Proof.md#5-the-first-positive-twist). The five-site multipliers are treated there for $\nu=(3,2,1)$ and [in the neighboring-tail proof](../neighboring-tails/Proof.md#1-the-result) for $\nu=(4,2,1)$, the only possibilities.

## 2. Applying the mixed and first differences

For $s>a$ only the target occurs. The mixed intersection argument of [ColumnMixed §3](../column-increments/ColumnMixed.md#3-applying-the-comparison-on-each-occupied-degree) applies. One can also use the argument separately for every generator in (1), by including $G(s,c-h-1)$ in $G(s,c-h)$ via multiplication by the first binary power of degree $s$. This inclusion intertwines binary raising and preserves the number of second letters. Use the usual site and cap inclusions on the other Gaussian. The binary degree of a generator is $sh-p$ by its realization at $s$ sites in degree $h$, so all these tests are at the prescribed $B$.

Fix $s\le a$. At twist $t=0$ the contribution vanishes at every corner, including the two predecessor terms at $a-1=s-1$ when $s=a$. At $t\ge2$ the mixed Pascal identity and the first-band test of [ColumnMixed §§2–3](../column-increments/ColumnMixed.md#2-the-polynomial-with-two-parameters) and [ColumnBand §2](../column-increments/Proof.md#2-the-occupied-terms) apply without change.

Both arguments extend to $t=1$. The only part of the Pascal proof using $t\ge2$ was the high-weight comparison for
$$
                 F_{d,1}(x',y')=G(d-1,n'+1)(B_{x'+1}^{n'}-B_{x'-1}^{n'}),
                 \qquad n'=x'+y',
$$
where $d=s-1$ or $s$. In the exceptional top step of the high-weight lemma we have $n'\ge3$. Thus $G(d-1,n'+1)$ has at least as many $U_4$ as scalars by [the invariant shift](../two-column-splitting/Proof.md#5-two-small-shifts-of-an-invariant), because $d\ge4$. Use the paired version of that lemma. The case $x'=-1$ gives a genuine product directly as before. For the first-band comparison with gap at least two, the only index is $i=1$ in ColumnBand. Its formula (6) has zero first parenthesis when $K\ge0$, since $J-1=K+1$. Thus the pair lemma applies directly, with $K<0$ handled in (5).

Finally, if $ab-2B-p<a$, only the current coefficient can contribute, so use the ordinary result. In the first band $a\le ab-2B-p<b$ the preceding first-band argument proves the sign when $b-a\ge2$. At gap one the predecessor vanishes by equal orders. With at least three legal corners use the mixed argument just proved and [the reflection rule in ColumnMixed §5](../column-increments/ColumnMixed.md#5-illegal-labels). If the smallest corner is illegal, the reflected sum on $s\le a$ is nonnegative. At gap one this is the full ordinary comparison at the smaller corner, since there $b-1=a$. At larger gaps use the individual signs from §1 for $s\le a-1$, with only a genuine target at $s=a$. This proves the theorem.
