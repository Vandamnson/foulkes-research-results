# Successive Foulkes differences at every legal second row

[Proof draft](Proof.md) · [Ordinary comparison](Proof.md#7-the-first-legal-label-and-ordinary-strictness) · [Review and limitations](REVIEW.md)

Fix $a$ and the rows $(B,\nu)$ below the first. Write $D_n$ for the coefficient of $s_{(an-B-|\nu|,B,\nu)}$ in $h_n[h_a]-h_a[h_n]$, zero if the label is illegal. The draft proposes the existence of absolute constants $\epsilon>0,a_0$ such that
$$
               a\ge a_0,\quad |\nu|\le\epsilon a
                 \quad\Longrightarrow\quad
               0=D_a\le D_{a+1}\le D_{a+2}\le\cdots .
$$
It gives the first and last strictly positive steps, including the possible missing step for a single transverse pair. Every legal second row is allowed, and there is no upper bound on the order or separate height bound. The constants are existential. The [successive-order draft](../successive-orders/README.md) still gives the explicit fraction $1/64$ when $(B-b)_+=o(a^2)$, as well as finite comparisons.

For large $B-b$ two neighboring terms can agree to very high relative accuracy. The proof treats their difference by varying $q^b$ in the normalized character on a small arc and by lowering the order exactly on its complement. Near equality of the two first rows one must also account for the movement of the center. This gives the two contributions in [formula (18)](Proof.md#6-at-the-moving-center). The argument uses the [connected expansion](../binary-asymptotics/Connected.md) and the [Gaussian polynomial estimates](../binary-asymptotics/Growing-tails.md).

The results are proposed ordinary multiplicity comparisons in characteristic zero. Independent mathematical review and formal verification are pending. The unrestricted ordinary Foulkes conjecture remains open in this work.

## Reproduction

Run in this directory with Python 3.10 or later, assertions enabled. The checks use the standard library and the neighboring directories [successive-orders](../successive-orders/README.md), [linear-area](../linear-area/README.md), [binary-asymptotics](../binary-asymptotics/README.md) and [common-roots](../common-roots/README.md).

```sh
set -eo pipefail
for name in local increments arcs
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Local ratios](local.txt) tests the rational dependence on $q^b$ in both orientations, including 37 comparisons to direct extraction, column cancellations and the size of the normalized step. The inequality on the last five inputs is a finite diagnostic.
* [Increments](increments.txt) computes 96,303 steps with both labels legal, and another 1,108 at the first legal label. It separately checks the support and sign of 97,411 ordinary differences. The near-center column counts steps within $a/2$ of the old center, and the next column counts $B-b\ge a^2$. These counts can overlap. The extraction uses monomial characters and the Weyl determinant. The predictions for the start of support use Schur functors.
* [Circle diagnostics](arcs.txt) checks the fixed-point bound in Lemma 2 at $q=-1$ and evaluates the centered step at $q=1$ for $\nu=(2)$, with exact cancellation before evaluation for $b=10^{140}$. The reported decimal ratios are rounded after the rational checks.

Finite tests cannot establish the asymptotic uniformity of the theorem.
