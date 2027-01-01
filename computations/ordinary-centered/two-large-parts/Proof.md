# Two exceptional sites in the ordinary Foulkes comparison

Research draft of 1 January 2027, developed with OpenAI Codex. Independent review and formal verification are pending.

Let $1\le a\le b$, $\lambda=(A,B,\nu)\vdash ab$. Define
$$
 m=\ell(\nu),\quad d=|\nu|-2m,\quad q=\nu_1,\quad
 k=\#\{i:\nu_i\ge2\},\quad N=\sum_{i\ge1}(\nu_i-2)_+,\quad C=\sum_{i\ge2}(\nu_i-2)_+ .
$$
For $d>0$, we have $N=d+m-k$ and $C=N-q+2$.

**Theorem.** Suppose $m\ge48,\ d\ge3$. Put $D=d$ for odd $d$ and $D=d+2$ for even $d$. In characteristic zero,
$$
 \boxed{\ q\ge\max(2D+2,D+14),\qquad k\ge2D,\qquad N+C\ge5D\ }
 \quad\Longrightarrow\quad
             [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].
$$
This is a sufficient condition on the tail for every gap $b-a$.

## How the comparison changes

In the [earlier calculation](../growing-above-mean/Proof.md) a bound on $q$ allowed at most one binary line with nonzero first cohomology among the occupied sites. Lowering this bound lets two such lines occur at once. Two issues arise. Their cohomology may interact with the single-line terms, and sites of equal degree give a symmetric or exterior square after taking invariants.

1. [The two-site calculation](TwoSites.md) retains both degrees of cohomology together. Sections 2–4 isolate the part of the Koszul numerator needed at large twists and filter by the maximum transverse degree. For distinct exceptional degrees, §5 applies the one-line calculation twice. For a tie, §6 computes on the product of two lines, including the exchange sign. Section 7 isolates the only possible subtraction at the last degree and absorbs it in a genuine remainder.
2. [The binary comparison](TwoStrings.md) handles the new products. It expands one difference into exterior-power terms and compares them for each index. The adjacent case uses a separate bracket identity to avoid a loss on division by the two-dimensional character.
3. [The final bounds](ShortOffsets.md) replace the preliminary assumptions of the two-site calculation. Section 1 uses alternation among the higher ordinary sites to guarantee shifts of at least five. Section 2 proves this is enough for the binary comparison. Section 3 gives the needed bounds at the consecutive pairs, including the endpoints. Use these changes throughout §7 of the two-site calculation. For even $d$, the comparison at the first twist uses lengths $m\pm2$ with excesses $d\mp2$. The minimum length is therefore 46 and the largest excess is $D$. This proves the stated implication. $\square$

The new condition on $q$ is weaker for large $D$. The earlier criterion can still be better for small $D$.

## Sharp length within this criterion

Write
$$
          Q=\max(2D+2,D+14),\qquad
          N_0=\left\lceil (5D+Q-2)/2\right\rceil .
$$
For fixed $m\ge48,d\ge3$, a tail satisfying the box exists **if and only if**
$$
                              m\ge 2D+N_0-d.                              \tag{1}
$$
Indeed $2N\ge5D+q-2$ and $m=N+k-d$ prove necessity. Conversely, set $k_0=m+d-N_0$ and take
$$
                 \nu=(Q,N_0-Q+4,2^{k_0-2},1^{N_0-d}).
$$
The inequalities $Q-2\le5D\le3(Q-2)$ give $2\le N_0-Q+4\le Q$. This partition has length $m$, size $2m+d$, $k=k_0\ge2D$ and $N=N_0$. It fits under two leading rows even at $a=m+2,b=m+3$, since $Q\le N_0+2\le m-d+2$ and $ab-|\nu|\ge2Q$.

For $D\ge12$ the right hand side of (1) is $\lceil 11D/2\rceil-d$. In particular for odd $d\ge13$ one can take $m=(9d+1)/2$. The resulting tail mean $2+d/m$ tends to $20/9$. At $d=13$ this gives
$$
      a=61,\quad b=62,\quad
       \lambda=(1826,1825,28,22,2^{24},1^{33}).
$$
Its $m=59$ is below the earlier length threshold 64. The limit concerns a family meeting the tests. The statement does not cover all tails of mean at most $20/9$.

See the [reproduction guide](README.md) for supplementary checks. The unrestricted ordinary conjecture remains open here.
