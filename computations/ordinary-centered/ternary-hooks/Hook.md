# Ordinary Foulkes multiplicities with an arbitrary hook below the second row

Research draft of 23 December 2026. The proof and its earlier project inputs await independent mathematical review. Work in characteristic zero and stable dimension.

## 1. Result

For $a<b$ and $\lambda\vdash ab$ write
$$
              S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$

**Theorem 1.** There is an absolute $a_0$ such that for every $b>a\ge a_0$,
$$
     \boxed{\quad \lambda=(A,B,q,1^{N-3}),\quad N\ge3,\quad A\ge B\ge q\ge1
                             \quad\Longrightarrow\quad S\le T .\quad}         \tag{1}
$$
Thus the third row, height and gap are all unrestricted. Equivalently, in this range it suffices that $\lambda_4\le1$. For at most two rows equality follows by symmetry of the Gaussian polynomial. The onset in (1) is unspecified. Nothing here handles arbitrary fourth and subsequent parts.

The [column allowance](../tail-prefix/Prefix.md#1-a-column-allowance-with-an-explicit-coefficient) already permits $q-1\le(2-\epsilon)a$ in this family. The [exterior boundary calculation](../ternary-edge/Edge.md#1-comparison-and-plan) permits arbitrary $q$ when $b-N\le\epsilon a/(\log a)^5$. The main issue here is that $b-N$ may be comparable to $a$ even when $N=o(a)$.

**Method.** Remove the first column and keep the number of missing rows exactly. This gives one product choosing distinct letters and another choosing a multiset. The gain from an additional outer factor is exactly the operation of excluding the unit letter from the multiset. We compare this gain with the effect of deleting high degrees. The multiset can be strongly concentrated on its cheapest letter. We fix its size before integrating the other variables and use a variance bound for its two exponent sums. The distinct letters supply a local Gaussian estimate. A separate argument checks the rational factors from extracting highest weights, including the poles crossed when the missing rows outnumber the present rows.

### 1.1. A strict comparison on sequences

Throughout put
$$
  M=B-1,\quad Q=q-1,\qquad X=M/N,\quad Y=Q/N,\quad \rho=N/(XY)
$$
when $Q>0$. For $\xi\ge1$ let $F_j(\xi)$ be the minimum of $\sum(v+\xi i)$ over sets of $j$ distinct pairs of nonnegative integers. The $j$th cheapest cost is $c_j=F_j-F_{j-1}$, counting ties and taking $F_0=0$.

**Proposition 2.** Suppose $a\to\infty$, $b/a\to1$, $3\le N\le a$ and
$$
  Y\to\infty,\qquad Y=o(X),\qquad X=o(N),\qquad a/N=O(Y),\qquad
                         \rho\to\rho_0\in[0,9/2].                            \tag{2}
$$
At $\rho_0=0$ assume $a=O(N)$. At $\rho_0=9/2$ assume, uniformly for $X/(4Y)\le\xi\le4X/Y$,
$$
                       M+\xi Q\ge F_N(\xi)+a-o(N).                           \tag{3}
$$
Then $T>S$ eventually. More precisely, the proof compares the gain and loss from each of the steps in Section 2. The absolute loss divided by the gain tends to zero.

### 1.2. Deduction of Theorem 1

Suppose $S>T$ along a sequence with $a\to\infty$. By Pieri $N\le a$. The [relative gap](../relative-gap/Ratio.md#1-main-assertion-and-inputs) and [second row](../quadratic-second/Second.md#1-result-and-outline) results give $b/a\to1$ and $B=o(a^2)$. Thus $A\sim a^2$. The first column allowance cited above gives $q\ge(2-o(1))a$. By the [first row estimate](../binary-minors/Minors.md#1-the-first-row) and [redistribution](../redistribution/Comparison.md#1-the-proposed-bound), with $L=\log a$,
$$
                   q+N-3<a^{9/5}L^5,\qquad B\gtrsim a^2/L^2.
$$
In particular $Q=o(M)$.

Put $W=(MQ)^{1/3}$. By the [leading row estimate](../arbitrary-leading-rows/Scale.md#1-statement) with three retained rows, $N\gtrsim\min(a,W)$. Indeed $B-a-1>q$ eventually, so its two cut rows have lengths $B-a-1,q$. The positive root there is at least $((B-a-1)q)^{1/3}$ by evaluating the product without cutting off factors below one. The tail size is $N-3$. It follows that
$$
            X/N=M/N^2\lesssim M/a^2+M/W^2
                       = M/a^2+(M/Q^2)^{1/3}=o(1).
$$
Since $S>0$, [the distinct pair bound](../ternary-exterior/Exterior.md#2-the-discrete-minimum) at base one gives $(M+N/2)(Q+N/2)\ge2N^3/9$. Therefore $Y\to\infty$ and $\rho\le9/2+o(1)$. Also $a/N=O(Y)$ since $Q\gtrsim a$. Pass to a subsequence with a limit of $\rho$. When $\rho_0=0$ we must have $a=O(N)$ since $W/N\to\infty$.

The diagonal partition with the same tail is legal as $B+q+N=o(a^2)$. At $\rho_0=9/2$, we have $\xi\asymp X/Y=o(X)$ in (3) and $c_N(\xi)\asymp X$. For the upper bound take a rectangle with side counts $\lceil\sqrt{N\xi}\rceil,\lceil\sqrt{N/\xi}\rceil$, and for the lower bound observe that at most $(1+t)(1+t/\xi)$ pairs have cost at most $t$. The [finite comparison at base one](../ternary-exterior/Exterior.md#3-a-finite-comparison-just-above-the-discrete-minimum) now forces $M+\xi Q\ge F_N+a-c_N$. This is (3), since $X=o(N)$. Proposition 2 contradicts failure and proves Theorem 1. $\square$

## 2. Separating an outer increment from a change of cap

We now prove Proposition 2. For $n\ge N$ let $P(n,c)$ be the multiplicity for outer degree $n$, inner degree $c$ and the same tail $(B,q,1^{N-3})$, adjusting the first row to give size $nc$. All partitions used below are legal for large indices since $B+q+N=o(a^2)$ by (2). Multiplication by a pure highest vector of weight $(c)$ in $\operatorname{Sym}(\operatorname{Sym}^c)$ gives $P(n+1,c)\ge P(n,c)$.

Let $g=b-a$. Use $R=\min(g,\lfloor N/3\rfloor)$ steps and split $g$ into $R$ positive integers as evenly as possible. In each step increase the outer degree by one and lower the inner degree by the assigned integer $d$. Starting at $(a,b)$ leads to $(a+R,a)$, after which multiplication reaches $(b,a)$. Each step has endpoints $(n,c+d)$ and $(n+1,c)$, with
$$
 k=n+1-N\ge1,\qquad c\ge a,\qquad k\le a-2N/3,\qquad
               d=O(1+a/N),\qquad n,c\sim a .                                \tag{4}
$$
The abbreviation $k$ always counts missing rows at the new outer degree. Compare
$$
        G=P(n+1,c)-P(n,c),\qquad D=P(n,c+d)-P(n,c).
$$
We will prove $G>0$ and $|D|=o(G)$ for **every** sequence of selected steps. This suffices by choosing a bad step if one exists.

### 2.1. The coefficient identities

Use alphabets and products
$$
 \begin{aligned}
 \mathcal H_c&=\{x^v u^i: v,i\ge0,\ v+i\le c\},\qquad
                \mathcal H_c^+=\mathcal H_c\setminus\{1\},\\
 V_c(z)&=\prod_{m\in\mathcal H_{c-1}}(1+z m),&
 W_c(y)&=\prod_{m\in\mathcal H_c}(1-y m)^{-1},\qquad W_c^+=(1-y)W_c,\\
 \Delta&=(1-x)(1-u)(1-u/x),&
 C(z,y)&=\prod_{\tau\in\{1,x,u\}}(1+y\tau/z)^{-1}.
 \end{aligned}                                                              \tag{5}
$$
Write $H_j=h_j[\mathcal H_c]$, $H_j^+=h_j[\mathcal H_c^+]$. Thus $H_j$ here counts multisets of size $j$, with the dependence on $c,x,u$ understood. Coefficient extraction in $y$ initially means expansion at zero.

From the [mixed identity](../mixed-center/Mixed.md) or [the exterior formula](../ternary-edge/Edge.md#2-exact-coefficients) at base one,
$$
             P(n,c)=[z^N y^{n-N}x^M u^Q]\,\Delta C V_c W_c.                  \tag{6}
$$
Indeed the missing rows give a column of length $n-N$ in the negative alphabet. Apply the involution interchanging elementary and complete functions to that alphabet and specialize it to a single variable. A site can use at most one deficit letter since any higher complete function becomes a vanishing elementary function. With the single letter the exterior choice becomes a multiset by exterior Cauchy. The contraction factors become reciprocal factors $1/(1+\tau t)$ for the new letter $t$. Substitute $t=y/z$, which separates the two counts. Equivalently (6) is the coefficient of $x^M u^Q$ in
$$
     \Delta\sum_{j=0}^{n-N}(-1)^j h_j[1,x,u]\,
                         e_{N+j}[\mathcal H_{c-1}] H_{n-N-j}.
$$
In particular, setting $J=V_{c+d}W_{c+d}/(V_c W_c)$, we get
$$
 \begin{aligned}
  G&=[z^N y^k x^M u^Q]\,\Delta C V_c W_c^+,\\
  D&=[z^N y^{k-1}x^M u^Q]\,\Delta C V_c W_c (J-1).
 \end{aligned}                                                              \tag{7}
$$
The quotient $J$ is a product on added diagonals and $J-1$ has nonnegative coefficients.

### 2.2. Crossed poles

We may take the $z,y$ circles on either side of any of the three moduli $|z|=|y\tau|$, avoiding equality. For $G$ take $|y|<1/\max(|x|,|u|)$, and for $D$ take $|y|<1$. Here $0<|u|<|x|<1$. To justify this, first enlarge $z$ while moving $y$ out from zero and maintaining $|z|>|y|$. Then adjust $z$ on its own. An apparent pole at $y=1$ is cancelled in $W_c^+$.

At $z=-y\tau$, the residue in logarithmic measure of $z^{-N} C V_c W_c$ contains, apart from the power $(-y\tau)^{-N}$ and the two remaining crossing factors, the product
$$
         \prod_{m\in\mathcal H_c\setminus\tau\mathcal H_{c-1}}(1-ym)^{-1}.
$$
For $G$ include $1-y$ and cancel the unit factor when necessary. The other two factors of $C$ at this residue have denominators $1-\tau'/\tau$. Multiplying by $\Delta$ leaves a Laurent polynomial of bounded degree. At $\tau=x$ the product has no $x$, so the exponent $M$ cannot occur after $x^{-N}$. At $\tau=u$ use $Q$ in the same way. At $\tau=1$ each remaining letter has total degree $c$ in $x,u$. After extracting $y$ it would give total degree at least $c(n-1)-O(1)$, whereas $M+Q=o(a^2)$. For $D$ apply this argument separately at $c$ and $c+d$. Thus all crossed residues vanish after the remaining extractions. This cancellation is related to the [transposed column argument](../column-profile/Profile.md#3-transposition-and-moving-the-circles).

## 3. Radii and the multiset distribution

Put $x=e^{-\alpha}, u=e^{-\beta}$. We choose a stationary point of
$$
             \Phi=\alpha M+\beta Q-N\log z+\log V_c(z)+\log H_k^+.             \tag{8}
$$
The three variables are $\log z,\alpha,\beta$. We give the two parameter ranges here, then establish the estimates needed for the choice. Compact boxes in positive coordinates stay bounded away from zero. Constants can depend on the sequence limits and the boxes.

* When $\rho_0<9/2$, called the regular case, take
$$
     z=\rho e^w,\quad \alpha=s/X,\quad\beta=t/Y,\quad K=N .
$$
We use compact boxes in $s,t>0$, $w\in\mathbb R$.
* When $\rho_0=9/2$, called the boundary case, take
$$
 \begin{gathered}
 z=e^w,\qquad 1\le w\le X^{3/4},\qquad 1/5\le s,t\le1/2,\\
 \alpha=sw/X,\quad\beta=tw/Y,\qquad U=1/\alpha,\qquad K=UY\asymp N/w .
 \end{gathered}
$$
Here $U\to\infty$, $K\gtrsim N^{1/4}$. We will have $w\to\infty$ at the minimum.

In both ranges $\alpha\to0$, $\beta/\alpha\to\infty$, $c\alpha\to\infty$ and $x>u$. In particular the largest letter of $\mathcal H_c^+$ is $x$. By (2), $Y<X<N$ eventually, $a=O(NY)$, and $N$ controls all the other integer parameters by fixed powers.

### 3.1. Conditioning on exactly $k$ letters

Give a multiset with occupation numbers $L_m$ summing to $k$ probability $\prod m^{L_m}/H_k^+$ at positive $x,u$. Write $V,I$ for the sums of the two exponents in this multiset. In particular $V$ here is a random integer, distinct from the product $V_c$.

For a positive alphabet $\mathcal B$, $h_j[\mathcal B]$ is log concave in $j$ since $h_j^2-h_{j-1}h_{j+1}=s_{(j,j)}\ge0$. For different letters $m,l$ the joint probability of $L_m\ge r,L_l\ge s'$ is
$$
                    m^r l^{s'} H^+_{k-r-s'}/H^+_k ,
$$
by deleting copies. Negative indices mean zero. Log concavity bounds this probability by the product of the marginal probabilities. Thus different occupancies have nonpositive covariance. For any deterministic real coefficients $b_m$, split them into their positive and negative parts to obtain
$$
            \operatorname{Var}\Big(\sum b_m L_m\Big)
                       \le 2\sum b_m^2\operatorname{Var}(L_m).                \tag{9}
$$
By adding $r$ copies of $x$ we have $\Pr(L_m\ge r)\le(m/x)^r$. Also $h_j[\mathcal B]\ge h_1[\mathcal B]h_{j-1}[\mathcal B]/j$ by counting choices of a distinguished letter, so we may use $(k m/H^+_1)^r$ instead. A tail bound $\Pr(L_m\ge r)\le p^r$ with $0\le p<1$ gives $\mathbb E L_m\le p/(1-p)$ and $\operatorname{Var}(L_m)\le2p/(1-p)^2$, by summing the first and second moments.

**Lemma 3.** In the regular case,
$$
                  \operatorname{Var}(V/X)+\operatorname{Var}(I/Y)=O(N).
                                                                            \tag{10}
$$
In the boundary case,
$$
 \begin{aligned}
  \mathbb E[\alpha(V-k)+\beta I]&=O(U(1+Y/w)),\\
  \operatorname{Var}(\alpha V+\beta I)+\operatorname{Var}(I/Y)
                              &=O(U(1+Y/w))=O(K).                            \tag{11}
 \end{aligned}
$$

**Proof.** For $m=x^v u^i$ let $e_m=\alpha(v-1)+\beta i$. This is zero only at $x$, and is positive elsewhere in $\mathcal H_c^+$. It dominates a constant times $\alpha|v-1|+\beta i$ for all large indices. We have
$$
                  \sum e_m L_m=\alpha(V-k)+\beta I.
$$
By the first tail estimate with $p=e^{-e_m}$, the summands bounding its mean and variance in (9) are at most $C e^{-e_m/2}$, omitting the zero cost letter. The same variance bound applies separately with weights $\alpha(v-1)$ or $\beta i$. The geometric sum is $O(\alpha^{-1}(1+\beta^{-1}))$. This proves (11) and proves (10) when $\rho_0>0$.

When $\rho_0=0$, $k=O(N)$ and $H_1^+\asymp XY$. Indeed the cap deletes an exponentially small relative mass since $c\alpha\to\infty$ and $\beta>\alpha$, and the unit letter is negligible. Now $k/H_1^+=O(\rho)=o(1)$. The second tail estimate and (9) give a bound by a constant times
$$
                    \rho\sum_{v,i\ge0} x^v u^i ((v/X)^2+(i/Y)^2)
                              =O(\rho XY)=O(N),
$$
as required. $\square$

## 4. Existence of the stationary point

### 4.1. The regular case

Uniformly on compact boxes we have
$$
 \frac{\log V_c}N=\frac{\mathcal I(\rho e^w)}{\rho st}+o(1),\qquad
            \mathcal I(z)=\int_0^\infty v\log(1+z e^{-v})\,dv.                 \tag{12}
$$
Use the integral on the quadrant with mesh $1/X,1/Y$. After division of the summand by $\rho$, the integrable bound is $C e^{-c_1(v/X+i/Y)}$ for a fixed $c_1>0$. This works even when $\rho\to0$, with limit $e^w/(st)$ in (12). The cap is negligible by $c/X\to\infty$.

For $0<\rho_0<9/2$ add $N\log\rho$ to (8) and divide by $N$. The multiset contribution is at least $-k\alpha/N$, which tends to zero, using $H_k^+\ge x^k$ and $a/N=O(Y)=o(X)$. At $s=t=1,w=0$ it is bounded above by an absolute multiple of $XY/N$ by summing
$$
              \log H_k^+\le\sum_{m\in\mathcal H_c^+}-\log(1-m)
                        \lesssim XY .
$$
For the last inequality, sum the logarithmic series over the full quadrant with the origin removed. At power $j$ the geometric sum without the origin is at most $1/(j\alpha)+1/(j\beta)+1/(j^2\alpha\beta)$ by $1/(e^v-1)\le1/v$.

The remaining limiting function
$$
                  s+t-w+\mathcal I(\rho_0 e^w)/(\rho_0 st)
$$
has compact sublevel sets. The sum before subtracting $w$ is at least $3(\mathcal I(\rho_0 e^w)/\rho_0)^{1/3}$ by the arithmetic-geometric mean inequality. As $w\to+\infty$, $\mathcal I(\rho_0 e^w)\sim w^3/6$ by integrating the positive part of $w+\log\rho_0-v$ and bounding the error by $e^{-|w+\log\rho_0-v|}$. The resulting coefficient of $w$ exceeds one. For $w\to-\infty$ the term $-w$ suffices. With $w$ bounded the positive terms bound $s,t$ above and away from zero. Choose a fixed box with limiting boundary values above the trial upper bound by at least two. Its exact minimum is interior eventually.

For $\rho_0=0$ pass to a subsequence with $k/N\to l<\infty$. For letters at most one, putting $H=H_1^+$,
$$
                   H^k/k!\le H_k^+\le H(H+1)\cdots(H+k-1)/k! .
$$
The lower bound follows by orderings and the upper one by bounding each power sum by $H$ in the exponential formula for complete functions. Here $H\sim XY/(st)$ on compact sets and $k^2/H=o(N)$. After also subtracting the constant $k\log(XY)-\log(k!)$ before division by $N$, the limiting function becomes
$$
                   s+t-w+e^w/(st)-l\log(st).
$$
It has compact sublevel sets, as seen by writing $w'=w-\log(st)$ and separating $e^{w'}-w'$ from $s-(1+l)\log s$ and $t-(1+l)\log t$. Again take a fixed box with an interior minimum. In both cases the change from $s,t,w$ to the three log radii is nonsingular, proving stationarity in (8).

### 4.2. The boundary case

Minimize (8) on the closed box in Section 3. Put $f_{vi}=w-\alpha v-\beta i$. As in [the sloping side estimate](../ternary-edge/Edge.md#6-an-interior-real-minimum),
$$
 \begin{aligned}
  \log V_c&=\sum_{v+i<c}(f_{vi})_+
                 +\sum_{v+i<c}\log(1+e^{-|f_{vi}|}),\\
  \sum_{v,i\ge0}e^{-c_1|f_{vi}|}(1+|f_{vi}|+i/Y)^j&\lesssim_{c_1,j} K
              \qquad(c_1>0,\ j\text{ a fixed nonnegative integer}).
 \end{aligned}                                                              \tag{13}
$$
Indeed $|f|\le r$ requires $i\le C Y(1+r)$ and gives at most $1+2rU$ integers $v$ per row. The first sum divided by $Nw$ is uniformly $1/(27st)+o(1)$ by the integral of $(1-sv'-ti')_+$ on the quadrant, using $XY/N\to2/9$ and $c/X\to\infty$.

For the multiset, uniformly
$$
            -\alpha k\le\log H_k^+\le C U(1+Y/w).
$$
Use the logarithmic bound of Section 4.1, with $1/\alpha=U\to\infty$ and $1/\beta=O(Y/w)$. Thus the lower error divided by $Nw$ is $O(a/(NX))=o(1)$, and the upper bound divided by $N$ tends to zero if $w\to\infty$. It follows that
$$
              \frac{\Phi}{Nw}\ge s+t-1+\frac1{27st}
                     +\frac{\sum_{v+i<c}\log(1+e^{-|f_{vi}|})}{Nw}-o(1).
$$
The first expression $s+t-1+1/(27st)$ is nonnegative, vanishing just at $s=t=1/3$. For bounded $w$ the additional sum divided by $Nw$ stays bounded below by a positive constant by using $v\le X$, $i\le Y$. At $s=t=1/3$ one can let $w\to\infty$ sufficiently slowly that $\Phi/N\to0$, multiplying the uniform Riemann sum error by $w$ and using (13). Consequently the minimizer has $w\to\infty$, $s,t\to1/3$.

We exclude $w=X^{3/4}$ by differentiating along $w$ at fixed $s,t$. Put $\xi=\beta/\alpha$. The first sum of (13) is homogeneous in $w$ and at least $Nw-\alpha F_N(\xi)$ since the $N$ cheapest pairs have cost $O(X)=o(c)$ as in Section 1.2. The derivative of the second sum costs $O(K/w)$ by (13). The derivative of $\log H_k^+$ is $-\mathbb E(\alpha V+\beta I)/w$ by direct differentiation. By (11) and (3) we obtain
$$
   \partial_w\Phi\ge \frac{s}{X}(M+\xi Q-F_N(\xi)-k)-O(K/w)
                \ \ge\ \frac{s}{X}(2N/3-o(N))-O(N/w^2)>0
$$
on this face, since $w^2=X^{3/2}$ and (4) holds. This proves stationarity also at the boundary.

## 5. The gain compared with the added diagonals

Fix minimizing radii as above and write
$$
        r_0=\min(1,\rho),\qquad
        \eta=d\,(z+r_0)(1+\beta^{-1})x^c .
$$
We will use
$$
                  \eta x^{-k}=o(1),\qquad H_{k-1}/H_k^+\le (1+o(1))x^{-k}.
                                                                            \tag{14}
$$

In the regular case $\rho_0>0$ we have $\alpha N\asymp Y$, and $d=O(Y)$ by (2), (4). When $\rho_0=0$, $d=O(1)$ and $(z+r_0)(1+\beta^{-1})\asymp \rho Y=N/X\to\infty$, while $\alpha N\asymp N/X$. Thus in both cases the first estimate follows from $c-k\ge2N/3$ in (4). At the boundary $\alpha N\asymp wY$ absorbs $z=e^w$ and every fixed power of $Y$, proving the same claim.

Let $H'_j=h_j[\mathcal H_{c-1}]$. For $1\le j\le k$ the three ratios $H'_{j-1}/H'_j,\ H_{j-1}/H_j,\ H^+_{j-1}/H^+_j$ are $O(r_0)$. Adding the largest letter proves this for $\rho_0>0$ and the distinguished letter bound of Section 3.1 proves it for $\rho_0=0$. Hence for a fixed sufficiently large $C_0$ and $R_0=C_0 r_0$,
$$
       H_{k-1}\le H'_{k-1}\prod_{v+i=c}(1-R_0 x^v u^i)^{-1}
                        \le H'_{k-1}\exp(O(\eta)).
$$
Indeed a diagonal of degree $j$ has mass at most $x^j/(1-u/x)\lesssim (1+\beta^{-1})x^j$, since $\beta/\alpha\to\infty$. All factors converge in this product, even if $R_0>1$. But $x\mathcal H_{c-1}\subseteq\mathcal H_c^+$, so $H_k^+\ge x^k H'_k\ge x^k H'_{k-1}$. This proves (14). The same diagonal estimate gives
$$
                      0\le J(z,R_0)-1=O(\eta)                                \tag{15}
$$
with $x,u$ evaluated at the real radii. We may enlarge the fixed $C_0$ whenever needed.

## 6. Three angles from the distinct letters

Use $\psi,\phi,\theta$ for the arguments of $z,u,x$, respectively, and primes for phased evaluations. We write $p=(p_1,p_2,p_3)$ for scaled angles and $J_0$ for the absolute Jacobian from $p$ to the original angles. In the regular case use
$$
           p=(\psi,Y\phi,X\theta),\qquad J_0=1/(XY).
$$
Take each original angle in $[-\pi,\pi]$. In the boundary case use
$$
      p_3=U\theta,\qquad p_2=Y(\phi-(\beta/\alpha)\theta),\qquad
                  p_1=\psi+w p_3,\qquad J_0=1/(UY).
$$
Take $|p_1|\le\pi$, $|p_2|\le\pi Y$, $|p_3|\le\pi U$. At fixed $\theta$ this just shifts complete angular periods of the other two variables. A site $(v,i)$ has phase $p\cdot d_{vi}$ with
$$
         d_{vi}=(1,i/Y,v/X)\quad\text{or}\quad(1,i/Y,-f_{vi}),
$$
respectively. In complex phases below $\mathrm i$ denotes the imaginary unit.

**Lemma 4.** For some $c_2>0$,
$$
        |V_c(z')|/V_c(z)\le \exp(-c_2 K\min(1,|p|^2)).                         \tag{16}
$$
The Hessian of the negative log modulus at the origin is $K\Sigma$ with $c_2\operatorname{Id}\le\Sigma\le C\operatorname{Id}$. The third derivatives in $p$ of the local complex logarithm of the product are $O(K)$ on a fixed small ball.

**Proof.** In the regular case use $X\le v\le2X$, $Y\le i\le2Y$ inside the cap. Each factor gives a loss of log modulus at least a constant times $\rho(1-\cos(p\cdot d_{vi}))$, by squaring its modulus. The normalized sum of $1-\cos$ dominates a fixed multiple of $\min(1,|p|^2)$. Indeed the two geometric sums have normalized moduli $O(1/|p_j|)$ when the corresponding $|p_j|$ for $j=2,3$ is large. On compact sets use integration on $[1,2]^2$, with a strictly positive loss except at $p=0$. Near the origin use the positive definite Gram matrix of $1,i/Y,v/X$ in the limit. Since $\rho XY=N$, this proves (16) and the Hessian lower bound. For the upper and derivative bounds, on bounded scaled coordinates all factors stay away from zero near zero angles. For the remaining sites $z x^v u^i$ is small. Summing $C \rho x^v u^i(1+v/X+i/Y)^3$ gives $O(N)$.

At the boundary the proof of [Lemma 3 for the sloping side](../ternary-edge/Edge.md#7-integration-along-the-sloping-side) applies with the present $U,Y,K$ and cap $c-1$. To specify the hypotheses, $U,Y\to\infty$ and $X=o(c)$, so for $0\le i\le Y/2$ the $2U+O(1)$ consecutive values of $v$ with $|f_{vi}|\le1$ are present. Their phase loss is bounded below by a constant times $1-\cos(p\cdot d_{vi})$. For large $|p_3|$ the normalized sum of exponentials in $v$ is $O(1/|p_3|)$. For bounded $p_3$ the average of $\exp(-\mathrm i f_{vi}p_3)$ in each row approaches the same integral on $[-1,1]$ uniformly in $i$. This permits the geometric sum bound in $i$ for large $|p_2|$. The compact region uses the Gram matrix and integral on $[0,1/2]\times[-1,1]$. This proves the lower bounds. The second and third log derivatives of a site are bounded by $C e^{-|f_{vi}|}(1+|f_{vi}|+i/Y)^3$ near zero angles, by factoring out the growing exponential for large positive $f$. Now use (13). $\square$

In both cases $\Delta(x,u)\asymp\alpha\min(1,\beta)^2$ and
$$
                      \Delta(x',u')/\Delta(x,u)=1+o(1)
                              \qquad (|p|\le K^{-2/5}).                     \tag{17}
$$
Indeed $\theta=O(\alpha |p|)$ and $\phi=O(\beta |p|)$ modulo full periods, and $\beta-\alpha\sim\beta$. For large $\beta$ use $\beta e^{-\beta/2}=O(1)$. The global cost of this ratio and the volume in $p$ are polynomial in $N$. The estimate (16) off that ball absorbs every such polynomial.

## 7. Taking the multiset coefficient in the presence of crossings

The factor $C$ in (5) has alternating coefficients and can have poles between the initial and preferred circles. Here we keep it through an estimate of the $y$ integral, using Section 2.2 to justify the radii. For $G$ and $D$, respectively, let
$$
 \begin{aligned}
     B_G(p)&=\int C(z',y')\, (W_c^+)'(y')\,(y')^{-k}\,\frac{d\omega}{2\pi},\\
     B_D(p)&=\int C(z',y')\, W'_c(y')\,(J'-1)\,(y')^{-(k-1)}
                                                     \frac{d\omega}{2\pi},
 \end{aligned}
$$
with $y'=y e^{\mathrm i\omega}$, $-\pi\le\omega\le\pi$. The radii $y$ can differ. In (7) these expressions are integrated against $\Delta' V'_c$ and the remaining monomials. The integrals above alone need not be equal to their initial formal coefficients at a changed radius.

**Lemma 5.** After passage to a subsequence, the radii can be chosen so that on $|p|\le K^{-2/5}$,
$$
    B_G(p)=c_* H_k^+(x',u')+o(H_k^+(x,u)),\qquad
          |B_D(p)|\lesssim \eta H_{k-1}(x,u),\qquad c_*\asymp1,\ c_*>0.       \tag{18}
$$
Here $c_*$ can depend on the index of the sequence. On the whole angular domain the corresponding absolute bounds by $H_k^+$ and $\eta H_{k-1}$ hold up to polynomial factors in $N$.

### 7.1. A convergent expansion

When $w\to\infty$ at the boundary, $z\to\infty$. At either multiset degree the geometric expansion of $C$ can then be used on small $y$ circles. For the gain, the contribution after its constant term in absolute value is at most
$$
          H_k^+\sum_{j\ge1}\binom{j+2}{2}(R_0/z)^j=o(H_k^+)
$$
by the ratios of Section 5. For the loss also expand $J-1$ by nonnegative coefficients and bound it at $R_0$ by (15), giving $O(\eta H_{k-1})$.

In the regular case with $k=o(N)$, the same proof works. For every $j\le k$ the two multiset ratios are $O(k/(XY))=o(z)$ by Section 3.1. Use this smaller bound in the expansion of $C$, retaining $R_0$ for $J-1$. This gives (18) with $c_*=1$ in both situations.

### 7.2. The remaining regular case

We may pass to $k\gtrsim N$. For either multiset alphabet $\mathcal B$ write $j=k$ or $k-1$, respectively, and $W(y)=\prod_{m\in\mathcal B}(1-ym)^{-1}$. Choose the positive $y$ below the first pole so that
$$
                    \sum_{m\in\mathcal B}\frac{ym}{1-ym}=j .                 \tag{19}
$$
The left side increases from zero to infinity. Here $y\asymp r_0\asymp z$, since $\sum m\asymp XY$, $j\gtrsim N$, and when $\rho_0=0$ also $j=O(N)$. For the lower bound use $1-ym\ge1/2$ if $y\le1/2$, and for the upper bound use both the first pole and $y\sum m\le j$.

The numbers $P_l=y^l h_l[\mathcal B]/W(y)$ give the distribution of the sum of independent geometric variables with parameters $ym$. Its mean is $j$, and its variance $\sigma^2=\sum ym/(1-ym)^2$ is at most $j+j^2$. We need two elementary estimates,
$$
   P_j\gtrsim (1+\sigma)^{-1},\qquad
   \int |W'(y')|/W(y)\,\frac{d\omega}{2\pi}
                         \lesssim\frac{\log(2+\sigma)}{1+\sigma}.            \tag{20}
$$
In the integral $W'$ denotes the generating function evaluated at the phased letters. For the first bound, concavity of the linear interpolation of $\log P_l$ gives $\log P_j\ge\sum_l P_l\log P_l$. The entropy is at most $\log(C(1+\sigma))+1$, by comparison with the probability proportional to $\exp(-|l-j|/(1+\sigma))$ on nonnegative integers. This comparison follows immediately by Jensen applied to the logarithm of the ratio of probabilities.

For the second estimate each geometric factor in the modulus ratio is
$$
                   (1+2v_m(1-\cos(\omega+\omega_m)))^{-1/2},
             \qquad v_m=ym/(1-ym)^2 ,
$$
where $\omega_m$ is the phase from $x',u'$. Apply Hölder with exponents $\sigma^2/v_m$. After taking this power the factor is at most $(1+2\sigma^2(1-\cos(\omega+\omega_m)))^{-1/2}$ by Bernoulli's inequality. Integration over one period costs $O(\log(2+\sigma)/(1+\sigma))$ by the quadratic lower bound on $1-\cos$ on $[-\pi,\pi]$. This proves (20).

Perturb $\log y$ downwards by at most $N^{-8}$ to stay at distance at least $N^{-10}$ from all three log moduli of the crossing poles. This is possible by deleting three intervals. The probabilities at $j$ change by a factor $1+o(1)$ since $j=O(a)=O(N^2)$ and the original mean bounds the log derivative of $W$ throughout this change. The new variance is comparable with $\sigma^2$ since $1-ym\ge1/(1+j)$ originally. Thus (20) still applies with the perturbed radius. The modulus of $C$ now costs at most a fixed power of $N$ everywhere, while $|J'-1|\le C_1\eta$ by (15), increasing $C_0$ there if necessary. This proves the global claims in the lemma.

On the central ball in $p$, take $|\omega|>N^{-1/4}$. On $X\le v\le2X$, $Y\le i\le2Y$, all induced phases $\omega_m$ are $O(N^{-2/5})$ and $ym\asymp\rho$, bounded away from one on this rectangle. Thus $|W'(y')|/W(y)\le e^{-c_3\sqrt N}$ there by multiplying the modulus losses of the geometric factors. This absorbs the global polynomial costs, including the inverse of $P_j$.

On the remaining arcs, $C(z',y')=C(z,y)+O(N^{-1/4})$ uniformly and $C(z,y)\asymp1$ is positive. By (20), the integrated error, divided by $h_j[\mathcal B]$, costs $O(N^{-1/4}\log N)$ for the gain and $O(\eta N^{-1/4}\log N)$ for the loss. With $C$ frozen, extend the integrals back to the whole circle using the same off-arc bound. For the gain we obtain $C(z,y)H_k^+(x',u')$. For the loss, take absolute values coefficient by coefficient after freezing $C$. Use $H_{k-1-t}\le R_0^t H_{k-1}$ and (15) to get the bound $O(\eta H_{k-1})$ without the logarithm. This last step matters if $\alpha N$ grows very slowly. This proves Lemma 5. $\square$

## 8. A positive average of Gaussian values

Use the three-angle integrals of Section 7 at the stationary point. Define
$$
         \mathcal A=\Delta x^{-M}u^{-Q}z^{-N}V_c(z) H_k^+\,J_0 K^{-3/2}.
$$
All factors here are at positive radii. From (16)–(18), integrating $|B_D|$ with the other factors gives
$$
            |D|\lesssim\mathcal A\,\eta H_{k-1}/H_k^+=o(\mathcal A)            \tag{21}
$$
by (14). Outside $|p|\le K^{-2/5}$ the exponential in (16) absorbs all polynomial factors, including the inverse of the central volume $K^{-3/2}$. For the gain the same bounds show that the absolute error from the replacement in (18) is $o(\mathcal A)$.

It remains to prove that the principal term of $G$ is positive on this scale. Let $Z$ be the sum of the vectors $d_{vi}$ of Section 6 over independently selected pairs with $v+i<c$, each selected with probability $zx^v u^i/(1+zx^v u^i)$. Let $L_*$ be the phase vector of an independent multiset of size $k$ with the law of Section 3.1. Thus in the two cases, respectively,
$$
               L_*=(0,I/Y,V/X)\quad\text{or}\quad
               L_*=(0,I/Y,\alpha V+\beta I).
$$
The characteristic functions at $p$ are exactly $V'_c/V_c$ and $H_k^+(x',u')/H_k^+(x,u)$. By stationarity of (8), the phase of the inverse monomial $(z')^{-N}(x')^{-M}(u')^{-Q}$ cancels the linear phase $p\cdot\mathbb E(Z+L_*)$. Indeed its three unscaled counts are $N,Q,M$ in the order $z,u,x$, and the angle changes are linear. The logarithmic derivatives of the two positive generating functions give precisely the respective means.

Put $\zeta=(L_*-\mathbb E L_*)/\sqrt K$. Lemma 3 gives $\mathbb E|\zeta|^2\le C$. By Lemma 4 the centered characteristic function of $Z/\sqrt K$ differs from $\exp(-v^{\mathsf T}\Sigma v/2)$ by $o(1)$ uniformly on compact sets of its argument $v$. The Taylor remainder in the exponent is $O(|v|^3/\sqrt K)$ there. Both functions have uniform Gaussian upper bounds in modulus for $|v|\le K^{1/10}$, the image of the central ball under $v=\sqrt K\,p$. The characteristic function of $\zeta$ has modulus at most one. We can therefore use (17), extend the Gaussian integral to $\mathbb R^3$, and integrate the Gaussian against this characteristic function, with total error $o(1)$ after normalization. This yields
$$
             \boxed{\displaystyle
       \frac{G}{\mathcal A}=
        \frac{c_*}{(2\pi)^{3/2}\sqrt{\det\Sigma}}\,
           \mathbb E\exp\left(-\tfrac12\zeta^{\mathsf T}\Sigma^{-1}\zeta\right)
                +o(1).}                                                      \tag{22}
$$
The expectation is bounded below by a positive constant by Jensen and the bound on the second moment, since the eigenvalues of $\Sigma$ are bounded above and away from zero. No limiting distribution for $\zeta$ is needed. Thus $G\asymp\mathcal A>0$ eventually. With (21) this proves Proposition 2, and completes the argument for (1). $\square$

## 9. An example with a short column and a large gap

For integers $a\to\infty$ let $l=\lfloor\log a\rfloor$, and set
$$
 \begin{gathered}
    N=\lfloor a/l^{1/3}\rfloor,\qquad b=a+\lfloor a/l^{1/6}\rfloor,\\
    M=\lfloor a^2/l\rfloor,\qquad Q=3a,\qquad
             \lambda=(A,M+1,Q+1,1^{N-3}),\qquad|\lambda|=ab .
 \end{gathered}
$$
Then $X\sim a/l^{2/3}$, $Y\sim3l^{1/3}$, $\rho\to1/3$ and $(b-a)/N\to\infty$. In particular (2) holds, so $T>S$ eventually. The number of missing rows is asymptotic to $a$, the first-column allowance of Section 1 is exceeded, and $N$ has the same order as $(MQ)^{1/3}$. The positive comparison in (22) permits grouping the change of inner degree even at this height.

The boundary condition (3) has mathematical content. At $\rho\to9/2$ the [complete triangles](../ternary-exterior/Exterior.md#6-exact-equalities-with-the-limiting-product) have $S=T=1$. Their least cost is attained exactly for a slope in the range in (3). They illustrate why the weak conclusion in Theorem 1 needs a separate argument near the minimum.
