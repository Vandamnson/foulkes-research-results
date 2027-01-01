# A sharper count at small supports

Use [the previous scalar argument](../growing-row-sum/Scalar.md) in characteristic zero. Suppose
$$
       D\ge2,\qquad q\ge2D,\qquad K\ge10D,\qquad
                    N=K+q-D,\qquad E=K-D.
$$

**Lemma.** At each support $1\le e<E$ the comparison
$$
       \langle C_e,A_e(N+1)\rangle_{N+1}
         +\langle L,A_e(N)\rangle_N
       \le \langle R,A_e(N)\rangle_N                                \tag{1}
$$
holds for the scalar modules of [the budget calculation](Budget.md).

The earlier proof assumed $K\ge90D$ to obtain an ample supply of partitions at one fixed residual degree. We allow the residual degree to vary and use the joint size of the two partitions that remain after removing a large entry.

## 1. The possible losses

Recall the argument at support $e$. Only Specht tails $\kappa$ of size $c\le e$ matter. For a nonzero cost in $C_e$ we have $c+e\le K$, so its transverse multiplicity is stable between $N$ and $N+1$ since $e+q\le N$. The cost $L$ requires $c\le D-1$. For $c>D$ use [the original tableau comparison](../simultaneous-powers/Charge.md#3-the-scalar-inequality) directly, since $e\ge3$. We focus on $c\le D$.

Fix a standard tableau of $\kappa$ having minimum positive cost $v$ and minimum maximum $h$ as in [the previous scalar argument](../growing-row-sum/Scalar.md#1-scalar-counts). Here $h\le c$, $c\le v\le c(c+1)/2$, and $v=h=0$ for the empty tableau. In the required degrees the first row contains at least $N-K\ge D$ zeros, so the positive lower tableau and positive entries of the first row are independent. Centering removes the ones from the first row.

Write $X=K-v$. The triples counted in $C_e$ have
$$
       m+|\lambda|+|\gamma|=X,\qquad
       \max(\lambda_1,h+\gamma_1)\ge m+e+1,                         \tag{2}
$$
where $\lambda$ has parts at least two, $\ell(\gamma)\le c$, $m\ge0$, empty first parts are zero, and the inequality is omitted when $m+e\le2$. The available count in $R$ uses all triples with total $X-1$ and no inequality.

For $c>0$ the baseline exclusions $\lambda_1\le m+c$ and $\gamma_1\le m$ would reduce the count at $X$ to exactly the count at $X-1$, by [the Gaussian identity](../simultaneous-powers/Charge.md#the-unrestricted-top-partition). At most one such exclusion is lost to the omissions in (2). Indeed for $e=1$ we have $c=1$, $m=0$ is impossible since $X>0$, and at $m=1$ the all-twos partition and the possible one in $\gamma$ are determined by parity. For $e=2$ only $m=0$ can intervene, with $\gamma$ empty and an all-twos partition. These exceptions require $v\le3$. When $c=0$ restore $m$ ones to count ordinary partitions. The baseline exclusions are obtained from the partitions of $K$ without ones by removing the largest part and making it the value of $m$. They have $\lambda_1\le m$ and $m\ge2$.

To count $L$ for this tableau, replace $m$ by $b\ge0$ and the right side of the inequality in (2) by $K+2-D+b$, allowing no omissions. Remove the largest part of the partition witnessing the inequality, choosing the first if both witness it. Let the remaining pair be $(\alpha,\beta)$ of total size $y$. Then
$$
            y\le D-2-2b-v+h\le D-2-2b .
$$
In particular a contribution is impossible if $v>2D$. For a fixed pair, the side and $b$ determine the removed part. There are at most $2(1+\lfloor(D-2-y)/2\rfloor)\le D-y$ choices. Here $\alpha$ has parts at least two, $\beta$ is arbitrary. For $D=2$ this bound can be reduced to one. Indeed $b=y=0$ and $v=h$ are necessary. A large first-row entry requires $v=0$, hence the empty tableau with no second partition. A large entry in the second partition requires $c>0$.

Let $B_D$ be one plus the sum of $D-y$ over all ordered pairs of this kind of size $y\le D-2$. For $D=2$ use $B_2=2$ by the refinement just given. For each standard tableau the potential deficit including $L$ is at most $B_D$, and is zero for $v>2D$.

## 2. Extra exclusions

Suppose $v\le2D$ and $h<e$. We construct at least $3B_D$ exclusions in addition to the baseline. For each pair $(\alpha,\beta)$ above of total size $y$ make a partition $\eta$ by using the parts
$$
                      2a+1\quad(a\in\alpha),\qquad
                      2b+2\quad(b\in\beta).
$$
All parts are at least four, the largest is at most $2y+2$, and $|\eta|\le4y$. Put $m_0=2y+2$ if $y>0$ and $m_0=3$ otherwise. Take all nonnegative solutions of
$$
            2j+2s+3t=T,\qquad T=X-2m_0-1-|\eta| .
$$
Set $m=m_0+j$ and let $\xi$ consist of $\eta$ together with $s$ twos and $t$ threes, so $\xi_1\le m$. If $c>0$ take $\lambda=\xi$ and $\gamma=(m+1)$. If $c=0$ take $\lambda$ consisting of $\xi$ and a new largest part $m+1$, and $\gamma$ empty. In either case the total is $X$. These triples fail the inequality in (2) by $h<e$, and lie outside the baseline by the part $m+1$. There is no omission since $m\ge3$.

To recover the data, remove the part $m+1$ and read off the twos and threes. The parity of each remaining part recovers its original side and value. Knowing $y$ then recovers $j$. Thus all these choices are distinct.

For $T\ge9$ the number of solutions is at least $T-4$. When $T$ is odd use $t=1,3$, giving $(T-3)/2+1$ and $(T-9)/2+1$ choices. For even $T$ use $t=0,2$, giving $T-1$ in total. If $y>0$ then $T\ge8(D-y)-5$ by $X\ge8D$. This yields at least $8(D-y)-9\ge3(D-y)$ choices since $D-y\ge2$. If $y=0$ and $D\ge3$ then $T\ge8D-7$, yielding at least $8D-11\ge3D+3$ choices. At $D=2$ only $y=0$ occurs. Now $v\le c(c+1)/2\le3$, so $T\ge20-3-7=10$ gives at least $6=3B_2$ choices. Summing proves the claim.

## 3. Pairing the deficits

There is now a surplus of at least $2B_D$ per standard tableau with $v\le2D$ and $h<e$. The only possible deficits have $h=e$, hence $c=e$ and $\kappa=(1^e)$ with $e(e+1)/2=v\le2D$. In this case every tableau of size at most $e$ has minimum cost at most $2D$.

The [sign argument](../growing-row-sum/Scalar.md#3-the-column-tail-at-support-e) therefore applies without changing the multiplicity estimate. In the full-support part of $S_\nu\mathbb C^e$ the sign multiplicity is at most twice the dimension of the other isotypic components, except for powers of the determinant. Thus the other tableaux at size $e$ cover the possible deficit. In the determinant case with a sign copy, the tail $(1^{e-1})$ survives at the same support and supplies the needed surplus, including when $e=1$. No other supports are used. This proves (1). $\square$
