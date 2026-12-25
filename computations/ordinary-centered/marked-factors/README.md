# Fixed numbers of missing rows in the ordinary Foulkes comparison

Research draft, 25 December 2026. This folder contains a proposed proof for a family of partitions at fixed gap. It has had an internal review. Independent mathematical review and formal verification are pending. **The unrestricted conjecture remains open in this work.**

## Result

Set $b=a+g$, with $g\ge1$ fixed. Let $\lambda$ be a partition of $ab$ padded to $a$ rows. Fix $r\ge2$ and $0\le e\le r-2$ with $c=b+e$ odd. Write $s=r-e$. The last $r$ rows may be empty. Let $E$ count the missing boxes at width $c$ through row $a-r$.

For all sufficiently large $a$, the [main theorem](Proof.md#1-main-result) proposes
$$
      [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
$$
whenever some $0\le u\le a$ satisfies
$$
     u^{s-1}+E+\sum_{i>u}(\lambda_i-c)_+ \le \eta a .
$$
Here $\eta>0$ depends only on $r,g,e$. Taking $u$ to be the number of long rows gives a simpler sufficient condition. The minimum over all cuts admits [examples with positive source multiplicity](Proof.md#7-positive-examples) and a positive fraction of rows longer than $c$. There is no numerical estimate of $\eta$ or the onset.

At $b=a+1$ odd, three whole rows can for example be removed from the rectangle $(b^a)$ and their $3b$ boxes put into $o(\sqrt a)$ rows in any proportions. The stronger cut above also lets a small linear number of these boxes be spread over other rows. When $b$ is even, the choice $e=1$ measures both deficits and excesses at $b+1$.

## Proof and review

1. [The comparison](Proof.md) uses the excesses to bound the number of sites of low degree. The other sites give many independent forms and a coefficient of controlled degree.
2. [Extending functions with marked factors](Extension.md) proves the proposed invariant extension for a list of forms with common linear factors. It includes a condition forced by an interchange of two factors. Sections 5 and 6 address the passage from fixed auxiliary degree to a linear degree bound.
3. [The projection criterion](Projection.md) uses this extension to detect nonzero images after projection. Its [last section](Projection.md#6-a-small-failure-of-extension) gives small failures and successes for a related restriction map.
4. [Internal review](REVIEW.md) records the checks, dependencies and limitations.

## Reproduction

Run from this directory using Python 3.10 or later with the standard library and the neighboring research directories present. The rank routines and Newton expansion are linked in the review. Each test prints the corresponding text file. The manifest covers this directory's notes, programs and outputs.

```sh
set -eo pipefail
for name in ideals3 swaps recovery3 connection brackets sizes positive comparison
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```
