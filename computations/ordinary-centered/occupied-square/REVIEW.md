# Internal review of the square inequality

This is a self-review. Independent mathematical review and formal verification are pending.

## 1. Dimensions and independence

In the [theorem](Proof.md#1-statement), $g<b$ forces the first $b-2$ rows to be nonempty. A deletion entirely past column $b$ leaves $b-1$ nonempty rows. The remaining excess is exactly $\nu$, with no choices of multiplicity for a fixed horizontal strip. All the required $\nu$ fit the $r$ excess letters. The degree bound $g\le n$ is used in identifying the balanced character and in the two linear maps in the proof.

The restriction which kills the last site is taken on the quotient. There is no assumption that restricting a harmonic polynomial keeps it harmonic. The pairing with the original harmonic vector gives the norm of its symmetrized placement. In (4) positive degree at every site is checked before harmonic projection. Orthogonality to the first subspace then survives both projections. This matters since the harmonic representative itself need not have positive degree at every site.

The first coefficient in the last-column variation is taken **after** expressing the incidence equations in a regular frame. Any derivative of the moving frame multiplies a zero constant term. The frame also explains why the extra coordinate occurs exactly once and only in the first row. At $p=1$ the even product theorem is used on the original full fiber. The pure-row special argument in the polarization lemma uses the odd product theorem in dimension at least $b/2$.

## 2. Testing the projection

In the [projection calculation](Projection.md#1-the-projection-with-one-more-letter) the tests are allowed to be arbitrary shear invariants. This is justified by taking the orthogonal projection to that subspace before reading its highest type. The derivative through a prescribed occupied column suffices because a full-height determinant can exchange columns with every smaller minor.

The earlier-factor count is exact for brackets of height two. A taller determinant can use fewer factors. In particular Test 3 leaves two or three factors depending on the type, and the proof uses only two. The individual transfers on the remaining positions all have degrees at most two there. For the exceptional binary derivative the two initial brackets kill the linear variation in the separating test, while the old coefficient has magnitude three. A separate test pairs all second letters of the variation outside the triple position and gives a nonzero coefficient. These two tests establish independence from the whole old image at that weight.

The [schedules](schedules.txt) check 249,975 transfer inequalities through width 1000. At widths 12 through 22 they enumerate the residual degrees up to permutation of positions of equal first degree. They check start positions, the final pair with a triple, the positive binary weights, and the diagonal tests in the single-three and all-twos cases. The sole unprocessed pure weight in each width is the one removed by deformation.

The [determinant expansions](brackets.txt) use two $Z$ rows to see both rows of every local type. They give rank eight out of nine for Test 3, leaving the determinant square. Test 2 gives full ranks $(c+1)(e+1)$ at $c=1,2$ and $3\le e\le18$. Ranks are lower bounds over the rationals by nonzero minors modulo $1000000007$. The nine-dimensional calculation uses eight rows and has the independent upper bound from the missing type. The calculation of the two separating coefficients uses integer arithmetic.

## 3. Finite part and scope

The [small-width calculation](comparison.txt) scans 2,854 labels satisfying the size and length restrictions, of which 2,528 have a positive second sum. In the zero cases the constant-site injection suffices. It computes the coefficients by undoing the relation factor with the exterior Cauchy expansion and applying the Newton recursion for symmetric sites. Through width eight it also checks 2,062 individual values, counting repeats, by ordinary plethysm without a mixed quotient. The two routines share power-sum transitions.

The [boundary calculation](boundary.txt) uses $\alpha=(12,3,2,2,2,2)$, $\gamma=(11),(10,1),(9,2)$. The maximum excess length allowed by (3) and the maximum $g$ occur simultaneously. The middle example uses the exceptional derivative label. Each example has just one strip entirely to the right. In the last example the square exceeds the source by $424052$ whereas the second sum is two. Direct evaluation gives $T>S$ for these three shapes. These checks give no general rank estimate for the map into the target.

The [earlier kernel characterization](../square-increment/Kernel.md) requires further bounds on dimension and separation of high powers. Inequality (1) makes no assumption about that kernel and gives no upper bound on it in the enlarged range. In particular the new theorem alone does not imply the ordinary conjecture throughout $g<b$.
