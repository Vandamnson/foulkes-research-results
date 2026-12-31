# An explicit multiplicity gain at the first legal order

The [draft](Proof.md) studies the ordinary multiplicities $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$. For $a<b$, $\ell(\lambda)\le a$, write
$$
 q=\lambda_1=a+s,\qquad t=q-b\ge2,\quad
 B=\sum_{i=1}^{a-t}(q-\lambda_i),\qquad
 m=\binom{2s-1}s,\quad m'=\binom{2t-1}t .
$$
For $s\ge24$, $a\ge65536s^4$ and
$$
          B\le\min\{m/(64s),\sqrt{b(1+b/m)}/64\}
$$
we propose
$$
               T\ge(1+b/m)^{.9999m-m'}S\ge(1+b/m)^{.744m}S.
$$
The bound on $B$ forces $\lambda_1=\lambda_2$. The order $b$ is therefore the first legal one for this tail. The proof handles both parities of $q$ using a common integral of characters. It includes examples with nonzero source and permits positive $B$. The onset is explicit and large.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in branching moments
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The two independent calculations test complement and branching formulas, the cost of a Weyl factor, phase moments, character variances, examples and numerical inequalities. Direct plethysm tests use small ranks. The full bound depends on the argument in the draft.
