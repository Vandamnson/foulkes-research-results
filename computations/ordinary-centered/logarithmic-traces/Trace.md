# Traces down to support two

Local research draft. Keep $n,d,v,B,u,D_n,K_n,\chi_n$ from [Lower](Lower.md) and [Upper](Upper.md), with $d$ integral.

**Theorem.** There are absolute constants $A,c,C>0$ such that for sufficiently large $H$,
\[
              H\ge\log(2+n+B),\qquad u\ge A H^2
\]
imply
\[
 \left|\log(K_n/D_n)+\frac n2\log(2\pi v)\right|
                  \le C(n/H^2+u/\sqrt H),\qquad
 \frac{|\chi_n(\pi)|}{K_n}\le e^{-c k u}
       \quad(k=|\operatorname{supp}\pi|\ge2).                      \tag{1}
\]
In particular
\[
                [s_\lambda]h_n[h_d]=(1+O(e^{-c'u}))K_n/n!.         \tag{2}
\]
The weight estimate follows from [Block](Block.md). By Lower and Upper the preliminary estimate
\[
                      |\chi_n(\pi)|/K_n\le e^{C n/\sqrt H-c_0 k u} \tag{3}
\]
holds even if $B$ is replaced by a larger bound, with $u$ computed using that bound. We will maintain such a bound at each step.

## 1. One split

Use $j,x,F,w$ for the current rank, variance, upper bound on the normalized width, and $w=x/F^2$. Begin at $j=n$ with $F=B$. Use the fixed original $H$ in all cutoffs. We justify below that $w\ge A_* H^2$ for a sufficiently large absolute $A_*$, and that Block and (3) can be used with parameter $2H$ at all required labels. Choose $\theta>0$ small enough that (3) yields $e^{-c_0 k w/2}$ whenever
\[
                             j\le\theta k w\sqrt H.                 \tag{4}
\]
If (4) fails, split the coordinates into groups of sizes $l=\lfloor j/2\rfloor,j-l$, placing the entire support in the first group. This is possible by the lower bound on $w$.

The dimension and balanced measures for the two labels $\mu,\nu$ have masses
\[
 c^\lambda_{\mu\nu}\frac{D_l(\mu)D_{j-l}(\nu)}{D_j(\lambda)},
 \qquad
 c^\lambda_{\mu\nu}\frac{K_l(\mu)K_{j-l}(\nu)}{K_j(\lambda)}
\]
for the current parent $\lambda$. The latter has zero mass unless both child means are $d$. Under it the normalized trace is the expectation of the corresponding normalized trace for the first group. Each dimension marginal follows ordinary interlacing.

Let $z$ be the larger of the two relative variance deviations from $x$, and put
\[
                  \epsilon=H^{-2}+k w/j .
\]
We have $\epsilon=o(1)$ uniformly by failure of (4). From (3) of Upper the dimension probability of $z>s$ is at most $8e^{-c j w s^2}$ for $0<s\le1/2$. First exclude $z>1/2$, at balanced cost at most $8e^{-c j w+CjH}\le e^{-c'j w}$ by the coarse weight bound. On $z\le1/2$ with both means $d$ we can use $3F$ as width bound on each child by interlacing. Their variance divided by $(3F)^2$ is between $w/18$ and $w/6$. Apply Block with these upper bounds on the widths, and with $F$ for the parent. The ratio of balanced to dimension probability then satisfies
\[
        p_l p_{j-l}/p_j\le\exp\big(C(j/H^2+w/\sqrt H+j z)\big).
                                                                    \tag{5}
\]
The last term bounds the change in the Gaussian factors. Using a width bound here ensures that a child with much smaller actual width incurs no large error in the second term.

For each dyadic range $s<z\le2s$ starting at $s=\epsilon$ and truncated at $1/2$, the balanced bad mass is at most $8\exp(-c j w s^2+C' j s)$ since $j\epsilon\ge k w$. As $w\epsilon\ge A_*$, a sufficiently large $A_*$ lets us sum these bounds to get at most $e^{-c' j w\epsilon^2}\le e^{-c'' j\epsilon}$.

For the first child's width put
\[
                \eta=D\sqrt\epsilon+D(w/j)^{1/3}.                 \tag{6}
\]
Here $D$ is a sufficiently large fixed constant and $\eta\le1/4$ for large $H$ by failure of (4). By the width estimate (4) of Block and (5) the balanced probability on $z\le\epsilon$ that the first width exceeds $(1+\eta)F$ is at most
\[
           C e^{-c j\eta^2+C w/\eta+C'j\epsilon}\le e^{-c' j\epsilon}
\]
since $j\eta^3\ge D^3w$ and $\eta^2\ge D^2\epsilon$. The total discarded mass at the step is at most $e^{-c j\epsilon}$ with adjusted constants.

## 2. Accumulation and constants

On retained first children take $F'=(1+\eta)F$. The variance ratio is within $1\pm\epsilon$. At every split $w/j<1/(\theta k\sqrt H)$ and the successive ratios $w'/w\ge(1-\epsilon)/(1+\eta)^2\ge 3/5$ for $H$ sufficiently large. Thus $w/j$ grows by at least a factor $6/5$ on each step. In particular, over all splitting parents,
\[
    \sum kw/j=O_\theta(H^{-1/2}),\quad
    \sum \sqrt{kw/j}=O_\theta(H^{-1/4}),\quad
    \sum(w/j)^{1/3}=O_\theta(H^{-1/6}).
\]
There are at most $2H$ halvings. Therefore $\sum\epsilon=o(1)$ and $\sum\eta\le 2D+o(1)$. It follows that $v/2\le x\le2v$ and $B\le F\le L B$ with $L=\exp(2D+1)$. These bounds apply to every prefix of retained steps.

Choose the constants in Lower, Upper and Block first, then $\theta$, $A_*$ large enough to cover the factor 18 and parameter $2H$ in Block as well as the dyadic estimate, then $D,L$. The original $A$ may now be taken so large that $w\ge u/(2 L^2)\ge A_* H^2$. For the logarithmic size bound, $3F\le3L B$ implies $\log(2+j+3F)\le2H$ for large $H$. Thus all required hypotheses hold inductively.

At the first terminal step (4) gives an absolute normalized trace at most $e^{-c k u}$. On any preceding split $j\epsilon\ge k w\ge c k u$, so the sum of discarded masses is bounded by $2H e^{-c' k u}$. Using the successive expectation identity and the trivial bound one on discarded normalized traces proves (1) after adjusting constants. Finally the Cauchy identity on $n$ slots followed by balanced degree projection and averaging gives $[s_\lambda]h_n[h_d]=\sum_\pi\chi_n(\pi)/n!$. Sum (1) over at most $n^k$ permutations of each support size to get (2).

