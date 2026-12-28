# A squarefree coefficient of ternary determinants

Research draft of 28 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. The argument uses a finite rank certificate. Independent review and formal verification are pending.

## 1. The coefficient theorem

Let $p$ be even, $p\ge8$. Use binary columns $z_i=(u_i,v_i)^{\mathsf T}$ on a finite set of labels, with a distinguished subset $B$ of size $p$. Write
$$
       [ij]=u_i v_j-v_i u_j,\qquad
       [ijk]=x_i[jk]-x_j[ik]+x_k[ij].
$$
The second notation uses ternary columns with $x$ in the first row. For a list $d$ of nonnegative degrees summing to $2p$ write $V(d)$ for the span of products of $p$ binary brackets in those multidegrees. It is the binary special linear invariant space by matrix Cauchy and generation of the rectangle by products of minors.

Let $K(B,d)$ be the span of
$$
            \left[\prod_{i\in B}x_i\right]\,\prod_{j=1}^p [a_j b_j c_j]   \tag{1}
$$
where the multidegrees before extraction are $d_i+\mathbf1_{\{i\in B\}}$. Coefficient extraction uses the exact monomial displayed. Columns outside $B$ can be taken with $x_i=0$.

**Theorem 1.** For every such $p$ and $B$,
$$
          \boxed{\quad \max_{i\in B} d_i\le p-2
                         \quad\Longrightarrow\quad K(B,d)=V(d).\quad}      \tag{2}
$$
There is no degree restriction on the other labels. This gives a Pieri projection for every two-row type in Section 8. The [application](Transfer.md) concerns simultaneous transfers in ordinary Foulkes multiplicities. The unrestricted conjecture is open in this work.

The parity is necessary. At odd $p$ use $p$ marked and $p$ unmarked labels, all of degree one in $d$. In (1) the coefficient on the product of the $v_i$ on $B$ and the $u_i$ off $B$ vanishes by exchanging the $x$ and $v$ rows. Pairing every marked label with a distinct unmarked label gives a binary product with this coefficient nonzero. The degree restriction cannot be raised uniformly to $p-1$ either. Take two marked degrees $p-1$ and two further marked degrees one, with the rest zero. Every ternary bracket must use both large labels. There is only one product up to sign. The two binary products obtained by taking $p-2$ copies of the bracket on the large labels and matching the remaining letters in either order are independent.

## 2. Multiplication and polarization

We call labels of $B$ marked. We use two elementary operations.

**Ordered multiplication.** Split $B=B_1\sqcup B_2$. A coefficient for $B_1$ on its own labels can be multiplied by a coefficient for $B_2$ using any labels, including labels of $B_1$ as outside columns. Multiply the ternary products before extraction. The first $|B_1|$ brackets must supply all their marks on $B_1$, so the second group supplies exactly the marks on $B_2$. This also works if the first group uses outside columns that are outside the entire set $B$.

**Outside letters.** For fixed $p$ it suffices to prove the theorem when there are no outside letters and in one additional case with marked degrees $(2^{p-1},1)$ and one outside letter. First polarize the outside letters, making their labels distinct and of degree one. Substitution of the same column for several outside labels commutes with (1), and powers span the symmetric tensors. Argue by induction on the number of outside letters.

If a marked position has degree zero in $d$, move one outside letter into it. On returning this letter to its old label, substitute in the binary column only, leaving the marked coordinate unchanged. This is substitution of a ternary outside column with first entry zero into the marked column by addition and coefficient extraction. In particular the resulting polynomials are still in the required image. It recovers the entire space since the original marked degree was zero.

Otherwise let $t$ be the number of marked degrees one. The number of outside letters is at most $t$. For each pair consisting of a marked singleton and an outside letter, the part symmetric in their binary letters lies in the image. Merge the pair at the marked position, apply the induction hypothesis and polarize the merged position using the same substitution. Raising degree one to two respects the degree bound here and in all smaller applications below. An orthogonal complement to the image inside $V(d)$ must be alternating on every such pair, using a permutation-invariant tensor metric on the singleton positions. These swaps generate the symmetric group on the two classes together. With at least three positions the alternating tensor vanishes in dimension two. The only outstanding case with outside letters has $t=1$ and one outside letter. Total degree forces all remaining marked degrees to be two.

These arguments also work at smaller $p$ if the particular merged lists have already been treated.

## 3. The finite input

The following table gives the exact uses of [the rank certificate](certificate.cpp). Each line requires full rank of (1). In a range all marked lists are taken up to permutation.

| $p$ | Marked degrees | Outside letters |
| --- | --- | --- |
| 4 | $(1,1,1,1)$ | four distinct |
| 6 | positive, at most four, at most two entries one | none |
| 6 | $(2^5,1)$ | one |
| 6 | $(3,3,3,1,1,0)$ | one |
| 8, 10 | all entries between zero and $p-2$ | none |
| 8, 10 | $(2^{p-1},1)$ | one |
| 12 | largest entry from seven through ten and at most three zeros | none |

There are 631 cases and 51,627 pivots. See the [complete transcript](certificate.txt). For each list the required rank is
$$
                [t^p]\,(1-t)\prod_i(1+t+\cdots+t^{d_i}),                    \tag{3}
$$
by subtracting the adjacent weight from the central weight for $\mathrm{SL}_2$. The program forms products of $p$ triples in the indicated degrees, checking the degrees and distinctness within each triple. For every product it uses Laplace expansion to place a distinct mark in each triple, using each required mark once. It evaluates the signed sum at binary columns $(t_i,1)$ and eliminates modulo the prime 10007. The number of pivots reaches (3) on every list. These evaluations prove the lower bound over the rationals by integer minors. Only the attained ranks are used. The choice of columns and points need not be generic.

We also use the uniform four-position coefficient, of marked degrees $(2,2,2,2)$. It contains
$$
         [12]^2[34]^2+[13]^2[24]^2+[14]^2[23]^2 .                        \tag{4}
$$
In fact expanding (1) for $[123][124][134][234]$ gives (4) up to a nonzero scalar. This identity can also be seen by permuting the labels. The product is symmetric since each transposition occurs together in two minors and exchanges the other two up to cancelling signs. The fully symmetric invariant on four binary quadratics is unique up to scalar, as follows from the pairing description in Section 5. At $z_1=z_2=(1,0)^{\mathsf T}$ and $z_3=z_4=(0,1)^{\mathsf T}$ the extracted product is nonzero.

## 4. At least four small degrees

Proceed by induction in even steps from $p=8,10$, which follow from Sections 2 and 3. For $p\ge12$ we need the lists without outside letters and the additional one-letter list in Section 2. Let $t$ now count all marked degrees at most one. Assume $t\ge4$, so there are no outside letters. Put $m=p-4$. We will separate four labels $L$ of degree at most one and four brackets. The remaining $m$ edges use only $B\setminus L$, at degrees at most $m-2$. The four separated brackets include all occurrences of labels in $L$, with at most one such label per bracket. This suffices by ordered multiplication with the $m$-label part first. For the four-label part, the marked singleton case with four outside letters is in the table. Any remaining zero positions are reached by moving singleton letters out to new outside labels, and outside labels can be identified.

Here and below a bracket $[ij]$ is viewed as an edge. If there are at least four zeros take four of them as $L$. Start with any $m$ edges retained. If a vertex has degree at least $m-1$ there, replace an edge at it with a separated edge avoiding it, possible by its original bound $p-2$. If another vertex has degree at least $m-2$, use an edge common to these vertices for the removal. Such an edge exists since the degree sum of the two exceeds $m$, and there is at most one such other vertex since $3(m-2)>2m$. Thus the sum of excesses above $m-2$ strictly decreases.

Otherwise take all zeros in $L$ and fill to four with singleton labels. At $p=12$ the finite input already treats largest degree at least seven, so when $m=8$ we can suppose the largest degree is at most six. By
$$
             [ij][ab]=[ia][jb]-[ib][ja]
$$
we can suppose no edge lies inside $L$. Whenever one does, use an edge disjoint from $L$ for the other factor, decreasing the number of edges inside $L$ on both resulting products. Separate all edges touching $L$ and fill to four arbitrarily.

We can first arrange that every one of the $m$ other labels still has positive retained degree. If a label $j$ is missing, take a separated edge through $j$. There exists a retained edge whose two endpoint degrees are both at least two, since at most $m-1$ labels have degree one and there are $m$ edges. If the separated edge misses $L$, exchange these two edges. Otherwise write it as $[ij]$ with $i\in L$, use the displayed identity with the retained edge $[ab]$, and in each term keep the edge through $j$ and separate the one through $i$. The number of missing labels decreases.

It remains to reduce a retained degree $r=m-1$ or $m$ at a vertex $y$. We may assume $m\ge10$. If $r=m$, at least $m-2$ neighbors of $y$ have retained degree one. If $r=m-1$, the other $m-1$ labels have total degree $m+1$ and hence at least $m-3$ of them have degree one. At most two of these can be off the star of $y$. Set $j=r-(m-2)$. There are at least $j$ separated edges avoiding $y$, by the original cap. If at least $j$ of them also miss $L$, exchange those with any $j$ retained edges through $y$ and keep $L$ unchanged. Otherwise at most $j-1$ of the four separated edges miss both $L$ and $y$. They therefore touch at most $4+j-1$ labels outside $L\cup\{y\}$. At least $j$ neighbors of $y$ have **original** degree one, since $m-2-5\ge2$ for $r=m$ and $m-3-2-4\ge1$ for $r=m-1$. Exchange $j$ separated edges avoiding $y$ with the edges to these neighbors. For each exchange put the newly separated neighbor into $L$ in place of the old label on the edge coming back, using one of the zeros if that edge missed $L$. There are enough zeros by the number of separated edges missing $L$. The chosen neighbors were original leaves, so the new separation still has the required incidence property. In either exchange the degree of $y$ becomes $m-2$ and no other vertex can exceed this. Indeed before the exchange the other degrees were at most three and we return at most two edges. This completes the induction in this case.

## 5. Pairings on quadratic slots

For $t\le3$, split off a quadratic from each of the $R=p-t$ positions of degree at least two. The $2t$ remaining letters can first be kept as distinct singleton arguments. It suffices to prove spanning before identifying the original letters. This follows either by polarization or by assigning distinct letters to the remaining occurrences in each binary bracket product.

Group the $2t$ letters in pairs and decompose each pair into its symmetric and alternating parts. An alternating pair supplies just a bracket. Each symmetric pair gives another argument in the three-dimensional space $U=\operatorname{Sym}^2\mathbb C^2$. Thus we need multilinear invariants on $R$ original quadratic arguments and $j\le t$ further quadratic arguments, called additional arguments. All statements below concern these multilinear tensors, with the original columns substituted back after the identities.

The invariants are spanned by products of pairings $B(x,y)$ and at most one volume $[x,y,z]_U$. Here $B$ is nondegenerate and on squares is the squared binary bracket up to scale. To see this, evaluate each argument first on a square. A binary bracket product of degree two in every label is a union of cycles. Associate to a column $v$ the traceless matrix $A_v=v(-v_2,v_1)$, which depends linearly on the square. An oriented cycle is the trace of the product of its matrices. Since
$$
                 A B+B A=\operatorname{tr}(A B)\,\mathrm{Id}
$$
for traceless two by two matrices, a trace of length at least four changes sign on adjacent exchanges modulo products of shorter traces. It is therefore equal modulo those products to its alternation, which vanishes by dimension three. A triple trace is alternating, and two volumes reduce to a determinant of pairings. This proves the assertion. We normalize a volume so that the determinant of the matrix of pairings between two triples equals their product of volumes.

If a volume uses only original arguments and $j>0$, move an additional argument into it. In dimension three one has
$$
           [a,b,c]_U\,x=[x,b,c]_U\,a+[a,x,c]_U\,b+[a,b,x]_U\,c .        \tag{5}
$$
Apply the remaining multilinear expression to this identity. We may thus assume any volume uses an additional argument when one is available.

With no volume, at least $(R-j)/2$ pairs use two original arguments. With a volume and $j>0$ the corresponding lower bound is $(R-j-1)/2$. With a volume and $j=0$ it is $(R-3)/2$. In the middle bound one can count the two original arguments and at least one additional argument used up by the volume. All bounds are rounded up.

## 6. Removing pairs

Suppose there are four pairings of two original arguments each. On these eight arguments take the tensor space spanned by all perfect pairings. Modulo products of a symmetric sum (4) on four arguments with pairings on the other four, this space is zero. Indeed take the sum of all transpositions of the eight arguments. In the quotient it acts on each pairing by
$$
                          4-2\binom42=-8 .
$$
Four swaps preserve the original pairing. For two of its pairs the four cross swaps give twice each of the other two pairings on these positions. Their sum is minus twice the original by (4). But the central sum on eight tensor factors of a three-dimensional space has eigenvalues at least $-8/6$ by the quadratic Casimir. Explicitly on type $\xi$ its value is
$$
       \tfrac12\sum_{i=1}^3 \xi_i(\xi_i+1-2i)
           =\tfrac12(\kappa_3(\xi)-24)
           \ \ge\ \tfrac12(64/3-24) .
$$
The identity follows by expanding the Casimir on a tensor power, with twice each swap among the cross terms. The inequality uses $\sum_i\xi_i^2\ge64/3$ and $\xi_1\ge\xi_3$. The subspace of products being factored out is permutation invariant, so the quotient cannot have eigenvalue $-8$.

We can therefore use (4) as the first group and apply the induction hypothesis on $p-4$ marked labels. The residual letters of the four removed labels now count as outside letters, and any original outside letters remain outside. Every marked degree still present is at most $2+2t\le8$. This suffices for $p\ge14$. The counts of Section 5 give at least four original pairs then. For $p=12$ the same reasoning works if $t\le2$, since the degree bound is then six and the counts still give at least four pairs. It also works when $p=12$, $t=3$ and the maximum degree is at most six if there are four original pairs. At $p=12$, $t=3$, degrees above six have already been treated by the certificate when there are no outside letters. The single additional list of Section 2 has $t=1$.

## 7. The last twelve-label case

Here $p=12$, $t=3$, all letters are marked and the largest degree is at most six. The counts give at least three original pairs. Choose three. On their six positions we can work modulo (4) times an ordinary pairing, since those terms have already been treated by induction on the other eight labels.

**Six positions.** The product of the three pairings is a linear combination of products of two volumes in this quotient. For a direct verification fix the original matching, and form the determinant of pairings between the two triples obtained by choosing one member of each pair for the first triple and the other for the second, keeping pair order. Sum over the eight choices. The identity permutations contribute eight times the original. Each transposition gives four copies with a minus sign of each of the two alternative matchings on two pairs. Over three transpositions this contributes twelve times the original modulo (4). The two three-cycles give twice each of the eight matchings with no original edge. The sum of all fifteen matchings is zero in the quotient, by summing the relations with one edge fixed. The six matchings with just one original edge sum to minus three times the original, so the eight with no original edge sum to twice the original. The determinant sum therefore gives 24 times the original, as claimed.

**Choosing the six labels.** For each of the nine original quadratic arguments give its label the nonnegative integer $d_i-2$. These nine numbers have sum $E\le6$. Of the nine, six are now in two volumes. Let $X$ be the sum of the numbers at the other three. Use the following reductions.

* If $X\ge3$ and one of these three numbers is at least two, one of the volume triples has sum at most one since $E-X\le3$. Use (5) to put the argument with number at least two in that volume. In each term $X$ strictly decreases.
* If $X=3$ with three ones and $E=3$, the same operation works with either volume since both have sum zero.

Thus it suffices to take $X\le2$, or three ones with $E>3$.

Use (1) on the six positions of the two volumes first, by the uniform quadratic entry at $p=6$. The remaining six marked degrees are three values $2+x_i$ with $\sum x_i=X$ and three values at most one. There are $E-X$ outside letters. The three small values sum to $6-E$. When $X\le2$, use outside letters to fill the zero labels as in Section 2. There remain $3-X\ge1$ outside letters and three singletons. The polarization argument reduces this to the $p=6$ cases with at most two singletons, including the case with one outside letter, in the table. In detail, each merge reduces the number of singletons by one, keeps all marked degrees at most four and leaves at most as many outside letters as singletons.

In the remaining case the first three values are $3,3,3$. Fill all but one zero label using outside letters. This gives the listed case $(3,3,3,1,1,0)$ with one outside letter. Ordered multiplication completes the proof of (2). $\square$

## 8. A projection on two-row modules

Let $E$ be the span of the marked labels, $D$ the squarefree product of its $p$ basis vectors in $\operatorname{Sym}^p E$. Let $\beta=(\beta_1,\beta_2)$ satisfy $p\ge\beta_1\ge\beta_2\ge0$. On the weight space of $\mathbf S_\beta E$ of weight $d$, the map
$$
         f\longmapsto\operatorname{pr}_{(p,\beta)}(D\otimes f)            \tag{6}
$$
is injective for $p$ even, $p\ge8$, $\max d_i\le p-2$.

To prove this, give the outside labels a space $W$ of dimension two. Regard the extraction in (1) as first keeping only the terms whose entire first row is on $E$, then extracting $D$. Before extracting $D$, the map is equivariant on $E,W$. It maps the ternary rectangle of width $p$ into $\operatorname{Sym}^p E$ tensored with the binary rectangle on $E\oplus W$. The outside type
$$
                     \gamma=(p-\beta_2,p-\beta_1)
$$
in the binary rectangle pairs only with $\beta$ on $E$, with multiplicity one. In the ternary rectangle it pairs only with $(p,\beta)$, again with multiplicity one. These are the rectangle complement identities, obtained from the Littlewood–Richardson coefficients by dualizing into a determinant power in two and three dimensions respectively.

For fixed marked weight $d$ after extraction, Theorem 1 gives surjectivity including all the outside multidegrees together. Taking the $\gamma$ multiplicity space preserves surjectivity. The map before extracting $D$ on this space is a scalar times the Pieri inclusion by multiplicity one. If the weight space in question is nonzero the scalar cannot vanish. Taking the adjoint of extraction at $D$ now gives (6) up to a nonzero normalization. This proves the assertion, including when the weight space is zero.
