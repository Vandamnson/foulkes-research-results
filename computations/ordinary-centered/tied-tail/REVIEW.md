# Internal review of the repeated-row construction

This directory contains an AI-assisted research draft. No independent human review or formal proof check is implied. The links in [the proof](Proof.md) identify the earlier drafts assumed, in particular the two-full-column theorem and the complement, derivative and transposition arguments of OE.

## Scope and proof checks

* The theorem requires $b=a+1$, $\ell(\lambda)=a$, $\lambda_2=b+1$. The first-row excess may be zero and any feasible number of tail rows may equal $b+1$. The proof invokes two full columns before assuming the last part is one. In that remaining situation the excess is positive.
* In even width the doubleton variables anticommute. The quotient induction uses an output containing $Y_x$ with exactly one incident edge. A marker $x$ in the input would require an additional incident edge. The $j=1$ Gram calculation and the $j\ge2$ length exclusion are separate. At active degree exactly twice the number of sites, first cohomology is excluded by Schur length, so no strict degree inequality is assumed there.
* In odd width the doubletons commute. The leading equation may have a kernel in length $b$. The next-size test uses degeneration through a three-dimensional radical. The trace removes the scalar ambiguity in the one-marker calculation. For the general calculation, the ordinary profile prescription and the residue on the symplectic quotient were reviewed separately.
* A sign needed correction when reading an output covector across the input covectors in the combined exterior algebra. With the signed complement in [Higher](Higher.md), the leading biform is $(-1)^jQ^j$. This choice keeps the second profile equal to $M$ or $M+S$ with the pole scalars in that file. For zero remaining marker degree, $M$ alone gives zero in the test, and $S$ is essential.
* The argument at $k=2$ uses only the leading profile. At two small widths one more pair of profiles loses one dimension. The $k=3$ proof retains both allowable summands and identifies the only label they could affect. That label is checked directly. The estimate for the groups in [Profiles](Profiles.md) uses $j\ge21$ when $m=11$ and $q\ge32$.

## Reproducibility

[balance.py](balance.py), [excess.py](excess.py) and [ordinary.py](ordinary.py) perform the finite parts of the proof. The first uses exact elimination with integer columns, clearing each pivot by cross multiplication and removing common factors. The other two use exact weight recurrences. A separate internal calculation of the small profiles by modular bounds for first cohomology gave the same two exceptions.

The remaining tests are cross-checks. Modular ranks certify the tested full ranks over $\mathbb Q$. They do not establish identities at unrestricted parameters. The exterior calculations in [residues.py](residues.py) and [low.py](low.py) work over the integers and evaluate the formulas in the combined exterior algebra. In the residue test the weak symplectic pair has weight one in the parameter. Each factor of the skew form using that pair accounts for precisely two weak indices, so counting indices after removing those contributed by the prescribed triple records the exact power before the inverse is applied. This tests the poles without invoking the simplified operator formulas from Higher Section 3.

## Assembled draft

A fresh AI review covered all six proof files, OE Sections A–D and 7, and the cited two-full-column argument. It found no fatal gap. A separate reconstruction of the finite matrices and geometric-series counts agreed on all six group dimensions, the thirteen residual profile tests, the fifteen partitions at $b=5$ and the two special comparisons. The review confirmed the common sign convention and the two nonzero pole scalars. We added clarifications on the relative normalization under transposition and on selecting the largest nonzero polynomial component before specialization. The proof remains a research draft.
