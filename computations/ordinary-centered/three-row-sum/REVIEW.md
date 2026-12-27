# Internal review of the three-row sum

[Draft](Proof.md) · [Reproduction](README.md)

This is a self-review. Independent mathematical review and formal verification are pending.

## Which spaces are being compared

* The multiplicity $B(n,c)$ uses a quotient of invariants. Replacing it by the invariants of a quotient without proof can enlarge it. The upper estimate in Section 3 uses the $H^1$ bound on $P_{j-1,i-1}$ to get an injection. The lower estimate lifts twice. The zero-site embedding by averaging remains compatible with simultaneous translation even on monomials whose support shrinks after translation.
* In the $H^2$ bound, dropping the whole positive term of the Laplacian would leave an estimate involving the first part. Commuting one pair of operators keeps the term $\xi_1-E_{00}$. At the stated endpoint the resulting lower bound on the Laplacian is still at least one.
* Section 3.1 filters a space of actual solutions. For a fixed nonlinear monomial (9) is injective before restriction to that space. It leaves the nonlinear monomial unchanged. This proves injectivity on the grades of the induced filtration even though a solution may involve many monomials. A grade with repeated degree $l$ can be discarded with nonnegative difference. For a grade with exactly one degree $l$, (5) is needed on the positive side for the lift. These are separate uses of injectivity and surjectivity.
* For $p<0$ no second large site is possible. For $p\ge0$, $m+w+v<i+2j$ excludes three large sites only at the original cutoff $j$. No such exclusion is used at the lower cutoff $l$. At $x=g$ we charge the full tensor product, so the cost estimate may be strict.

## Checks on division and splitting

* The old paths at a fixed level use only subspaces divisible by $P^g$. This is a replacement comparison on the individual multiplicities. It makes no claim about individual matrix entries of (9). If a highest polynomial that solves the derivative equations is divisible by $P$, its quotient satisfies those equations too. This relies on the constant bracket having been set to zero.
* The bound $k\le j-h$ uses the length bound for the positive-site kernel even after division by $P^k$. In this step there are at least three sites left by horizontal Pieri, so the one-site exception in (6) cannot enter. A first part of one after division is also impossible.
* In (14) the polynomial in the two arguments is symmetric. Dropping terms constant in one site commutes with the derivative modulo constant brackets. The map kills all linear brackets, so reduction modulo $P$ is well defined. The splitting lemma would fail on products of only linear brackets.
* The proof first takes the minimum number of linear brackets. Without this step a split leaving a new linear bracket could affect the largest nonlinear degree. For the fourth power the newly created bracket of degree $D+2$ is the only one of that degree. For the second power the equal quadratic degrees require a separate calculation. Formula (15) is for distinguished positions. When both degrees are two, counting both orders of the pure square would double its coefficient.
* The scalar construction uses $[X^{r+1}]/(r+1)$, so one differentiation gives $[X^r]$ for $r>0$. The $r=0$ derivative is zero in the quotient. Every primitive is checked before reduction, including the cap five for the degree-six Vandermonde square on three scalar arguments after the shift by one.

## Recovery and endpoints

* The value $b_0$ in (16) is independent of the input path at fixed $t,w,i,j$. The lower bound on $\gamma_1-\sigma_1$ uses $\chi_1\ge w$ when $w>j$. The limiting cases $b_0=0$ and $b_0=i-l$ are included. When $w=v$, moving a box into the second row could break interlacing, and here $b_0=0$ since $l>v$.
* If $k=0$ and $x=1$, the splitting map adds four letters and the cap increases by at most three. The inequality $v+p+2t<j$ holds for these split operations, where $t\le2$. For larger $t$ the scalar multipliers have small cap, independently of the size of the product. One should not apply that stronger inequality to the entire table.
* Paths often share $\gamma,\sigma$ with old paths. The extra index $g-s$ distinguishes the quotient used, and the table recovers $x,k$. Within a finite filtration, summing dimensions of these quotients does not require a choice of compatible lift for their elements.
* In Section 8 the comparison for $j=a-1<h$ uses the lower estimate in (8), whose proof only uses the size inequality (3). The centered Gram construction uses at most $a-1$ sites in any one determinant. No determinant on all $a$ centered sites is assumed nonvanishing.

## Numerical evidence

The [route record](routing.txt) has 70,721 cases with an old path at the same pair of labels. These count paths satisfying the tested necessary conditions before weighting by multiplicity. The [ordinary record](ordinary.txt) also tests actual multiplicities in the reserved quotients, including seven nonzero examples at $k=j-h$. For $(a,b)=(10,11)$ and tail $(18,3^7)$ both multiplicities vanish. This disproves strictness throughout the test set. The Newton recurrence and an independent count by excluding large sites agree there and in the other six boundary examples.

These calculations are finite checks. The proof of the claimed range does not extrapolate their signs.
