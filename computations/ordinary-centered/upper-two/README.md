# A fixed interval ending two above the rectangle

[Theorem and examples](Proof.md) · [Alternating forms](Alternating.md) · [Interpolation and explicit frames](Interpolation.md) · [Equations](Lift.md) · [Counting](Comparison.md) · [Larger row spaces](Geometry.md) · [Internal review](REVIEW.md)

Research draft developed with OpenAI Codex. This argument and its earlier inputs await independent mathematical review and formal verification.

For fixed integers $r,L\ge0$ the proposed ordinary Foulkes comparison holds uniformly over $b\ge a$ when $a$ is sufficiently large and after padding a partition of $ab$ to $a$ rows,
$$
                \sum_{i\le a-r}\operatorname{dist}(\lambda_i,[b-L,b+2])
                                         \le\eta a .
$$
The allowance $\eta>0$ and onset depend only on $r,L$. Neither is effective here. Longer partitions have zero source. There is no short-row hypothesis. The unrestricted problem remains open.

The [earlier first-row result](../paired-columns/Comparison.md#11-a-uniform-first-row-theorem) covers $\lambda_1\le b+2$ with no constraints on shorter rows. The result here allows excess above $b+2$ in exchange for controlling the total deficit below $b-L$ apart from $r$ rows. The [two-sided result](../two-sided-window/Proof.md) already covers all fixed upper offsets at gaps of at least two. The contribution of this proof is at consecutive powers, including small core dimensions.

At even $b=a+1$, the initial source has a single alternating form. Its Pfaffian coefficients, together with a cubic sector in the target, give a polynomial algebra on which we can perform interpolation. [Explicit polynomial bases](Interpolation.md#4-direct-choices-of-frame) preserve the core and row characters in the process of solving the equations. [One family](Proof.md#6-one-outlying-row-of-linear-size) allows an outlying first row of linear size and gives $T/S\ge c_n a^n$ eventually at every fixed $n\ge2$, with positive source.

## Reproduction

Run in this directory with standard-library Python 3.10 or later, assertions enabled. The scripts import [rational rank](../fixed-window/pivots.py), [ordinary enumeration](../marked-factors/comparison.py), [symmetric recurrence](../paired-sites/ordinary.py) and [exterior recurrence](../cubic-projection/counts.py).

```sh
set -eo pipefail
for name in alternating binary quadratic pivots sites symmetry ordinary family
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

| Test | Record | Scope |
| --- | --- | --- |
| [Alternating](alternating.py) | [Log](alternating.txt) | Weyl dimensions and binary products from the alternating highest weight spaces |
| [Binary](binary.py) | [Log](binary.txt) | Explicit binary frames, rank and determinant covariance |
| [Quadratic](quadratic.py) | [Log](quadratic.txt) | Trace construction and covariance after clearing denominators |
| [Pivots](pivots.py) | [Log](pivots.txt) | Exterior and cubic translation matrices and the ternary Pfaffian differential |
| [Sites](sites.py) | [Log](sites.txt) | Copies, clearing and determinant characters, exact site counts and gains |
| [Symmetry](symmetry.py) | [Log](symmetry.txt) | Root charges, finite-order losses and equality cases |
| [Ordinary](ordinary.py) | [Log](ordinary.txt) | Direct multiplicities in both orientations of the shifted character |
| [Family](family.py) | [Log](family.txt) | Area and count checks with and without a first-row excess |

Finite calculations test the indicated steps. They cannot certify the asymptotic result.
