# A larger tail bound determined by the leading rows

Use the setting of [the main theorem](Theorem.md). This refinement allows the size threshold to respond to the rows between the second and the $r$th, including when the second row is very close to $a$.

## 1. Statement

For fixed $r\ge2$ write $m=\lambda_2$, $p_r=\sum_{i>r}\lambda_i$. When $m>a$, form the partition $\theta$ by removing a horizontal strip of size $a+1$ as far up as possible from $(\lambda_2,\ldots,\lambda_r)$, ignoring the later rows. Explicitly, put $D=m-a-1$ and
\[
 \theta_i=\max(\lambda_{i+1},\min(\lambda_i,D))\quad (2\le i\le r),
                    \qquad\text{using zero for }\lambda_{r+1}
                    \text{ in this formula}.
\]
Take $L$ to be the positive root and $U$ the cutoff
\[
          L=\prod_{i=2}^r\max(1,\theta_i/L),
                        \qquad U=\min(a,\max(\sqrt m,L)).
\]
The root is unique by monotonicity. If the positive parts of $\theta$ are ordered, one may compute it by taking the maximum of one and $(\theta_2\cdots\theta_{j+1})^{1/(j+1)}$ over $1\le j\le r-1$. Indeed at a trial value $x\ge1$ the product of the maxima is the largest prefix product divided by the corresponding power of $x$, including the empty prefix.

**Refinement for review.** There are $\delta_r>0$ and $a'_r$ such that for all $a'_r\le a\le b$ with $m>a$,
\[
                    p_r\le\delta_r U\quad\Longrightarrow\quad S\le T .
\]
For $m\le a$ the comparison holds with no tail condition by the degree argument. The constants remain non-effective.

## 2. Proof

Repeat the contradiction argument of Theorem with $p_r=o(U)$. We still have $p_r=o(a)$. All cases using the large-gap argument in [Blocks](Blocks.md) or two positive area fractions are unchanged. The binary case $r=2$ is also unchanged since $L\le\sqrt m$. For clarity the remaining deductions are as follows.

* If $m/a\to1$ with $\lambda_3=o(a)$, the sum below row two is still $o(a)$. The short-row result applies.
* If $m/a\to1$ and $\lambda_3\gtrsim a$, then $L\gtrsim\sqrt a$ since $\theta_2=\lambda_3$ eventually. Also $L=o(a)$ by the fixed number of parts, each $O(a)$. Thus $p_r=o(L)$. In [Edge](Edge.md) the root $N$ uses $\rho(0)$ with the actual next part in place of the final zero of the present definition. Only the last part of the list can change, from $\theta_r$ to $\max(\theta_r,\lambda_{r+1})$. As $\lambda_{r+1}\le p_r=o(L)$ the defining product at $L$ is unchanged, so $N=L$. In Edge the size hypothesis on the tail is used to give $p_r=o(N)$ when forming the suffix, the rank bound $\ell(\omega)=o(N)$, and $|\omega|=O(a)$. All three continue to hold. The remaining proof of Edge uses only these consequences.
* If $\liminf m/a>1$ and $m=o(a^2)$, let $N$ be the root formed with the original leading list in Section 4 of Theorem. Then $N\ge\sqrt m$ and $N\ge L$ by coordinatewise monotonicity. Consequently $p_r=o(\min(a,N))$. At $N/a\to\infty$ this suffices for the large product proof. At $N=O(a)$ the suffix after taking all parts with positive limiting ratios to $N$ has size $o(N)$. If only the second row remains then $N=\sqrt m$ and the binary estimate applies. With more rows the [dominant-first-row proof](../singleton-count/Theorem.md) applies on the same scales as before.

These are all the cases.

## 3. Uniform examples

If $\lambda_2=\lambda_3=\lfloor a^{3/2}\rfloor$ and $r=3$, then the remaining two parts give $L\sim a$. The theorem allows $p_3$ up to a positive constant times $a$ for every gap. Thus the two tied secondary rows can be followed by a linear number of ones.

More generally, fix $\eta>0$. If
\[
                  \prod_{i=2}^r\max(1,\lambda_i/a)\ge\eta a
\]
then $U\gtrsim_{r,\eta} a$ for all sufficiently large $a$ whenever $m>a$. Indeed $m/a\to\infty$ uniformly since $(m/a)^{r-1}\ge\eta a$. Every cut part lies between $(1-(a+1)/m)\lambda_i$ and $\lambda_i$ by the cut formula. Hence the product for $\theta$ evaluated at $a$ is at least $\eta a/2$ eventually, giving $L\ge\min(1,\eta/2)a$. Thus a sufficiently small linear tail is permitted even without two positive area fractions.

At the opposite edge, let $\lambda_2=\cdots=\lambda_r=a+1$ with fixed $r\ge3$. Here the cut leaves $r-2$ parts equal to $a+1$ and a zero. The permitted tail scale has order $a^{(r-2)/(r-1)}$.

