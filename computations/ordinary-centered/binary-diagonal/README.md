# Binary weights and a bound on the third row

Research draft of 23 December 2026, developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and formal verification are pending.

The [proof](Diagonal.md) compares the Schur multiplicities of $\lambda=(A,B,\nu)\vdash ab$ in $h_a[h_b]$ and $h_b[h_a]$ over the complex numbers, for $b>a$. Set $p=|\nu|$, $q=\lambda_3$, $L=\ell(\lambda)$ and $m=b-L$.

* **Finite criterion.** For $4\le L\le a$ and $q\ge2$ the draft proves the comparison under
$$
           2(B+p)+(q+m)^2\le (L-3)^2
$$
provided $B>q+am$ or at least $m$ parts of $\nu$ equal $q$.
* **Asymptotic consequence.** Fix $0<\delta<1$ and $\epsilon>0$. For all sufficiently large $a$ and every $b>a$ with $q\le(1-\delta)a$, the comparison follows if **either** $b-L\le\delta^2 a/(10^9(\log a)^2)$ **or** $p\ge a(\log a)^{6+\epsilon}$. The second alternative allows every height. This uses earlier project drafts, with no explicit onset.

The proof controls binary weights in two resolutions of the same incidence problem. It avoids the [earlier cap on the total deviation from a common width](../binary-window/Window.md#1-a-finite-criterion). The [examples](Diagonal.md#8-a-family-with-positive-source) include an infinite family with positive source and the finite instance $\lambda=(280,78,3,2^4,1^{11})$ at $(19,20)$ with ordinary multiplicities $1\,106$ and $1\,692$. See the [internal review](REVIEW.md) for dependencies and the remaining gap. The unrestricted comparison is open in this work.

## Reproduction

Use a checkout containing the sibling directory `common-roots`. Only the Python standard library is required, tested with Python 3.13.5. Run from this directory with assertions enabled.

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in diagonal bounds endpoints layers family
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Check | Evidence |
| --- | --- |
| [Diagonal](diagonal.py) · [output](diagonal.txt) | Compare the two Euler characters on 2,975 ordered lists of site degrees, at ranks three through eight. The calculation sees 2,550 nonzero terms of positive total degree before cancellation. In 179 examples the ordered Euler character has at least one negative highest coefficient. |
| [Bounds](bounds.py) · [output](bounds.txt) | Check the two shuffle cases, the exact arithmetic for 40,704 outer and 841,372 diagonal indices, and the extremal second-row bound for 131,882 integer triples. |
| [Endpoints](endpoints.py) · [output](endpoints.txt) | Compute 225 pairs by transposing all the transverse letters and extracting the Schur coefficient. The six diagrams below row two have widths two and three. There are 72 positive sources, including 53 where the earlier common-width cost exceeds $a$. |
| [Layers](layers.py) · [output](layers.txt) | Recompute using width two as the reference and transposing only the deficit diagram. Test both expansions (8) and the binary weight interval on the same six tails. Match all 450 individual multiplicities against the previous calculation. |
| [Family](family.py) · [output](family.txt) | Verify the parameters at $128\le n\le1024$ by integer arithmetic. Check the determinant factors on explicit matrices with four and six columns under row shears, permutations and scaling. |

The diagonal and layer calculations use the binary character operations of [cluster.py](../common-roots/cluster.py). Tests involving numerical bounds do not calculate the huge multiplicities in the infinite family. The proof of the infinite assertions is in the draft.
