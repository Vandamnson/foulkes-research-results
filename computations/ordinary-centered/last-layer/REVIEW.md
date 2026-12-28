# Internal review of the last section space

Reviewed 28 December 2026. This is a local mathematical and computational review of the draft. The earlier results are used as research drafts. There is no independent mathematical certification or proof assistant verification.

## Character and endpoints

* In (2) substitute $i=t$ into the first-site expansion. Apart from the Euler terms $j=0,1$, only $j=w$ survives. Here $M=n+t$ and $M-w=n-2$, which fixes the leading Gaussian.
* $B_0$ counts the trivial multiplicity twice. All higher differences compare consecutive multiplicities of a fixed parity, starting at one for odd weights. The pairing argument uses only copies still available at the lower order. The test on $U_e T_t$ stops strictly below the top of $T_t$ since all its weights are nonnegative.
* At $X=t$ the product with $U_{2t}-1$ is controlled by shifts through $t+1$. For $X>t$ the top exterior difference at $t=1$ needs an additional argument. At $D=2s-1\ge45$ the central multiplicity of $[s]T_1$ uses the output of parity $s-1$ at zero or one. Its orders in $T_1$ avoid the loss at $s(s-1)-2$. The estimate on $W$ uses $B_0/2$ at the base of the sum.

## Uniform inequalities

* In the principal interval the sum of numerator fourth powers is bounded by $4N^2/3$ times the sum of differences of squares. The condition $S\ge8N^2$ therefore suffices for the exponent $-y^4/720$. The outer interval is estimated using only the first Gaussian. The other character has normalized absolute value at most one.
* The two smaller terms in (2) have upper parameters $N'$ and $N'-1$. They both meet the required cutoff when $N'\ge111$. At fixed $n$ the normalized dimension increases in the second index. The estimates separately cover $(n,t)=(9,1),(10,1)$.
* For $5\le n\le8$ the second-difference estimate is checked from upper parameter 109. At an endpoint of a polynomial interval the subset with index just beyond the left end can have a nonnegative argument. It is charged by the exact running maximum through the subset sum. The remaining comparison is by forward differences of degree at most $n+2$.
* The polynomial calculation for $D\le9$ uses only odd slopes, so the sign of each argument is fixed on its unbounded interval. At earlier layers zero slopes can also occur. They are evaluated separately by series division. For a positive slope the penalty for a negative argument includes the error polynomial as well as the absolute coefficients of the principal part.

## Coverage

The [finite output](small.txt) includes 51,808 parameter triples, 763,173 central differences and 19,329 scalar outputs. The [earlier layer output](early.txt) covers 36 fixed $D$ profiles and 11 fixed $n$ profiles with 6,310 finite points. The 72 points that failed the increasing-multiplicity test were checked by direct multiplication. They do not produce exceptions to the comparison.

For $t\ge5$ at gap one with $X\le t$ the remaining tests are stated explicitly at the end of the proof. No positivity of these remaining scalars is assumed in this draft.
