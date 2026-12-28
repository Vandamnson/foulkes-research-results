# Internal review of the comparison through third part two

This is a local audit, with independent mathematical review and formal verification pending. The precise theorem and its dependencies are in [Proof.md](Proof.md).

## Reductions

- The gap-one and even-gap results handle all areas. The large-area result covers $p\ge a-2$. When $p\le a-3$ and there are at least three twos, one has $u=a-p+1\ge4$ and $t=p-2\ge4$. No case is omitted between the two area ranges.
- The term $B=G(H,v-1)G(u,t)$ is the first term of a difference for $C_{p-1}$, with correction $G(W_0,u-1)G(v,t)$. The sign of the correction is positive in (1). This check matters because replacing $C_{p-1}$ by its opposite would lose the implication.
- The proof only needs $[r]P$ to be genuine at $r\ge2$. In (4) the two lengths are either $t/2,t/2$, $t,0$, $(t+1)/2,(t-1)/2$ or $2,t-2$. No singleton is needed at the minimum $t$ for either parity.
- The odd case of (5) retains only the indicated monomials before branching. In particular the unused translates outside that selection have the original shifts. Bounding all translates after branching could exceed the required threshold.

## Estimates

- The principal integral uses the common scale $D$. The factor $[N]$ cancels the remaining sinc denominator in the positive kernel. The upper bound for the subtracted product uses $D_B\ge D-1$ and the ratio $vA/(HNd)\le1/3$. The parity condition in Fourier inversion uses the difference $2t$ between the two top weights.
- The outer integral for $B$ always has a factor with smaller Gaussian index at least six. For indices six through eight the small dimension ratio uses $H=N-v+1\ge262$. For the positive term, $m_0\le8$ forces $t\le8$, since $A\ge11$. When $u\ge9$ the two adjacent differences both meet the hypothesis $i\ge8$.
- The mixed estimate retains the extra singleton from the normalized $[N]$. Its smallest possible total number of singleton factors is one. The sums over long cycles use the two different widths $N,L$ and the lower bound $L$ on both. [bounds.py](bounds.py) verifies the rational inequalities without numerical integration.

## Computations

The finite proof works in unsigned modular arithmetic with enough bits to recover both nonnegative sides of every comparison. The reciprocal recurrence only reads coefficients already written in the current step. The comparison includes $j=0$ or $1$ on its supported parity and all $j<N$. The translate proof starts at $N$. The [finite tally](finite.txt) agrees with an independent count of the support. The [separate checks](verify.txt) compare selected digests, include cases with every shift choice, and check both plethysms by transverse extraction at $(a,b,\nu)=(9,12,(2,2,2))$.

The argument depends on the earlier two-column splitting, occupied-site signs and binary integral estimates. The conclusion is limited to ordinary Foulkes multiplicities with third part at most two.
