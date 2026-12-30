# Equality at adjacent powers and minimum excess

Use [the main draft](Proof.md) with $g=1$, $H=c=\lambda_2-b$ and $T=S+c$. We treat $e=a-1$, where $e=\lambda_1-\lambda_2$. For $c=1$ use the [tied-row theorem](../tied-tail/Proof.md). Hence take $c\ge2$. The [two-full-column theorem](../four-slot-transfer/Four.md#1-statements) allows assuming $\lambda_a=1$. All short rows except the last then have length $b-1$, by equality in $\mathcal D\ge a+T-1$ in Section 8. Put $A$ equal to the first $c+1$ letters of $H_0$ and $B$ equal to the remaining ones as in Section 7.

## 1. The exceptional one-site marker

The intermediate space is the target itself, and the $j=0$ term is absent since $e<a$. At every $j\ge2$, the active surplus is $e-a+j=j-1>0=L_*$. Thus the construction and independence in Sections 2–7 of the main draft apply unchanged to these marker counts. At $j=1$ there are $k=a-1$ small active sites and no larger ones.

Suppose $a$ is odd. Already the $j=1$ highest input space vanishes. The $B$-indices alternate since the tail of $\rho'$ beyond row $c+1$ is $(1^k)$, as all short rows except the last have length $b-1$. The small sites are odd, so at most one can equal $u_A$. Of the $k$ small sites at least $k-2$ therefore have exactly one $B$ letter. Fix the number of $B$ letters at the marker and the corresponding distribution over the small sites. This projection respects both letter groups.

Dualize each site's $A$ factor using $\bigwedge^d A=\det A\otimes\bigwedge^{c+1-d}A^*$, including the marker. After removing $a$ determinants the partition on $A^*$ has size $a(c+1)-ca=k+1$ and last part $a-\rho'_1\ge2$. But the sites with one $B$ letter contribute a symmetric power of $A^*$ of degree at least $k-2$. Indeed the site sign and the sign on their $B$ letters cancel. By Pieri the first part is at least $k-2$, leaving at most three boxes for the last $c$ parts, impossible when $c\ge2$.

For even $a\ge18$ apply the [odd-width theorem](../odd-adjacent/Proof.md) at $\lambda_{a-1}=b-1=a\ge17$. It remains to check even $6\le a\le16$. There are no smaller cases since $T=S+c\ge4$.

## 2. Finite check

Write the positive row excesses below the first row as $(c,\pi)$, with $\pi\vdash S-c$ and $\pi_1\le c$. Then
$$
 f=a-2-\ell(\pi)-S-c\ge0,\qquad
 \alpha=(a+c,1+c,1+\pi_1,\ldots,1+\pi_{\ell(\pi)},1^f).
$$
The partition is obtained by adding $a$ to each part of $\alpha$ and appending $S+c-1$ rows of length $a$ and a final $1$. The [mixed character identity](../mixed-center/Mixed.md) at base $a$ uses the same positive label $\alpha$ of size $2a-1$ on both sides. The parameters $(n,d,\beta)$ are $(a,1,(a-1))$ and $(a+1,0,(a,a-1))$. Both site signs are trivial.

[boundary.py](boundary.py) uses Newton's recurrence for $h_n[W_d]$ in that identity, specializing the negative alphabet to $(1)$ or $(1,u)$. In the latter case take the coefficient at $u^{a-1}$ minus that at $u^{a-2}$ after the contraction factors. Each negative letter $y$ contributes a factor $\prod_x(1-xy)$, applied by vertical Pieri with weight $(-y)^r$ for a strip of size $r$.

For the positive alphabet, multiplication by $h_r(X^l)$ uses the following alternant rule at output label $\eta$. Form decreasing beads $\eta_i+L-i$, $L=\ell(\eta)$. Lower each by a nonnegative multiple of $l$ for total decrease $lr$, keeping it strictly above the next original bead in the same residue class and nonnegative. Sort the result, using the sorting sign, and remove the staircase to obtain the input label. Indeed expanding $h_r(X^l)$ against the input alternant gives a signed matching of the two bead lists within each residue class. Its matrix has entries $\mathbf1_{\text{input}\le\text{output}}$. Nested rows give determinant zero unless the lists interlace in the stated way, when the determinant in residue order is one.

The [exact results](boundary.txt) are as follows.

| $a$ | Shapes | Positive sources | Least target minus source |
|---:|---:|---:|---:|
| 6 | 1 | 1 | 43 |
| 8 | 3 | 3 | 672 |
| 10 | 7 | 6 | 1043 |
| 12 | 15 | 13 | 269 |
| 14 | 27 | 22 | 5 |
| 16 | 47 | 39 | 0 |

These checks finish the equality case. [equality.py](equality.py) separately tests the exterior maps by integer elimination, the bead rule by direct alternants, and all four $a=6,8$ shapes by ordinary plethysm without the mixed character reduction.
