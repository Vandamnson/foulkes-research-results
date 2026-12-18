# The remaining adjacent comparison as a difference of two characters

18 December 2026. Companion note to [One free site](One-site.md), pending independent review. This gives a test for wider shapes and an exact description of a remaining problem.

## Statement

Let $b=n=a+1$, $p=n-1$, $L=2n+s$ and $0\le s\le n-6$. Write $\lambda=(np-L,\mu)$ with $|\mu|=L$ and assume $\ell(\mu)\le n-2$. Higher shapes have zero source. The first row on the diagonal is legal since $2L\le p^2$. Use the centered characters $I_j$, free algebra characters $P_d$ and site restriction kernels from Sections 2 and 3 of the paper.

Set $\Delta_j(d)=I_j(d)-I_{j-1}(d)$ and put

$$
 Z_{p,e}=\Delta_p(p+e)-h_pP_e,\qquad 0\le e\le s .
$$

These are genuine characters on the chosen alphabet. Indeed $e\le p-5$, so $P_e=I_{p-1}(e)$. Polarize a degree $p$ form on $p$ centered sites and multiply by the evaluation of a degree $e$ power-sum polynomial. This map into the restriction kernel is injective. For a direct verification, take the derivative as in (5). The first transfer is injective since the total residual degree $e$ is below $p$. On the independent positions the total degree is $e+1\le p-4$. Failure of the next transfer requires at least $p-1$ letters there. Failure at step $i\ge2$ requires at least $2p-4$. This proves the claim, including in the longest allowed alphabet. The formula (8) alone at $p$ sites would not cover that last length.

Define $X_{n,s}$ to be the quotient of the restriction kernel in degree $L$ on $n$ sites by the direct sum of the two images in Section 8.3. For the first map use any equivariant section and a complement to the derivative kernel. On $n-2$ letters its character is

$$
 X_{n,s}=\Delta_n(L)-h_n I_{n-1}(n+s)
       +\sum_{j=0}^{s}s_{(n+j,n)}P_{s-j}-h_2[h_n]P_s .
$$

This follows from (8) and (10). Each residual degree $s-j$ is small enough to use the free algebra on the $n-2$ sites. Both $X$ and $Z$ denote characters of actual quotient spaces, regardless of the choice of complements.

**Reduction.** The target multiplicity minus the source multiplicity is exactly

$$
 [s_\mu]\left(X_{n,s}-\sum_{j=0}^s h_{n+1+j} Z_{p,s-j}\right). \tag{A}
$$

In particular the comparison follows whenever no horizontal strip of length $n+1+j$ in $\mu$ leaves a constituent of $Z_{p,s-j}$, for every $j$ from zero to $s$.

## Keeping every high degree

Now allow arbitrary $\mu_1$. The loss from $\Delta_n(L)$ in the outer increment is

$$
 \sum_{q=n}^{n+s+1} h_q\Delta_{n-1}(L-q).
$$

Only one of the $n$ positive sites can have degree at least $n$, since otherwise their degree is at least $3n-2>L$. For the inner increment, mark a site of degree $n$ and allow the others to be uncapped. The marked count is $h_n I_{n-2}(n+s)$. As in (11), two degree-$n$ sites require subtracting $e_2[h_n]P_s$. A site of degree $n+j$, $j\ge1$, beside the marked site must be removed completely. Thus the inner cost is

$$
 h_n I_{n-2}(n+s)-e_2[h_n]P_s
            -\sum_{j=1}^s h_n h_{n+j}P_{s-j}.
$$

There is no triple of high sites. In each double term the remaining degree is at most $s$ on $n-3$ sites, so its centered character equals the free character. These expressions give the relevant multiplicities by extracting $[s_\mu]$.

The $q=n$ loss and the marked count combine into $h_n I_{n-1}(n+s)$. Substitute $X_{n,s}$ for the two-image calculation. Since $h_2[h_n]+e_2[h_n]=h_n^2$, the remaining positive terms are

$$
 \sum_{j=0}^s (h_n h_{n+j}-s_{(n+j,n)})P_{s-j}
       =\sum_{j=0}^s h_{n+1+j} h_{n-1}P_{s-j}
$$

by the two-row Jacobi–Trudi identity. Pairing these with the losses for $q>n$ proves (A).

## What is left

At $e=0$ the only profile consists entirely of singletons, so $Z_{p,0}=0$. At $e=1$ one has

$$
 Z_{p,1}=h_{p-1}h_2-h_p h_1=s_{(p-1,2)}.
$$

Thus (A) suffices without a residual inequality at $s=0$. At $s=1$ a single horizontal-strip test remains. The [earlier paper](../critical-kernel/Next.md) treats both degrees by different methods. At arbitrary $s$ the condition $\mu_1\le n$ also kills every subtracted term, recovering the adjacent case of (9).

The [check](residual.py) computed $X$ and the strip costs independently of the ordinary multiplicities on 255 shapes of width greater than $n$. The tested values had $6\le n\le9$, $0\le s\le n-6$ and at most three rows in $\mu$. The [record](residual.txt) has 127 instances of zero cost and 128 of positive cost. The option `--details` prints each instance. A positive cost requires a corresponding multiplicity in the quotient $X$. For general $s$ we have no proof here that $X$ covers every required copy.
