# Refining the balanced weight probability on a block

Keep $H\ge\log(2+n+B)$, $u=v/B^2$ and integral mean $d$. Write
\[
             f_n=\log\big(p_n/G_n(v)\big),\qquad
             p_n=K_n/D_n,\quad G_n(v)=(2\pi v)^{-n/2}.
\]
The notation $f$ always includes the label at the rank in question. In this note $B$ may be any upper bound for the original normalized width, with $u$ computed using that bound. The coarse estimates below still hold since the true variance divided by squared width is at least $u$.

**Proposition.** For $H$ sufficiently large and $u\ge A_1 H^2$ with a sufficiently large absolute constant,
\[
                       |f_n|\le C(n/H^2+u/\sqrt H).                 \tag{1}
\]
We use the coarse estimate $|f_n|\le Cn/\sqrt H$ of [Lower](Lower.md) and [Upper](Upper.md), the single-step estimate of [Transfer](Transfer.md), and the two-group probability measures of [Halving, Section 3](../balanced-flags/Halving.md).

## 1. A block of restrictions

At a parent rank $j$ let the variance be $x$ and let $F$ be any upper bound for its normalized width. Write $w=x/F^2$. In the block argument assume $\log(2+j+F)\le 2H$ and $w\ge A_2 H^2$ for a sufficiently large constant. Constants can be chosen using the coarse bounds with parameter $4H$ for all fixed losses in $w$ below. The parent and child means along the restricted paths will all equal $d$. Put $l=\lfloor j/2\rfloor$.

Consider two unnormalized measures on the paths from the parent to rank $l$ along ordinary interlacing with each deleted weight equal to $d$.

* The first is the dimension probability of each path multiplied by $p_l$ at the endpoint. Its total is $p_j$ by branching. After normalization this is the balanced path measure.
* The second is the dimension probability of the path multiplied by $G_l(x_l)/G_j(x)$, restricted to $|x_i-x|\le x/2$ at every rank in the block and $|x_{i-1}-x_i|\le x_i/2$ at every step. Here $x_i$ is the current variance. Call this measure $Q$.

Then
\[
                         e^{-Cj/w}\le \|Q\|\le e^{Cj/w}.             \tag{2}
\]
To prove this, use the single-step weights of (1) in Transfer, killing steps outside the local half-variance window. All rows before the first exit from the parent window have width at most $3F$ and variance at least $x/2$, hence the row sums are $1+O(1/w)$. The upper bound follows by multiplying. For the lower bound subtract all first exits from the parent window. At such an exit with nonzero step weight the new variance is still at least $x/4$. The product of Gaussian ratios telescopes and is at most $e^{CjH}$ because $\log(2+x)=O(H)$. By (2) of Upper the total unconditioned probability of first exits is at most $2e^{-c j w}$. Consequently the mass removed is at most $2e^{C jH-c j w}$, negligible compared with $(1-C/w)^{j-l}$. Here and below exponentially small errors may be absorbed by increasing $C$ in (2), since $w\le C j$.

Under the normalized balanced measure the probability of failing either variance condition on the path is also exponentially small. Such paths have a deviation from $x$ of more than $x/6$ at some rank, since two successive values within $x/6$ of $x$ differ by at most $x/3$. Use (3) of Upper and a union bound over the block, followed by the cost $1/p_j\le e^{CjH}$, to obtain $e^{-c j w}$ with adjusted constants.

## 2. Comparing the endpoint laws

The endpoint marginal of the balanced path measure is the first marginal of balanced branching into groups of sizes $l,j-l$. Indeed restricting the other group one coordinate at a time counts the same fixed-weight spaces. For a pair of labels with both means $d$, the ratio of the balanced probability to the dimension probability is $p_l p_{j-l}/p_j$. Under the dimension law the two marginals are the ordinary restrictions. By (3) of Upper and the cost $1/p_j$, the balanced probability that either endpoint variance differs from $x$ by more than $x/\sqrt H$ is at most $e^{-c j w/H+CjH}$ up to a fixed factor. Choose $A_2$ large to make this at most $e^{-c' j w/H}$. When both variances are in the window the coarse estimates give
\[
                         p_l p_{j-l}/p_j\le e^{Cj/\sqrt H}.         \tag{3}
\]
Indeed both widths are at most $3F$ when the means are $d$, by interlacing.

Suppose $j>C_0 w$ with $C_0$ sufficiently large, and put
\[
             \eta=D H^{-1/4}+D(w/j)^{1/3}\le1/4 .
\]
The dimension probability that the first endpoint has mean $d$ and width above $(1+\eta)F$ is at most
\[
                            C\exp(-c j\eta^2+C w/\eta).             \tag{4}
\]
This is the width estimate (3) of [Scale](../balanced-flags/Scale.md), also valid for an upper bound $F$ instead of the true width. In its proof take $e^t-1=(1-\eta/4)/F$. The exponential moment is bounded by $C t^2x/\eta\le C w/\eta$ in logarithms and the lower bound on every flagged endpoint uses the threshold $(1+\eta)F$ with this same $t$.

Call an endpoint good if $|x_l-x|\le x/\sqrt H$ and its width is at most $(1+\eta)F$. From (3) and (4) the probability of a bad endpoint under the balanced measure can be made at most $e^{-L j/\sqrt H}$ for any fixed $L$. First choose $D$ large enough for this, then choose $C_0$ large and $H$ sufficiently large for $\eta\le1/4$. On paths admitted to $Q$, the ratio of $Q$ to the normalized balanced measure equals
\[
                           \exp(f_j-f_l)\le e^{C' j/\sqrt H}        \tag{5}
\]
by the coarse bounds, since $x_l\ge x/2$ and the width is at most $3F$. Take $L>C'+10$ to discard the bad endpoints under both measures. The good paths satisfying both path restrictions then have balanced probability at least $1-e^{-c j/\sqrt H}$ and $Q$-mass between $e^{-C j/w}$ and $e^{C j/w}$ with adjusted constants. Comparing via (5), without the final inequality there, proves
\[
               |f_j|\le C j/w+\max_{\text{good endpoints}} |f_l|.  \tag{6}
\]
All path restrictions in this comparison are imposed before taking the maximum. In particular the good endpoint set is nonempty.

## 3. A short iteration

Begin at rank $n$ with $F=B$. At each retained child take the new upper bound $F'=(1+\eta)F$ regardless of its actual width. Stop at $j\le n/H^{3/2}$ or $j\le C_0 w$, whichever occurs first. There are $O(\log H)$ blocks. Thus $v/2\le x\le 2v$ and $F\ge B$, so $w\le2u$. For each splitting rank the sum of $(w/j)^{1/3}$ over the splits is bounded independently of the parameters. To see this without requiring $w$ constant, the successive $w$ ratios are at least $(1-H^{-1/2})/(1+\eta)^2\ge 3/5$ for large $H$. Consequently $w/j$ increases by a factor at least $6/5$ at each split and is bounded above by $1/C_0$ at every splitting parent. This gives the claimed geometric sum. Also $H^{-1/4}\log H$ is bounded. Hence $F\le C_*B$ and $w\ge u/(2 C_*^2)$ at all visited ranks. Choose $A_1$ large enough that $w\ge A_2 H^2$ throughout and $H$ large enough that the logarithmic size bound holds. These bounds follow inductively for each prefix, without assuming eligibility of later labels.

The sum of $j/w$ in (6) is at most $C n/u$. At termination use the coarse bound, with $j\le n/H^{3/2}+2 C_0 u$. This gives (1).

