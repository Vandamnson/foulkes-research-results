# Splitting labels at the same transverse partition

Use the [low-growth conditions](Budget.md#2-the-remaining-case) including (1)–(3) of that note. Write $t=\lfloor h/L\rfloor$ and let
$$
             D_{\rm all}=\langle P_{K-1}(N),S_\nu V_N^*\rangle_N .
$$
We will prove that, after passing to a subsequence,
$$
        a(\rho)D_{\rho,N}[K-1]\ \le\
                         \exp(-0.3t)D_{\rm all}.                    \tag{1}
$$
The index $i$ denotes the largest transverse degree among the one or two groups having long rows. We treat separately transfer from a long row and transfer from many boxes of high transverse degree.

## 1. Polarization and multiplicities

We give the common construction first. Let $Z$ be a letter space of dimension at least $p$, and $H_j=\operatorname{Sym}^j Z$. The transverse module for the input is $\bigotimes_j S_{\rho_j}(H_j)$, with multiplicity $a(\rho)$ at $S_\nu Z$.

In a chosen group of degree $d$ keep a subshape $\alpha_d\subseteq\rho_d$, and take one or two batches of sizes $v$ from the removed boxes, each with an auxiliary partition $\mu\vdash v$. Choose the partitions so that the input Schur functor is a summand of
$$
        S_{\alpha_d}(H_d)\otimes\bigotimes_{\rm batches}S_\mu(H_d).
$$
This is the ordinary Littlewood–Richardson rule. For unchanged groups put $\alpha_d=\rho_d$. Within a batch fix positive integers $j_1,\ldots,j_s$ with sum $d$, allowing repetitions. Polarization embeds
$$
                  H_d\longrightarrow H_{j_1}\otimes\cdots\otimes H_{j_s}
$$
by grouping tensor slots, and we apply this inclusion to each of the $v$ labels. The group $\mathfrak S_v$ permutes the $v$ resulting lists simultaneously.

Reorder all the output labels by their new degrees, writing $n'_j$ for their numbers. The group
$$
          G=\prod_j\mathfrak S_{|\alpha_j|}
                    \times\prod_{\rm batches}\mathfrak S_v
$$
acts on these labels by permutations within each degree, including simultaneous permutations just specified. Take the multiplicity space of
$$
                 U=\bigotimes_j[\alpha_j]
                              \otimes\bigotimes_{\rm batches}[\mu]
$$
for this group, with tensor products across different groups understood as external. Before polarization this is the tensor product into which we included the original module. After polarization, Schur–Weyl decomposition in each output degree gives
$$
  \bigoplus_{\omega_j\vdash n'_j}
    \left(\bigotimes_j S_{\omega_j}(H_j)\right)^{\oplus b_\omega},
   \qquad b_\omega=
     \dim\operatorname{Hom}_{G}\left(U,\
                 \operatorname{Res}_G\bigotimes_j[\omega_j]\right).
$$
We obtain both bounds
$$
    a(\rho)\le\sum_\omega b_\omega a(\omega),\qquad
     b_\omega\prod_j f^{\alpha_j}
                          \prod_{\rm batches}f^\mu\le\prod_j f^{\omega_j}.
                                                                         \tag{2}
$$
The second bound follows by dimension, even when two or more new degrees coincide. For $b_\omega>0$ we have $\omega_j\supseteq\alpha_j$ by branching on the kept labels. In either construction below a group that loses boxes receives none, so it has output exactly $\alpha_j$. Only outputs with $b_\omega a(\omega)>0$ need be considered.

## 2. Splitting from a long row

Suppose $i\to\infty$ or $i$ is fixed with $iu\ge1$. Choose $j,i-j$ by [Budget, Section 3](Budget.md#3-finding-two-small-groups). Shorten the last long row of $\rho_i$ by $t$. The next row is $O(h)$ and the length being shortened is $\omega(h)$, so this removes a horizontal strip. Use a single batch with $\mu=(t)$ by Pieri and split each of its labels into $j,i-j$.

The new support is $e+t$. The change of the factor at $i$ costs only $\exp(-o(t))$ by [Weights, equation (5)](Weights.md#3-the-cost-of-removing-boxes). The two receiving groups, counted with repetition, give a factor at least $\exp(0.5t)$ times the ratios of standard tableau numbers by [Weights, Section 2](Weights.md#2-the-cost-of-adding-boxes). The product of these ratios is at least $b_\omega$ by (2), since all unchanged and shortened factors cancel, and $f^{(t)}=1$. At the radius provided by [Weights, Section 1](Weights.md#1-choosing-a-radius-using-the-output), the ambient first row costs only $\exp(o(t))$ in either direction. Thus by coefficient comparison,
$$
         b_\omega D_{\rho,N}[K-1]\ \le\
                        \exp(-0.4t) D_{\omega,N}[K-1] .             \tag{3}
$$
In particular using $j=i-j$ is permitted. In that case (2) controls a single induction from a group exchanging pairs together, and there is just one ratio of tableau numbers.

## 3. Concentration of area at large degrees

Suppose now $i$ is fixed and $iu<1$. The groups containing long rows have total transverse area at most $ie=(iu+o(1))hL$. By (1) of [Budget](Budget.md), for some fixed $c>0$ the other groups have area at least $2chL$. Together they have at most $Ah$ boxes for some fixed $A\ge1$. Hence the groups with
$$
                         d\ge cL/A
$$
carry area at least $chL$. None has a long row. All the indices in this section are transverse degrees.

Choose a bounded $j>i$ with $n_j\le0.01h$, by trying more than $100 A$ consecutive indices. The choice can vary along the sequence. Of the groups above the displayed cutoff, keep the parity of $\lfloor d/j\rfloor$ accounting for at least half their area. In a kept group a label can be split into
$$
                d-r_dj,\quad\underbrace{j,\ldots,j}_{r_d},
       \qquad r_d=\text{largest odd integer at most }d/(2j).
$$
For large $K$ we have $r_d\ge d/(3j)$. The first new degree is at least $d/2$ and its quotient on division by $j$ has the opposite parity of the integer part. Thus none of the groups losing labels will receive one. The same is true if $r_d$ is reduced to any smaller positive odd integer.

The total available number of new $j$ labels is at least $chL/(6j)>t$. Take the selected groups in increasing order, splitting labels with this rule until reaching $t$. At the final label choose the smallest positive odd integer at least the number still needed. This is at most its available $r_d$. Thus the number $t'$ of new $j$ labels is $t$ or $t+1$. Each group uses just one batch, except possibly the last, which may use a second batch of one label.

Let $v_d$ be the number removed from group $d$ and $V=\sum v_d$. The number of residual labels of degrees $d-r_dj$ (including the last adjusted degree) is also $V$. We have
$$
            V=O(t/L+1),\qquad
       \sum_{d>L^3}v_d=O(t/L^3+1).                                  \tag{4}
$$
These bounds follow from the lower bound on $r_d$ with one possible exception. The support has increased by $t'$ and the total number of changed boxes is $O(t)$. All the changed groups have size $O(h)$, before and after the change.

### Choosing the removed shapes

We choose the shapes in (2) so that
$$
        \prod_{d:v_d>0} f^{\alpha_d}
                         \prod_{\rm batches} f^\mu
             \ \ge\ \exp(-o(t))\prod_{d:v_d>0} f^{\rho_d}.           \tag{5}
$$
Indeed restrict the Specht module $[\rho_d]$ to the product of the symmetric groups on the retained labels and on its batches. An irreducible of this product with multiplicity $b$ and dimension $f$ satisfies
$$
   b f\le f^{\rho_d},\qquad
   b f^{\rho_d}\le I_d f,\qquad
            I_d=\frac{n_d!}{(n_d-v_d)!\prod_{\rm batches\ at\ }d v!}.
$$
The second bound uses induction and reciprocity. Thus $b\le\sqrt{I_d}$ and $I_d\le 2^{v_d}\binom{n_d}{v_d}$. Their product is at most $2^V\binom{\lfloor Ah\rfloor}{V}=\exp(o(t))$ by (4). The number of possible lists of shapes in these restrictions is $\exp(o(t))$, as verified in Section 4. Comparing dimensions in the product of the restrictions proves (5) for some choice with nonzero multiplicities. Such a choice allows the required inclusion of Schur functors by the Littlewood–Richardson rule.

### Comparing the scalar factors

For the removed groups use [Weights, equation (6)](Weights.md#3-the-cost-of-removing-boxes). Apart from the ratios of $f$'s, their cost is at worst $\exp(-o(t))$. Indeed it suffices to check
$$
                     \sum_{v_d>0}v_d\log^+(h/n_d)=o(t).
$$
At $d>L^3$ this follows from (4) times $L$. At smaller degrees use $v_d\le n_d$ and $v_d<h$ eventually. With $V_0$ the sum of these $v_d$, concavity bounds their contribution by
$$
                   V_0\log(L^3 h/V_0)=o(t)
$$
by (4), taking zero at $V_0=0$. The residual groups receiving $V$ labels together cost at most $\exp(O(V))$ apart from tableau ratios, by [Weights, equation (4)](Weights.md#2-the-cost-of-adding-boxes) and their $O(h)$ sizes.

At group $j$, the output size is at most $0.01h+t+1$, and $\gamma\le 3$. Thus the same equation yields at least $\exp(t)$ times its tableau ratio. By (2) and (5) the product of **all** ratios of tableau numbers is at least $b_\omega\exp(-o(t))$. The ambient comparison and passage to coefficients in [Weights, Section 1](Weights.md#1-choosing-a-radius-using-the-output) now give (3) also in this case.

## 4. Number of choices and conclusion

For a set of at most $O(\sqrt p)$ nonzero groups with total size at most $O(p)$ the number of lists of partitions of prescribed sizes $m_d$ is at most
$$
        \exp\left(O\left(\sum_d\sqrt{m_d}\right)\right)
                       \le\exp(O(p^{3/4}))=\exp(o(t)).
$$
Use the [elementary partition bound](../sharp-increment/Weights.md) and Cauchy–Schwarz, since $p\le10^5 hL^3$ and $t=\lfloor h/L\rfloor$. A profile has at most $\sqrt{2p}$ occupied groups. This bound also works for the restrictions in (5), with at most three shapes for each occupied group. The number of possible size lists for whole profiles is at most the partition number of $p$, by $\sum jn_j=p$. In particular there are $\exp(o(t))$ profiles in total.

For every contributing output, $e'\le E$ for large $K$. By the [profile formula](../sharp-increment/Singleton.md#4-labels-of-each-transverse-degree),
$$
                         a(\omega)D_{\omega,N}[K-1]\le D_{\rm all}.
$$
Multiply the first inequality of (2) by $D_{\rho,N}[K-1]$, use (3) for each term and sum. This proves (1). $\square$
