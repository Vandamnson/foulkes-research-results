# A limit on pair transfers in the ordinary comparison

[Four-page paper](output/pdf/Linear-limit.pdf) · [Editable argument](Obstruction.md) · [Internal review](REVIEW.md)

19 December 2026. Byline-free research note developed with OpenAI Codex. Independent mathematical review and Lean verification are pending.

## What fails

The [height-independent argument](../outer-scale/Comparison.md) splits one high degree into two. In its final step an input whose low sites are all linear has the same property on output. Even if we allow every target summand with that property and at most two additional high sites, their combined dimension can be too small by an unbounded factor. This occurs at $b=a+1$ for three-row shapes.

The [proposition](Obstruction.md#1-a-limitation-of-the-transfer-argument) counts actual summands of both increments. All high multisets with repeated degrees are included. Its lower bound on the ratio is independent of the chosen transfers and of how their costs are weighted. For a second family even increasing the high count by a small constant times $\log a$ leaves too little room.

The note gives an example within the [earlier area bound](../redistribution/Comparison.md), where the full ordinary comparison holds. It does not challenge the positive theorem under its stated hypotheses. The new obstruction points to target terms containing nonlinear low sites or a greater change of high count. The unrestricted Foulkes conjecture remains open here.

## Reproduction

Run with assertions enabled in Bash or Zsh and Python 3.10 or later. Both programs use only the standard library.

~~~sh
set -e
set -o pipefail
for script in characters parameters
do
    python3 -B "$script.py" | diff -u "$script.txt" -
done
shasum -a 256 -c SHA256SUMS
~~~

The [character tests](characters.py) and their [record](characters.txt) use direct multiset enumeration, generating series and full three-letter Weyl extraction. The [parameter tests](parameters.py) and their [record](parameters.txt) check the numerical inequalities and examples using integers and rational arithmetic. The [PDF builder](reading_copy.py) uses TeX Live and ReportLab through the earlier [preamble](../sparse-increments/reading_copy.py). Run <code>python3 -B reading_copy.py</code> with the sibling directories in place to regenerate the PDF.
