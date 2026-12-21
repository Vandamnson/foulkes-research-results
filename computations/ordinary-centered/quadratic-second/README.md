# A quadratic second row in ordinary Foulkes multiplicities

[Paper](output/pdf/Second.pdf) · [Proof in text](Second.md) · [Internal review](REVIEW.md) · [Numerical example](hook.txt)

For $\lambda\vdash ab$ put $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$ over the complex numbers. The draft proposes that for every fixed $\delta>0$ there exists $a_0(\delta)$ such that
$$
                b>a\ge a_0(\delta),\qquad\lambda_2\ge\delta a^2
                 \quad\Longrightarrow\quad S\le T.
$$
It gives no numerical onset. Independent mathematical review of the proof and earlier drafts is pending. There is no formal verification here. The full conjecture remains open in this work.

## Change from earlier results

The [previous comparison](../moving-center/Center.md#1-statement) needed $\lambda_3\le\epsilon a$. Here the third row and height can both grow proportionally to $a$, and the statement imposes no upper bound on either. A sequence of failures with $a\to\infty$ would have to satisfy both $\lambda_2=o(a^2)$ and $b-a=o(a)$, the latter by the [fixed relative gap argument](../relative-gap/Ratio.md#1-main-assertion-and-inputs).

The proof uses the [linear deviation theorem](../thin-classes/Thin.md#1-the-comparison) to choose a common width below the second row. Long rows and long columns in the two diagrams of differences are retained simultaneously. A [signed content formula](Second.md#6-signed-contents) and [strip estimate](Second.md#8-removing-strips) handle the remaining boxes. The [interior comparison](Second.md#11-comparing-the-two-orientations-in-the-interior) uses different arguments according to how many deficit boxes the target gains. At [the boundary](Second.md#12-equality-at-the-least-energy) a quadratic minimum separates the sizes of binary labels, allowing the other occupied groups to remain fixed.

For an example take $b=a+1$ and a hook $(p_0,1^k)$ below the second row. The [example in Section 13](Second.md#13-a-limiting-ratio-for-a-hook-below-the-second-row) has limiting values about $0.966964$, $0.415037$ and $0.438473$ for $p_0/a$, $k/a$ and $\lambda_2/a^2$ with the exact constants defined there. It predicts $S/T\to0.65157411\ldots$. The [finite table](hook.txt) reports exact multiplicities through selected $a\le28$. The ratios need not increase with $a$.

## Reproduction

Use Python 3.10 or later with assertions enabled, keeping the sibling [integer weight routines](../sum-bound/characters.py). The optional PDF build uses pdfLaTeX and the [shared header](../sparse-increments/reading_copy.py). The finite hook calculation is the slowest test and can take several minutes.

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in character strips reconstruct boundary hook
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
python3 -B reading_copy.py
~~~

[Character](character.py) compares the simultaneous extraction with multiset weights and Kostka inversion. [Strips](strips.py) compares direct strip removal with a falling factorial recurrence. [Reconstruction](reconstruct.py) compares the two numerical evaluations of omitted-letter contributions. [Boundary](boundary.py) checks identities for the least energy, the change in maximum and the paired product. [Hook](hook.py) computes finite values for the example. The tests check specified formulas and do not bound the analytic errors of the proof.
