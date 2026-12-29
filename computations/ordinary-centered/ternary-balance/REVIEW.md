# Internal review of the ternary balance argument

This is a research draft. Separate passes examined the large-degree argument, the common-column construction and the dependencies on the earlier transfer results. Independent mathematical review and formal verification remain pending.

## Large degrees

* The tuple class is enlarged only when no fixed nonregular balanced pattern repeats. After Part I the proof chooses a new tuple with respect to the pattern actually obtained.
* The bound on the second largest degree uses the singleton proof only at excess two. Its large receiver in part 3 must be considered separately. It removes one of the old heavy labels, and the bounded number of distinguished brackets can affect at most three positions per bracket. The remaining fresh subproduct obeys the earlier weight bound at excess zero or one. The estimates in the other receiver cases use a bounded number of unmarked slots.
* A position of degree four cannot serve as an extended donor because a mark could remove its heavy status. The large donors used in Section 4 have degree at least five. There are one or two of them, and each possible tie removes a degree at least proportional to the number of heavy labels.
* In the optimization, the square sum uses only the heavy degrees. Counting the squares of all degrees would allow the regular padding to change the statistic.

## Common column

* Before taking the multilinear part on a long list, the ideal argument uses the span of all evaluations under mixing on the short list. A power of a single evaluation would not establish the required disjoint-copy assertion.
* In Section 5 the scalar binary arguments lift to ternary singletons. Large even powers give both the large order and the parity required for coefficient surjectivity. The discrimination of the cubic subspace and the quadratic exclusions use signed tensor calculations.
* The identity on the common column holds before extracting its coefficient. Keeping every unused binary pair within that coefficient prevents a change of the anchor assignments. All surviving terms then have two extra occurrences at each anchor, so the fixed-receiver orientation convention applies.
* When the receiver is in the base, one first splits the choices of marks among factors. The base alone has insufficient support. When the receiver is in a future batch, combine that batch with the whole base. All possible anchor positions are already counted. In both cases the extra private factor is outside the existing private tuple.
* The number of batches is fixed. Later batch sizes can be chosen successively from finitely many earlier degree lists, before selecting the nonvanishing derivative. The bound at excess one in the singleton induction is independent of the initial pattern and of all intermediate maximum degrees.
* The remaining conclusion is a restriction on products of complementary minors. The argument does not deduce that arbitrary long products must contain a balanced subproduct.
