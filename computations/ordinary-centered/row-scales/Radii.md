# The saddle with several sizes of rows

Local research draft. We analyze $[s_\lambda]h_n[h_d]$ for $n\to\infty$, $d\to\infty$, $d=O(n)$, with a fixed upper bound on the number of parts. This note selects the positive radii in a coefficient integral. [Integration](Integration.md) treats the phases.

## 1. Regimes along a subsequence

Pass to a subsequence on which $\lambda$ of size $nd$ has fixed length. Its bounded parts form a fixed final partition $\beta$ after a further subsequence. Write the remaining parts as $\alpha_1,\ldots,\alpha_w$, all tending to infinity. Put $\mu_i=\alpha_i/n$. By taking finitely many further subsequences one can arrange the following.

* In the first group $H=\{1,\ldots,h\}$ the ratios $\alpha_i/(nd)$ tend to $x_i>0$. There is at least one such row by bounded length, and $\sum_{i\in H}x_i=1$.
* In $M$ one has $\mu_i\to\infty$ but $\mu_i/d\to0$. Group together indices whose $\mu_i$ have finite positive limiting ratio. Give all members of a group the same scale $D_i$, the $\mu$ of its first member. Write $m_i=\lim\mu_i/D_i>0$.
* In $L$ one has $\mu_i\to m_i\in(0,\infty)$.
* In $P$ one has $\mu_i\to0$ but $\alpha_i\to\infty$. Use groups of comparable $\mu_i$ as for $M$. Give all members the common scale $p_i$ of the first member, and write $m_i=\lim\mu_i/p_i>0$.

All groups are consecutive by ordering. Scales in successive groups of the same kind have ratio tending to zero in the direction of decreasing size. Put
\[
                    W=d^{h-1}\prod_{i\in M}D_i .
\]
Our assumption throughout is $W/n\to\infty$. This is equivalent along the subsequence to
$\prod_{i\ge2}(1+\lambda_i/n)/n\to\infty$,
since the factors from $H$ after the first are comparable to $d$ and the other factors not in $M$ are bounded. All constants may depend on the chosen subsequential limits. No rates are assumed for scale separation.

## 2. A generating function and the bounded rows

Use $X$ of length $w$ and $Y$ of length $\ell(\beta)$. For a scalar variable $z$ define
\[
 \begin{split}
  \mathcal P_d(z,X)&=\prod_{|k|=d}(1-zX^k)^{-1},\\
  \mathcal R_d(z,X)&=[s_\beta(Y)]\,
       \prod_{i,j}(1-Y_j/X_i)\ \mathcal P_d(z,X,Y).
 \end{split}                                                       \tag{1}
\]
The products for $\mathcal P$ use all weak compositions into the number of letters indicated. Put $b_i=\alpha_i+w-i$ for $i\le w$, and $\Delta(X)=\prod_{i<j}(X_i-X_j)$. Then exactly
\[
                 [s_\lambda]h_n[h_d]
                         =[z^n X^b]\,\Delta(X)\mathcal R_d(z,X).   \tag{2}
\]
Here $X^b$ uses the vector of shifted upper parts. Indeed apply the ordinary Weyl alternant on $X,Y$ to the multiset generating product. The cross factors are $\prod_{i,j}(X_i-Y_j)$. Removing $\prod_i X_i^{\ell(\beta)}$ from the alternant and the requested monomial leaves precisely the product in (1) and the staircase in (2). The $Y$ extraction contributes the lower alternant. These operations are on homogeneous components.

For the top group write $E=\{\sum_{i\in H}t_i=0\}$. Use a scalar $v$ and coordinates $t\in E\oplus\mathbb R^{w-h}$ to set
\[
 \begin{array}{ll}
        z=(n/W)e^v,& X_i=e^{t_i/d}\quad (i\in H),\\
        X_i=e^{t_i/D_i}\ (i\in M),&
        X_i=e^{t_i}\ (i\in L),\qquad
        X_i=p_i e^{t_i}\ (i\in P).
 \end{array}                                                       \tag{3}
\]
Initially take bounded real parameters with $t_i<0$ on $M,L$, staying a fixed distance from zero there. Uniform estimates below hold on compact subsets and on sufficiently small complex neighborhoods. Write $u=(v,t)$ and
\[
   \Phi(u)=n^{-1}\log\mathcal P_d(z,X)
               =n^{-1}\sum_{j\ge1}z^j h_d(X^j)/j .
\]
The variables satisfy $\max |zX^k|=O(n/W)=o(1)$ since the largest letter has modulus at most $e^{C/d}$.

## 3. Limits of the potential

Define
\[
   F(u)=\frac{e^v}{(h-1)!}\mathbb E e^{\sum_{i\in H} t_i U_i}
           \prod_{i\in M}(-t_i)^{-1}\prod_{i\in L}(1-e^{t_i})^{-1},
\]
where $U$ is uniform on the simplex of $h$ parts and equals $(1)$ if $h=1$. The function $F$ is independent of $t_P$. Write $u_0=(v,t_H,t_M,t_L)$ and treat the **letters** $X_i$ on $P$ for now as independent complex variables $y_i$. On a fixed small closed polydisk about zero in these letters,
\[
           \Phi(u_0,y)\longrightarrow F(u_0)\prod_{i\in P}(1-y_i)^{-1}.
                                                                    \tag{4}
\]
The convergence is uniform locally with derivatives of every fixed order. In particular after setting $y_i=p_i e^{t_i}$,
\[
             \Phi\to F,\qquad p_i^{-1}\partial_{t_i}\Phi
                                      \longrightarrow F e^{t_i}\quad(i\in P).
                                                                    \tag{5}
\]

To prove (4), first use the $j=1$ term. Summing the exponents on $M,L,P$ without a total constraint gives products of geometric sums. Under absolute weights their total mass is $O(\prod_M D_i)$ and their total degree divided by $d$ tends to zero in normalized first absolute moment since $D_i=o(d)$. At any remaining degree $d-l$ with $l=o(d)$ the contribution from $H$ divided by $d^{h-1}$ tends to the simplex expectation divided by $(h-1)!$, by the composition Riemann sum. It is uniformly bounded at all degrees up to $d$, and zero for negative degree. For $h=1$ it is identically one at nonnegative degrees, since $t_H=0$. The geometric factors on $M$ divided by $D_i$ tend to $-1/t_i$. Splitting the sums at a cutoff $o(d)$ above the mean scale proves (4) for $j=1$, also for complex variables by the same absolute bounds. The same limit holds for $h_{d-l}(X)/W$ at each fixed $l\ge0$, omitting the factor $e^v$. For $j\ge2$ we have $|h_{d-l}(X^j)|\le C^j W$ by taking a supremum over the $H$ monomials and summing the geometric bounds on the other groups. Hence their contribution to $\Phi$ is $O(n/W)$. Uniform holomorphic convergence on slightly larger neighborhoods gives the derivative statements. The bounds $C^j W$ hold for unrestricted angular arguments of the letters at the chosen real radii.

For later use expand $\Phi$ in $y$ about zero. Its coefficients of $y_i$ converge to $F$, and the higher coefficients are bounded by $C^{1+|\nu|}$ on compact neighborhoods in $u_0$, by Cauchy's estimates on the fixed polydisk. Derivatives in $t_P$ therefore cost at most a constant times the product of the $p_i$ over the distinct indices differentiated. This bound persists after any fixed number of $u_0$ derivatives and when arbitrary phases are added on $P$.

## 4. Existence of a real saddle

We solve
\[
      \nabla\Phi(u)
            =\nabla\left(v+\frac1n\sum_i b_i\log X_i\right),       \tag{6}
\]
in the coordinates of (3), using Euclidean gradient on $E$ and the ordinary coordinates elsewhere. Divide each equation in $P$ by $p_i$. The limiting equations on $u_0$ are $F=1$, the simplex mean equation for $x_H$ in $E$, $-1/t_i=m_i$ for $i\in M$ and $e^{t_i}/(1-e^{t_i})=m_i$ for $i\in L$. For the simplex equation the strict convexity and coercivity argument of [Saddle, Section 1](../tilted-rows/Saddle.md) applies in dimension $h$, with no equation when $h=1$. The scalar $v$ then sets $F=1$. On $P$ the equation is $e^{t_i}=m_i$. Indeed the staircase corrections in the right side of the divided equations are $O(1/(n p_i))=o(1)$.

The Hessian $F''$ on $u_0$ at this real solution is positive definite. The log Hessian of $F$ is positive on all directions other than the scalar $v$ by the tilted simplex covariance, the terms $1/t_i^2$ on $M$ and geometric variances on $L$. The gradient square term restores strict positivity in the scalar direction. The full limiting Jacobian after dividing the equations is block triangular with the additional diagonal entries $m_i>0$ on $P$. By (4)–(5) the divided equations converge in $C^1$ to these equations on a fixed neighborhood. Thus (6) has a real solution tending to the limiting one. For example subtract the new residual multiplied by the inverse limiting Jacobian at the root from the identity map. On a sufficiently small fixed ball this is a contraction mapping the ball into itself for large $n$. This real solution minimizes $\log\mathcal P_d-n\log z-\sum b_i\log X_i$ on its real domain in the indicated coordinates by convexity in the logarithms. The domain consists of $zX^k<1$ and is convex in those coordinates.

Let $C_P$ be diagonal, identity on $u_0$ and $\sqrt{p_i}$ on each coordinate of $P$. Then
\[
           C_P^{-1}\Phi''(u)C_P^{-1}
                    \longrightarrow F''(u_0)\oplus
                                   \operatorname{diag}(F e^{t_i})_{i\in P}
                                                                    \tag{7}
\]
locally on complex neighborhoods of the limiting solution. This follows from the coefficient bounds after (5). On real compact sets in the parameter domain the limiting matrix is uniformly positive definite.

## 5. Extracting the final bounded parts

At the radii in (3), factor
\[
                    \mathcal R_d=n^{|\beta|}\mathcal P_d\,A_n(u).
\]
The analytic amplitude $A_n$ in a neighborhood of the saddle converges to
\[
                F^{|\beta|}\frac{f^\beta}{|\beta|!},               \tag{8}
\]
where $f^\beta$ is the number of standard tableaux of the fixed shape (one for the empty shape). In particular it is bounded above and below by positive constants at the real saddle. It remains bounded when all phases are varied freely.

Indeed set $Y_j=y_j'/n$ in (1), keeping only terms through total degree $|\beta|$ in $y'$. The logarithm of the ratio of the two multiset products has degree-one term
$(z/n) h_{d-1}(X)\sum_j y_j'$, whose coefficient tends to $F$. Every term of degree $l\ge2$ in this finite list is bounded by $O(n^{1-l})$ by the formula
\[
   \sum_{j\ge1}\frac{z^j}{j}
     \sum_{k=1}^{d} h_{d-k}(X^j) h_k((y')^j)n^{-jk}
\]
and $|h_{d-k}(X^j)|\le C^jW$. All these bounds hold on the phase torus as well. The contraction factors have coefficients tending to those of one, since $n\min_i |X_i|\to\infty$ even on $P$. Exponentiate in the finite degree range and use $[s_\beta]h_1^{|\beta|}=f^\beta$. This proves (8), with analytic convergence also when the small letters have arbitrary phases since they tend to zero.

