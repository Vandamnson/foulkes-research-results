# Internal review of uniform detection

Two separate Codex proof reviews checked the stable ideal correspondence, the primeness argument, the derivative theorem and the passage to a repeating template. One also checked the disjoint-product consequence and proposed the final prescribed-center version. No blocking gap was identified. Independent mathematical review and formal verification remain pending.

* **List operations.** Extracting degree one at each target prevents unintended identifications. Short-list restriction applies to the finite set of active degrees in an individual polynomial and gives a common power bound for independent products. Simultaneous substitutions force radicality of a stable prime, and interpolation modulo the ordinary primes above it gives ordinary primeness.
* **Generic point.** At the eventual annihilator prime, adjoining a contraction cannot increase the rank of a list. Bases in finitely many degrees recover the annihilator ideal. The local field extension at the diagonal factor is faithfully flat. Separability gives the desired residue field with a section.
* **Overlapping columns.** For a repeated column one must first extract its coefficient with one derivative. This accounts for the extra order in Section 3.4. The Rees argument uses only one-column generators and finitely many frozen variables.
* **Descent.** Taylor expansion at the center residues accounts for all center differences. A denominator can be fixed for each of finitely many generators because their tensor entries can be renamed away from the frozen ones. Only the original centers need appear in both.
* **Determinants.** At each choice of centers the test is applied again to the entire product. When the span is deficient, exceptional ordinary inputs must meet every determinant without a center derivative. For prescribed centers the number of affected entries is at most the derivative order times the maximum of one and the remaining degree bound.

During testing an initial expected value treated every ordinary end of a repeated bracket as a singleton. An ordinary end can have degree $t$, giving $\rho_t=1/t$. The corrected check uses that value. The example is separate from the general proof.

Bounded changes to individual entries do not by themselves preserve an exact maximizing profile or settle the ordinary Foulkes comparison.
