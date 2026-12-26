# Several tall determinants

Use [the projection notation](Projection.md) at $N=N_0=b/2-\lfloor g/2\rfloor$, $f=2\lfloor g/2\rfloor$ and $d=(2^{N-f},3^f)$. There are at least $9g+2$ twos. Take $D_0=x^d$ and $s=\gamma_1$.

**Coalesced lemma.** On every weight $h$ of $\mathbb S_{(b,\gamma)}U$ the projection $P_{D_0,b}$ is injective if each $d_i+h_i\le b$, and zero otherwise. Images of distinct weights have distinct weights if nonzero.

The excess-degree obstruction is immediate from the target width. We prove injectivity, taking a weight vector $F$ in the kernel with $|h|=b+g$ and $d_i+h_i\le b$ for all $i$.

## 1. Determinant coordinates

For each $1\le l\le s$ take an ordered set $H_l$ of $1+\gamma'_l$ positions. Let $[Y,Z]_{H_l}$ be the determinant using $Y$ and the first $\gamma'_l$ rows of $Z$ on these columns. Repetitions across sets are allowed. For $\mathcal H=(H_l)_l$ define
$$
    m=\sum_l\mathbf 1_{H_l},\qquad
      \left(\prod_l[\partial_Y,\partial_Z]_{H_l}\right) F
                          =g_{\mathcal H} Y^{h-m}.
$$
Set $g_{\mathcal H}=0$ if $m\not\le h$. The coordinates determine $F$ by the same [matrix Cauchy and Fischer pairing argument](../hook-projection/Words.md#1-extracting-one-tall-determinant) as for one determinant. Specifically the products of these minors times $Y^{h-m}$ span this highest space, by taking column substitutions of the standard product and selecting the multidegree. Pairing extracts $g_{\mathcal H}$ times the factorial of the remaining monomial.

Hold the sets other than $H_l$ fixed with occurrence vector $m^-$ and take $K_l$ one position larger than $H_l$. Write $\epsilon_{l,x}$ for $(-1)^{j-1}$ if $x$ is in position $j$ of $K_l$. The determinant with a duplicate first row of derivatives gives
$$
        \sum_{x\in K_l}\epsilon_{l,x}(h_x-m^-_x)
                   g_{(\ldots,K_l\setminus x,\ldots)}=0 .               \tag{1}
$$
The orders in the deleted sets are induced. This follows by applying the other differential minors first. When some index $j$ has $h_j\ge s$, (1) allows us to require that $j$ belong to every $H_l$. Indeed on adjoining a missing $j$ its coefficient is at least $h_j-(s-1)>0$, and replacement does not change the other sets.

For a list of enlarged sets $K_l$ let $M=\sum_l\mathbf 1_{K_l}$. Apply the corresponding product of tall differential minors on $A,Y,Z$ to $A^d F$. For choices $x_l\in K_l$ put $e=\sum_l\varepsilon_{x_l}$ and $\mathcal H(x)=(K_l\setminus x_l)_l$. The binary word sum
$$
       \sum_{x_l\in K_l}
          \left(\prod_l\epsilon_{l,x_l}\right)
          \left(\prod_j(d_j)_{\underline{e_j}}\right)
          g_{\mathcal H(x)}
             A^{d-e}Y^{h-M+e}                                       \tag{2}
$$
has zero invariant projection. Here falling factorials account for repeated derivatives and infeasible terms are omitted. Both residual exponent sums are $b-s$. Indeed pairing with a product of $b-s$ ordinary binary determinants completes the test to a highest product of type $(b,b,\gamma)$. All binary invariant functionals in this multidegree are available by matrix Cauchy.

## 2. Many missing positions

Suppose at least $s$ entries of $h$ vanish. For any potentially nonzero coordinate $\mathcal H$ enlarge the sets by adjoining a different such position to each, called its tag. These are outside every $H_l$. Every tag must supply the $A$ derivative in its determinant. In (2) there is just one term, with scalar a nonzero multiple of $g_{\mathcal H}$.

If some $d_j+h_j>b-s$, that position is unique since $2(b-s-2)>b+g$. Also $h_j\ge s$, so require it in every $H_l$ by (1). The residual column degrees are now at most $b-s$. Each tag has positive first exponent and zero second exponent. The [scalar lemma](Binary.md#2-one-exceptional-first-exponent) applies with $B=3$ and $W=b-s$. In particular at least two untagged first twos remain. Thus $g_{\mathcal H}=0$ for all the required coordinates.

## 3. Two groups of positions

Assume fewer than $s$ entries of $h$ vanish. Fix a coordinate with $g_{\mathcal H}\ne0$ and choose $s$ distinct tags $i_l$ with $d_{i_l}=2$ outside the union of the $H_l$. There are enough to avoid any one additional position, since the union has size at most $g+s$. Let $I$ be the tag set, $K_l=H_l\cup\{i_l\}$ and let $P$ be any subset of the union of the $H_l$ such that every nonzero contribution in (2) chooses its $A$ derivatives from $I\cup P$. Initially one can take the full union. Later we will use a smaller $P$.

Multiply the binary columns within $I$ and within $P$ separately, using a scalar unit for an empty group. The columns outside these two groups stay fixed at $(d_j,h_j-m_j)$. Write $n,m_*$ for the two group degrees, $D,H$ for their total first and second exponents. In a term choosing $l$ tags the first exponent in $I$ equals $2s-l$. In particular the choice of every tag gives a unique coefficient, nonzero by the choice of $\mathcal H$. At most $s+1$ different first exponents occur.

**Claim.** If any outside column is off the diagonal, this is impossible.

Suppose $l_0$ distinct first exponents occur after collecting terms. Use the initial orders $0\le k<l_0$ on the two groups. By [Lemma 1](Binary.md#1-initial-orders), one resulting scalar is nonzero. Its new column is $(D-k,H-k)$ and the residual sums are $W=b-s-k\ge b-2s$. We check [Lemma 2](Binary.md#2-one-exceptional-first-exponent) with $B=6g$.

* The merged first entry is at most $D=s+\sum_{j\in P}d_j\le s+2(g+s)+f\le6g$. All others are at most three, and at least two twos remain outside. We have $W\ge19g+4\ge23$, $W\ge3B+4$, and $B+3\le W/2$.
* Outside the union of the original sets and the tags, at least $N-g-3s+1\ge6g+3$ positions have positive second entry since fewer than $s$ are missing. All these are unchanged. Thus the merged degree is at most $W$ by comparing its first entry with this outside second sum. At any other position the first entry is at most three and at least $6g+2$ positive second entries remain elsewhere, which suffices there as well.

An off-diagonal outside column now gives a nonzero invariant projection. The operations were equivariant, contradicting (2). This proves the claim.

## 4. The balanced case

Write $F_0=\{i:h_i\ne d_i\}$, nonempty since the sums differ by $g$. Every nonzero coordinate must cover all of $F_0$ in the union of its sets. Otherwise avoid one missing member in the choice of tags and apply the claim with $P$ the full union.

Choose a nonzero coordinate minimizing $\sum_{j\in F_0} m_j$. Take tags outside its union as before. Each tag now has $h_i=d_i=2$. Any term choosing an $A$ derivative at a position in $F_0$ must have zero coordinate, since that choice decreases the minimized total. Take
$$
                   P=\left(\bigcup_l H_l\right)\setminus F_0.
$$
The claim applies if $h_j-m_j\ne d_j$ at any $j\in F_0$. Thus assume equality at all of them. Summing gives $\sum_{j\in F_0}m_j=g$. Since $\sum_j m_j=g+s$, exactly $s$ occurrences belong to $P$.

Every $H_l$ has at least one member of $P$. Otherwise apply (1) after adjoining its tag. The tagged term has coefficient $\pm2$ and every other term decreases the minimized total, a contradiction. Consequently each $H_l$ contains exactly one member $q_l$ of $P$. A given member may occur in several sets.

The only surviving choices in (2) select either $i_l$ or $q_l$ in each set. **Switching all the choices multiplies the scalar by $(-1)^s$.** To check this, fix the other choices and apply (1) in the remaining set. All terms deleting a member of $F_0$ vanish by minimality. At $i_l$ and $q_l$, if the other choices used $e^-_j$ first derivatives at $j$, then
$$
            h_j-m^-_j=d_j-M^-_j+e^-_j,
$$
where $M^-$ counts occurrences in the other enlarged sets. In particular this is $2$ at the tag but need not equal the available first power at $q_l$. We detail the resulting coefficients below.

Let $r_j$ count sets whose unique member of $P$ is $j$. Then $r_j\le d_j$ because $m_j\le h_j=d_j$ there. In switching from tag $i_l$ to $j=q_l$, let $e$ of its other occurrences already have $A$ selected at $j$. The number of other remaining occurrences at $j$ is $r_j-1-e$. Thus the two multipliers in (1), apart from signs, are $2$ and $d_j-r_j+1+e$. The two additional first derivatives in the alternative terms contribute factors $2$ and $d_j-e$, respectively, in (2). Combining these ratios, including the expansion signs, the scalar in (2) changes by
$$
                      -\frac{d_j-e}{d_j-r_j+1+e}.
$$
All factors are defined and nonzero. Relative to the all-tag choice the coefficient for counts $e_j$ at members of $P$ is therefore
$$
          (-1)^{\sum e_j}
          \prod_{j\in P}\frac{(d_j)_{\underline{e_j}}
                            (d_j)_{\underline{r_j-e_j}}}
                           {(d_j)_{\underline{r_j}}}.                  \tag{3}
$$
Complementing all choices replaces $e_j$ by $r_j-e_j$. Since $\sum r_j=s$, this proves the sign assertion, with full allowance for repeated positions.

After multiplying in the two groups, complementing the choices interchanges the two binary letters. Indeed in the tag group there are $2s-l,s+l$ letters when $l$ tags supply the first entry, and in $P$ there are $c-s+l,c-l$ with $c=\sum_{j\in P}d_j$. Both total exponent sums are $s+c$. Thus the collected sum has interchange sign $(-1)^s$. It is nonzero by the unique all-tag term. By [Lemma 1](Binary.md#1-initial-orders) an order $k\le s$ on these groups is nonzero. An order-$k$ transvectant acquires sign $(-1)^k$ under interchange of the two letters, while its output here is diagonal. Hence $k\equiv s\pmod 2$. The residual sums $W=b-s-k$ are even. The size checks of Section 3 remain valid, and [Lemma 2](Binary.md#2-one-exceptional-first-exponent) now works on this entirely diagonal list.

This contradicts (2) also in the last case. The coalesced lemma follows. $\square$
