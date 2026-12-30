# Internal review of the marked-position draft

The [draft](Proof.md) was read by two Codex workers involved in its development. Two fresh workers also checked the argument. One reviewed the earlier inputs and reproduced all seven five-site calculations in the pairs and triples argument. This is an internal mathematical review. Independent external review and formal verification of the proof and its dependencies are pending.

## Points checked

* The source comparison at each step changes the first part of the partition while fixing the tail. The step with index $G-1-j_0$ has gain at $i$ sites and cap $n$. This assignment permutes the steps. The large cases use the separate region with more than $L$ nonlinear positions.
* In the first region the least nonlinear count is a filtration on the actual kernel after the upper support bound has been imposed. The block tests kill the translation relations and give lifts within that bound. In Section 3 one may project the ordinary images to the individual profiles before testing independence. The text explains how the complements inject into the quotient by the ordinary images.
* Differentiating a quadratic position and merging the resulting linear factor gives the harmonic condition. The two-point determinant reduction in Section 4.3 requires $2\nu-\eta_1$ one-entry minors, with $p-\eta_1$ available. The transfer toward zero is the adjoint of the projected transfer away from it.
* The transfer relations are computed before the quadratic quotient. Pairs involving a quadratic position project to zero on the other positions. The mixed-power estimate uses both terms of $u\ge C+2B$ in the secant bound.
* In Section 6 the number of old descents bounds the change in comajor index. The partition recurrence includes all multiples through $W$, so it also applies when the list of positions is short. In Section 7 the mark is either above the cut or a separate, identifiable spectator.
* In Section 8 the consecutive interval supplies the distinct old entries before primitive degrees are taken. The comparison needs injectivity on each edge of the count. The two reserved exponents in a common class distinguish the ordered marks even when the marked primitive degrees coincide. The stabilizers agree. Symmetry of coincident final degrees permutes labelled summands before invariants are taken.

## Reproduction and limits

The [reproduction instructions](README.md) compare the saved output for five tests.

* The low-kernel test uses 172 weights with 977 dimensions of admissible leading data. Direct rational elimination lifts all these dimensions, allowing higher nonlinear counts up to three times the initial count.
* The primitive-coordinate test checks 370 labelled decompositions with total dimension 1,476. Of 478 nested primitive columns, 331 involve a nonzero shift. The examples include a single harmonic position and a three-letter example.
* The list test compares 990 multiplicities with direct tableau enumeration, checks 1,115 corner steps, and tests 38,307 restricted partition inequalities.
* The orbit test includes 49,140 ordered mark configurations, of which 8,190 have coincident marked primitive degrees. The subset tests also check reversibility and incoming edge counts.
* The integer estimates use 1,367 parameter selections including 702 tests of the consecutive-interval bounds.

These examples exercise individual steps, including instances outside the large sufficient ranges. A successful run is a consistency check on those steps. It does not establish the general comparison.
