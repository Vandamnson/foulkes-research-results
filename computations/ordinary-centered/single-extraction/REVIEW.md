# Internal review of One extraction

This is a self-review of the [research draft](Single.md). The comparisons are proposed results. Independent review and formal verification are outstanding. The calculations test finite consequences of the proof.

## Points to check in the argument

1. **Separation is on the label representation.** In [Section 3](Single.md#3-separating-the-columns) the Cartan copy is chosen before taking any coefficients. Identifying alphabets recovers the highest vector on that copy. The raising operators on the second alphabet commute with taking coefficients in the first one.
2. **Two extremal choices are needed.** The largest possible number of marks excludes a receiver leaving the inside group. The smallest possible first-alphabet degree on those marks excludes transfers of first-alphabet letters into it. Order the outside positions and take their first-alphabet coefficient only at this stage. Old symmetry gives equal contributions over assignments even when the outside degrees differ.
3. **The induction has two kinds of exterior positions.** In [Lemma 3](Single.md#4-recovering-a-common-power) an original outside position has a first-letter lower bound. A mark temporarily placed in the exterior has a transverse upper bound. Equation (6) pays for both. With no exchange of receivers but a positive inflow of transverse letters, the same number of marks has strictly smaller transverse size. In the remaining terms all complementary positions give only first letters, so the [retained matrix](../square-root-height/Height.md#3-a-normalized-averaging-matrix) applies. The [second matrix estimate](../square-root-height/Height.md#4-cancelling-the-linear-term) is needed only when the first bound fails.
4. **The last extraction uses all positions.** For each covector on the second alphabet extend it by zero on the first. After Lemma 3 fix a nonzero coefficient of the first alphabet on the marks. This coefficient is independent of the covector. The remaining degrees are at least $b-t$ everywhere. No first-alphabet letters need to be charged to the prefix of $\mu$.
5. **Order of specialization.** In [Section 5](Single.md#5-one-extraction-on-every-position) the untouched coefficient survives the partial transfer by the two-position string argument. It could vanish on specializing the receiver to the first covector. The translation equations recover it from that specialization using at most the degree of the receiver in Taylor order. This is why the bound on the $j$th exponent is $jq-1$. See also the [partial extraction lemma](../transfer-jets/Jets.md#3-extraction-from-a-finite-taylor-expansion).
6. **Scope of the comparison.** The examples exceed the previous Theorem 3 uniformly in its parameters. The converse inclusion is not claimed. The linear-height family with short second rows in the previous paper concerns a particular transfer. For the ordinary inequality the [padding argument](Single.md#7-the-distinction-at-short-second-rows) suffices throughout $\lambda_2\le a$.

## Reproducible evidence

| Program | Expected output | Scope |
| --- | --- | --- |
| [Cost](cost.py) | [Log](cost.txt) | 12,800 recurrence comparisons, 149,115 transitions in (6) and 145,631 admissible degree tuples before imposing diagram conditions |
| [Recovery](recovery.py) | [Log](recovery.txt) | 37 retained matrix blocks, 3,219 columns, 412 coordinates recovered modulo the other columns |
| [Mixed alphabets](mixed.py) | [Log](mixed.txt) | 27 blocks with positive first-alphabet degree, 331 columns, 234 dimensions in the kernel of the raising equation |
| [Common extraction](common.py) | [Log](common.txt) | 810 independent columns over six choices of degrees and transverse alphabets |
| [Families](family.py) | [Log](family.txt) | 14,350 area tests and 9,672 triples in the two-parameter family with varying gap |

The recovery calculation builds the original smaller transfer on one transverse color, with symmetric marks and ordered outside donors. Within the tested total degrees it keeps blocks containing a requested coordinate. It retains outputs with at least $g$ pure inside positions and inserts nuisance columns first in rational elimination. Four blocks are singular. Each required column still gives a new pivot. The case with outside degree eight and $b=7$ tests only the local statement. A preliminary generator sorted only two marks and duplicated some representatives at three marks. The distributed code enforces ordering and uniqueness at every tested size, and the logs use the corrected enumeration.

The mixed calculation sends one of three letters to each receiver. One letter belongs to $E$ and two belong to $V$. It stacks the full smaller transfer with the raising operator on $V$ and checks trivial joint kernel below the prefix threshold. The cases include 70 highest dimensions at or above the $k=1$ threshold. This calculation begins at (5), after separation. It does not test the Cartan inclusion.

The common extraction calculation uses [direct binomial transfer matrices](../transfer-jets/extraction.py) on spaces cut out by monomial bounds, with an empty receiver and the required Taylor order. The family calculation checks inequalities and weights. The multiplicity lower bound for the large examples comes from the independent vectors in [Section 6](Single.md#6-examples-beyond-the-preceding-finite-test).

See the [reproduction instructions](README.md#reproduce-the-checks).
