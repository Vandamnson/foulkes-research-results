# The interaction for a rectangular tail of threes

The [draft](Proof.md) computes the correction to occupied sites at every height for $\nu=(3^{r-1})$. The two cohomology constituents interact through a second transvectant. The resulting four-term formula works at both parities. A marked-partition injection gives the ordinary comparison at even gaps for a range of second rows beyond the threshold $a=2r$. See Theorem 1 and [the internal review](REVIEW.md). Independent review is pending.

## Reproduction

Use Python 3.10 or later from this directory in the repository. These scripts require only the standard library and the preceding research directories.

```sh
set -eo pipefail
for name in boundary projection correction partitions
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [boundary.py](boundary.py) constructs alternating Koszul cycles and applies the second transvectant directly. It checks every weight rank modulo 1000003 against (10), and tests the kernel and cokernel character identity further. See [output](boundary.txt).
* [projection.py](projection.py) uses full plethysm characters computed by transverse Weyl extraction. It reconstructs occupied characters, checks positivity and vanishing above the transverse area, and compares the outer numerators above that area directly. See [output](projection.txt).
* [correction.py](correction.py) compares the four terms with the subtraction of the image in the original two constituents and with the direct kernel and cokernel sum. It also tests the individual comparisons beyond the proved sign range. See [output](correction.txt).
* [partitions.py](partitions.py) checks the marked-maximum formula against (4), the reflected indices in (16), the bound in Theorem 1, the injection on explicit tagged objects and selected full ordinary multiplicities. See [output](partitions.txt).

The finite ranks and comparisons test the proof. No computational cutoff enters the result.
