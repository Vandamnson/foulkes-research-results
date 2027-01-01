# Internal review

This research draft was developed and checked with OpenAI Codex. Multiple internal agent passes considered the argument and its dependencies. This record reports the scope of that work. External mathematical review and formal verification remain outstanding.

## Points examined

* **Defect versus families.** The dual of the defect embeds in a space of sums. Filtering by representatives modulo the high span avoids assuming uniqueness of a marked decomposition. In the covering equations a high error has a single exponent above $d$ or combined pair degree at least $d_0+d$. At equality $d=d_0$ the exceptional pair $(d,d)$ vanishes after restriction modulo the other $d$th powers. For $d<d_0$ one exponent exceeds $d$ before restriction, which preserves the simultaneous-power calculation.
* **Missing labels.** For two prescribed sites $z,i$, expansion in the basis $e_k-e_z$ preserves omission of an outside label. The lower projection removes the direction $e_z-e_i$ within each resulting subspace. In degree zero of the residual scalar part, the singleton positions are evaluated first, so contraction inside the other columns remains valid.
* **Large supports.** The deletion bound is used only for $e+q\le N$. The slide moves the added box to the minimum, preserving the descents among the original entries. This choice bounds the major-index increase by the number of descents plus one, independently of the alphabet size.
* **Small supports.** We checked the positive recurrence, the factor at $c=2$, the correction for invalid tableaux in the subtracted degree, the extra symbol distinguishing one site and the separate count when an ideal threshold is omitted. At a column deficit the payment uses two copies of its errors at each allowed companion. The repeated-largest-part construction also works if the added three ties the largest part.
* **Propagation.** The distance $E$ stays fixed as the second row is reduced. The proof switches to the earlier first-difference theorem when the shifted excess is at most one. For each linear consequence at small $E$, the bound on the excess of the second row is used only in the stated range of $a$.

The numerical checks in the [reproduction notes](README.md) are finite. In particular the row calculations below do not test the entire filtration.

## Rank conventions

Run `python3 row_ranks.py` to reproduce [the table](row_ranks.txt). These checks use the high-generator span by itself, before the low string and saturation arguments, so no string hypothesis is needed. The input is $n,q,K,C,U$ with $\nu=(q)$, $C\le\min(K,n-q)$ and $0\le U\le C$. The high generators use the pair threshold $d=C-u$ for $u<U$ and a single extra mark at $d=1$ thereafter, with the all-equal top row at $t=0$.

The rank is computed entirely over the rationals. In the model with two row variables $x,y$, projection onto the Schur summand of highest row type $(B,q)$, up to an overall factor, is
$$
     \sum_{j=0}^q \frac{(-1)^j E_{21}^j E_{12}^j}
                          {j!(B-q+2)\cdots(B-q+j+1)} .
$$
Indeed the commutator with $E_{12}$ telescopes on weight $B-q$, and the formula is the identity on the kernel of $E_{12}$. It is a scalar multiple of projecting by column alternation followed by row symmetrization, by the multiplicity-one Pieri rule and nonvanishing of the Young symmetrizer. Both row and column realizations preserve all raw site multidegrees under the isomorphism. For each input monomial the permutation average is represented by its sorted list of pairs of site exponents. The implementation clears denominators, checks $E_{12}=0$ on every output and uses exact integer elimination.

The columns `rank` and `covered_rank` are the dimensions of the high span and of its projection onto the coordinates using every site. Their difference `missing_rank` is the dimension satisfying the covering restriction. `row_bound` sums (7) before replacing its varying $s$ by a common maximum and uses the single trivial cost for the all-equal first row.
