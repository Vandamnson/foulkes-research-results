# Evaluation of symmetric tensors and relative estimates for highest weights

[Theorem 1](Proof.md#1-evaluation-and-a-multiplicity-inequality) gives an explicit balanced symmetric tensor in $n\ge2$ letters of degree $r\ge17$ and a polynomial bound for prescribing the values of equivariant maps. With $B=(16(n+r))^{16}$, degree $d\ge B$ suffices for tensor orders $\ell\le n$ subject to $rd\equiv\ell\pmod n$. For arbitrary order it suffices to take $d\ge(B+n)(1+\ell)$ subject to the same congruence. The resulting multiplicity comparison can change just the leading rows of a partition.

[Relative estimates](Weights.md) uses both Gram matrices of a Gaussian matrix to control the difference between a weight and its possible highest weights, row by row. It combines this with the evaluation theorem to correct a sequence of blocks at distinct scales. [Section 5](Proof.md#5-an-application-to-the-ordinary-comparison) describes the use in ordinary Foulkes for even first part above $b$.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in evaluation gram prefix
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [evaluation.py](evaluation.py) checks the monomial distances, rational two-letter marginals, permutation tags, numerical margins at the proposed bound and the tensor block residues.
* [gram.py](gram.py) computes 2,580 row and column moment comparisons by expanding products of minors and row lowerings and integrating monomials exactly.
* [prefix.py](prefix.py) tests 19,661 successive corrections, including the residue adjustments, and estimates the root trace for 240 symmetric lists with large pure-power counts. It uses fixed random seeds.

The scripts are finite consistency checks. They do not certify the analytic estimates or universal statements.
