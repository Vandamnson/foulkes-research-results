# Real estimates with two marked degrees

Use [the main proof](Proof.md), especially (3)–(9). We work at a decreasing step (4), with $F=f-c$. The arguments involve all the subsets of the retained columns, even if their number exceeds any power of $a$.

## 1. A positive product

Let the scalar letters be $\mathcal T=(1,x=x_2,x_3,\ldots,x_t)$, and write $x^u=\prod_{i=2}^t x_i^{u_i}$ for nonnegative exponents. Use $z$ for count, $y_j$ for column $j$, and $p_i$ for the first power sum in a large diagram of sign $i\in\mathcal B$. In this note set $p_i=0$ on $\mathcal S$. Write
$$
 \begin{gathered}
     z_I=z\prod_{j\in I}y_j,\quad \epsilon_I=(-1)^{c+|I|},\quad
     H_l=\sum_{|u|\le l}x^u\quad (H_l=0\text{ if }l<0),\\
     P_F=\prod_{I\subseteq[m]}\prod_{|u|\le F-|I|}
                                  (1-\epsilon_I z_I x^u)^{-\epsilon_I},\\
     A_F=\sum_I z_I
         \sum_{\substack{i,j\ge0\\ i+j>0}}
                 H_{F-|I|+j-i}\frac{p_+^i p_-^j}{i!\,j!},\qquad
     \mathcal F=x^{-M'}z^{-n}y^{-h}p^{-D_{\mathcal B}}P_F\exp(A_F).
 \end{gathered}                                                                \tag{1}
$$
The monomial in $p$ uses the large coordinates only. Use $0^0=1$. A subset is symmetric at $\epsilon_I=1$ and exterior otherwise. The sum in $A_F$ converges normally on compact sets of the variables by the factorials, since scalar degree grows at most linearly in $j$. We use logarithmic coordinates
$$
      x=e^{-\alpha},\quad s=a\alpha,\quad x_i=e^{-\beta_i}\ (i\ge3),\quad
              w=\log z,\quad v_j=\log y_j,\quad u_i^*=\log p_i\ (i\in\mathcal B).
$$
Write $\beta_2=\alpha$. The real domain has nonnegative scalar prices $\beta_i$, with $z_I<1$ on symmetric subsets.

**Lemma 1.** The log of $\mathcal F$ has a unique minimum $P_0$ in the interior. The prices $\beta_i$ increase weakly in row order, and $v_j$ decrease weakly in column order.

**Proof.** Put $I_0=\{j:v_j>0\}$, $w_0=\log z_{I_0}$, $W=\max(0,w_0)$ and $b_j=n-h_j$ on $I_0$, $h_j$ otherwise. Then
$$
 \log\mathcal F=\sum M'_i\beta_i-nw_0+\sum b_j|v_j|
                  -\sum_{i\in\mathcal B}D_i u_i^*+\log P_F+A_F .             \tag{2}
$$
If $w_0\le0$, use for each large sign the term in $A_F$ on $I_0$ with zero scalar exponents and $l=\lfloor a/4\rfloor$ marks of that sign alone. Its contribution minus $D_i u_i^*$ equals
$$
       \frac{\exp(w_0+l u_i^*)}{l!}-\frac{D_i}l(w_0+l u_i^*)+\frac{D_i}l w_0 .
$$
The first two terms together are coercive in $w_0+l u_i^*$. The last terms leave a positive coefficient of $-w_0$ since $D_{\rm L}/l=o(n)$.

If $w_0>0$, the maximizing subset is exterior and $|v_j|>W$ for all $j$ by one-bit changes. Use the same bound with $l=1$. The scalar linear term plus $\log P_F$ is at least $W(\min(\mathcal C_t,2a)-o(E_*))$ by (9) of the main proof at prices $\beta_i/W$, using the positive parts at $I_0$. Retain a fraction $\Lambda^{-62}$ of the scalar linear term for coercivity, multiplying that lower bound by $1-\Lambda^{-62}$. Combining with (8) there leaves at least $WE_*/2$ and $\sum b_j(|v_j|-W)$. When $\mathcal C_t>2a$ use just $n\sim a$ and $D_{\rm L}\ge0$. Thus (2) controls all variables at infinity in either case. The symmetric poles cause divergence on bounded sets.

Strict log convexity follows from the spanning site vectors at the empty subset, individual bits, individual scalar letters and individual marks. At a minimizer the $w,v_j,u_i^*$ equations hold. Unmarked occupations have weights $z_I x^u/(1-\epsilon_I z_I x^u)$, and marked occupations have the individual monomial weights of $A_F$. Their sums against $1,\mathbf1_{j\in I}$ and mark counts are $n,h_j,D_i$ respectively. Each scalar moment is at most $M'_i$ by the one-sided derivative. Restoring the first letter of weight one gives a first moment at least
$$
             n(F-m)-D_{\rm L}-\sum M'_i\sim a^2.
$$
A zero-price scalar has the same moment by symmetry, impossible since every target is $o(a^2)$. The scalar equations therefore hold with equality. Ordering follows from strict convexity and transpositions. $\square$

## 2. The positive maximum cannot be arbitrarily large

At $P_0$ use
$$
   X=1/\alpha,\quad U=(1+W)X,\quad Y=\prod_{i=3}^t(1-e^{-\beta_i})^{-1},
           \quad A=\sum_I z_I,\quad \rho=p_++p_- .
$$
We claim $W<\Lambda^{65}$ eventually.

Conditioning on one scalar axis, unmarked occupations have conditional mean exponent at most $C(1+W)/\beta_i$ and at most $C e^{W-\beta_i}$ if $\beta_i>W+1$. For positive log weight at the start of an exterior line, separate the initial segment through energy $W$ and compare the rest with geometric weights within a factor two, as in [the one-axis estimate](../growing-interval/Radii.md#2-occupation-and-scale-bounds). Marked lines use just geometric weights with a finite cap. Thus
$$
      U\gtrsim a/R,\qquad
          \beta_i\le W+\eta\Lambda+O(1),\qquad
                         \beta_3\le W+O(1+\log M).                            \tag{3}
$$
Here the bound involving $\eta$ is for $i\ge3$. For $W>0$ the unmarked scalar line at $I_0$ gives $B\gtrsim\min(a,U)^2$ by taking a fixed small fraction of its first $\min(a,U)$ entries. Hence $U\lesssim \sqrt B=o(a)$. Let $n_*$ be the unmarked count on $I_0$. Taking also a small fraction of $(1+W)/\beta_3\le U$ on the third axis gives
$$
        n_*\gtrsim U(1+(1+W)/\beta_3),\qquad
                               \beta_3\gtrsim(1+W)/R .                        \tag{4}
$$

Suppose $W\ge\Lambda^{65}$ and set $\nu=\Lambda^{-61}$. For every $\nu/1000\le l\le1$ we have
$$
                         \prod_{i\ge3}(1-e^{-l\beta_i})^{-1}\lesssim R .        \tag{5}
$$
The axes of price above $W/4$ have product $1+o(1)$ since $t\le N\le a$. On the other axes there are $O(R)$ tuples of energy at most $W/2$, since each permits order $U$ scalar choices with occupation at least $1/2$ by (4). They fit the cap by ordering of prices. Cut the units of a tuple in order at first reaching $W/4$, repeatedly. Each completed piece has cost between $W/4$ and $W/2$. The remainder has cost below $W/4$. The sum over such lists is at most $O(R)/(1-O(R)e^{-l W/4})$, proving (5).

Each $p_i\le n e^{-W}$ by the one-mark site at $I_0$. Thus the total count at sites with two or more marks, even weighted by their number of marks, is $o(\nu a)$ by the bound
$$
                 O(A(1+X)Y\,\rho^2 e^\rho)
$$
from the infinite sums, since $A\le e^W(1+e^{-W})^m$. The count of marked sites is consequently $D_{\rm L}+o(\nu a)$. Off $I_0$ the marked count is negligible even weighted by the distance from $I_0$, by the same bound with $\rho e^\rho$ and the subset sum restricted to nonzero distances. For unmarked sites at distance at least two the distance-weighted count is $O(m^2 e^{-W}(1+X)Y)$ by first powers. Distance one cancels from the identity $n-\sum b_j=\sum_I(1-|I\triangle I_0|)n_I$ with $n_I$ the total count at $I$. Hence
$$
                     n-\sum b_j=n_*+D_{\rm L}+o(\nu a).                       \tag{6}
$$

Evaluate $\mathcal C_t$ at $\pi_i=\beta_i/W\le2$. The positive parts all fit at $I_0$ since their degrees are at most $U$. Using the unmarked moments there, the excess over $n_*$ of the price plus positive parts is
$$
         \frac1W\sum_{|u|\le F-|I_0|}
             \frac{|W-\beta\cdot u|}{1+\exp(|W-\beta\cdot u|)}=O(\nu a).
$$
For $|W-\beta\cdot u|\le\nu W/20$ each summand is at most $\nu/20$ times the occupation. Above that window in log weight there are at most $2n$ sites with exponentially small errors. Below the window the summand is at most $C\exp(-\nu(W+\beta\cdot u)/1000)$, summable by (5) and $O(1+X/\nu)$ on axis two. On every other unmarked line and **every marked line**, the average price is $O((1+\log R)/W)$ by the geometric bound and (5) at $l=1/2$, using $\beta/(e^\beta-1)\lesssim-\log(1-e^{-\beta/2})$. Changing moment targets back to $\lambda_i$ costs $O(t(c+t))=o(\nu a)$. Thus $\mathcal C_t\le n_*+O(\nu a)$. This contradicts (8) of the main proof by (6). The asserted bound on $W$ follows.

## 3. Sizes and comparison of the caps

Let $L$ be the sum of first weights. Include all marks, including zero, using $z_I x^u p_+^i p_-^j/(i!j!)$ at cap $F-|I|+j-i$. Thus the zero-mark part uses first powers even at exterior sites. Put
$$
                 L_\infty= A(1-x)^{-1}Y e^\rho .
$$
The following estimates hold at $P_0$.
$$
 \begin{gathered}
      a/R\lesssim U\lesssim a/\sqrt R,\qquad
            \beta_3\gtrsim R^{-3},\quad 0\le W<\Lambda^{65},\quad
                       |v_j|\le W+2\eta\Lambda,\\
      \frac{a e^W}{C(1+W)R}\le L\sim L_\infty\lesssim a e^W,\qquad
                p_i\sim D_i/L\quad(i\in\mathcal B),\qquad
                      \rho\lesssim R^4(1+W)e^{-W}.                            \tag{7}
 \end{gathered}
$$
Further, $N_T$ denoting the count outside the unmarked symmetric sites with all later scalar exponents zero, we have
$$
                         N_T\gtrsim a/R,\qquad
                    \alpha N_T\gtrsim(1+W)R^{1/10}.                           \tag{8}
$$

For $W>0$ we have the scalar bounds already and $L\gtrsim e^W X$ on $I_0$. When $W=0$, if $z_{I_0}\ge1/2$ the unmarked axis at $I_0$ gives $X\lesssim\sqrt B$ as before. Otherwise count weights lie within factors two of first weights. At least half the count uses later exponents plus positive marks totaling at most $a/4$ by (3) and (6) of the main proof. On those lines the scalar mean is at least a constant times $\min(a,X)$, giving $X\lesssim B/a$. At $W=0$ we also have $B\lesssim XL$. Indeed on an unmarked line of starting weight $u$ the scalar moment at level $l\ge1$ is bounded by $l u e^{-\alpha l}/(1-e^{-\alpha l})\lesssim X u e^{-\alpha l/2}$. Summing up to any cap gives at most $O(X)$ times its sum of first weights. The marked case follows by conditioning. Thus $L\gtrsim a/\sqrt R$.

Always $L\lesssim n e^W$ by comparison with occupations. At $W=0$ the mass of first weights outside the inner third, meaning $|u|+i+j>a/3$ for scalar tuple $u$ and marks $i,j$, is at most $O((B+tq+D_{\rm L})/a)=O(a/R)=o(L)$. At $W>0$ the marked part outside the inner third costs at most the same, and the unmarked part has unrestricted mean degree $O(X+tR)=o(a)$ by (4). Thus there too the inner third accounts for $1-o(1)$ of $L$. When $W=0$ and $\beta_3\le1$, the first weights on lines meeting the inner third give $q+t\gtrsim L\min(a,1/\beta_3)$ using the unmarked occupation lower bound of half the first weight and the marked geometric means. This proves the missing bound on $\beta_3$ in (7).

Deleting one mark shows that $D_i$ equals $p_i$ times the corresponding first-weight sum with cap shifted down by one for $+$, up by one for $-$. These sums include the inner third. This first gives the upper bound on $\rho$. The independent geometric and Poisson distributions in $L_\infty$ now have total mean degree $O(X+t R^3+\rho)=o(a)$. Thus $L$ and the two shifted sums are all asymptotic to $L_\infty$, proving the mark estimates. If $|v_j|>W+1$, the weights opposite the maximizing bit have count bounded by twice their first weights. This gives $b_j\lesssim L_\infty e^{-|v_j|}$, which by (6) of the main proof implies the bit bound.

When $W>0$, $N_T\ge n_*$ proves (8) by (4) if $(1+W)/\beta_3\ge R^{1/10}$. Otherwise the conditional mean on the third axis given a positive exponent is $O(1+R^{1/10})$ by translating the one-axis estimate. Hence $N_T\gtrsim q/R^{1/10}$ and (8) follows. When $W=0$ and $\beta_3\ge R^{-1/4}$ the same conditioning gives $N_T\gtrsim q/R^{1/4}$, which suffices. Otherwise adding a third unit in the inner third gives $N_T\gtrsim L$. For $z_{I_0}<1/2$ use $L\gtrsim a$ and otherwise $L\gtrsim X/\beta_3$. This finishes (8).

### 3.1. Perturbations and diagonals

Use Euclidean balls of radius $4a^{-d}$ in log coordinates about $P_0$, with $d$ as in (7) of the main proof, and the same real parts at arbitrary phases. Put $\alpha'=\Re s/a$. The unrestricted absolute first-weight sum stays within a factor $1+o(1)$ of $L_\infty$ by (7), since its log change is at most $O(a^{-d}(1+tR^3+m+\rho))$. In particular
$$
     \left(\sum_I |z_I|\right)
           \prod_{i=3}^t(1-|x_i|e^{\alpha'})^{-1}
                       \exp((|p_+|+|p_-|)e^{\alpha'})
                       \lesssim (1+W)R e^W .                                  \tag{9}
$$
Here the shifts cost $o(1)$ in the log by $\alpha\lesssim (1+W)R/a$. On the complex balls the finite first sums including shifts by one remain relatively $1+o(1)$ times $L_\infty$. This follows by summing absolute derivatives at the largest radii using the unrestricted first moments, and the real estimates. We use these observations also with $F+e$.

For a diagonal of new terms at $F+l$ with $1\le l\le e$, determine the second exponent from $|u|=F+l-|I|+j-i$. Relative to (9) this costs at most $\exp(-\alpha'(F-m))$ since the positive marks and later axes were shifted there. Consequently the absolute log cost of changing the two products $P_F$ and $\exp(A_F)$ at their added sites is bounded by
$$
                      C e (1+W)R e^W\exp(-\alpha'(F-m)).                       \tag{10}
$$
Here $e$ is the integer cap change. Each added unmarked monomial is small since its modulus is at most $\exp(W+o(1)-\alpha'(F-m))$. The logarithm in (10) refers to the added factors themselves, so no branch of an unmarked log on arbitrary phases is needed. By (4) of the main proof and (7)–(8) here,
$$
   \mathcal E=C e(1+W) R e^W\exp(-\alpha'(F-m))=o(1),\qquad
        \mathcal E \exp(\alpha' r_0)=o(1)
                  \quad(0\le r_0\le F-N_T/3).                                 \tag{11}
$$
Indeed $\alpha' m=o(1)$ and $R^{1/10}\gg 1+\log R$. The bounds allow any fixed constant $C$.
