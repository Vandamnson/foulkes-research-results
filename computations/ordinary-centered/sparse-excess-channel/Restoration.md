# Smaller correction blocks

This supplement records the parameters for using the [harmonic restoration theorem](../harmonic-restoration/Proof.md) with a smaller size difference. The estimates are included because its originally stated size threshold is too high here.

## 1. Hypotheses

Take $g=a^{o(1)}\ge1,\ b=a+g$, signed degree $|d|\le a^{o(1)}$, and either sign. Fix $\rho\subseteq\alpha,\ \tau\subseteq\beta$ with
$$
 \begin{gathered}
 |\rho|-|\tau|=ad,\qquad |\alpha|-|\beta|=bd,\qquad
 |\alpha|+|\beta|\le a^{1+o(1)},\\
          a-\ell(\rho)-\ell(\tau)\ge a^{1-o(1)},\\
 |\alpha|-|\rho|,\ |\beta|-|\tau|\ge a^{.55},\qquad
             l(\alpha/\rho)+l(\beta/\tau)\le a^{.005}.
 \end{gathered}
$$
Here $l$ on skew shapes denotes the maximum number of cells in a column. Then eventually
$$
        H_b^\epsilon(\alpha,\beta;d)
                  \ge \exp(-a^{.51})\, H_a^\epsilon(\rho,\tau;d).     \tag{1}
$$

## 2. Simultaneous removal

Use
$$
 t=\lfloor a^{.001}\rfloor,\quad J=\lfloor a^{.022}\rfloor,\quad
 m=tJ,\quad k=m-g,\quad h_0=\lfloor a^{.006}\rfloor.
$$
Apply [the removal proof](../harmonic-restoration/Removal.md#2-sampling-only-light-sites) with light cap $B_0=\lfloor a^{.004}\rfloor$ and $\delta=a^{-.0006}$. The fraction of nonlight sites is at most $a^{-.004+o(1)}$, and the height slack as a fraction of all sites is at least $a^{-o(1)}$. Thus the required slack $8\delta$ holds among the light sites. In [the sampling bound](../harmonic-restoration/Sampling.md#1-result) we have
$$
    k\delta^2=a^{.0218+o(1)}\gg B_0,\qquad
    B_0^3/(k\delta^3)=a^{-.0092+o(1)}.
$$
The squared error bound for the complementary contractions is $O(k^2(B_0+1)^2)\le a^{.054+o(1)}$, negligible relative to the rank slack after removal. Counting the sampled slots costs $O((1+kB_0)\log a)$ in the logarithm. Consequently some $\rho'\subseteq\rho,\ \tau'\subseteq\tau$ on $b-m$ sites has multiplicity at least $\exp(-a^{.03})$ times the rightmost multiplicity of (1), with total size loss at most $2kB_0$ and combined skew heights lost at most $k(1-2\delta)$.

For the new differences $\alpha/\rho',\ \beta/\tau'$ the sum of maximum column heights is therefore at most
$$
                       a^{.005}+k(1-2\delta)\le m-2J ,
$$
since $k\delta\gg J$. After deleting the first $h_0$ cells of each column in each skew diagram, the remaining total size is at most $2kB_0\le a^{.03}$. Indeed the original differences each had fewer than $h_0$ cells in any column.

## 3. Restoration on the additional sites

Follow [Sections 2–5 of the restoration proof](../harmonic-restoration/Proof.md#2-ordering-the-site-degrees). The first histogram costs $O(\sqrt{|\tau'|+1}\log(a+2))\le a^{.50+o(1)}$ in the logarithm. For the two skew diagrams take the partitions conjugate to their sorted column heights. Split each after $h_0$ rows. Distribute the remaining rows among $J$ blocks, at most $t-2$ rows in each block over both sides. Their total size is at most $a^{.03}$.

Put $\bar w=(|\beta|-|\tau'|)/J\ge a^{.528}$. To choose the block sizes $w_i$ of the negative alphabet we need initial degrees within $4t^3$ of $w_i/t$, avoiding one another and the occupied degrees of the first histogram. We record the changed estimate for this step. In the range from $\bar w/(3t)$ to $3\bar w/t$ there are at most $3|\tau'|t/\bar w\le a^{.473+o(1)}$ occupied degrees. Each and each preceding block excludes $O(t^4)$ possible integer values of $w_i$. Thus
$$
                O((a^{.473+o(1)}+J)t^4)=o(\bar w).
$$
As in the original argument, group the indices into pairs and possibly one triple with prescribed group sums rounding their respective shares. Varying one size in an interval of fixed positive relative width also avoids all forbidden values for its partner by reflection, and their mutual overlap excludes only $O(t^4)$ more. For the triple choose its first entry near $\bar w$ first. This gives $\bar w/2\le w_i\le 2\bar w$ with the required sum.

The leading one-row factors of the proof there have lengths between $\bar w/3$ and $3\bar w$, after the changes for the distributed rows and $td$. They produce the first $h_0$ rows by dominance, since $J/h_0\to\infty$. Each chosen block pair has sum of lengths at most $t$, sizes at least $\bar w/3$, and at most $a^{.03}$ cells off its two first rows. In [the small block construction](../harmonic-restoration/Proof.md#3-small-blocks-with-nearly-equal-initial-degrees) the subtraction $3t(t-1)$ is therefore permissible on both sides, leaving room for the balanced degrees and $d$. The same first histogram width $4t^3$ follows. Multiplication on disjoint initial degrees embeds the tensor product in either character, completing (1) with both logarithmic costs included. $\square$
