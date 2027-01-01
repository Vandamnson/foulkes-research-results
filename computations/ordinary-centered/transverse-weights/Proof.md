# Two binary rows in the ordinary Foulkes comparison

Research draft, 1 January 2027. Work in characteristic zero. The argument uses earlier project drafts. Independent mathematical review and formal verification are pending.

Write $b=a+g\ge a\ge4$, $\lambda=(A,B,\nu)\vdash ab$, and put
$$
 \begin{aligned}
    S_b&=[s_\lambda]h_a[h_b],& T_b&=[s_\lambda]h_b[h_a],\\
    q&=\lambda_3=\nu_1,& E&=a-1-q,\qquad e=a-q,\\
    p&=|\nu|,& K&=B-a-1,\qquad k=K/a .
 \end{aligned}
$$
Use zeros for absent parts. Call $S_b>T_b$ a failure. When $\ell(\lambda)\le a$, pad $\nu$ to length $a-2$ and set
$$
             M=\frac1a\min_{z\in\mathbb R}
                         \sum_{i=1}^{a-2}|\nu_i-z|.
$$
This is the sum of distances to a median divided by $a$. All logarithms are natural.

## 1. Statements

**Proposed theorem.** For $q\le a$, any failure as $a\to\infty$ must satisfy **all** of
$$
 \boxed{\quad
       g+M=O(\log a),\qquad E=O((\log a)^3),\qquad
       k=O((\log a)^4).
       \quad}                                                       \tag{1}
$$
Also $k\ge1/2-o(1)$, and $k\ge1-o(1)$ if $g\ge2$.

In particular there are absolute constants $C,a_0$ such that for $a\ge a_0$ and $\lambda_3\le a$, **any one** of the following conditions suffices for $S_b\le T_b$.
$$
     b-a+M\ge C\log a,\qquad
     a-\lambda_3\ge C(\log a)^3,\qquad
     B-a\ge Ca(\log a)^4 .                                         \tag{2}
$$
The first condition uses $\ell(\lambda)\le a$. Greater heights are automatic. The constants are not evaluated.

**Low variation, arbitrary third row.** For every fixed $C_0$, any failure with $M+g\le C_0\log a$ satisfies $k=O_{C_0}((\log a)^4)$, with no bound on $q$ assumed. In particular (2) in its third alternative extends beyond $q=a$ under this variation condition, with $C,a_0$ allowed to depend on $C_0$.

The [previous argument](../carrying-exponents/Proof.md#1-statements) used $2(B-a)\le aE$ or a parity-dependent variant. Here $B$ and $E$ may vary independently, subject to $\lambda$ being a partition of $ab$. There is no lower bound on $A-B$ beyond dominance. These statements concern ordinary multiplicities. They do not establish injectivity of a specified Foulkes–Howe map.

## 2. Where the extra freedom comes from

Use the polynomial model for highest vectors over $\mathbb C$. At the source there are $a$ columns of degree $b$ each, and at the target $b$ columns of degree $a$ each. In both cases the polynomial is invariant under column permutations. It has row degrees $\lambda$ and is fixed under additions of earlier rows to later rows. This computes the two multiplicities by taking the symmetric part of the tensor product at the sites. Call the first two rows binary, the rest transverse.

The space needed for binary polynomials depends on the **actual transverse weight** at a site. If the transverse degree there is $r_i$, the available target degree is $a-r_i$. Replacing every $r_i$ by the upper bound $q$ can lose almost all of this room. The proof keeps both binary rows present until the end.

* [Binary](Binary.md) gives an injective restriction at the source and a complementary Schur construction at the target, with two ordered anchor columns. It also gives the permutation averaging argument. Independent tensors attached to the marked columns allow their recovery after averaging.
* [Concentration](Concentration.md) estimates how much of a Schur module has enough binary degree at every site. A trace estimate controls this loss after pairing with any permutation representation. [Spread](Spread.md) handles large $M+g$ for $q\le a$.
* [Direct](Direct.md) handles small $M+g$. It carries parts of the scalar exponents in an extra row of the complementary diagram, while preserving individual weight restrictions. When $q>a$, even the two anchors can start with a negative formal allowance $a-q$. [Section 6](Direct.md#6-giving-both-anchors-a-binary-degree) transfers weight to both of them from disjoint groups of ordinary columns. A specialization isolates one pair of groups and proves full column rank of the combined operator.

The direct construction uses a free binary highest order $A-B$. Its remaining degree correction is accomplished with squared determinants and symmetric binary covariants. This is why the midpoint requirement can be removed.

## 3. Proof from the estimates

There is equality for $g=0$. A failure requires $\ell(\lambda)\le a$ by Pieri. It also requires $B>a$. Indeed by [the centered model](../all-height-excess/Cover.md#1-two-vanishing-conditions), one may first forget the site degree caps, where appending zero sites on centered configurations induces a surjection from target to source. Every unrestricted highest polynomial of type $(B,\nu)$ has degree at most $B$ at each site, by the one-site Schur branching rule. For $B\le a$ no cap cuts down either space.

On a sequence of failures with $a\to\infty$, the [polynomial-gap corollary](../corner-response/Proof.md#1-statements) gives
$$
     b\sim a,\qquad A=o(a^2),\qquad k=o(a),\qquad
                \operatorname{median}(\nu)\sim a.
$$
In fact only $o(a)$ padded parts differ from $a$ by at least $\eta a$ for any fixed $\eta>0$. Hence the height is $a-o(a)$.

Suppose first $q\le a$. In the [covering criterion](../all-height-excess/Cover.md) the excess area below the first row is then exactly $B-a$. Thus
$$
        a-o(a)=\ell(\lambda)-1\le
        \begin{cases}
             2(B-a) & g=1,\\
             B-a & g\ge2 ,
        \end{cases}
$$
giving the claimed lower bounds on $k$. Now [Spread, (1)](Spread.md) applies. It forces $M+g<10^6\log a$ eventually.

It remains to consider $M+g=O(\log a)$, and we can drop $q\le a$ at this step. If either upper bound on $E$ or $k$ in (1) fails, pass to a subsequence with
$$
            E/(\log a)^3\longrightarrow+\infty
           \quad\text{or}\quad k/(\log a)^4\longrightarrow+\infty .
$$
On a further subsequence with $k<E/3$ either growth assumption gives $E/(\log a)^3\to+\infty$ and $2(K+1)\le aE$ eventually. This contradicts [the previous estimate](../carrying-exponents/Proof.md#1-statements). On a subsequence with $k\ge E/3$, [the direct construction](Direct.md) gives the contradiction.

This proves (1) and the separate assertion. Uniformity follows by the same sequence argument. If the constants in (2) could not be chosen, taking $C=a_0\to\infty$ would give a sequence of failures with one of the three normalized quantities unbounded. The shifts by one in $E,K$ have no effect here. $\square$

## 4. A family with equal first two parts

Take $a$ odd tending to infinity, $b=a+1$, and an even integer $D$ with
$$
             (\log a)^4=o(D),\qquad D=o(a).
$$
For an integer $0\le r\le a\log a$ put
$$
 \begin{aligned}
 A=B&=2a-2+(a-3)D/2-2r,\\
 \nu&=(a-1+4r,\ a+1-D,\ (a-1-D)^{a-4}).
 \end{aligned}
$$
The size is $ab$, the parts are even, and $B\sim aD/2$ dominates $q=O(a\log a)$ eventually. We have
$$
      E=-4r,\qquad M=(D+2+4r)/a,\qquad k\sim D/2.
$$
Thus $M+g=O(\log a)$ and the direct result applies even with $A=B$. Taking $r=0$ gives $q=a-1$ at zero deficit $E$. Taking $r=\lfloor a\log a\rfloor$ gives $q/a\to\infty$. The previous midpoint test fails throughout.

These comparisons have positive source multiplicity. As in [the real-square argument](../short-row-prefix/Proof.md#3-a-finite-example-and-a-family), choose a nonzero real highest polynomial of type $\lambda/2$ and degree $b/2$ at every source site. It exists by matrix Cauchy and balancing the weights by two-coordinate strings. Squaring and summing its translates under permutations is nonzero over the reals.

The small examples below are computed independently of the asymptotic estimate. They use the displayed formulas at $(a,b)=(5,6)$, allowing a final zero part. [The computation](ordinary_check.py) performs two weight calculations and two Schur extractions.

| $D$ | $r$ | $\lambda$ | $S_b$ | $T_b$ |
|---:|---:|---|---:|---:|
| 2 | 0 | $(10,10,4,4,2)$ | 2 | 5 |
| 2 | 1 | $(8,8,8,4,2)$ | 1 | 2 |
| 4 | 0 | $(12,12,4,2)$ | 5 | 9 |
| 4 | 1 | $(10,10,8,2)$ | 3 | 6 |

## 5. What remains

Even when $q\le a$, bounded gaps, small variation, $q$ within a bounded distance of $a$, and $B-a$ comparable to $a$ can occur together. For $q>a$, the large-variation case also remains outside this proof. The estimates here give no numerical universal onset and do not settle bounded $a$. The [finite checks](README.md) test ingredients. They do not certify the asymptotic proof or its earlier inputs.
