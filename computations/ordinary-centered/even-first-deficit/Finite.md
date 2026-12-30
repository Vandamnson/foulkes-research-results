# The finite comparisons

Use the notation of [the main argument](Proof.md). In both ranges below $\lambda_a=B-1$ and $g\ge2$. The programs use only exact arithmetic.

## 1. The smaller values of L

Take $B\le11$ and $L\le s-1$. Here $\sum_{i\ge2}(a-\lambda_i)_+=L+1=a-(B-1)$ is exhausted by the last row. Thus with $q=a+s$ the tail is exactly
$$
      (q,a+\pi_1,\ldots,a+\pi_r,a^{\,a-3-r},B-1),
              \qquad \pi\vdash a+1-2s,\quad \pi_1\le s .
$$
Also $B\ge s+1\ge4$ and $6\le a\le 2B-2$. These bounds give 173 possibilities including repetitions of $q$.

Keep a tail fixed. By OE Section A the source at any gap $g$ has upper bound the full centered multiplicity at that tail, obtained when the site cap first reaches $q$ at $g=s$. Denote it by $M$. The target maps onto $J_2$ at every gap $g\ge2$, and also onto $J_1$ when $L\ge0$, by the usual $Z$ derivative. Both $J_1,J_2$ depend only on the tail. The program [small.py](small.py) verifies $M\le\dim J_1$ whenever $L\ge0$ except two instances, and $M\le\dim J_2$ at those two and whenever $L=-1$. In the exceptional cases $(a,s,B,\pi)=(8,3,8,(3)),(10,3,10,(3,2))$ the pairs $(M,\dim J_2)$ are $(1,4857)$ and $(1,182475)$.

### Source

In the centered site space $W$ of dimension $a-1$ use the complementary type $\rho=(q-\lambda_a,\ldots,q-\lambda_2)$ with site character $\operatorname{sgn}^q$. Twist by $\det(W)^{-s}$. The required site character then becomes trivial because $a$ is even. The positive and negative partitions of the resulting rational type are $(L+1)$ and $\nu=(s,\pi)$, with a zero positive part omitted. The combined lengths are at most $a-1$. For a permutation of cycle type $\kappa$ let
$$
       \sum_{i\ge0} H_i t^i=(1-t)\prod_{c\in\kappa}(1-t^c)^{-1}
$$
be the symmetric power traces on $W$ and set $H_i=0$ for $i<0$. The inverse permutation has the same traces. By the rational Cauchy identity in [Mixed characters](../mixed-center/Mixed.md), the trace on the rational type is
$$
    \sum_{\nu/\mu\ {\rm vertical}} (-1)^{|\nu|-|\mu|}
                  H_{L+1-|\nu|+|\mu|}\det(H_{\mu_i-i+j})_{i,j}.
$$
Indeed extract one positive letter and use vertical Pieri on its contraction factors, followed by Jacobi–Trudi on the negative group. The desired $M$ is the average of this expression over permutation types with their class sizes.

### Targets

For $w=1,2$ in the ranges used here, $J_w$ is the original target multiplicity with gap $w$ and the same tail, since $aw-B\ge0$. Use the mixed character formula of [Mixed characters](../mixed-center/Mixed.md) at base $a$, trivial site sign and parameter $d=0$. The positive and negative labels at $n=a+w$ sites are
$$
       \alpha=(s+aw-B,s,\pi),\qquad \beta=(a^w,L+1)
$$
dropping any zero. When $\beta=(d_1,d_2)$ we extract the positive Schur coefficient at $\alpha$ by the Newton recurrence of [CC Boundary, Section 2](../centered-coefficients/Boundary.md) with negative alphabet $(1,u)$, including the two contraction factors by vertical Pieri. The negative coefficient is the difference at $u^{d_2}$ and $u^{d_2-1}$. Thus the helper `twoY` computes this coefficient, and all ordinary monomial weights in $u$ are recovered by summing the Schur coefficients for two letters.

For $\beta=(a,a,1)$ put $Y=(1,u,v)$. The required negative coefficient is $[u^a v]$ after multiplying by $(1-u)(1-v)(1-v/u)$. At $v$-degree zero use the previous two-letter character. Before multiplying by that alternant the coefficient at $v$ equals the two-letter character at $n-1$ sites times
$$
              \sum_{r\ge1} h_r(X)(1+u+\cdots+u^{r-1})
$$
minus the two-letter character at $n$ sites times $h_1(X)$. This follows by selecting exactly one site of negative $v$-degree one or a single extra contraction. The product by $(1-u)$ telescopes the sum at degree $r$ to $1-u^r$. The $v$-linear part of the alternant is $u-u^{-1}$. These are precisely the terms of `three_last_one`.

The log [small.txt](small.txt) records $a,s,B,L,\pi,M,J_w,\dim J_w$ in that order. Its last line counts only the exceptional comparisons at $L=0$.

## 2. The larger values of L

The program [large.py](large.py) and log [large.txt](large.txt) cover $6\le a\le20$ even, $3\le s\le a/2$, $2\le B\le\min(11,a-s)$ and every $\pi\vdash a+1-2s$ of width at most $s$. This describes every tail with $\lambda_a=B-1$ there, as in Section 1. All 3565 comparisons pass. Cases with zero source bound are counted but their target is unnecessary and omitted in the log.

Use precisely the same unrestricted centered source $M$ and the same $J_1$ two-letter formula as in Section 1. The computation uses fraction-free elimination for Schur traces. For the target recurrence, first omit the scalar degree-zero slot, then sum over the actual number of positive slots from zero to the requested site count. Each positive slot contributes degree at least one and one symmetric power on the positive alphabet, so a label longer than the number of positive slots has coefficient zero. This gives the pruning in `positive_slots`. Evaluate the second negative letter at $u=2^{256}$, the first at one. The polynomial coefficients at fixed positive degree $d$ and $n$ available slots are bounded by $(2n)^d$, strictly below this base throughout. Indeed the full labelled space is contained in the tensor power of the positive alphabet times $(\mathbb C^{2n})^{\otimes d}$ after symmetrizing the $d$ tensor positions simultaneously. Equivalently, for a fixed highest weight $\alpha$ bound by the full weight space, ordering its $d$ positive letters and assigning each one a slot and a choice of negative letter. Every ordinary monomial of that weight has such an assignment. Thus the nonnegative integer coefficients are recovered by digit extraction after evaluating the Newton recurrence exactly. The two vertical strips and the final negative coefficient difference are applied after unpacking. At $a\le8$ the original two-letter helper is checked as well.
