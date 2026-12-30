# Repeated omissions in a hypothetical transfer kernel

The [proof](Proof.md) gives necessary conditions on the kernel of the transfer $\mathcal M$ for $g=b-a\ge3$. The conditions use signed determinant differentials omitting $r$ old slots at a time. They apply to any $1\le r<a$.

Let $M$ be one less than the least prime exceeding $g+1$, and $K_0=4M+g+2$. For $r\ge2$ and $K_0\le k\le\lambda_{a-r}$, some viable order-$k$ product must have more than $(k-K_0-3M)/2$ repeated incidences. The estimate is independent of $r$.

For $r=2$, an order-$k$ product is a graph on the omitted labels. If $k=K_0+tM\le\lambda_{a-2}$ with $t\ge4$, a viable matching of size $k$ forces a viable graph of that size on $s$ vertices with
$$
                       k-2g-1\le s<k+38(g+1).
$$
This restricts how the kernel could behave when more rows are missing. It gives no contradiction by itself.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in coefficients frames staircase schedules chains ordering surgery bounds
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

## Coverage

* [coefficients.py](coefficients.py) compares direct differentiation with the signed formula in 1,638 examples in ranks two, three and four.
* [frames.py](frames.py) checks common quotients and the polarized binary factors, including repeated centers.
* [staircase.py](staircase.py) enumerates both designated and displaced receiver possibilities after clean projection for $3\le g\le7$.
* [schedules.py](schedules.py) checks the missing marks and degree comparisons up through gap 200.
* [chains.py](chains.py) tests determinant exchanges and the assignment of markers through rank ten.
* [ordering.py](ordering.py) checks the order on labeled multigraphs through seven vertices with more vertices than edges, and on 980 larger examples.
* [surgery.py](surgery.py) checks both branches of the tree modification and the determinant identity.
* [bounds.py](bounds.py) checks the numerical estimates through gap 25,000 and the cost of full hits through gap 500.

The finite tests concern specific steps. They do not verify the full theorem or decide whether a given graph acts nontrivially on an unknown kernel vector.
