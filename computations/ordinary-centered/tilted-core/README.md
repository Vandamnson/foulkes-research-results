# Linear deviations with either parity

Research draft of 23 December 2026, developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and formal verification are pending.

The [proof](Tilt.md) compares the ordinary characteristic-zero multiplicities $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$. Take $2\le s\le a<b$ and $\lambda\vdash ab$ of length at most $a$, padded with zeros. For the first $a-s$ rows measure the total deviation
$$
                 w=\sum_{i=1}^{a-s}|\lambda_i-(b+s)|.
$$
The last $s$ rows can have arbitrary shape subject to the hypotheses and the total area.

* With $d=s+b-a$, $g_j=\binom{2j-1}j$, the direct estimate gives $T\ge e^{b/4} S$ and $T>0$ if $b\ge e^{2000}$, $d\le10^{-40}b^{1/4}$, $g_d\ge5b/2$ and $w\le10^{-150}b$. Under these conditions $g_s\ge5b/2$ also gives $S>0$.
* Combining the estimate with earlier drafts gives $S\le T$ for every gap if $b\ge e^{2000}$, $s\le10^{-41}b^{1/4}$ and $w\le10^{-150}b$.
* The [logarithmic comparison](../logarithmic-bound/Comparison.md) gives a further extension for sufficiently large $b$ with $a-s\ge C\log b$ and the same $w$ bound. Both $C$ and the onset in this version are unspecified.

Each statement treats both parities of $b+s$. The [previous linear estimate](../fermat-lifts/Fermat.md) allows much larger deviations when $g_s\le .9b$. The [previous fourth-root estimate](../exterior-ground/Exterior.md) has a larger explicit range of $s$ and allows $w\le\sqrt b/100$. See [the example](Tilt.md#a-family-where-the-tilt-matters) and [internal review](REVIEW.md) for the distinction and limitations. The general ordinary Foulkes conjecture remains open in this work.

## Reproduction

Run the commands below from this folder in a checkout that keeps the sibling directories. Tested with Python 3.13.5, NumPy 2.3.1 and mpmath 1.3.0. The numerical experiment prints rounded values. Last digits may depend on the numerical libraries.

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in identity deletion geometry saddle bounds
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Check | What it tests |
| --- | --- |
| [Identity](identity.py) · [output](identity.txt) | Expand the site and Weyl products and compare with a direct ordinary character calculation on 356 individual multiplicities, of which 225 are positive. Both calculations use the weight and Weyl routines in [ordinary.py](../exterior-ground/ordinary.py). Omitting the three cross factors one at a time changes 192, 170 and 82 answers respectively. A further 32 comparisons use Murnaghan–Nakayama and a wreath product average independent of those routines, including gaps of two. |
| [Deletion](deletion.py) · [output](deletion.txt) | At identity core and $z=1/4$, compare the exact rational disjoint block calculation with 72 product expansions. Test 1,136 one-box ratios at ranks 12 and 20, through total label size six. |
| [Geometry](geometry.py) · [output](geometry.txt) | Test 4,840 multisets of fourth roots, pair splits, five Gaussian cubic moments using a separate expansion in monomials, and 36 fourth moments of composition weights. |
| [Critical point](saddle.py) · [output](saddle.txt) | Compare the orbital determinants at ranks two through six and try undamped Newton steps on eleven small examples. Seven reach a positive Hessian at a stationary point. Four failures at rank four are preserved in the output. |
| [Constants](bounds.py) · [output](bounds.txt) | Use rational comparisons for the numerical margins and integer arithmetic for eight instances of the example. This checks the hypotheses without computing enormous multiplicities. |

These checks test identities, examples and estimates. The argument for the infinite ranges is in the draft.
