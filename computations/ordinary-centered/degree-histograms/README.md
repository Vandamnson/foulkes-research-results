# A single logarithm in the ordinary Foulkes bound

[Paper](output/pdf/Degrees.pdf) · [Statement and proof](Degrees.md#1-the-result) · [Internal review](REVIEW.md) · [Finite example](Degrees.md#10-a-finite-comparison-at-gap-one-and-above)

Research draft of 21 December 2026, developed with OpenAI Codex. The byline is blank. Independent mathematical review of the proof and its dependencies is pending. No formal verification or priority claim is made.

For some absolute $C,a_0$ and all integers $a\ge a_0$, $b\ge Ca\log a$, the draft proposes

$$
           [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
                        \quad\text{for every }\lambda\vdash ab
$$

in characteristic zero. This would improve the [preceding bound](../grouped-slots/Groups.md#1-the-degree-bound) by one logarithm. The constants are ineffective. The result concerns ordinary multiplicities and leaves the unrestricted conjecture open.

[Sections 2 and 3](Degrees.md#2-restricting-the-possible-shapes) use earlier drafts to separate the third row from the lower rows. [Sections 4 through 9](Degrees.md#4-a-scalar-grade-and-two-distinguished-sites) give an independent comparison under hypothesis (2) even at gap one. The final degree bound uses [Peng's binary reduction](https://hexagonmath.org/pdf/2612.01518v1#page=3). At $a=32$ and $\lambda=(32b-66,33,33)$ a separate exact calculation gives a gap of at least 1,249,793 for every $b\ge33$, attained at $33$.

## Reproduction

Keep the adjacent directories of this repository. These checks use Python 3.10 or later with assertions enabled. Run in this directory. The optional PDF build also uses ReportLab, pdfLaTeX and the [shared header](../sparse-increments/reading_copy.py).

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for entry in batches compare packing growth release example \
             ../grouped-slots/layers ../grouped-slots/matrices \
             ../shifted-layers/dimension ../redistribution/characters_check \
             ../redistribution/centered_pair ../absolute-rows/coefficients \
             ../thin-classes/branching ../thin-classes/binary
do
    python3 -B "$entry.py" | diff -u "$entry.txt" -
done
python3 -B reading_copy.py
~~~

| Test | Recorded result |
|---|---|
| [Several batches in one minor](batches.py) | [10 modular ranks and 224 Weyl ratios](batches.txt) |
| [Centered dimensions and both losses](compare.py) | [1,823 labels and 12,950 pair choices](compare.txt) |
| [Two-letter encoding](packing.py) | [625 restoration identities and 4,845 encodings](packing.txt) |
| [Small hooks and redistribution](growth.py) | [10,891 grade inequalities and 400 reverse records](growth.txt) |
| [Releasing a site](release.py) | [72 full ranks and three negative controls](release.txt) |
| [Finite comparison](example.py) | [Two independent estimates of the gap](example.txt) |

These tests check finite steps. They do not certify the asymptotic theorem.
