# Two reductions for the uniform asymptotic Foulkes inequality

Research draft, 1 January 2027. The statements used from research drafts and preprints are listed explicitly. Their proofs have not been independently certified. Lean checks the [numerical implication](Reduction.lean) in the first reduction and the [area bound](Concentration.lean) in the second.

## 1. Aim and status

For integers $1\le a\le b$ and $\lambda\vdash ab$, put
$$
           S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
We work in characteristic zero. Call $S>T$ a failure.

**Proposed uniform conclusion.** There exists an absolute $a_0$ such that
$$
                 S\le T\qquad(b\ge a\ge a_0,\quad\lambda\vdash ab).        \tag{1}
$$

We give two deductions of (1) with different inputs. Each deduction is conditional on its cited estimates. There is no explicit value of $a_0$. Even if all the estimates hold, (1) leaves a finite problem. It does not prove the unrestricted Foulkes conjecture or injectivity of a particular map.

There is a closely related earlier reduction. [Mingchang Liu, *A reduction of the uniform asymptotic Foulkes conjecture to five comparisons*, Theorem A and Table 1](https://hexagonmath.org/pdf/2612.06971v1#page=3) obtains (1) assuming five comparisons from earlier drafts in this repository. Neither argument below invokes that conditional theorem. The second uses Liu's Theorem B and part of his proof of Proposition 2.1. The project inputs have common predecessors, so the two deductions do not independently verify one another.

When $a=b$ the two multiplicities are equal. If $\ell(\lambda)>a$, then $S=0$ by Pieri, since the source is a summand of $(\operatorname{Sym}^b V)^{\otimes a}$. Henceforth suppose $b>a$ and pad $\lambda$ by zeros through row $a$, or through any larger rank in use. Set
$$
           g=b-a,\qquad E=\sum_{i=1}^a(\lambda_i-b)_+,\qquad
           R_n=\sum_{1\le i<j\le n}(\lambda_i-\lambda_j).
$$
Thus $E$ counts boxes to the right of the rectangle $(b^a)$. The center for the variation at rank $b$ is the number $a$.

## 2. First reduction by the first row and the variation

Only the following parts of three estimates are needed.

1. **Wide diagrams.** For all sufficiently large $a$, the comparison holds when $\lambda_1\ge2a$. This follows from [the all-gap first-row draft, (1)](../adjacent-first-row/Proof.md#1-statement) since $a+a^{.999}\le2a$.
2. **Large variation at bounded width.** For some fixed $A>0$, for all sufficiently large $b$, the comparison holds whenever $\lambda_1<2a$ and
   $$
              v_b=\frac{\sum_{i\le b}(\lambda_i-a)^2+R_b}{b^2-1}
                      \ \ge\ A\log b .
   $$
   This is [the logarithmic variation draft, (1)](../logarithmic-bound/Comparison.md). The additional width factor in its denominator is exactly one since $\lambda_1-a<a\le b$. [A shorter verification](Variation.md) explains which parts of that draft are needed in this range.
3. **Bounded excess.** For every fixed $C>0$, for all sufficiently large $a$, the comparison holds if $g\le C\log a$ and $E\le Ca\log a$. This is [Mingchang Liu, *Foulkes inequalities near a rectangle*, Theorem A](https://hexagonmath.org/pdf/2612.05492v3#page=1).

**Numerical lemma.** For $\ell(\lambda)\le a<b$,
$$
                (b^2-1)v_b\ \ge\ R_b
                         = R_a+gab\ \ge\ aE+gab.                       \tag{2}
$$

**Proof.** Let $I=\{i\le a:\lambda_i>b\}$. The terms of $R_a$ with one index in $I$ and one outside it sum to
$$
       (a-|I|)\sum_{i\in I}\lambda_i-|I|\sum_{j\notin I,\ j\le a}\lambda_j
         =a\sum_{i\in I}(\lambda_i-b)=aE.
$$
Every other pair contributes a nonnegative quantity. Each of the $g$ appended zeros contributes $\sum_{i\le a}\lambda_i=ab$ to $R_b$. The omitted squares are nonnegative. $\square$

**Deduction of (1).** If the first two comparisons do not apply at large $a$, then
$$
             b\le\lambda_1<2a,\qquad v_b<A\log b .
$$
Here $b\le\lambda_1$ follows by averaging the first $a$ rows. Using (2), $b<2a$ and $\log b\le2\log a$ for $a\ge2$ gives
$$
        g< A\frac{b}{a}\log b\le4A\log a,\qquad
        E< A\frac{b^2}{a}\log b\le8Aa\log a .                         \tag{3}
$$
The third comparison now applies with the **single fixed constant** $C=8A$. Take $a_0$ to be the maximum of $2$, the first two thresholds and the threshold for this choice of $C$. The second threshold is originally on $b$, which is at least $a$. This proves (1) under the three inputs. $\square$

The file [Reduction.lean](Reduction.lean) proves the padded pair identity, the lower bound and the uniform implication. It sums the positive parts of ordered differences, and proves equality to the sum over $i<j$ on decreasing rows. It takes the comparison predicate and the three estimates as arguments. No estimate for a plethysm coefficient is supplied by the formal check.

## 3. Second reduction by concentration in the first rows

The second reduction needs just **one fixed first-row comparison** from the project. Its threshold is a small positive fraction of the total area. First we give a necessary condition for a large failure without using any comparison from this repository.

### 3.1. Inputs and conclusion

Use these three results.

1. [Xuyang Peng, Theorem 1.2](https://hexagonmath.org/pdf/2612.00293v2#page=1) gives the comparison for $b\ge(a-1)^2-3$. This lets us assume $b<a^2$.
2. [Mingchang Liu, Theorem B and (1.2)](https://hexagonmath.org/pdf/2612.06971v1#page=2) give growth and trace estimates independently of the five comparisons in that paper. Put
   $$
         J_n=\sum_{i\le\lfloor n/2\rfloor}
                \log\left(1+\frac{\lambda_i-\lambda_{n+1-i}}{n}\right).
   $$
   Let $D_n=\dim\mathbf S_\lambda\mathbb C^n$, and let $K_n$ be a weight multiplicity at balanced content, whose entries may differ by one. It is maximal by two-coordinate strings. There exist $c,D>0$, with $cD>20$, such that for large $n$ with $\ell(\lambda)\le n,\ |\lambda|\le2n^2$ and $J_n\ge D\log n$, we have $K_{n+1}\ge e^{cJ_n}K_n$. At $n=a,b$ subject to these same conditions, the ordinary multiplicity is $(1+o(1))K_n/n!$. Increase $D$ to at least 20.
3. [Liu, *Foulkes inequalities near a rectangle*, Corollary 9.1](https://hexagonmath.org/pdf/2612.05492v3#page=49) gives the comparison eventually, for each fixed $B,C>0$, if
   $$
        J_a\le B\log a,\qquad g\mu\le Ca\log a,\qquad
        \mu=\lambda_{\lfloor a/2\rfloor+1}\ge2a^{1-10^{-6}} .
   $$

**Concentration proposition.** Subject to these three preprint inputs, put $\eta=10^{-6}$ and $K=\lceil8D\rceil$. Every sufficiently large failure satisfies
$$
   \sum_{i>K}\lambda_i\le3b a^{1-\eta},\qquad
                      \lambda_1\ge \frac{ab}{2K}.                         \tag{4}
$$
More precisely, take $n=a$ when $b<2a$ and $n=b$ otherwise. Let $m=\lambda_{\lfloor n/2\rfloor+1}$, which is zero in the second case. Then $m<2a^{1-\eta}$ and for **every** integer $0\le k\le a$
$$
   \sum_{i>k}\lambda_i\le(a-k)m+
                n(k+1)\left(a^{4D/(k+1)}-1\right).                        \tag{5}
$$
In particular if $b\ge2a$, the first bound of (4) improves to $(K+1)b\sqrt a$.

Liu's [Lemma 9.2 and §9.4](https://hexagonmath.org/pdf/2612.05492v3#page=50) give the underlying bounded-ratio argument, including concentration after taking a subsequence. See also [Proposition 2.1 of the five-comparison paper](https://hexagonmath.org/pdf/2612.06971v1#page=3). Below we handle $b\ge2a$ directly at rank $b$, keep the constants uniform, and bound the tail for each $k$.

### 3.2. Controlling the spread

We will repeatedly use
$$
 T\ \ge\ \frac{D_b}{2b!(1+ab)^b}\quad\text{if } J_b\ge D\log b,            \tag{6}
$$
since $K_b\ge D_b/(1+ab)^b$ by counting possible weights. The log of the denominator is at most $4b\log b$ eventually. Also $S\le D_a$ and
$$
          \log(D_b/D_a)=\sum_{l=a+1}^b\sum_{i=1}^a
                  \log\left(1+\frac{\lambda_i}{l-i}\right).
$$

**When $b\ge2a$** every nonzero row faces a zero in $J_b$. Thus
$$
            J_b=\sum_{i=1}^a\log(1+\lambda_i/b),\qquad
            \log(D_b/D_a)\ge g J_b\ge bJ_b/2.
$$
If $J_b\ge D\log b$, (6) gives $T>D_a$, a contradiction. This uses Liu's estimate only at rank $b$, where $|\lambda|\le b^2$. Thus
$J_b<D\log b\le2D\log a$.

**When $a<b<2a$** every rank $a\le j\le b$ satisfies $|\lambda|\le2j^2$. The paired differences for the first $\lfloor a/2\rfloor$ pairs can only increase under padding. Concavity gives $J_j\ge(a/j)J_a$. If $J_a\ge4D\log a$, then $J_j\ge D\log j$ throughout. Both endpoint estimates and all the growth estimates apply. Hence
$$
          T/S\ \ge\ (1+o(1))\exp\big(cgJ_a/2-g\log b\big)>1,
$$
a contradiction. So $J_a<4D\log a$.

In this same case let $r=\lfloor a/3\rfloor\ge a/4$ for large $a$. By area $\mu\le2b$, so $v=\log(1+\mu/b)\ge\mu/(3b)$. At rank $b$ the new zeros give $J_b\ge v\min(g,r)\ge vg/4$. In the Weyl quotient the $rg$ pairs of a row among the first $r$ and a new zero give $\log(D_b/D_a)\ge rgv$. If $g\mu\ge400D a\log a$, then
$$
    J_b\ge g\mu/(12b)\ge D\log b,\qquad
    \log(D_b/D_a)\ge ag\mu/(12b)>4b\log b.
$$
This again contradicts (6). Now the third input with $B=4D,\ C=400D$ forces $\mu<2a^{1-\eta}$.

### 3.3. From spread to area

In either case we have $J_n\le4D\log a$ and $m<2a^{1-\eta}$. For $1\le i\le a$ put
$$
 x_i=\log\left(1+\frac{(\lambda_i-\lambda_{n+1-i})_+}{n}\right).
$$
The $x_i$ are decreasing, nonnegative and sum to $J_n$. For every $i$,
$\lambda_i\le m+n(e^{x_i}-1)$, since at least one row in an opposite pair has length at most $m$. For $i>k$, the first $k+1$ terms give
$$
     x_i\le u=\frac{4D\log a}{k+1},\qquad
     e^{x_i}-1\le\frac{x_i}{u}(e^u-1).
$$
The second inequality is the chord bound for the exponential on $[0,u]$. Sum over $i>k$ and use $\sum x_i\le(k+1)u$. This proves (5). The file [Concentration.lean](Concentration.lean) proves this numerical step with $u>0$ arbitrary and a bound $(k+1)u$ on the spread.

At $k=K$ the exponent $4D/(K+1)$ is at most $1/2$. Thus the right side of (5) is at most
$2a^{2-\eta}+(K+1)b\sqrt a\le3b a^{1-\eta}$ eventually. This is $o(ab)$. The first $K$ rows carry at least half the area, proving (4). $\square$

### 3.4. The single remaining project input

Use only the third alternative of [the polynomial-gap draft, Theorem 1](../corner-response/Proof.md#1-statements) at the one fixed value $\epsilon=1/(2K)$. It proposes the comparison for $\lambda_1\ge a^2/(2K)$, which contains all the shapes in (4). This gives (1) under the second set of inputs. The threshold in this argument may be very large. For instance the estimate $3a^{-\eta}\le1/2$ alone would use $a\ge6^{10^6}$, and other thresholds in the proof are unspecified.

The concentration proposition by itself needs no result from this repository. It still depends on the three preprint inputs. Neither this proposition nor the single remaining project comparison has been independently certified here.

## 4. The finite question

Assuming either complete set of inputs, the threshold $a_0$ in (1) is independent of the partition, the height and the larger degree. By [Xuyang Peng, *Foulkes' conjecture at the quadratic boundary and for the seventh, eighth and ninth symmetric powers*, Theorem 1.2](https://hexagonmath.org/pdf/2612.00293v2#page=1), surjectivity in the opposite direction gives the ordinary comparison when $b\ge(a-1)^2-3$. Hence a possible failure must satisfy
$$
                 1\le a<a_0,\qquad a<b<(a-1)^2-3 .                    \tag{7}
$$
There are only finitely many such pairs and finitely many partitions for each. No list of the pairs follows without controlling $a_0$. Neither the reduction nor its formal check rules out isolated failures in (7).
