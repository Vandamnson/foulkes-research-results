# Internal review of the odd-degree construction

31 December 2026. Codex checked the main argument and both companion notes in separate readings. The additional odd-gap proof received a fresh reading after it was added. Independent mathematical review and formal verification are pending.

## Mathematical checks

* The main calculation uses the exterior quadratic identity to isolate a single source copy. The sign under column exchanges, the incidence equations, the leading counts of repeated axes and the positivity of the local operator were checked along with the parameter estimates. The reviewers checked the small thresholds separately and used [Nagura's estimate](https://www.jstage.jst.go.jp/article/pjab1945/28/4/28_4_177/_pdf#page=1) in the larger range.
* In the odd-gap proof, the scalar calculation depends on normalized projectors and on the complementary type after the determinant twist. The review checked these normalizations and the Gram determinant calculation in (6). In the even-gap proof, it checked the pole bound for singular reserves and the exceptional translated coefficient.
* In [the additional argument](Additional-odd.md), the projection in the unswapped variables forces their unchanged terms. On the swapped variables the width bound $k+1$ leaves a determinant factor, giving zero on singular reserves. In the remaining exchanges the quadratic signs cancel and the shuffle sign remains. This explains the product of $1-m_i$.
* The companion statements use earlier project results as indicated in the proofs. The readers checked the hypotheses where used. The entire dependency chain was not formally verified.

## Reproduction

The [seven transcripts](README.md) were reproduced. The main bounds script covers 91532 pairs. The local averaging script compares 155 patterns. For $g=7,h=8$ a separate computation using hook contents and Newton recurrence on the 27 degree lists confirmed the upper bound $12823653081275/16374242758783<0.784$. Two calculations, using Cramer's rule and enlarged determinants respectively, gave the same 15 nonzero residues at gaps three and five. The repository includes the standard-library version using Cramer's rule.

No unresolved defect was identified in the stated ranges. The complementary first-row problem at odd $b$ still has cases outside them.
