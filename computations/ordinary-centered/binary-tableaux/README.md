# Cancellation by standard tableaux

Research draft of 23 December 2026, developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and formal verification are pending.

The [proof draft](Tableaux.md) compares $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$ in characteristic zero. Write $\lambda=(A,B,\nu)\vdash ab$ with $a<b$, $L=\ell(\lambda)\le a$, $q=\lambda_3\ge3$ and $p=|\nu|$. Let $z$ and $f$ be the counts of parts of $\nu$ equal to $q$ and one.

**Proposed comparison.** Assume $2B\le L(L-2q)$. Then $T\ge S$ under either condition below.

* All parts of $\nu$ are $q$ or $q-1$.
* $p+q-1-z\le2(L-1)+f$.

The second condition includes equality, where a summand in the [previous argument](../binary-veronese/Veronese.md#8-examples-and-limits-of-the-argument) can be negative. In particular the two conditions together cover every tail of width three under the stated bound on $B$. The [precise test](Tableaux.md#2-the-precise-test-and-lower-bound) gives a lower bound on $T-S$ using increments of centered multiplicities and counts of standard Young tableaux of a specified major index. The [strict family](Tableaux.md#8-a-strict-comparison-at-unbounded-width) has $T>S>0$, with unbounded $q$ occurring just once in the tail.

**How cancellation enters.** At $(a,b)=(8,11)$ and $\lambda=(68,7,3,2^5)$ the ordinary multiplicities are $1$ and $29$. The four terms of their difference are $1,19,9,-1$. The last two split as $3+6$ and $0-1$. The correction $6-1$ counts five tableaux. The [rectangle identity](Tableaux.md#3-corners-in-consecutive-rectangles) computes the whole signed sum at once. The [internal review](REVIEW.md) discusses the connecting maps that still obstruct a general argument. The full conjecture remains open.

## Reproduction

Use Python 3.10 or later with assertions enabled. Run in this directory with the earlier directories of the repository in place. The calculations use only the standard library and the project files linked below.

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in corners increments strict repair widths
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Calculation | Checks |
| --- | --- |
| [Rectangles](corners.py) · [output](corners.txt) | Compare 2,002 differences to tableau major indices by removing entries in descending order. In 210 of these cases enumerate the partitions and their corners directly as well. |
| [Centered increments](increments.py) · [output](increments.txt) | Use the cycle types of the symmetric group and the Jacobi–Trudi determinant on the sum-zero representation. Check 50 rectangular tails through 16 sites. |
| [Signed corrections](repair.py) · [output](repair.txt) | At 184 inputs of width three, compare both orientations, check each corrected binary interval and restore the signed sum by tableaux. The calculation encounters 117 negative intermediate coefficients before correction. The lower bound is positive 138 times. |
| [Wider tails](widths.py) · [output](widths.txt) | Compare 74 inputs at widths four and five by two determinant shifts and check the tableau lower bound. In 40 cases at least two different increments contribute positively. |
| [Strict family](strict.py) · [output](strict.txt) | Check parameters for $128\le N\le1024$, construct 9,563 smaller tableaux and test the highest polynomial on three through twelve sites. |

The scripts use [binary arithmetic](../common-roots/cluster.py), [divisor characters](../binary-diagonal/diagonal.py), [endpoint extraction](../binary-diagonal/endpoints.py), [mixed characters](../binary-diagonal/layers.py) and [the width-three extraction](../binary-veronese/examples.py). The finite checks do not test all weights or prove the general cohomology assertions.
