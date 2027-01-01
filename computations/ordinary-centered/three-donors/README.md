# Equations of forms with a linear factor

[Paper](LinearFactor.pdf) · [LaTeX source](LinearFactor.tex) · [Proof outline with links](Proof.md)

This draft treats three questions about common transfer operators over $\mathbb C$.

* **A.** In degree $d+1$, the proposed space of equations of degree-$d$ forms having a linear factor is zero for odd $d$ and the single rectangular Schur module $\mathbf S_{(d^{d+1})}V^*$ for even $d$. No degree or dimension cutoff is needed. This supersedes the [partial classification](../critical-factor/Proof.md) and avoids the finite checks there.
* **B.** For $b\ge m\ge2$ the [marked transfer](Marked.md) on $m$ labelled degree-$b$ donors takes $b-m+2$ letters from one and one from each of the others. Its proposed kernel is exactly $\mathbf S_{(b^m)}V^*$, removing the [earlier second-row restriction](../labelled-factors/Marked.md).
* **C.** Extracting $b-m+2$ successive common letters has kernel contained in the alternating donor space. Section 5 gives a short new derivation of the [labelled theorem](../labelled-factors/Proof.md) from B. Both the number of receivers and the distribution of letters distinguish C from B.

The paper gives the argument in order, including the [two-receiver calculation](TwoReceivers.md), [exchange formulas](Swaps.md) and [overlap argument](Overlap.md). No numerical check is required as a lemma. Vanishing on forms with a single linear factor and vanishing on completely split forms impose different conditions.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in swap_check marked_check
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

[swap_check.py](swap_check.py) uses [the original pattern generators](../critical-factor/chains.py) modulo $1000003$ to test the two coefficient criteria in the appendices. [marked_check.py](marked_check.py) independently expands donor monomials after substitution and computes ranks modulo the same prime, grouping letter weights up to permutation. Each line in [its output](marked_check.txt) compares the resulting nullity with the Weyl dimension of the predicted rectangle, with dimension zero in too few letters.

## Rebuilding the paper

The TeX source uses the supplied [diagram](ReceiverDiagram.pdf). Run the following twice with a TeX installation containing the packages listed in the source, including newpx and Source Sans Pro.

```sh
pdflatex -no-shell-escape -halt-on-error LinearFactor.tex
```

To regenerate the diagram, run `python3 -B diagram.py` first with ReportLab installed. For the recorded build the diagram and the paper each reproduced byte for byte in a clean folder with the same software. PDF hashes can differ across font and TeX installations.
