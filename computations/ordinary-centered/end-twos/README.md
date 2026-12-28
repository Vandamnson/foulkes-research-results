# Threes ending in a two, and a reduction to two site counts

For $\nu=(3^v,2)$, $v\ge1$, the [draft](Proof.md#1-results) proposes the ordinary Foulkes comparison at every gap, including the adjacent gap with equal leading rows. For $\nu=(3^v,2^w)$ with $w\ge2$ it leaves a sufficient sign test on two explicit expressions, with every other contribution accounted for. The unrestricted conjecture remains open here.

The [comparison of relations](Syzygies.md) groups an alternating sum into cohomology spaces on a projective line. At two boundary values it uses a pencil of Koszul differentials and the action of a separate special linear group. See [internal review](REVIEW.md). Independent mathematical review and formal verification are pending.

## Reproduction

Use Python 3.10 or newer with assertions enabled in this directory of the repository.

```sh
set -eo pipefail
for name in layers hooks pencil algebra ordinary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [layers.py](layers.py) checks the extra inequalities for the small exterior differences in [Lemma 2](Syzygies.md#3-a-layer-comparison). See [counts and exception](layers.txt).
* [hooks.py](hooks.py) verifies the residue calculations and the small cases in [Section 5](Proof.md#5-the-free-terms). See [output](hooks.txt).
* [pencil.py](pencil.py) checks the two ranks in the [pencil calculation](Syzygies.md#2-the-two-boundary-values). See [output](pencil.txt).
* [algebra.py](algebra.py) compares the two groupings of the signed relations and checks the initial cancellation directly. See [output](algebra.txt).
* [ordinary.py](ordinary.py) extracts the ordinary multiplicities with the [transverse involution](../root-contraction/involution.py), inverts the occupied and graded expansions, and tests the proposed reduction. See [output](ordinary.txt).

The first two tests are finite steps in the proofs. The other three are independent checks of parts of the arguments. The calculations also use [binary arithmetic](../common-roots/cluster.py) and [Gaussian products](../odd-exterior/gaussian.py). Earlier results linked from the drafts have their own checks.
