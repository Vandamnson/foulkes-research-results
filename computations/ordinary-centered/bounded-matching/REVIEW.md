# Internal review of the conditional rank-two argument

The authoring session and two Codex workers read the argument, including the revised Sections 5–8. One of the workers contributed to the original star argument. These are internal checks. This draft has no independent human certification or formal verification.

## Points checked in the proof

- The hypothesis is about *each* viable graph. The matching number of the union of their supports need not be bounded.
- Spectators must remain disjoint from the active star. The two plateaus first fix their number and then permit cofactor substitution over enough unused leaves. Section 4 allows the low-gap choice $Q=6$.
- The maximum support is taken among viable products at the same order $K$. Moving a cofactor from a repeated edge preserves its other endpoint, and the repeated edge retains both original vertices.
- For distinct neighbors, the passive polynomial need only have some viable coefficient. The averaged tests recover the balanced assignments in their span. This avoids assuming that a nonzero polynomial acts nontrivially.
- If a receiver lies in the passive block, every receiver lies there. Large-weight hits force more new support labels than can be lost. When each hit has weight at most one, the two original anchors together have at most $g$ free color marks. The perturbed test in Section 7 rules out that case.
- Ordering the marker blocks prevents a label from needing its colors twice. The final use of transfer injectivity depends on the degrees at each step of the schedule.

## Reproduction and scope

The six deterministic checks cover 29,988 budget pairs, direct subset counts for gaps 3 through 9, triangular elimination through gap 50, prime reductions through gap 2,000, small signed cofactor calculations, chain perturbations through gap 12, receiver placement through gap 7, and 350 multigraphs for the marker schedule. The [instructions](README.md) reproduce the recorded outputs.

These checks do not bound the matching number. A proof of an unconditional threshold by this method also needs a bound on disjoint omissions.
