# Internal review and scope

The [main argument](Proof.md), [flag lemma](Flags.md) and [orbit calculation](Orbits.md) have received internal AI-assisted review. The argument remains a research draft. Independent mathematical review and formal verification are outstanding.

## Dependencies

The finite proof adapts [the marked row tests](../missing-site/Row.md) to a degree cap one smaller. It uses [the centered covering criterion](../all-height-excess/Cover.md), [the dual cap expansion](../double-power/Cap.md), [the power relation](../simultaneous-powers/Defect.md), [exterior support](../simultaneous-powers/Support.md) and [the marked-site lifting criterion](../marked-restriction/Proof.md). We checked how those results apply and the changes needed at the new cap.

The deduction at all heights additionally uses [the polynomial gap corollary](../corner-response/Proof.md). In particular it needs a subpower bound on the number of short rows in any sequence of failures. This review does not independently certify that corollary and its chain of earlier estimates. The numerical examples do not require it.

## Points checked in the argument

1. At the smaller cap, the dual coefficient extractions begin at degree $a$, giving $M=K+1$ and $P=E+1$. For $u\le F-2$ the high error on a pair has residual total at least $P+E-L=2d$. Equality leaves two powers of order $d$ if neither is larger. A high error on one label leaves excess $P+F-1-L-d=F-1-u\ge1$. Both errors vanish after the indicated restriction in the quotient.
2. At $u=0$ the required union can use all $a$ labels outside the mark. The exterior support test permits equality in $r+q=a$. A representative supported on at most $r-1$ labels must vanish because of the height of the first transverse column. The choice of marked representatives is retained during subtraction.
3. Projecting the lower rows away from $e_z-e_i$ preserves the centered spaces omitting an outside label. At scalar residual degree zero the all-equal first row is tested separately. At the final cap the marked-site criterion is applied to the increment of the **inner** degree on $a+1$ fixed sites. The top boundary test is vacuous since $E+q=a-1$.
4. The minors for one set of blocks can be tested on a special matrix. The common generic matrix follows by finitely many open rank conditions. Averaging the products uses the invertibility of the full orbit evaluation matrix. The dimension estimate charges only the removed boxes crossing from the first $J$ rows and a separate term for pairs contained in those rows.

5. The retained subgroup is contained in the original stabilizer, even when positions are detached from a class. The determinant complement is taken in dimensions $a-2$ and $a-1$. After all retained groups are separated, the added row permits all the required sign powers on the other directions. The two logarithmic losses, $7m/8$ and $m/16$, sum to less than $m$.
6. The cutoff uses $S(t-1)=S(t)+r(t)$ and the strict comparison $\sqrt8>1+\sqrt2$. In the reverse count the term that vanishes for $r\ge T$ is $\log^+(T/r)$. An earlier wording left that term ambiguous. The bound $4.5m$ includes the choices of retained classes and of multiplicities restored to them. The final centering argument counts each injection separately and charges the full number of terms.
7. The numerical coefficient follows from $4096(10/160)^3=1$. A strictly larger coefficient is used. At fixed positive multiples of $\sqrt K$, the additional deduction needs $K=o(a^2)$, which here follows from $E=o(a)$ along the proposed failures.

## Reproducible checks

* [Assignment](assignment.py) tests 3,600 scalar profiles by direct regrouping. It includes profiles smaller than the theorem's size hypotheses to test the cutoff, cost, and counting steps in isolation. The reverse-count check uses floating-point logs as a diagnostic. The proof gives the inequalities separately.
* [Bounds](bounds.py) checks 1,985 members of the positive-source family and 1,200 further parameter choices, including 609 instances with $a=512DR$. The logarithmic size condition uses the bit length of $2a$ as a stronger integer upper bound. This file checks the finite theorem's arithmetic.
* [Characters](characters.py) checks 10,886 instances of both centered complement formulas with exact Schur characters, and 468 sign projections directly against the dimension after deleting the interpolation columns.
* [Minors](minors.py) checks 5,296 entries at specialized matrices. It also obtains full rank for 21 orbit matrices with shared reference columns by reduction modulo a prime. This certifies the corresponding ranks in characteristic zero. These small examples test the algebra of the projection before the estimates for large parameters.

The general proofs are needed in addition to these checks. No computation here checks every partition of a large degree.
