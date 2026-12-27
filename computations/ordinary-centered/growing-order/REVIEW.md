# Internal review

This is a self-check of the [draft](Proof.md) and the passage from the [fixed-order calculation](../fixed-order/Proof.md) to uniform estimates.

## Sites and equations

The residual degree is bounded by $2n$ in the site coordinates including $X,b,w$, with $n=r+p$. This is much less than $d=a-1$ here. Before imposing the constraints, the triangular argument uses one leading orbit sum for every list of moment factors. After imposing them, the ideal of the matrix equations is radical, and averaging an ideal expression is valid since every generator is invariant. This excludes additional linear dependencies between the observed monomials.

The exact test has first moments $TZ$ even at sites with some zero data. They must be simplified before counting losses. Each scalar or auxiliary letter outside a first moment can give one loss. Two such losses may come from the same moment. A vector letter can move at most once from a single moment, since repeated labels in the squarefree coefficient give zero. Unmoved factors may still be evaluated at a moving label. The expansion allows these coincidences.

## The recovery estimate

The norm distinguishes the two pure vector letters from the unbalanced donor in the second observation. The recovered polynomial in the donor variables uses the derivative of the diagonal restriction of a bivariate polynomial. Differentiating only its second argument would give a different inverse. The observation with power one of the common shift needs its additional weight because it returns two first moments from a single pure quadratic moment.

In the third observation all the first moments of a contributing input must have been differentiated. After those differentiations, a term starting with one or two first moments and $q$ moves has receiver imbalance $1+q$. The $q$ negative imbalances must all be identified with the receiver. This produces the factorial in (7). The estimate sums the other exclusions with weight $1/L$ per identification. In the resulting bound the coefficient of the second observation is at most $12+96/6=28$.

## The error estimate

After $e$ losses, a separate marked scalar label adds one initial moment and one label that must be distinct. These two effects cancel in the exponent in (9). The strengthened imbalance estimate for the first observation is needed to pay for its extra factor $L$. In the case of a receiver originally empty but joined to another label, (9) counts it among the initial factors. Only a receiver still empty after all identifications gets the factor $d$. At one loss this latter contribution is exactly $(d/a)$ times (5).

The code uses an unsigned site count together with signed identifications. Its isolated coefficient checks use both three and five for the order. It checks all columns in the indicated multilinear spaces and reconstructs three parts of a signed combination at $t=0$. It separately tests the remaining part after removing the other two. Only the estimates establish the asserted norm bounds uniformly. The dependence on the known ordinary comparison is for scope alone and plays no role in proving injectivity on the observed orders.
