# The transition for the unrestricted increment

Let $B=a+1+K$ be the second row and $\nu$ the partition below it. The [main argument](Proof.md) proposes asymptotics for the adjacent target increment $J_K$ and the unrestricted marked dimension $I_K$, for fixed $\nu$ and growing $K$. At width at least two their difference changes sign in a window around
$$
      a=h(3\log h+\log(C_\nu/A_\nu)),\qquad h=\sqrt{6K}/\pi .
$$
The proof gives strict increase in that window for large $K$. The [constant term](Constant.md) locates the change to an error tending to zero inside a ceiling. For $\nu=(2)$ it adds $1+9/\pi^2$ after the logarithmic corrections. This shows why the stronger estimate from the [first-row test](../missing-site/Proof.md) has a limit. The actual source increment can be smaller. At $(a,b,\lambda)=(6,7,(25,15,2))$ the source increment is $19$, the target increment $21$ and the unrestricted dimension $24$.

[Positive sites](Stable.md) give a uniform upper side of the threshold for growing lower partitions when $|\nu|=o(\sqrt K\log K)$. A [support-one example](Support.md) identifies a second limitation of the scalar comparison for some growing partitions.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in example transition crossing tails stable_check
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

Keep the neighboring [Newton recurrence](../linear-output/characters.py) in place. The checks use exact integer coefficients. Columns involving logarithms, asymptotic estimates and interpolation use floating point.

* [example](example.py) extracts the diagonal, source and target by counting multisets and applying the three-variable alternant. It prints the first failure of the stronger estimate in the specified second-row interval, when one occurs. For $a\le8$ the three multiplicities at each printed failure are checked by the Newton recurrence.
* [transition](transition.py) compares the short two-box formula with the full positive-site extraction in 2,406 instances and samples the limiting law.
* [crossing](crossing.py) varies $a$ through five entire windows for $\nu=(2)$ and verifies each positive difference step.
* [tails](tails.py) expands the two mixed alphabets for nine lower partitions, using rectangles for repeated monomials and horizontal strips for the constants. It compares 135 target increments with the Newton recurrence. At the two larger sizes it looks for a pair bracketing zero in a short interval around the predicted point. The first integer recorded there is local to this probe.
* [stable_check](stable_check.py) checks stable characters, profile bounds, finite scalar and transverse comparisons and the two finite losses on a bounded grid of partitions on three letters.
