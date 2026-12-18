# A fixed gap and a bounded number of exceptions to an equal row length

Research draft for independent review, 15 December 2026. Characteristic zero.

## 1. Combined statement

Fix integers $q\ge1$ and $k\ge0$. Let $b=a+q$ and $\lambda\vdash ab$ have at most $a$ rows, padded with zeros. Put
\[
                     S=[s_\lambda]h_a[h_b],\qquad
                     T=[s_\lambda]h_b[h_a].
\]
**Theorem for review.** For all sufficiently large $a$ depending on $q,k$, if at least $a-k$ of the padded rows have the same length $0\le c\le b$, then $S\le T$. There is no restriction on the other row lengths beyond the partition condition and area, and there is no explicit estimate of the onset.

The scope includes arbitrarily placed positive and negative changes from $c$ with total sizes unbounded. For instance the exceptional rows can differ from the common length by a mixture of constants, $\lfloor\log\log a\rfloor$, $\lfloor a^{1/3}\rfloor$, quantities of order $a$ and larger quantities. One must still have a legal partition. The assertion is asymptotic for **fixed** gap and exception count. This does not resolve the ordinary Foulkes conjecture.

## 2. Earlier cases and the remaining regime

The combined statement depends on earlier local drafts. To see the reduction, take a sequence of failures and pass to subsequences throughout.

* At even common length, use [the even comparison](../critical-count/Comparison.md). Its case $c=0$ uses [Peng, Theorem 1.1](https://hexagonmath.org/pdf/2612.01518v1#page=1).
* If $c/a$ has positive limit, use [the linear base result](../unequal-rows/README.md). If $\lambda_2/a^2$ has positive limit, use [the two large rows result](../two-fractions/Theorem.md).
* Thus it remains to consider $c$ odd with $c=o(a)$ and $\lambda_2=o(a^2)$. Put $B=\prod_{i\ge2}(1+(\lambda_i-c)_+/a)$. If $B/a\to\infty$, use [the large product estimate](../small-base-rate/Comparison.md). If $B/a\to0$, the source vanishes as follows. In the [mixed calculation](../mixed-center/Mixed.md) with the leading letter specialized to one, any occurrence needs $a$ distinct monomials with exponent sums at most the positive differences below the leading row and the reversed deficits, respectively. This is the same unsigned weight test as in [Cap](../odd-cap/Cap.md), now before removing any site. Deficit degrees total $o(a)$. By the sum bounds at least half the sites must then be pure positive monomials in the box with each coordinate at most $4(k+1)$ times one plus its corresponding mean. This box has size $O_k(B)=o(a)$.

The new argument below is for
\[
              c\text{ odd},\qquad c=o(a),\qquad\lambda_2=o(a^2),
                         \qquad B\asymp a .                         \tag{1}
\]
Its main estimate uses the [finite cap test](../odd-cap/Cap.md) and extends [the boundary estimate](../exterior-boundary/Theorem.md) to growing small positive and deficit coordinates. It does not use the even comparison, the large product estimate or the two large rows result within (1).

## 3. Splitting the labels

Choose the positive differences strictly below the leading row and the reversed positive deficits on the $a$ padded rows. The target has $q$ additional deficits equal to $c$. Take the lengths constant on a subsequence. Split the target lists in decreasing order as follows.

* The main positive list $\mu$ of length $d$ has $\liminf\mu_i/a>0$. Set $R_i=\max(1,\mu_i/a)$, $R=R_1$. Thus $\prod_i R_i\asymp a$ and $R=o(a)$, so at least two scales tend to infinity after subsequence selection.
* Keep all the other **unbounded** entries of the two lists as small active coordinates, taking them to infinity individually. Write $p_j$ for these entries, of either sign in the degree constraint. Thus each $p_j\to\infty$, $p_j=o(a)$. Include the $q$ new deficits here if $c\to\infty$. Use the term active for all the main and small active coordinates together.
* Let $\sigma,\eta$ be the bounded positive and deficit tails respectively, taken constant. The source removes the $q$ new deficits. If $c$ is fixed, they are in $\eta$ and we write $\beta$ for the remaining deficit partition. If $c$ grows, the bounded tails are unchanged.

Choose $c$ constant or tending to infinity. Write
\[
                 f=a-c,\qquad m=|\sigma|+|\eta|,\qquad n=b-m .
\]
Use variables $X$ for the $d$ main coordinates and $Z$ for the small active ones. The mode set on the active variables is
\[
 \mathcal U_F=\{(u,l)\in\mathbb N^d\times\mathbb N^e:
                 |u|+\epsilon\cdot l\le F\},
\]
where $e$ is the number of small active entries and $\epsilon_j$ is $1$ for positive and $-1$ for deficit coordinates. Zero is included. Let
\[
            P_F(z,X,Z)=\prod_{(u,l)\in\mathcal U_F}(1+zX^uZ^l).
\]
Even when there are infinitely many modes, the product converges absolutely on compact sets with spatial moduli strictly below one.

Apply [the finite test](../odd-cap/Cap.md) to the full two lists. Infeasibility proves $S\le T$. Otherwise it is necessary that for every positive price system $(w,v)$ on the active coordinates
\[
 w\cdot\mu+v\cdot p-\Omega_{n-1}(w,v)
                    \ \ge\ (f+1)\min_{i\le d} w_i .               \tag{2}
\]
Here $\Omega_h$ sums the cheapest $h$ distinct vectors in the **whole** active orthant, without a cap. Indeed the first main row exceeds the first nonmain positive difference by more than $f+1$ eventually. The greedy strip thus uses only main coordinates. At most $m$ of the remaining $b-1$ sites use a bounded letter. The rest give distinct active vectors at total cost at most the prescribed cost minus the strip cost. The counts of the growing small entries have not been subtracted from the site number.

## 4. Conditional estimate used to finish the proof

Under (1), (2) we obtain a tilt $(\tau,w,v)$ for $P_f$ at $(n,\mu,p)$, with $L=\max(1,|\tau|,\max_i R_i w_i)$ and $G=\prod_i(1-e^{-w_i})^{-1}$. We claim
\[
                           T>0,\qquad S/T\longrightarrow0           \tag{3}
\]
eventually and in the indicated limit, respectively. For $c$ constant and either $L\le\log^2 a$ or $c=1$, there is also the ratio
\[
        \frac TS\sim e^{(c-1)q\tau}G^{cq}\frac{D_\eta}{D_\beta},
              \qquad D_\xi=\frac{f^\xi}{|\xi|!},                  \tag{4}
\]
where $f^\xi$ counts standard tableaux and $D_\varnothing=1$. For $G$ one may equivalently use the averaged prices in [Extraction](Extraction.md).

The estimate is proved in four steps.

1. [Prices](Prices.md) uses (2) to show $L=O(\sqrt R)$ independently of the growth rates of the small entries. Their prices tend to infinity but can be on either side of $\tau$.
2. [Moments](Moments.md) gives a separate variance scale for each small coordinate. The proof uses the estimate for a strip of fixed price width on the main coordinates both above and below. Modes with two or more small letters are included.
3. [Inversion](Inversion.md) proves a joint local estimate and controls averaging of close prices. In particular the integration tails need no lower power bound on the small scales.
4. [Extraction](Extraction.md) takes the two Weyl differences, handles the bounded tails, and proves (3) and (4).

This excludes every remaining sequence of failures and proves the combined statement subject to the cited results. For $c>b$, [the reversed argument](../unequal-rows/Reverse.md) covers $|\alpha|\gtrsim a$, with $\alpha$ the positive differences from $c$. The case of even $c>b$ with $|\alpha|=o(a)$ lies outside the combined statement.
