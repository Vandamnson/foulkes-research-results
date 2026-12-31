# Two estimates near the column $a+2$

This appendix to the [mixed comparison](Proof.md) uses the [moving-column argument](../past-column-two/Proof.md) (MC) and [Random flags and the ordinary Foulkes comparison](../centered-flags/main.tex) (RF). We record the estimates separately since they involve no mixed contraction groups.

## 1. A two-sided bound at the cap

Take $b=a+g$ with $g=1,2$ and $\ell(\lambda)\le a$. Put $\mu=(\lambda_2,\lambda_3,\ldots)$, $R=b-1$, $G=(\lambda_1-a)/R$, $M=\lambda_2$ and
$$
       B_0=\sum_{i\ge2}(\lambda_i-a)_+,\qquad L=\log(2a).
$$
Assume $a\le M\le2a$, $B_0\le3R$ and at least $.9a$ parts of $\mu$ are at least $a$. For all sufficiently large $a$, a failure of the ordinary comparison implies
$$
                     G<2000L .                                   \tag{1}
$$

For an exponent $X$ of one specified letter in $s_\mu(1^R)$, sampled with monomial multiplicity, bound $\Pr(X>a)$. The flag integral of RF §4 gives the expectation of $e^{tX}$ as the expectation of the product over columns $j$ of
$$
        1+(e^t-1)\sum_{i\le\mu'_j} P_i ,
$$
where $P$ consists of the squared moduli of the coordinates of a uniform complex unit vector. Multiply the first $a$ factors each by $e^{-t}$. They become $1-(1-e^{-t})\sum_{i>\mu'_j}P_i$. Thus we estimate the moment of $X-a$ using both sides of the cutoff at once. Pad $\mu$ to $R$ terms, write $B=B_0/R$ and put
$$
           u_i=\frac{(e^t-1)(\mu_i-a)_+
                         -(1-e^{-t})(a-\mu_i)_+}{R}.
$$
Using $1+x\le e^x$ gives, whenever $u_i<1$,
$$
         \mathbb E e^{t(X-a)}
          \le\mathbb E e^{R\sum_i u_iP_i}
          \le\prod_i (1-u_i)^{-1}.                                \tag{2}
$$
In the second step use independent mean-one exponentials for $P_i$ before normalization. Their sum is independent of the normalized vector, as follows by changing variables to proportions and total. Its mean is $R$, so conditional Jensen gives the inequality for either sign of the exponent.

Take $t=1/100$. We have $t-t^2\le1-e^{-t}\le t\le e^t-1\le t+t^2$. The total scaled deficits equal $G+B$ since $aR-|\mu|=\lambda_1-a$. In particular $|u_i|\le2t$,
$$
   \sum_i u_i\le-(t-t^2)G+2t^2B,\qquad
   \sum_i u_i^2\le4t^2(G+2B).
$$
The logarithm of the last product in (2) is at most $\sum_i(u_i+u_i^2)\le-.009G+.003$ since $B\le3$. If $G\ge2000L$, this gives $\Pr(X>a)\le b^{-8}$.

For each of the first $a$ columns, $\mu'_j\ge .9a\ge R/2$. Their contribution to the sum of the largest $R$ values of $\min(\mu'_j,R-\mu'_j)$ is at least $R(G+B)$ in the sense that this sum dominates the total over those $a$ columns. It is thus at least $1000R\log b$. The capped multiplicity bound in RF §8 and the rank comparison in RF §9 now give $T>b^{100g}S$, including when the analogous column sum is small at the source rank. This proves (1). We use the cited trace estimates without changing their constants.

## 2. A smaller threshold for the independent profiles

Assume $g=1,2$ and
$$
       3\le s=M-a\le \sqrt a/L^3,\qquad
       B_2=\sum_{i\ge2}(\lambda_i-a-2)_+\le a/2,\qquad
       \lambda_1=O(a L).
$$
Use the independent source profiles $\alpha$ in MC §3 on $a-1$ positions, their multiplicities $M_\alpha$, and the number $k(\alpha)$ of positions strictly above $s-g$. Put
$$
   D=\sqrt a\,L^{5/2},\qquad V=\lfloor D/1000\rfloor,\qquad
   c=\lceil\sqrt a\,L\rceil,\qquad R_0=\lceil L^{5/4}\rceil.
$$
Call a profile large if $k(\alpha)\ge D$ or $\max\alpha\ge D$. With any fixed constant in the bound on $\lambda_1$, uniformly as $a$ grows,
$$
                   \sum_{\alpha\ {\rm large}} M_\alpha\le o(1)T.   \tag{3}
$$

Here are the full changes to MC §§4–7. The insertion of §4 at $t=2$ is unchanged. We have $b-1$ positions after it, of which at most three are retained below $s$, with deficit at most two each. The at most two additional determinant factors have size at least $s+1$. The other positions are grouped with their site symmetry. Some position has size at least $D$, by the first determinant or the largest old degree. The sum $W$ of all positive excesses above $s$ satisfies
$$
                    W\le\lambda_1-M+s+6=O(aL).
$$
Separate all positions of size at least $10V$. Denote their sizes by $v_1\ge\cdots\ge v_H$ and put $P=H R_0$. Then
$$
 H=O(\sqrt a/L^{3/2}),\qquad P=O(\sqrt a/L^{1/4}),\qquad
                       R_0 c=o(V),\qquad s=o(V).
$$
Reserve the largest two positions or, at $H=1$, the sole such position and one from the small grouped degrees below. For $i=3,\ldots,H$ put
$$
         r_i=\left\lceil (v_i-4V)/(2V)\right\rceil,\qquad
                        R_*=\sum_{i=3}^H r_i .
$$
We have $R_*=O(W/V)=O(\sqrt a/L^{3/2})$. The ratio $R_*/P$ need not tend to zero, so the count will use both kinds of increments.

As in MC §5 use $P$ receivers for small payments, including all retained positions and all non-donor determinant positions at the start of the first list. These mandatory positions number at most five. Use another $R_*$ receivers for larger payments. All remaining selections, including the additional reserve at $H=1$, are from groups of degrees in $[s,s+a^{.2}]$ of multiplicity at least $a^{.2}$. Indeed at most $O(a^{.8}L)$ positions lie above this range, and at most $O(a^{.4})$ are in smaller groups in it. Select by exhausting such groups successively, touching at most $1+(P+R_*+1)a^{-.2}$ of them.

Each donor has a list of $R_0$ small payments in $[c,2c]$. The first one or two lists are paid by the first donor if $H=1$ or $v_2<v_1/2$, and by the second otherwise. Each other donor pays its own list. These payments cost $o(V)$ per donor. The mandatory receivers start below $10V$ and have a payer of original size at least $500V$. The grouped receivers start at $o(V)$. Thus the same two-position injections as in MC §5 apply.

For larger payments by $i\ge3$, require that the cumulative sum of its first $l$ larger payments differ by at most $V/8$ from
$$
                           l(v_i-4V)/r_i,\qquad 1\le l\le r_i.
$$
Given the preceding choices, this gives an interval of length $V/4$ for the next payment, regardless of $r_i$. Since $1.5V\le(v_i-4V)/r_i\le2V$, every larger receiver ends in $[V,3V]$. Its donor ends in $[3.5V,4.25V]$, so every step is injective. These running bounds avoid a loss of interval length when a large donor pays many times.

As in MC avoid coincidences of final sizes with untouched positions and with one another. Every new size other than the reserved pair is at least $s+c/2$, so there are at most $2W/c=O(\sqrt a)$ occupied sizes in this range. Avoiding both the receiver and the residual donor collision on the final larger payment still leaves at least $c/2$ choices at each step, since $V/c\to\infty$. There are at least $(c/2)^{P+R_*}$ assignments. All lower degrees are below $11V$. The two reserved degrees $x,y$ have sum between $900V$ and $2M$ and differ by at least $c$ by the rule for the first lists. They can therefore use MC §6 verbatim with $V$ in place of $V_0$ and $M$ here in place of its rectangle width $q$.

Fix $H,R_*$, and put $J=P+R_*$. Use the reversal of MC §7. The original counts at degrees through $s$, the complete donor data, the records of selected groups and the final residual donor degrees together cost at most
$$
       a^{O(1+H+J a^{-.2})}=\exp(o(J)),
$$
since $H\le J/R_0$ and $J\ge R_0$. Giving in order the $J$ final receiver degrees costs at most $(K_0\sqrt a)^J$ for a fixed $K_0$ by the occupied-size bound. These data again determine the entire assignment. Comparing with the outgoing count bounds the ratio for fixed $H,R_*$ by $(K_1/L)^J$ for a fixed constant $K_1$. Each assignment gives the same multiplicity bound as in MC §6, with one target subspace per lower profile. There are only $O(a^2)$ possible parameter pairs, and $a^2(K_1/L)^{R_0}\to0$. This proves (3). $\square$
