# A martingale for the probability of exceeding the cap

Local research draft. This note controls the next violation probability as coordinates are exposed. It uses [Median, Section 1](Median.md) but does not require the median deletion bound of its later sections.

Use the tail $\rho$ of rank $r=b-1$, $|\rho|\le r^2$, $\xi=|\rho|/r$, $x=v_r(\rho)$, $\sigma=\sqrt x$, $F=B_r(\rho)$ and $w=x/F^2$. Let $H=\log b$, $j_*=\lceil\sqrt b\rceil$. Fix $D>0$. Assume $w\ge A_D H$ with a sufficiently large absolute constant for this $D$, and
\[
                         0\le a-\xi\le D\sigma\sqrt H.
\]
In the ordinary dimension chain, at tail rank $j$ write $p_j^*$ for the single-coordinate probability of exceeding $a$ on **that row**, and $p=p_r^*$. This is different from the joint probabilities in Median. Under ordinary branching $p_j^*$ is a martingale as $j$ decreases, by exchangeability of the next two weight coordinates. We also study the law choosing a dimension child conditional on the current removed degree $d\le a$ at each step. This sequential conditioning is distinct from conditioning the whole path on all future degrees.

## 1. A regular set of rows

Call a row regular at rank $j\ge j_*$ if its mean $\xi_j$, variance parameter $x_j$ and width $B_j$ satisfy
\[
  |\xi_j-\xi|\le\sigma,\qquad x/2\le x_j\le 2x,\qquad
                  B_j\le W_j=C_0(F+\sigma/\sqrt j),                \tag{1}
\]
where $C_0$ is an absolute constant. Under ordinary dimension probability the chance of any failure in this range is at most $e^{-c j_*}$.

Here are details for arbitrary ranks, since repeated fixed relative losses in width would be too expensive. While regular, $x_j/B_j^2\ge c\min(w,j)$ with $c$ depending only on $C_0$. The one-step mean increment is $(\xi_j-d)/(j-1)$. By [Chain, (2)](../balanced-flags/Chain.md) the stopped increments have summed log moment at most $C u^2 x/j_*$ for $|u|\le c j_*/\sigma$, meaning the sum of their conditional log moment bounds is at most that quantity. Use both signs at $c' j_*/\sigma$. This gives failure probability $e^{-c'' j_*}$ up to a factor $2b$ by a union bound. To control the variance, a unit change of an interlacing removal coordinate changes the child variance by at most $C W_j/j$ by differencing the two sums after a determinant shift. By the martingale identity and (5) of Chain the corresponding sum of stopped log moment bounds is at most
\[
              C u^2 x W_{j_*}^2/j_* \qquad
                      (|u|\le c j_*/W_{j_*}^2).
\]
At a small constant times the parameter endpoint this gives an exponent at least $c j_* x/W_{j_*}^2\ge c' j_*$. These stopped estimates include the step of first exit.

For the width event at any $j$ with the mean still in (1), apply the conditional Jensen argument of [Chain, (4)](../balanced-flags/Chain.md) with $u=10/W_j$ and the corresponding $e^u-1$. On $|u_1|^2\ge1/2$ in that formula the bracket is at least $(j/2-1)u$ by concavity. An extreme part at least $jW_j$ from the mean therefore gives either the positive or negative one-coordinate moment about $\xi_j$ at least
\[
               2^{-(j-1)}\exp\{jW_j(j/2-1)u/(j-1)\}.
\]
For negative deviations use duality. Centering instead at $\xi$ loses at most $u\sigma\le 10\sqrt j/C_0$ in the logarithm. The expected moment with that center equals the initial one by branching, bounded by $\exp(Cu^2 x)\le\exp(C' j/C_0^2)$ if $C_0$ is sufficiently large. Thus the width failure with mean in range has probability at most $2e^{-c j}$ by Markov. This argument is unconditional at rank $j$. Together with the two stopped estimates it bounds all first exits, proving the claim.

## 2. A one-box sensitivity estimate

Let a regular parent at rank $j>j_*$ be fixed. Write $q=p_j^*$, and $q(\mu)$ for the next-coordinate probability at an interlacing child $\mu$ of rank $j-1$. Set $\alpha=\sqrt{H/x}$. We claim that for children differing by a single box,
\[
                  |\log q(\mu)-\log q(\mu')|
                               \le C_D\,\alpha H/j.                 \tag{2}
\]

First, every such child has width at most $3W_j$ and variance between $x/3$ and $3x$ by the deterministic interlacing bounds in [Window](Window.md), since $W_j^2/x=O(1/w+1/j)$. Its mean changes by at most $C W_j$. Thus $a$ is within $C_D\sqrt{xH}$ of its mean. Its variance divided by squared width is at least $c\min(w,j)$, which exceeds any required fixed multiple of $H$ by increasing $A_D$. The argument of Section 1 of Median applies to these rows and the parent with the same global $H$. To check the use of that proof here, all ranks are at least $j_*-1$, all parts at most $b^2$, the standard deviation is at most $C b^2$ and the exponent in the exceptional probability of Transfer is at least a sufficiently large multiple of $H$. These suffice for polynomial propagation of the ratios and the anchor by Chebyshev. No comparison between the current size and the square of the current rank is needed. We obtain
\[
  q(\mu)\ge b^{-C_D},\qquad
       \Pr_\mu(X=a)+\Pr_\mu(X=a+1)\le C_D\alpha q(\mu).             \tag{3}
\]
The same threshold atom bound as in Median applies at $a+1$, and the strict tail there is at most $q(\mu)$.

Assume $\mu'$ adds a box to $\mu$, so the height of just one column increases from $h$ to $h+1$. Use the same Dirichlet proportions and the same independent uniform variables in their column representations ([Marked, Section 2](Marked.md)). Except with probability $O(b^{-M})$, each proportion is at most $C_M H/j$, the sum of the first $\lfloor(j-1)/2\rfloor$ proportions is at most $3/4$ and at least $1/4$. This follows from beta tails and exponential Markov on the two sums of independent exponentials as in Median. Here $M$ can be arbitrarily large and fixed.

For $h\le\lfloor(j-1)/2\rfloor$ condition on the proportions and all outcomes in the smaller diagram. A crossing can only come from degree $a$ and failure in the changed column. Its conditional chance is at most $4 C_M H/j$ by the lower bound on the failure parameter. For larger $h$ condition instead on the outcomes in the larger diagram. A crossing can only come from degree $a+1$ and a success in that column. Its conditional chance is at most $4 C_M H/j$ by the lower bound on the success parameter. Hence the difference is bounded by $C_D\alpha H/j$ times the larger tail plus $O(b^{-M})$. By (3) and $\alpha\ge c/b^2$ we may absorb the additive error by choosing $M$ large. This proves (2).

## 3. Drift when conditioning on a low degree

Given a regular parent let $Z=\log q(\mu)$ in the ordinary dimension step. Applying (5) of Chain with the Lipschitz bound (2) gives
\[
  \log\mathbb E\exp(u(Z-\mathbb E Z))
           \le C_D u^2 H^3/j^2,\qquad |u|\le c_D j/H.              \tag{4}
\]
Indeed $x_j\alpha^2\le2H$ and $\alpha W_j=O(1)$. Since $\mathbb E e^Z=q$, Jensen and (4) at one give
\[
                   \log q-C_D H^3/j^2\le\mathbb E Z\le\log q .
\]
For any fixed $M$, using a sufficiently small constant times $j/H$ in (4) shows $Z\ge\log q-C_{D,M} H^2/j$ except with probability at most $b^{-M}$. Choose $M$ so the latter is $o(q b^{-2})$ by (3). In particular, on the event $d>a$ the expectation of $q(\mu)$ conditional on this event is at least $q(1-C_D H^2/j)$. No independence of $d$ and the child is assumed.

Denote expectation given $d\le a$ by $\mathbb E_0$. Subtract the high event from the ordinary expectations. If $q\le1/2$, then
\[
 \begin{split}
       \mathbb E_0 q(\mu)&\le q(1+C_D q H^2/j),\\
 \log\mathbb E_0 e^{u(Z-\log q)}
         &\le C_D u^2 H^3/j^2+2q,\qquad 0\le u\le c_D j/H .
 \end{split}                                                       \tag{5}
\]
The second line simply bounds the density of the conditioned step by $1/(1-q)$ and uses $\mathbb E Z\le\log q$. The first line, which will control the cumulative cost, uses the sharper conditional estimate.

## 4. Following the low-degree process

Assume $\Lambda=bp=o(\sqrt b/H^{3/2})$. In the sequentially conditioned chain stop on first failure of (1) or first $p_j^*>2p$, and freeze the current value of $p_j^*$ from that step on. Denote the stopped probabilities by $\widehat p_j$. Before the stop $p_j^*\le2p=o(1)$. Then
\[
 \begin{split}
       \Pr_0(\text{stop by rank }j_*)&\le
                       e^{-c_D j_*/H^3}+e^{-c j_*/2},\\
       \mathbb E_0\widehat p_j&\le p\,\exp(C_D p H^3)
                                              \quad(j\ge j_*).      \tag{6}
 \end{split}
\]

For the first line one should avoid paying for the entire path in the second inequality of (5) when $\Lambda$ can exceed $j_*/H^3$. We give the refinement. On a step with $q\le2p$ put $V=Z-\log q$. From (4), the upper and lower tails of $V$ are bounded by
\[
      2\exp\{-c_D\min(j^2 v^2/H^3,jv/H)\}
                   \quad\text{at } |V|>v\ge C_D H^3/j^2 .
\]
For $0\le u\le c_D' j/H^{3/2}$ these bounds yield
\[
              \mathbb E[V^2 e^{u|V|}]\le C_D H^3/j^2
\]
by integrating the tails after scaling by $j/H^{3/2}$. The same bound holds under $\mathbb E_0$ since its density is at most two. Moreover $\mathbb E_0 V\le\log(\mathbb E_0 q(\mu)/q)\le C_D pH^2/j$ by the first line of (5). Using $e^v\le1+v+v^2 e^{|v|}$ gives
\[
        \log\mathbb E_0 e^{uV}
                \le C_D u p H^2/j+C_D u^2 H^3/j^2 .                \tag{7}
\]
The bound holds for stopped increments as well. Sum it from rank $r$ down to $j_*$. The total drift coefficient is $O_D(pH^3)=o(1)$ and the quadratic coefficient is $O_D(H^3/j_*)$. Taking $u=c_D''j_*/H^3$ in the exponential bound gives the first term of (6) for a probability exit, since the stopped log ratio then exceeds $\log2$. For a regularity exit use Section 1, multiplying its probability by $e^{4bp}$, an upper bound on the path density through the stopping step. Since $bp=o(j_*)$, this gives the second term. Finally iterate the first inequality of (5) on the stopped process with $q\le2p$ before stopping and sum $1/j\le 1$ over the ranks with harmonic sum at most $1+H$. This gives the expectation bound of (6).

