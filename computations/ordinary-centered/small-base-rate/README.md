# Relative multiplicity comparison at small common row lengths

Local research drafts prepared with OpenAI Codex, 15 December 2026. The arguments await independent mathematical review. They make no priority or formal verification claim.

## Results for review

Let $q,r,l$ be fixed with $q\ge1$, $r\ge2$, $l\ge0$, $b=a+q$ and
\[
       \lambda=(c+\alpha_1,\ldots,c+\alpha_r,\ c^{a-r-l},
                                    \ c-\beta_l,\ldots,c-\beta_1)
                                                   \vdash ab.
\]
The lists are nonnegative weakly decreasing partitions with $\beta_1\le c$ when present. Write
\[
      S=[s_\lambda]h_a[h_b],\quad T=[s_\lambda]h_b[h_a],\qquad
                   B=\prod_{i=2}^r(1+\alpha_i/a).
\]
For $c=o(a)$ and $B/a\to\infty$ the proposed result is eventual positivity of both multiplicities and $T/S\to\infty$. Together with [the constant-block comparison](../unequal-rows/README.md), it gives the ordinary inequality uniformly at $0\le c\le b$ and $B\ge K a$ for sufficiently large $K$ and $a$. Neither threshold is explicit.

[Comparison](Comparison.md) gives the ratio including a leading constant under an interior condition. It applies also to some sequences with $B$ only of order $a$. For example when $q=1$, $c=2$, $r=2$, $l=0$ and the top two rows are equal, it predicts $T/S\sim a^2/8$. For $q=c=1$, $r=3$, $l=0$ and three equal top rows at $3\mid a$ it predicts $T/S\sim e^{-2}\binom{a+1}2$. The relative equivalent is for fixed $c$. For growing $c$ the log ratio is determined up to $o(c)$.

The unrestricted conjecture remains unresolved in this work. In particular at small common row lengths the argument leaves cases where $B/a$ is small or the limiting parameters approach a boundary. It does not cover an arbitrary number of exceptional rows or a varying gap. The [simultaneous projection](../simultaneous-sites/README.md) gives an independent finite comparison near the full rectangle with no fixed-gap assumption.

## Proof guide

1. [Shift](Shift.md) compares two products at the same parameters with site degrees differing by $q$. The extra monomials on a face of the composition simplex contribute to the constant. With one principal positive coordinate the corresponding cutoff contribution tends to zero.
2. [Factor](Factor.md) proves relative cancellation of the positive-letter factors. The reference critical equations do not require a label of that degree to exist. Check the normalized derivative perturbation, the exact common shifts at ties, and the passage from sublinear deficits to the hook factors.
3. [Comparison](Comparison.md) applies the formula to the ordinary inequality and derives the two explicit tests. At $s=0$ the full limiting parameter condition is automatic. At $s>0$ verify the interior condition before using the ratio formula.

The analytic prerequisites are [the sublinear extraction lemma](../unequal-deficits/Rare.md), [the angular and scale argument](../unequal-rows/Many.md) and [the centered alternants](../harmonic-products/Extraction.md). Earlier results include [the degree-cap limit](../logarithmic-traces/Saddle.md), [the relative window](../logarithmic-traces/Relative-window.md) and [the centered variance comparison](../centered-variance/Comparison.md).

## Reproduction

Keep all sibling directories and run in this directory with assertions enabled.

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The first verifies the manifest and repeats the two exact character calculations and their ratio diagnostics. The second adds the shift diagnostic and all inherited tests including NumPy, SciPy and mpmath calculations. The records are compared byte for byte. The archive builder [package.py](package.py) is separate.

* [binary.py](binary.py) uses Gaussian polynomial differences and the binary symmetric square. There are 22 mixed and four direct cross-checks. At $a=256$ the exact multiplicities have 143 and 146 digits and $8T/(a^2S)$ is about $1.0021883$. [Record](binary.txt).
* [exterior.py](exterior.py) uses packed integers and Pieri to compute seven exterior comparisons. At $a=24$ the normalized ratio is about $1.1429463$, so the leading term still differs appreciably at the available sizes. [Record](exterior.txt).
* [shift.py](shift.py) tests the two contributions to the change in the logarithm at one and three principal positive coordinates, at both parities. A geometric summation evaluates the thin cutoff without enumerating the simplex. [Record](shift.txt).

The exact tests concern the listed finite parameters. The numerical results do not certify the limiting estimates.
