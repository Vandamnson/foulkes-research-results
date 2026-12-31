# Internal review

This proposed argument was developed with OpenAI Codex. A separate review checked the bounds and replayed both scripts. The review used earlier drafts for the filtration, the transfer to linear and quadratic positions, the comparison at small occupancies and the large-spread criterion. The earlier arguments were examined selectively. Independent mathematical review and formal verification remain pending.

## Points checked

* The use of [the fixed-tail proof](../fixed-tail-increase/Proof.md) §3 in both arguments needs the two spread and separation inequalities established locally. The older sufficient hypothesis on the length of the first row is replaced here.
* In [the small-area proof](Gap.md), Pieri controls how many degrees can lie near or above the cap even in the presence of other polynomial factors. The two counts are used for different purposes. One bounds the total amount moved at small gaps, the other the identification cost of new degrees at large gaps.
* At small occupancies the reservation and its quotient are filtered in opposite orders as in the earlier work. For larger occupancies the comparison either acts on the actual grade or uses the height condition for the full grade. At large gaps the $7m$ additional positions fit even when the input occupancy is $a$. Counting the placements and reversals needs only separate dimension comparisons for each assignment.
* In [the proof for a long first row](Proof.md), extraction from the grade of maximum $p$ is injective by site symmetry. A derivative in the specified position cannot contribute to the degree-$p$ component. The remaining factor therefore belongs to the projected kernel, before any new positions are added. The range for $p$ uses the deficit bound on the original list.
* The output profile can have $b$ positions even though the median argument pads to $b-1$ for a full list. Only the excess estimate for a subset of high positions is used on output. It follows directly from the decreasing prefix bound with spectators.
* The last ratio in the long-row argument is at most $153/20480<1/128$. The small-area bound can be summed starting from the diagonal. In the long-row bound a preceding comparison is still needed if the separation starts later.

## Finite evidence

See the [reproduction instructions](README.md). The degree tests include 1,088 large-gap assignments and 1,296 plateau assignments, with 864 nontrivial shifts in the latter. The kernel tests use two ordinary letters and cover 930 extraction weight spaces and 1,536 linear transfer weight spaces. These test local constructions and numerical bounds. The unrestricted ordinary conjecture remains open.
