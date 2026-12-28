# Internal review

These are checks on the [draft](Proof.md). They do not constitute an independent mathematical review or formal verification.

## What separation needs

The sum over strictly negative degrees in the quotient complex includes the source in degree $-1$ and excludes its target in degree zero. Between two negative degrees the signs cancel. Inside a shear row the second binary part can only increase, and for a higher differential between shear rows the row index decreases. Condition (4) excludes the corresponding two kinds of crossings, including coincidences at the last site $b$. The argument allows other differentials. The [site test](separation.txt) detects a crossing at 10 for four threes, and at 14, 15 and 16 for a five followed by nine twos.

In the four-variable identity, dividing by the mean at site count zero only affects single columns. Every shuffle used there has width at least two. The [independent cycle calculation](../binary-tableaux/increments.py) agrees with (8) on 4,062 invariant dimensions after first differencing for 705 shapes. The support tests include 2,717 generated tails. In the example with two active rows the shift with one more two is proved directly for all lengths once there are two twos. The finite sum at two twos is the only numerical input for that example.

## Detecting and repairing the drops

The classification uses the same symmetric and exterior transfer conventions as the [exact correction](../third-width-transfer/Proof.md). The difference series uses half of the character in steps of two. For odd $y-x$ the degree $D$ is even. In the finite sweep the inner update still forms the first two Gaussian ratios even at $x=1$, and the bound on the final weight coefficients from the preceding proof is unchanged. The program compares both locations and sizes of all 988 losses in the additional range.

For the residue check, the term from shifts 1 and 2 together occurs only at the middle for $(x,y)=(2,3)$. Negative arguments of the reciprocal denominator are set to zero in the direct check. The unbounded two-variable test starts at $u=6$ so its arguments are nonnegative. At the six isolated triples the listed [neighboring differences](residues.txt) were computed from the original two products.

The only exceptions after multiplication by a string of dimension at least two come from a negative coefficient at weight two. The correction in (6) avoids these since its string has dimension at least four. This argument makes no inference from weightwise positivity alone.

## Scope

The ordinary even-gap conclusion about all tails through third part three leaves rectangular strings of threes of length at least two as a possible exception. For threes and twos with both present the correction proof applies at odd gaps as well. The comparison of the occupied terms at odd gaps needs an additional argument. At larger widths the numerical and support hypotheses in the text are essential to the present proof.
