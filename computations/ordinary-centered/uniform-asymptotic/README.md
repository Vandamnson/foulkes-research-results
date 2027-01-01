# Two reductions for the uniform asymptotic Foulkes inequality

[Paper](Uniform.pdf) · [Proofs](Proof.md) · [Bounded-width argument](Variation.md) · [Review and limitations](REVIEW.md)

Research draft, 1 January 2027, developed with OpenAI Codex. The byline is blank for review.

For $\lambda\vdash ab$ in characteristic zero, write $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$. We give two **conditional** deductions of $S\le T$ uniformly in $b\ge a$ and the shape for all sufficiently large $a$.

* [Concentration](Proof.md#3-second-reduction-by-concentration-in-the-first-rows). Using results of Liu and Peng, every sufficiently large failure would have all but at most $3ba^{1-10^{-6}}$ boxes in the first $K$ rows for an absolute $K$. This step uses no project comparison. It reduces the asymptotic problem to one fixed case of [the proposed first-row comparison](../corner-response/Proof.md#1-statements).
* [Variation](Proof.md#2-first-reduction-by-the-first-row-and-the-variation). Two project estimates and Liu's rectangle comparison suffice. The constants in the last input are fixed before taking $a$ large.

[Mingchang Liu already obtained the same conditional asymptotic conclusion](https://hexagonmath.org/pdf/2612.06971v1#page=3) assuming five earlier project comparisons. We make no priority claim. The estimates used here are research inputs. There is no explicit onset. Even if all inputs hold, isolated failures may remain.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification of the plethysm estimates are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in window_check review_anchor review_middle
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

## Lean checks

Use Lean 4.34.1 in a Mathlib environment with the [tested revision](https://github.com/leanprover-community/mathlib4/tree/d13f23b723b8a846827a245b89c10fc7d3f11612) already built. Run these commands with that environment active and this directory as working directory.

```sh
set -eo pipefail
lean -j 2 Reduction.lean | diff -u lean-check.txt -
lean -j 2 Concentration.lean | diff -u concentration-check.txt -
```

[Reduction.lean](Reduction.lean) takes three comparisons as arguments and proves the uniform numerical implication for decreasing, zero-padded rows of the correct area. [Concentration.lean](Concentration.lean) bounds the tail area assuming a bound on the paired logarithmic spread. Neither file formalizes plethysm multiplicities, any preprint estimate, or the full conjecture.

## Paper

The [five-page PDF](Uniform.pdf) puts the concentration result first. The [detailed notes](Proof.md) put the variation argument first, so the equation numbers differ. Run the following with pdfLaTeX and the packages listed in [the source](Uniform.tex). The PDF was built with TeX Live 2025. Other installations may produce a different binary.

```sh
mkdir -p build
pdflatex -halt-on-error -output-directory=build Uniform.tex
pdflatex -halt-on-error -output-directory=build Uniform.tex
```
