# Ordinary Foulkes for tails averaging at most two boxes

Research draft of 1 January 2027, developed with OpenAI Codex. We work in characteristic zero. The proof uses the earlier research drafts linked below, including their exact computations. Independent review and formal verification are pending.

## 1. Statement

Write a partition of $ab$ as $\lambda=(A,B,\nu)$, padding the first two rows with zeros if necessary. Set $p=|\nu|$ and $m=\ell(\nu)$. For all $1\le a\le b$ we propose
$$
       \boxed{\displaystyle
         p\le2m\quad\Longrightarrow\quad
              [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].}
$$

Equivalently, among the rows **after the first two**, each box to the right of column two can be matched to a different row of length one. This follows by summing $2-\nu_i$ over those rows. There is no fixed bound on the third row. For example, for every $q\ge5$ this includes
$$
                \nu=(q,1^{q-2}),\qquad
                \nu=(q,q,1^{2q-4}),
$$
including equal leading rows whenever the size and dominance conditions allow them. For $q=6$ the second example gives $\lambda=(68,68,6,6,1^8)$ at $(a,b)=(12,13)$. The criterion also permits arbitrary insertion of twos. It leaves out, for example, $(q^m)$ below the first two rows with $q>2$.

## 2. Argument

A one-row partition has multiplicity one on both sides. Two rows give equality by Hermite reciprocity. If $m+2>a$, the source multiplicity vanishes by Pieri. The diagonal is equality, and the [width-four theorem](../four-threes/Proof.md) handles $\nu_1\le4$. Thus take $q=\nu_1\ge5$ and $b>a\ge m+2$.

Keep $\nu$ fixed. Group the multiplicities at all $A\ge B\ge q$ into one binary character, attaching $\operatorname{Sym}^{A-B}\mathbb C^2$ to each copy. The binary special linear group distinguishes these pairs because their sum is prescribed. For a site count $s$ and inner degree $c$, project the shear kernel onto terms using a letter of $\nu$ on every site. Write the resulting character as $P_{s,c}$.

1. [GeneralRow, Sections 2–4](GeneralRow.md#2-a-single-shuffle-and-the-small-degrees) reduces the comparison to the sum over $m+2\le s\le p$ of
$$
           G(a,b-s)P_{s,a}-G(b,a-s)P_{s,b},
       \qquad G(i,j)=\operatorname{Sym}^j(\operatorname{Sym}^i\mathbb C^2).
$$
   A negative symmetric index gives zero. The reduction means the actual character difference dominates this sum. The centered multiplicity for $\rho=\nu-(1^m)$ can grow at several successive numbers $M$ of sites. In the relevant range each increment $e_M$ survives the individual degree bound.
2. [GeneralRow, Section 5](GeneralRow.md#5-why-the-relations-separate) separates the relations from these different starting indices. In a fixed degree the only possible differential between two positive rows would require a quantity to change from positive to negative as it increases. The resulting decomposition (10)–(11) has genuine free coefficients and explicit signed terms indexed by the starts.
3. [GeneralPair](GeneralPair.md) compares a whole signed contribution at once. Together with the shift by two ones in [GeneralRow, Section 6](GeneralRow.md#6-the-first-positive-twist), this proves the assertion for $p<2m$.
4. [EqualMean](EqualMean.md) proves the case $p=2m$. At the smallest site count a determinant changes the problem to one on alternating sites. At larger counts a [restriction on centered shapes](Strip.md) justifies the shift outside four exceptional pairs of parameters. The possible negative binary multiplicity is confined to $a+1=b$, $A=B$. A moment inequality, including the [rational bounds near a row](EqualMoment.md), settles this multiplicity. This argument also handles $m=q-1$, for which the earlier decomposition at the smallest site count was not asserted.

These cases exhaust $p\le2m$. The proof uses the finite checks recorded in [the reproduction guide](README.md).

## 3. A further comparison

In three families admitting a free decomposition there is a stronger [mixed difference inequality](FreeMixed.md). There one holds $(B,\nu)$ fixed and changes both orders, declaring the multiplicity zero whenever the resulting label is illegal. In particular the ordinary gap increases weakly in $b$. This consequence uses the theorem above at the boundary of legality. The proof of the theorem itself does not depend on the mixed inequality.

The unrestricted conjecture remains open in this work.
