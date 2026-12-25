# The ordinary Foulkes comparison at a polynomial gap

[Main argument](Proof.md) · [Character estimate](Response.md) · [Finite caps](Letters.md) · [Choosing the cut](Cut.md) · [High degrees](Tail.md) · [Local integral](Local.md) · [Transition formula](Ratio.md) · [Internal review and checks](REVIEW.md)

Research draft of 24 December 2026, developed with OpenAI Codex. The byline is blank for review. The proofs and their earlier project dependencies await independent verification. No claim of priority is made.

## Proposed result

Fix $0<\epsilon<1$. For sufficiently large $a$ and every integer $b\ge a+a^\epsilon$, [Theorem 1](Proof.md#1-statements) proposes that in characteristic zero
$$
                \boxed{\quad [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a]
                                  \quad\text{for every }\lambda\vdash ab.\quad}
$$
For example, this includes $b=a+\lceil a^{1/100}\rceil$ eventually. There is no numerical estimate for how large $a$ must be. The onset can depend on $\epsilon$, so substituting $\epsilon=1/\log a$ is unjustified.

At every $b\ge a$, the same proof proposes the comparison for $\lambda_1\ge\epsilon a^2$, or when at least $a^\epsilon$ of the first $a$ rows have length at most $(1-\epsilon)a$ after padding by zeros. The [previous proof](../strip-moments/Proof.md#1-statements) required an additional bound on the number of distinct lengths.

If the argument holds, then along a sequence of failures with $a\to\infty$ the gap must grow more slowly than any positive power of $a$, $\lambda_1=o(a^2)$, and for each fixed $\delta>0$ the number of rows among the first $a$ with $|\lambda_i-a|\ge\delta a$ must also grow more slowly than every positive power of $a$. A fixed positive gap, including one, is allowed. **The unrestricted conjecture remains open in this work.**

## Why the cut can be made

A proof by coefficient extraction keeps the longest rows and columns as individual variables and treats the remainder by symmetric group characters. The earlier version needs space around the dividing length to control a signed product. Counting boxes guarantees some space, but the leading correction from a transposition can be larger than this space.

The [character calculation](Response.md#41-keeping-the-first-two-terms) keeps the transposition term with its sign. The [site identities](Letters.md#1-three-identities-at-a-finite-cap) put the same correction into the retained lengths, with opposite signs for rows and columns. One can therefore look for space among [transformed sizes](Cut.md#2-choosing-the-three-thresholds). There is an exact example. For $L$ independent scalar draws with geometric weight $x$, the total mean is $v=Lx/(1-x)$ so $Lx=v/(1+v/L)$. For $L$ bits with odds $y$ the mean is $v=Ly/(1+y)$ so $Ly=v/(1-v/L)$. On the character side the hook-content formula at $L$ equal letters gives the same signed denominator for one corner. [The exact test](content.py) checks this family.

Even with this correction, a fixed-radius estimate does not justify integrating the entire crossing product. [The tail bound](Tail.md) first groups by the total number of removed boxes and controls those coefficients on different circles. Only a [short polynomial](Local.md) enters the final local calculation.

## Limiting ratio

[Theorem 2](Ratio.md#1-statement) proposes a formula for the logarithmic multiplicity ratio per unit gap near the transition in area below row two. Under its explicit second-row, third-row, area, height and square-sum hypotheses it removes both extra restrictions on the location of the area from [the earlier result](../cycle-roots/Ratio.md#1-statement). For an [example with all that area in the retained rows](Ratio.md#5-all-the-mass-in-the-retained-rows) and gap one, the predicted ratio tends to $\max(1,e^{\beta-2})$.

## Reproduction

Use Python 3.10 or later with assertions enabled from this directory in the repository. The tests use the standard library and earlier sibling files. [The review](REVIEW.md#finite-checks) explains what each calculation establishes.

```sh
set -eo pipefail
for name in anchor content letters merge portions inverse degrees interpolation powers
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```
