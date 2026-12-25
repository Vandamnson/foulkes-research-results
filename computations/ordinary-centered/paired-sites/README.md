# The half-height boundary at even width

Research draft of 25 December 2026. Internal review only. Independent mathematical review and formal verification remain pending.

Fix $r\ge2$, $g=b-a\ge1$ and suppose $c=b+r-1$ is even. Pad a partition of $ab$ to $a$ rows. Through row $a-r$, let $h$ count the rows above width $c$ and let $E$ count all boxes missing from that width.

The [proposed result](Proof.md#1-statement) first bounds $2h$ by $a+2E+O_{r,g}(1)$ when the source is positive. It gives constants $\eta,C>0$ depending on $r,g$ such that for all sufficiently large $a$,
$$
         E+(a-2h)_+\le\eta a
         \quad\Longrightarrow\quad
         [s_\lambda]h_b[h_a]\ge C a^5[s_\lambda]h_a[h_b].
$$
The constants are nonexplicit. The last $r$ rows may be empty. The [odd-width argument](../wide-sites/Proof.md) has a different range. **The unrestricted ordinary Foulkes conjecture remains open in this work.**

The [normalization of the equations](Slice.md) isolates empty sites and pairs containing the first transposed letter. The [simultaneous orbit argument](Pairs.md) uses a form and a plane of forms to preserve the remaining multiplicities.

## Finite results

[Two exact comparisons](Proof.md#7-two-finite-computations) with three empty rows were computed twice, by series multiplication and by Newton’s identities.

| $a,b$ | Shape before padding | Source | Target |
|---|---|---:|---:|
| $15,16$ | $(20^{12})$ | 11 | 1,431 |
| $19,20$ | $(24^{15},20)$ | 569 | 14,413,839 |

See the [internal review](REVIEW.md) for the scope and limitations of the checks.

## Reproduction

Run from this directory in a checkout with neighboring project directories present. Use Python 3.10 or later with the standard library. The final five-letter recurrence also needs a C++17 compiler with signed 128-bit integers and checked arithmetic builtins, such as Clang or GCC. The script uses the compiler named by CXX, defaulting to c++. The direct five-letter series multiplication is the slowest check. The checks require no network access.

```sh
set -eo pipefail
for name in capacity restriction rows translate ordinary source newton verify target
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```
