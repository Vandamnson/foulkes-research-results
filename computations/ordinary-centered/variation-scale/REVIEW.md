# Internal review

This is a model-assisted draft. Two further model instances reviewed the estimates and construction against the earlier arguments. All mathematical claims, including the previous inputs, remain subject to independent review. Formal verification is pending.

## Range

The sequence reduction uses the finite middle-interval test only for the preliminary estimate $a-z\le200k$ under $P=o(k)$. On this sequence its own quantity $L_{\rm mid}$ is $(1+o(1))k$. The two appearances of the absolute row estimates in (1a) are consequences after (1) and are unnecessary for its proof. The polynomial-gap corollary supplies both $k=o(a)$ and a subpower bound on the number of short rows. The gap is also subpower, as used in (3).

## Projections

* A bound depending on the number of clock stages would be too costly for slow growth. In the smaller range, the geometric sum starts at $f_1\sqrt K$ bounded below by a fixed positive multiple of $T$. Only the late batches enter the rounded allocation of many positions.
* In the larger range the sampling proof uses independent indicators before rescheduling. Their off-diagonal covariances vanish. The empirical list is chosen to preserve the entire clock event, together with first and second moments. The slot argument uses the unconditional moments and the probability of the event. It never conditions the moment bounds on the event.
* Sorting early batches by probability to number their positions leaves the projection chain in chronological order. The factor $1.01$ on colors pays for using a different color in the same group. The new early assignment counts all possible residues including absent indices. The old terminal labels keep their disjoint positions.
* The logarithmic cost of recording exceptional indices is estimated by distinct sorted codes of bounded sum. The terminal gain retains a positive coefficient even if $a/T$ grows slowly. The marker factors in (3) are smaller by a vanishing ratio.

## Cap and recovery

The enlarged caps apply only to sites outside $I$. The excess above $1000k$ is bounded by $a(M+g)$ by majorization, even when a small set of weights has very large entries. The product variance is bounded by $a\sum_i m_i/4$, using both the degree sum and the trivial individual bound $a$. The remaining slack in the binary construction is at least $(2-1.76-0.025-o(1))K$. Both anchor filters have enough possible donors since $q=o(aT)$. Recovery uses the low cap $2T$ only on $I\setminus J$, where it is unchanged.

## Finite checks

The decoder checks 206,640 late and 43,214 early names in finite assignments. The sample includes a position used by 513 different names, distinguished by their colors. The rare-batch tests use only the selected entries of large color groups. These are checks of the deterministic assignment, with a separate calculation of the weighted tail of the geometric probabilities. They do not simulate the catalogue proof.

The cap tests use 79,238 redistributions and 36 compressed large-shape examples. The string test uses a direct calculation of principal specialization via interlacing on 519 individual Schur characters and 401 products having different caps. Neither these examples nor the preceding projection reviews establish the unrestricted conjecture.
