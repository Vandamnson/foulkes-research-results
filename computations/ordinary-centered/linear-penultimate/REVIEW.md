# Internal review of the linear bound

30 December 2026. Three Codex reviewers read the assembled proof. Two worked on related constructions or estimates. A third reviewed it from a separate part of the project. None reported a remaining mathematical objection. This is an internal review by AI systems. Independent expert review and formal verification are pending.

## Questions checked

1. **Does coefficient extraction preserve orientation and multiplicity?** With one ordering per receiver set, the old determinant sign and row expansion sign leave exactly the interchange factor in (4). The falling factorial products agree. Direct checks on products of powers include examples with negative orientation.
2. **Can the rank-three correction use just six probes?** The contractions in (5) have equal twist and use the same normalized dual tensor at the squarefree point. Differentiating the Hessian contributes $-3$ on a pure cube. A single full probe gives zero. Two full probes force equal inputs of the remaining color.
3. **Can the protected pairs be projected independently?** The comparison is expanded into determinants with two vector outputs before passing those vectors to the remaining rows. Fixing boundary vectors makes the projection of the other expression a polynomial identity. A clarification in Section 4.2 makes this order explicit.
4. **Does the minimum-support argument assume clean probes?** The estimate in Section 3.4 uses the derivative on distinct colors before cleanliness is known. This excludes a passive hit in (9). The passive support plus the old probes keeps all surviving profiles in the minimizing class, so the passive excess exhausts the budget.
5. **Does a hit at either of two anchors increase support?** An old label missing a color in the passive block already supplies an $x$ there, even if it supplies the mark elsewhere. This gives $M$ positive positions inside plus $r-2$ outside.
6. **Can the donations be ordered strictly?** The two schedules use precisely the missing marks. The comparisons are strict through the last donor in each list. Both the proof and the checks use different common donor counts for (7) and (9).

## Finite checks and scope

The [reproduction instructions](README.md) include eight scripts and their outputs. The two clean assignment systems have one solution each for every $3\le g\le7$, over 67,508 receiver subsets in total up to color relabeling. The argument for arbitrary $g$ uses the first displaced label. The sample profiles for allocation cover the ordinary, paired and two-anchor cases. A notation slip in the paired-block normalization has been corrected to $J_M$.

The conclusion is sufficient injectivity for a specified transfer under a penultimate-row condition. No conclusion about necessity, the canonical map, the missing gaps, or the unrestricted ordinary conjecture follows.
