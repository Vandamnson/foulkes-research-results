# The full insertion image for three symmetric marks

[Research draft](Proof.md) · [Internal review](REVIEW.md)

For a third row of length three, starting with $s\ge4$ sites of degree $h+d$, the span of exterior insertions contains the whole shear kernel at $s+d$ sites of degree $h$ whenever $h,d\ge3$. With $s=4$, $h\ge4$, the intersection is larger than the span of products with pure binary sites. This supplies a family in which cancellations among inserted subsets are necessary. For instance, both copies at $(21,4,3)$ in the $(7,4)$ target are in the image. Just one is a pure product.

The statement concerns the union of the images after taking their linear span. The extra exterior factor on the input is essential in the proof. This gives no new comparison of ordinary multiplicities on its own. Independent review is pending. The unrestricted conjecture remains open here.

## Reproduction

Run from this directory with Python 3.9 or newer and assertions enabled.

```sh
shasum -a 256 -c SHA256SUMS
for name in certificate ranks
do
    python3 -B "$name.py" | diff -u "$name.txt" - || exit 1
done
```

[certificate.py](certificate.py) uses primitive integer column elimination. It verifies each resulting relation on the original integer matrix before recording the [ranks](certificate.txt). [ranks.py](ranks.py) uses modular lower bounds against characteristic-zero dimension counts for the four small steps raising the degree. See its [output](ranks.txt).

The calculations reuse the Vandermonde expansion in [descent.py](../marked-wedge/descent.py), elimination in [transfer.py](../even-gap-transfer/transfer.py), and ordinary multiplicities from [full.py](../marked-line/full.py) and [cluster.py](../marked-line/cluster.py). No external packages are needed.
