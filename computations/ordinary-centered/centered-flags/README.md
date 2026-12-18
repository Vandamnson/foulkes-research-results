# Random flags and the ordinary Foulkes comparison

Local research draft, 13 December 2026. Independent verification is pending. The ordinary Foulkes comparison remains unresolved here for general partitions.

Read [the draft](output/pdf/Centered-flags.pdf) and [review guide](Review.md). Theorem A gives a criterion on a single partition. Section 2 includes a family with repeated rows where the cap matters even at adjacent parameters. Section 11 treats staircases separately.

## Reproducing the checks

From this directory use Python 3.9 or later with assertions enabled and a TeX installation with newpx and the other packages in main.tex.

```sh
shasum -a 256 -c SHA256SUMS
python3 -B check.py | diff -u checks.txt -
python3 -B flags.py | diff -u flags-output.txt -
pdflatex -halt-on-error main.tex
pdflatex -halt-on-error main.tex
```

The figure tail.pdf is included. Regeneration with diagram.py requires ReportLab. Neither test program relies on a computer algebra system. The sample calculations do not certify the general inequalities.
