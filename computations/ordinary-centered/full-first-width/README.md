# Foulkes multiplicities at the second row a+1

13 December 2026 · Research draft · Byline left blank for review

The proposed theorem is the ordinary plethysm comparison for all partitions of ab with second row at most a+1 and all 2 ≤ a ≤ b over the complex numbers. There is no bound on the number of tied parts beyond the partition conditions. The unrestricted conjecture remains open in this work. No assertion of priority is intended.

Read the [additional internal audit](Audit.md), which includes a separate verification of the 111 finite labels. External review remains pending.

Start with [the paper](output/pdf/Full-first-width.pdf) and [the review guide](Review.md). The complete LaTeX source is in `main.tex`. No other research folder is needed.

## Reproduce the computations

Run the commands below in this directory with Python 3.9 or later and assertions enabled. All programs use the standard library. The long calculation is the last one. The files ending in .txt are the expected outputs.

```sh
shasum -a 256 -c SHA256SUMS
python3 -B identities.py
python3 -B exceptions.py
python3 -B small.py
python3 -B first.py | diff -u first.txt -
python3 -B dimensions.py
```

The direct finite check in Section 9 is implemented by `small.py`. It computes the monomial characters independently of the centered character method, then compares every resulting pair of coefficients with that method. The latter is implemented in `dimensions.py`. Both methods use the same list of tails. Its size for each n is independently given by the binomial coefficient (2n−3 choose n−3), since the partition below the first row of the tail fits in an (n−3) by n rectangle.

The finite cases n = 3 through 6 are part of this version of the proof. All larger computations check consequences of the argument. None substitutes for reviewing the argument in general. The helper `vertices.py` supplies a fraction-free integer determinant.

## Rebuild the paper

Use pdfLaTeX with the packages listed in the preamble, including newpxtext and newpxmath. Two passes resolve the references.

```sh
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

This leaves the rebuilt file at `main.pdf`. PDF timestamps may vary. The included checksum list refers to the files in this release of the draft and checks.
