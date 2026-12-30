# Two extra sites at full height

The [research draft](Proof.md) proposes the ordinary comparison for $b\ge a+2$ and $\lambda\vdash ab$ of length $a$ when
$$
   \lambda_2=a+s,\quad s\ge2,\quad
   B=s-1+\sum_{i=2}^a(\lambda_i-a-1)_+,\qquad a\ge\max(3B,2B+22).
$$
At the same tail $(\lambda_2,\ldots,\lambda_a)$, the proposed result bounds the stabilized source multiplicity by the target multiplicity already at gap two. There is no extra condition on the first row. For $b=a+1$ use the separate [adjacent criterion](../adjacent-all-levels/Proof.md).

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in bounds directions readings signs
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* `bounds.py` checks 374,501 parameter choices at the width boundary and 50,000 seeded larger choices. It tracks sorted pairs of omission counts. In the boundary run 5,460 pairs within the tested settings were shared by distinct marker counts.
* `directions.py` checks 268 directed constructions and 7,934 even monomials. It also checks the two-position assignment average by comparing coefficient expansion with finite-difference polarization and the original polynomial, including mixed edge directions.
* `readings.py` imports the preceding arithmetic from `bounds.py` and produces 1,500 seeded synthetic readings, of which 1,027 use a split. For 1,162 with at most twelve omitted letters it enumerates possible allocations by a recurrence. It retains the maximum total deficiency and number of maximizing allocations for each coverage and count. In 895 examples more than one count was possible. In every test the maximum deficiency followed by the minimum necessary count recovered the chosen tuple uniquely. These data need not come from highest vectors.
* `signs.py` verifies coproduct, exterior sign, singleton prefix and two-position highest-weight calculations on small inputs. Its common-direction checks and the mixed-direction tests in `directions.py` address separate parts of Section 5.

The checks concern intermediate claims. The proof of the tag test uses the [adjacent argument](../adjacent-all-levels/README.md), which has separate rank and chain tests. None of these computations verifies the full theorem.
