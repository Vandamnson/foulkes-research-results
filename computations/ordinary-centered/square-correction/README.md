# A test at the square for all Foulkes degrees

[Eight-page paper](output/pdf/Correction.pdf) · [Proof](Correction.md) · [Internal review](REVIEW.md) · [Earlier linear presentation](../cartan-relations/Presentation.md)

Research draft of 20 December 2026 developed with OpenAI Codex. Byline left blank for review. Independent review and formal verification are pending. The unrestricted ordinary Foulkes conjecture remains open in this work.

## What the result says

Fix the smaller degree $a$. A counterexample at **any** larger degree would force an orthogonal projection onto one irreducible copy in the kernel at the square. The projection must arise in a particular way from a function on partitions at degree $a+1$. The existence of a nonzero square kernel alone says very little about that requirement.

* [Theorem 1](Correction.md#1-the-two-degrees-in-the-test) allows exchanges between polynomial generators and multipliers to change the answer inside the common image. Exact exchange in the slot algebra forces a scalar multiple of the canonical map.
* [Proposition 2](Correction.md#3-a-single-span-of-incidence-vectors) gives a sufficient test by a single linear system on partitions of $a^2$ and $a(a+1)$ labels. [Theorem 3](Correction.md#4-the-exact-obstruction-at-the-square) identifies the space of admissible corrections by orthogonality.
* [Theorem 4](Correction.md#5-what-an-actual-counterexample-would-force) uses the whole family of corrections, even if every individual matrix is singular. Inequality (10) bounds a possible multiplicity loss at arbitrary gap by dimensions at the square. To rule out an ordinary counterexample it suffices to exclude the irreducible projection described there. We have not proved that exclusion.
* [Section 7](Correction.md#7-the-cost-of-extending-off-the-ideal) exhibits the extra cost of requiring a correction on every polynomial at the square. A model with an arbitrarily large minimum rank passes the earlier ideal test and fails this extension test.

The ordinary conclusion concerns the existence of an equivariant embedding. The argument does not assume injectivity of the canonical map or of an adjacent routing.

## Reproduction

Run the commands below here in Bash or Zsh using Python 3.10 or newer with assertions enabled. The programs use the standard library and perform exact arithmetic.

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in incidence extension blocks
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Calculation | Record | Scope |
| --- | --- | --- |
| [Labeled incidence](incidence.py) | [Output](incidence.txt) | All pointed orbits at orders two and three, then a modified common image to test nonzero obstructions |
| [Extension off the ideal](extension.py) | [Output](extension.txt) | The two module families in Section 7 |
| [Matrix spaces](blocks.py) | [Output](blocks.txt) | Correlated summands and the difference between projecting and intersecting the annihilator |

The programs share [rational elimination](eliminate.py). The tests of modified images and abstract modules check the method. They are separate from the actual Foulkes calculations. The [typesetting script](reading_copy.py) uses the shared [TeX header](../sparse-increments/reading_copy.py). Run it with Python, ReportLab and TeX Live to rebuild the reading copy. The PDF checksum can depend on the installation.
