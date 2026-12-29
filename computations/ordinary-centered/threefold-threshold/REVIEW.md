# Internal review

An additional Codex reviewer first checked the proposed argument and then read the full draft. The review covered the order of the constants, the bounded-degree estimate with singletons, the threshold changes, both kinds of center exclusion, the two ordinary lists, the endpoint with a protected miss and the final equality arguments. No blocking error was reported. The table now explicitly qualifies the positive directions on the distinguished list by the spanning condition.

Three details matter for the scope of the argument.

* The choice of the lower breakpoint $-B$ comes after the degree scales. The argument does not use growth of the support excess for all bounded-degree products.
* At $m=d$ with one missed protected position, the full derivative list can have total weight zero. The value left after deleting it is still a required zero, because the exponent at the new slot is mixed.
* Splitting the nondistinguished positions of a repeating product can leave a bounded number of exceptions. Entire affected copies are discarded before asserting repetition.

The checks reproduced 6,095 convex-cost tests, 2,205 scale tests, 86,373 mark and transfer tests and 356,866 threshold comparisons. The receiver grid includes both the quadratic endpoint and the single protected endpoint. This is internal review with finite consistency checks. Independent mathematical review of the result and its dependencies and formal verification remain pending.
