# Interpolation with one marked argument

The [theorem and proof guide](Proof.md) treat the map $A(F,Q)\mapsto A(F,wF)$, where $A$ is linear in the degree-$(b-1)$ form $F$ and has degree $n-1$ in the degree-$b$ form $Q$, for $b\ge n\ge2$.

* [Centering](MixedMarker.md) gives injectivity for $\lambda_2\le b-1$.
* [Determinant differentiation](MarkedDerivative.md) gives injectivity at height $n$, and at height $n-1$ when $b>n$. The [recursive argument](MarkedDerivative.md#4-an-effective-bound-for-every-power) gives height-dependent estimates and an all-height bound of $b\ge\lfloor(n-1)^2/4\rfloor$ for $n\ge10$.
* [Four cofactors](FourCofactors.md) give injectivity for $\lambda_{n-1}\ge4$ when $b=n\ge6$. The [frame calculation](FrameMarks.md) and the same four-cofactor proof also give labelled results.

At the square, (1) compares the adjacent ordinary modules tensored by a common symmetric power. The resulting sum over horizontal strips does not settle the individual differences.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in frame_check rank_check
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

[frame_check.py](frame_check.py) expands the small products of differences over the integers and tests the polarized two-slot equation for $3\le b\le10$. The latter test assigns signs to subsets of $2b-2$ labels, with opposite signs required on disjoint $(b-2)$-subsets. Connectivity and an odd cycle force zero. See the [output](frame_check.txt).

[rank_check.py](rank_check.py) uses the [pattern routines](../critical-factor/chains.py) modulo $1000003$ to form the original transfer on multiplicity spaces. It imposes symmetry on the first $n-1$ slots, transfers once from each of them, then sums over the $n$ positions of the mark. The [output](rank_check.txt) covers all partitions at $(3,3),(4,4)$ of length at most the number of slots, those with fourth part at least four at $(5,5)$, and selected examples at $(6,6),(6,7)$. The control $(4,3)$ lies below the theorem's range. These computations are consistency checks. No computed rank enters the proofs.
