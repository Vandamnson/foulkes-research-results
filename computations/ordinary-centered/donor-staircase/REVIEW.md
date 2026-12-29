# Internal review of the donor argument

This note records checks within the investigation. External review and formal verification remain pending.

* **Order of quantifiers.** Fix one step, with all previous choices fixed. The further list is finite. Choose the main list long enough for the coefficient theorem, then the private sets and finally the reserve. At each step the number of patterns is finite up to relabeling. Iteration requires no uniformity in the number of steps.
* **Private sets.** The sum of their order minus support can be positive. Each padded zero there is marked and therefore unavailable to the transfer. Counting outside the sets still gives exactly $D-1-s$ zero donors. After a hit the private tuple may change. Viability allows every tuple of the maximal size.
* **Missed marks.** A marked position used as receiver contributes output degree $d_w+1$ and removes one initial mark from the nonreceiver count. The two units cancel in (4). The spare is outside the main list, so an absent spare mark and the main miss required for $\epsilon=1$ are distinct. A main receiver falls in the unrestricted internal case of the enumeration.
* **Degrees.** A donor at degree $r+1$ could drop below the heavy threshold. This degree is excluded from the extended donor choice. A donor of degree one disappears on being marked. A donor receiver is counted separately and cannot also be marked.
* **Enumeration.** One implementation uses counts of marked donors at each degree. The second chooses individual labeled subsets, merges equivalent outcomes and uses a different selection procedure. Both give the same successor sets on all reached states, including the seven states of excess two in rank three. The tests do not enumerate actual Foulkes maps.
* **General estimate.** If a donor is the receiver and another of the large donors falls by one, a single fresh donor may not repair the staircase. Section 6 allows two, with the first restoring the size. The estimate uses the additional degree cost of the second one.
* **Scope.** These are restrictions conditional on a repeating regular product. The proof does not supply such a product for all putative failures.
