# Internal review of the two-twos comparison

28 December 2026. This is a self-review. Independent mathematical review is pending.

## Reduction

The theorem uses the earlier two-column decomposition in both directions at $a,b\ge m+2$. The occupied sum consists of exactly one site count $m+2$. In the one-two term with index $m-1$ it is empty. The correction has the same explicit string $[m-1]$ in both tails. Their sizes differ by two, so the common binary weight uses $(A+1,B+1)$ in the shorter tail. The leading weight in (3) is two below the leading weight of the shorter-tail difference. The scripts check both this shift and the leading coefficient.

## Signs

The common factor $T$ can have poles, so its sign is never used. The ratios in Section 3 serve only to check the identities. In (4) the last term at odd $m$ may need both of its representation factors before dividing by $[2]$. The character test divides that complete term. The sign of $P$ follows from the even inner gap $Y-(X-1)=d+1$.

At $X=2$ the third term of (4) vanishes. At $m=2$ the fourth vanishes, and so does the second term in (5). The special product (6) accounts for $d=3,m=2$. At larger even $m$ and $d=3$ the two nonconstant Gaussian factors in $V$ are both essential in the proof. At $d=5$ the expansion of the first multiplier in (4) has precisely the three terms $U_6+U_2-U_0$.

## Differentiation

The degree bound in (9) is strict. Each differentiation lowers the polynomial degree by one and raises the highest weight by $n$. The last derivative uses $q-(i-1)>j+(i-1)n$. The action $D_s$ in the next argument is the derivation extending a power of the matrix of $E$ on the generators. Raising the derivation itself to that power would kill every invariant and would invalidate the argument.

In Proposition 5 the target pair is distinct for every source pair at fixed $j$. The shifted first weight uses $r=Y-t-1$ and the second uses $Y$. Their difference grows from $u-t$ to $u+t+2$. This accounts exactly for the required boundary in Clebsch–Gordan. The check covers derivative orders through 13. No upper bound on that order occurs in the argument.

## Checks and limits

[The symbolic calculation](identities.txt) verifies six identities. [The character calculation](ordinary.txt) includes 224 odd-gap decompositions and 876 summands, 288 independent character comparisons covering 15,728 legal top pairs, and a separate 749 full Weyl comparisons. [The weight calculation](weights.txt) checks 10,920 pairs for the derivative argument. All are exact. The larger finite checks do not replace a general proof. The stronger comparison (1) is asserted only in its stated range, and the argument does not extend as written to arbitrary numbers of twos.
