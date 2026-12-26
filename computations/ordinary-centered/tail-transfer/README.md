# Transferring five columns with additional rows and columns

[Results and proof](Proof.md) · [Separation lemma](Test.md) · [Internal review](REVIEW.md)

Research draft developed with OpenAI Codex. Independent mathematical review and formal verification are pending.

For every fixed $K,r\ge0$ this draft gives the ordinary Foulkes comparison for $b\ge a$ with $a$ sufficiently large when the total distance of the first $a-r$ rows from $[b-2,b+K]$ is at most $\eta a$. The allowance $\eta>0$ and onset depend only on $r,K$ and are nonexplicit.

There is a separate [effective injection](Proof.md#1-results). Suppose $b=a+1$ is even and $\lambda_a\le2$. Let $D$ be the summed distance of the first $a-1$ rows from $[b-2,b+3]$. It suffices that $a\ge42+10D$ and at least $12+D$ of those rows are at most $b-2$. The [example](Proof.md#6-an-effective-family-with-both-tails) has both kinds of cost growing linearly.

The earlier [five-column map](../five-transfer/Proof.md) adds a site and uses five contractions. Here the number of contractions can grow. Extending selected column determinants by distinct linear positions rules out every unwanted larger site. This also imposes the highest conditions on the added deficit letters. The unrestricted conjecture remains open.

## Reproduction

Use standard-library Python 3.10 or later with assertions enabled, in a shell supporting pipefail. Imports include the [binary projection calculation](../five-transfer/gram.py) and the [ordinary character check](../consecutive-window/ordinary.py) with its project dependencies.

```sh
set -eo pipefail
for name in exterior columns budget ordinary_cases
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

| Check | Record | Scope |
| --- | --- | --- |
| [Exterior derivatives](exterior.py) | [Log](exterior.txt) | Signed contractions against the four-row minor formula |
| [Determinants](columns.py) | [Log](columns.txt) | Highest equations, restriction and minimum number of positions without the new letter |
| [Degree bounds](budget.py) | [Log](budget.txt) | Allocation inequalities, binary Gram eigenvalues and the linear family |
| [Small examples](ordinary_cases.py) | [Log](ordinary_cases.txt) | Direct ordinary coefficients and mixed counts with both tails present |

The calculations check separate finite steps. The uniform assertion also uses the earlier [five-column reduction](../alternating-pair/Proof.md).
