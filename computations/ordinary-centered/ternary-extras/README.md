# Growing deviations from a hook below row two

[Draft](Extras.md) · [Coefficient estimate](Extras.md#4-a-uniform-estimate-that-retains-the-two-assignments) · [Coupling](Extras.md#5-changing-the-size-of-a-multiset) · [Example](Extras.md#7-a-square-of-exceptional-boxes-with-an-increasing-gap) · [Internal review](REVIEW.md)

Research draft of 23 December 2026 developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and formal verification are pending. No claim of priority is made.

For $b>a$ and $\lambda\vdash ab$ let $L=\ell(\lambda)$ and $m=\sum_{i\ge4}(\lambda_i-1)_+$. The proposed result gives
$$
       [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
       \quad\text{if}\quad
       m\le\epsilon\max\left\{\sqrt L,\frac{\sqrt a}{(\log a)^{1/3}}\right\}
$$
for some absolute $\epsilon>0$ and all sufficiently large $a$. Neither the constant nor the onset has been evaluated. The ordinary characteristic-zero conjecture in full generality remains open.

The [hook comparison](../ternary-hooks/Hook.md) treats $m=0$. In the [earlier exterior boundary estimate](../ternary-edge/Edge.md), at base one the quantity bounded was $m+b-L$. Here only the boxes below row three and to the right of column one count. This permits many missing rows and any number of ones. The earlier estimate still gives more near a full column. In the [example family](Extras.md#7-a-square-of-exceptional-boxes-with-an-increasing-gap) the fourth row, the number of following rows longer than one and the gap divided by the height all tend to infinity.

Each extra box can occur with a distinct choice or a multiset choice. Their combined main contribution uses a Schur factor and a binomial sum. The proof bounds the change in this factor under a cap reduction separately. A coupling of multisets of neighboring sizes then allows the same positive Gaussian integral as for a hook.

## Reproduction

Use Python 3.10 or later with assertions enabled. The checks require the standard library and the sibling [exterior utilities](../ternary-exterior/check.py), [mixed coefficient calculation](../ternary-deviations/exact.py), [cycle traces](../common-roots/full.py) and [partition routines](../common-roots/cluster.py).

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in characters couple estimates phases
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Check | Recorded scope |
|---|---|
| [Character formula](characters.py) | [2,800 steps](characters.txt) against ordinary cycle traces, of which 1,893 involve both deficits and positive exceptional labels. Also 1,194 identities with reversed crossings. |
| [Coupling](couple.py) | [40 exact couplings](couple.txt) with 5,720 positive pairs, both marginals, the extra letter law and 1,440 binomial estimates. |
| [Two error estimates](estimates.py) | [240 signed evaluations](estimates.txt) of the coefficients using power sums over the rationals. The last column illustrates the effect of omitting the multiset terms in the main approximation. |
| [Characteristic functions](phases.py) | [1,296 numerical estimates](phases.txt), count radius checks and the sizes of seven diagrams in Section 7. No multiplicities were calculated for the large diagrams. |

The finite checks cover selected identities. They do not establish uniform asymptotic estimates.
