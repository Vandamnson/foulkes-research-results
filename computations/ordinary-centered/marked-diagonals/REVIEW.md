# Internal mathematical review

These are research drafts. Internal reading, algebraic reconstruction and finite calculations provide checks. No independent external review or formal proof is claimed.

## Where the bounds enter

* The two orientations of the map agree under the coefficient pairing. Differentiation of $x_i^b$ against a monomial gives its exponent, with no factors depending on the position of the mark. Averaging changes the adjoint by a common scalar. The arguments on invariant tuples use simultaneous permutations of entries and positions.
* In [the integral proof](MixedMarker.md) each term of highest marked degree becomes independent of the corresponding old variable. For any coefficient, all omissions outside its support give the same number, so their sum cannot cancel. The inverse on the full product of Euler operators needs the bound on the second part.
* In [the derivative identity](MarkedDerivative.md) the operator with the determinant has a fixed order of columns, with the variable column last. Multiplying by $D_T$ accounts for exactly one common factor $D_R$. Immediately before its final transfer the receiver degree is $2(n-r)+r-2$ and the donor degree is $b-1$, giving the strict inequality for $b\ge2n-r$. When $R$ is empty there is no factor to cancel.
* A polynomial with $r$ rows in $r$ letters is spanned by multiples of maximal minors. If a minor omits the marked slot, one residual letter there brings the mark into the minor by the alternating relation. This is why the derivatives containing the mark suffice. Full height is also an independent consequence of the [earlier interpolation formula](../pointed-interpolation/Pointed.md#6-omitting-several-points).
* In [the frame prescription](FrameMarks.md), the only candidate poles are maximal minors. Using a different omitted column at each such prime leaves the degree cap at that prime sufficient. The cofactor vectors all rescale by the same factor under a single slot rescaling. The construction requires a homogeneous translation-invariant polynomial in the parameters, and all uses have that property.
* For the labelled assertion in [FrameMarks](FrameMarks.md), a pair of highs uses the equality of the two high marks even when the exponent of one of them is one. The move from one high to the other is made from exponent at least two. In the exceptional profile at $b=n$, three transfers of letters through the empty position exchange two letters and contribute three minus signs. Taking the exterior product leaves precisely the rectangular type analyzed in the earlier draft.

## Audit of the four-cofactor proof

The square argument in [FourCofactors](FourCofactors.md) received an additional internal reading. We checked the following steps separately.

1. A class is indexed by the actual exponents $d=r+\mathbf e_i$, with $r_i=-1$ allowed. When terms in the free-letter identity have negative entries in $s$, each such site must be omitted from the squarefree coefficient. This is exactly the condition that it belongs to $J+i$.
2. A repeated unit and two or more occupied sites leave at least $k+1$ zeros. Comparing two $k$-subsets of zeros starts the common $k-1$ transfers at receiver degree one. This cancellation works even for $e=k$. With four distinct occupied sites we retain just the equation for all $k$ zeros.
3. The path coefficients give two positive endpoints and a choice of positive middle high, with the other two highs negative. The sum of the high coefficients is $-1$. The separate squared-difference test and the retained zero-set equation imply $X_j=Y$, without a smaller interpolation hypothesis.
4. In the sole use of the [critical one-factor theorem](../three-donors/Proof.md), the four cofactors have even total degree, making the polynomial symmetric in the $k+1$ low slots. At even $k$ the possible rectangle times the high row has multiplicity one at each Pieri label. The sign from simultaneous permutation in the displayed highest vectors is $(-1)^k=1$ for a transposition. Summation over the substituted directions gives a positive coefficient $l+(k+2)(k+1-l)$. At $l=0$ the remaining sum of even powers is nonzero at a generic real matrix.
5. In the three pair equations the superscripts on the missing-mark polynomials specify an unordered pair. Therefore the terms denoted by $T_i$ literally agree when the pair equations are compared. After subtracting, the last two transfers use degree $e+1$ against receiver degrees $k-1,k$. This avoids any assumption of injectivity at equal degrees.
6. The reduction to two cofactor sites takes place in the labelled quotient. All discarded representatives either lift or vanish at every pair coincidence. Thus compatibility tests the residual restriction on each pair independently. Averaging is used at the end. For $b>n$ the transfer giving $Y=0$ is injective on labelled inputs, so the same proof works without averaging.

The first version of the tree check prescribed the opposite overall sign for the last three trees. We fixed their orientations in the expected list. Multiplying an individual tree equation by $-1$ has no effect on its use. See the [reproduction instructions](README.md) for the tests and the distinction between the sample ranks and the general arguments.

## Iteration and the binary step

We checked the power recursion against the direct operator identity. At rank $r$, the last cancellation needs $b-1\ge(s+1)(m-r)+s(r-1)$, giving the stated $s(m-1)+m-r+1$. At rank two this yields $(s+1)(m-1)$. The calculation of the maximum in the guide includes $n=10$, where the two relevant numbers are both $20$.

For the binary step we checked [Theorem 1.5 in the original paper](https://arxiv.org/pdf/1810.11635#page=4) and the [earlier Wronskian calculation](../marked-transfer/Binary.md#2-the-first-three-transverse-weights). With ambient dimension $m+1$ the required dimension is $2m-1$, and the symmetric exponent is $m-2$. The annihilator condition holds because a decomposable element would give two nonproportional binary forms with zero Wronskian in characteristic zero. The equality of dimensions at $b=m$ and the separate argument increasing $b$ are both needed.
