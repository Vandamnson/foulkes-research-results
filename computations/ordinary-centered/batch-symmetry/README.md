# A tail of size up to a constant times $a\log a$ in the ordinary Foulkes comparison

Research draft developed with OpenAI Codex on 16 December 2026. Awaiting independent mathematical review. No priority claim or formal verification is intended. The unrestricted conjecture remains open in this investigation.

## Start here

Read the [consolidated proof](Proof.md). It contains the full argument for the strongest statement, independently of the earlier local saddle analyses. The main external estimates are the [Féray–Śniady bound on symmetric group characters](https://annals.math.princeton.edu/2011/173-2/p06) and the [Hardy–Ramanujan partition estimate](https://dlmf.nist.gov/27.14.E8).

For $\lambda=(ab-m-p,m,\nu)$ let $p=|\nu|$, $s=\ell(\nu)$, $w=\nu_1$. The proposed comparison in characteristic zero for fixed $0<\epsilon<1/8$ is
\[
 b\ge a\ge a_\epsilon,\quad
 a\le m\le a^{2-2\epsilon},\quad
 s,w\le a^{1-\epsilon},\quad
 p\le c_\epsilon a\log a
 \quad\Longrightarrow\quad [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].
\]
The constants $c_\epsilon>0$ and $a_\epsilon$ are not made numerical. The comparison is strict when $b>a$ and $p\ge a/200$. This is a result for ordinary multiplicities and does not assert injectivity of the canonical map.

For a concrete gap-one family let $a=4t^4$, $b=a+1$, $m=2a+w$, $s=2t^3$, $w=2t\lceil\sqrt{\log a}\rceil$, $\nu=(w^s)$. The area below the first two rows is $a\lceil\sqrt{\log a}\rceil$. The [determinant example](Columns.md) also gives a nonzero source. For a family with a long column of ones see [Rectangle, Section 4](Rectangle.md).

## Review priorities

* In Sections 3–4 check the treatment of the pure cap and the order of the two cutoffs. The $i=0$ term uses every marker degree. For $i\ge1$ the count expansion is used only on a restricted number of generators, and one high-degree term is restored and estimated separately.
* In Sections 5–6 verify the cumulative loss of internal factorials. The number of generators $N_0$ is allowed to exceed $a$. In particular the error for internal blocks of size below $\log a$ is charged against the external factorials.
* In Section 7 verify that the normalized trace estimate applies on the space after the earlier projections. For a block permutation only the internal symmetries of its fixed blocks are imposed before estimating the trace. The cycle average on moving blocks matters for the lower bound.
* In Section 8 check the alternating constituent in a narrow rectangle, the determinant used to add a column and the disjoint levels of the last three factors. This permits unbounded numbers of rows of length one.
* In Section 9 compare the estimates with their full logarithmic terms. The factor $f^\nu\exp(-p\log\log a)$ occurs on both sides.

## Development notes

[Theorem](Theorem.md) gives the first variant with a lower bound on $m$ and height at most $\sqrt m$. [Batches](Batches.md) treats the two uses of characters and [Levels](Levels.md) improves the cost at small second rows, giving [Range](Range.md). [Columns](Columns.md) and [Hooks](Hooks.md) treat special shapes. [Factorials](Factorials.md) increases the size bound and [Rectangle](Rectangle.md) removes the remaining condition on the unit rows. These are intermediate arguments. The archive also preserves the [earlier review package](../binary-absorption/README.md).

## Exact computations

Extract the complete archive and run `python3 -B reproduce.py` from this folder with Python 3.10 or newer and assertions enabled. The script checks the manifest, replays all five tests here and compares outputs byte for byte. The optional flag `--height` also replays six preceding stages. `--inherited` asks for still older tests. Rebuild the bundle using `python3 -B package.py`.

* [Marker tests](marker_check.txt) compare 6,456 low marker coefficients of the order expansion with a finite Gaussian-polynomial calculation. A separate cycle-character routine checks 1,370 individual multiplicities from 685 dominant shapes, including 89 shapes with $p\ge2a$. In 390 of the 685 comparisons the main term exceeds the exact difference. The test uses small integer marker cutoffs with $a-\mathrm{cut}>0$ and verifies each retained coefficient. The examples are not a numerical onset.
* [Permutation tests](batch_check.txt) enumerate 2,960 tensor permutations and compare their full cycle decompositions with the internal products around block cycles. The 3,150 conditional trace tests include 633 negative traces. Among the 516 nonzero spaces before a batch, 167 have zero final invariant dimension. This illustrates why the asymptotic estimates are necessary.
* [Projection tests](projection_check.txt) compare relaxed and full groups on 420 shapes. Discarding internal permutations increases the dimension in 412 of these comparisons.
* [Tableau tests](tableau_check.txt) use lattice-word enumeration. They check 385 partitions without unit rows, 4,310 skew translations, and 36,348 rectangular slot products in the alternative hook construction.
* [Rectangle tests](rectangle_check.txt) use cycle-index recursion to check 487 Schur involutions, 201 determinant comparisons including 47 positive cases, 75 complementary partition coefficients and 1,070 finite tilted sampling inequalities.

The tests support the identities and check conventions on small instances. They do not establish the asymptotic estimates, independent proof review or the full conjecture.

