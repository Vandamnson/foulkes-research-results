# Two short rows and a projection from binary quadratics

[Mathematical draft](Proof.md) · [Empty sites](Proof.md#3-splitting-according-to-empty-sites) · [Repeated quadratic](Proof.md#4-a-projection-with-one-repeated-quadratic) · [Arbitrary quadratics](Proof.md#5-many-independent-quadratics) · [Final projection](Proof.md#7-restriction-to-the-matrix-equations) · [Internal review](REVIEW.md)

Research draft of 24 December 2026, developed with OpenAI Codex. The argument is self-reviewed. Independent mathematical review and formal verification are pending. The unrestricted ordinary conjecture remains open.

Take $b=a+g$ odd, $g\ge1$, and $\lambda\vdash ab$ with at most $a$ rows. Pad with zeros and suppose the first $a-2$ rows have length at least $b$. Write $L$ for the number strictly longer than $b$ and $u,v$ for the last two lengths. The proposed result compares **all copies** at a given weight,
$$
                S=[s_\lambda]h_a[h_b]\le T=[s_\lambda]h_b[h_a].
$$

* For $g=1$, $u\ge1$, a sufficient bound is $b\ge168L+150$. For $u=v=1$ this reduces to $b\ge168L+129$.
* For $g\ge2$, [Theorem 1](Proof.md#1-result) gives an explicit sufficient bound of order $gL+g^3$ that permits both short rows to be empty. The theorem also gives a vanishing criterion.
* For the [nearly square family](Proof.md#8-the-nearly-square-family) with $g=1$, $u=v=1$, $L$ is the least integer with $L(L+1)/2\ge a$. The result covers all even $a\ge57000$. The numerical onset is only sufficient.

For the last family two separate small calculations give

| $a$ | Excess above $b$ | $S$ | $T$ |
|---:|:---|---:|---:|
| 8 | $(5,5,4,2)$ | 129 | 5,751 |
| 10 | $(5,5,5,5)$ | 201 | 61,505 |

These [counts](counts.txt) use symmetric functions. They leave intermediate sizes outside the theorem undecided by this calculation. The [earlier construction](../three-directions/Proof.md#10-detecting-the-near-square-vectors-off-the-diagonal) gives nonvanishing on a specified subspace for every even $a\ge8$.

## Reproduction

Use Python 3.10 or later with assertions enabled. The seven checks use only the standard library. Run from this directory.

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in quotient products paths words brackets bounds counts
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Check | What is checked |
|---|---|
| [Empty sites](quotient.py) · [output](quotient.txt) | The two parts of the quotient at one excess letter, using relation matrices and the dimensions from a regular sequence. |
| [Products](products.py) · [output](products.txt) | Evaluation at three ternary factors and multiplication in ordered degree four, giving an alternative verification for the cubic input. |
| [Paths](paths.py) · [output](paths.txt) | The reduction of triples of traceless matrices and a four-tensor evaluation of value 24. |
| [Words](words.py) · [output](words.txt) | Signed permutations on 12,787 independent input columns, including the two empty sites at gap one. |
| [Brackets](brackets.py) · [output](brackets.txt) | Small projection matrices, including full ranks and losses below the bound. |
| [Estimates](bounds.py) · [output](bounds.txt) | 250,600 degree lists, two positive orders of vanishing on the chart and the family threshold. |
| [Counts](counts.py) · [output](counts.txt) | Nine pairs of ordinary multiplicities by the mixed character identity and Newton identities. |

The proof of (2) uses the [quadratic stabilization theorem](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex#L77-L98) together with the elementary quartic evaluation. The seven tests are reproducibility checks. Their finite ranks are not assumptions in the general proof.
