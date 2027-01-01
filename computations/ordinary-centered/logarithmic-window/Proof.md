# A logarithmic window for the ordinary Foulkes comparison

Research draft, 1 January 2027. Work in characteristic zero. This proposed proof uses earlier project drafts. Independent mathematical review and formal verification are pending.

Let $b=a+g\ge a\ge4$, $\lambda=(A,B,\nu)\vdash ab$. Put
$$
  S_b=[s_\lambda]h_a[h_b],\qquad T_b=[s_\lambda]h_b[h_a],
      \qquad q=\lambda_3,\qquad E=a-1-q,\qquad K=B-a-1,\quad k=K/a .
$$
Call $S_b>T_b$ a failure. Use zeros for missing parts. For $\ell(\lambda)\le a$, write
$$
              M=\frac1a\min_{z\in\mathbb R}
                        \sum_{i=1}^{a-2}|\nu_i-z|.
$$
Thus $aM$ is the total distance of rows three through $a$ from a median. All logarithms are natural.

## 1. Statements

**Proposed theorem.** There are absolute constants $C,a_0$ such that every failure with $a\ge a_0$ and $\lambda_3\le a$ satisfies
$$
   \boxed{\qquad
       b-a+M+(a-\lambda_3)+\frac{\lambda_2-a}{a}\ \le C\log a .
          \qquad}                                                   \tag{1}
$$
In particular each of the following, by itself, suffices for $S_b\le T_b$ at sufficiently large $a$, after increasing $C$ if needed.
$$
 \begin{gathered}
       \lambda_3\le a-C\log a,\\
       \lambda_3\le a,\qquad b-a+M\ge C\log a,\\
       \lambda_3\le a,\qquad \lambda_2-a\ge Ca\log a .
 \end{gathered}
$$
The height is unrestricted, with $M$ needed only when $\ell(\lambda)\le a$. There is no extra hypothesis on the first row or on parity. The constants are not evaluated.

**Low variation with arbitrary $\lambda_3$.** Fix $C_0$. If $M+g\le C_0\log a$, then on any sequence of failures as $a\to\infty$,
$$
                   \lambda_2-a=O_{C_0}(a\log a).
                                                                    \tag{2}
$$
Here $\lambda_3$ may exceed $a$, even by an unbounded factor.

The [preceding argument](../transverse-weights/Proof.md) gave the powers three and four of the logarithm for the last two terms of (1). This draft puts both on the same scale as the gap and variation. The conclusion concerns the ordinary multiplicities and makes no assertion about a given natural map.

## 2. Two changes to the argument

In the complementary Schur module an extra first row can record part of a list of scalar exponents. Earlier projections along a chain of subspaces incurred a quadratic cost in the number of short rows. We control the whole chain using a random matrix whose row count is the number of short rows, with a minimum of one.

1. [The matrix lemma](Barrier.md) treats positive semidefinite matrices summing to the identity. Given independent uniform times, moving only $O(L)$ of the $L\times L$ matrices to time zero suffices with high probability to keep every partial sum above a fixed fraction of its expectation.
2. [The projection lemma](Gram.md) transfers these simultaneous inequalities to Schur modules. A complementary determinant polynomial supplies a probability density on complex matrices. On that measure a lower bound for the least eigenvalue on a block forces suitable first rows on its complement, in the sense of jointly nonzero projections. [The scalar assignments](Schedules.md) fit the resulting batches and can be decoded with a polynomial list of choices.
3. [Small second-row excess](Small.md) uses these projections for the earlier centered restriction and adds an interpolation argument when very few distinct scalar exponents are occupied.
4. [Large second-row excess](Large.md) retains both binary rows. It keeps the individual degree bounds even at sites with almost no spare degree. The most constrained set is recovered from the transverse degrees after averaging. A second set is recovered by reduction modulo powers of the binary coordinates. Only one extra degree from each of the $g$ added directions is needed at each deficient site.

## 3. Proof

There is equality at $b=a$ and $S_b=0$ above height $a$. By [the preceding reduction](../transverse-weights/Proof.md#3-proof-from-the-estimates), on any sequence of failures as $a\to\infty$ we have
$$
     B>a,\qquad k=o(a),\qquad
                      \operatorname{median}(\nu)\sim a .
$$
For $q\le a$ we also have $g+M=O(\log a)$, $K\ge a/4$ eventually and $E=O((\log a)^3)$. These statements use the earlier [polynomial-gap corollary](../corner-response/Proof.md#1-statements), [covering criterion](../all-height-excess/Cover.md) and [large-variation proof](../transverse-weights/Spread.md).

First suppose $M+g=O(\log a)$, without bounding $q$. If $k/\log a$ were unbounded on failures, choose a subsequence tending to infinity in this ratio. It satisfies the hypotheses of [the large-excess construction](Large.md), a contradiction. This proves (2), uniformly for any fixed $C_0$ by the same sequence argument.

Now take $q\le a$. We have just proved $k=O(\log a)$. If $E/\log a$ were unbounded, a further subsequence with $\log a=o(E)$ would satisfy $E\le(\log a)^4$ eventually and all the other hypotheses of [the small-excess construction](Small.md). This gives the second contradiction. All terms of (1) are therefore $O(\log a)$, uniformly, since failure of an absolute bound would give a sequence with unbounded normalized sum. $\square$

## 4. Examples and limits

Let $a$ tend to infinity through odd integers, $b=a+1$, and let $D$ be the smallest even integer at least $(\log a)^2$.

* Set $q=a-1-D$, $B=2a$, $\nu=(q^{a-2})$, and $A=ab-B-|\nu|$. This is a partition eventually, with $M=0,\ k\sim1$ and $E=D$. The first condition in Section 1 applies.
* In [the family with equal first two parts](../transverse-weights/Proof.md#4-a-family-with-equal-first-two-parts) take this $D$ and any integer $0\le r\le a\log a$. Explicitly,
$$
   A=B=2a-2+(a-3)D/2-2r,\qquad
   \nu=(a-1+4r,\ a+1-D,\ (a-1-D)^{a-4}).
$$
Here $M=(D+2+4r)/a=O(\log a)$, $k\sim D/2$, and the size is $ab$. Dominance holds eventually since $B/(a\log a)\to\infty$. Thus (2) gives the comparison for these shapes even with $A=B$ and $\lambda_3/a\to\infty$ when $r=\lfloor a\log a\rfloor$.

Both examples have positive source multiplicity by [squaring a real highest polynomial](../short-row-prefix/Proof.md#3-a-finite-example-and-a-family), since $b$ and every part are even.

The bound does not exclude failures inside (1), nor does it impose (1) when the third row exceeds $a$. In particular $M$ measures deviations from a median, so the estimate on $a-\lambda_3$ does not give the same estimate on every lower row. The argument provides no explicit universal onset for $a$. The unrestricted conjecture remains open here.
