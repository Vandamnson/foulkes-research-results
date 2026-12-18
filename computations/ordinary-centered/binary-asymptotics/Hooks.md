# Hook tails at all heights for large first parameter

Research draft, 13 December 2026. Independent review pending. Characteristic zero. This concerns ordinary multiplicities. We use the exact formula in [Examples.md](Examples.md) and the elementary estimates on Gaussian polynomials in [Growing-tails.md](Growing-tails.md), Section 5, called G below.

**Theorem.** There is an absolute $a_0$ such that whenever $a_0\le a<b$ and
\[
      \lambda=(A,B,2,1^{k-1})\vdash ab,\qquad 1\le k\le a-2,
\]
the target multiplicity in $h_b[h_a]$ is at least the source multiplicity in $h_a[h_b]$. If $b\ge a+2$ the difference is strictly positive exactly when
\[
                           B\ge a+\binom{k}{2}.
\]
The comparison at $b=a+1$ holds for every $a\ge3$. If $k>a-2$ the source vanishes by the length bound from horizontal Pieri. The onset in the theorem is not computed.

## 1. Two expressions for one polynomial

Use ordinary uncentered notation
\[
 [j]_q=1+q+\cdots+q^{j-1},\qquad
 g(i,j)=\prod_{v=1}^i\frac{1-q^{j+v}}{1-q^v}.
\]
Set $d=b-a$, $x=a-k-1\ge1$, $y=b-k-1=x+d$, $S=a+y=b+x$ and $D=ab-2a-k^2-1$. On undoing the centering in the hook formula of Examples, the multiplicity difference is
\[
       [q^K](1-q)P(q),\qquad
       K=B-a-\binom k2\le D/2,
\]
where $P$ is the symmetric polynomial of degree $D$ given by
\[
\begin{split}
 P &= \frac{[d]_q[b-1]_q}{[a]_q}\ g(b,x)g(k-1,y)                 \tag{1}\\
   &= [k]_q\big(g(k,x)g(a,y-1)-q^d g(k,y)g(b,x-1)\big).         \tag{2}
\end{split}
\]
Indeed (1) follows by factorial cancellation, and (2) by $[b]_q[y]_q-q^d[a]_q[x]_q=[d]_q[S]_q$. In particular the quotient in (1) causes no poles in $P$. At $d=1$ the formula simplifies to $g(a+1,x)g(a-k,k-1)$, which has nonnegative first differences through its center by binary representation theory.

Assume henceforth $d\ge2$. For $0\le K<b-1$ the answer is exactly
\[
       [q^K]\ \frac{[d]_q\,g(k-1,y)}{1-q^a}
                  \prod_{i=2}^{x}\frac1{1-q^i}.                    \tag{3}
\]
The omitted numerator factors of (1) all start beyond this range. For $x\ge2$ the terms at zero and one in $[d]_q$ together with parts of size two give every degree. For $x=1$ and $a\ge4$, the Gaussian is positive at every index from zero to $(a-3)(d+1)$ by the rectangle partition interpretation. Since $(a-3)(d+1)+d\ge a$, the scalar denominator fills all remaining indices. Thus (3) is strictly positive for $a\ge4$.

We only have to consider $b-1\le K\le D/2$. Suppose there are failures along a sequence $a\to\infty$. Passing to a subsequence, either $y\to\infty$ or $x,y$ are fixed. In particular we do not require a polynomial bound on $b$.

## 2. Both parameters growing in at least one Gaussian

Suppose $y\to\infty$. Write $r=e^{-t}$, $t\ge0$, and put
\[
         L=\min(a,y,1/t),\qquad M=\min(b,1/t).
\]
Use $1/0=\infty$. Let $V=g(b,x)g(k-1,y)$ and denote the mean and variance of its exponents at $r$ by $\mu(t),\sigma^2(t)$, i.e. minus the first derivative and the second derivative of $\log V(e^{-t})$. Consider $t=0$ and other $t=o(1)$, so $L\to\infty$.

One Gaussian in $V$ has larger parameter comparable to $b$ and smaller parameter comparable to $\min(a,y)$. Indeed use $g(b,x)$ if $x\ge\min(a,y)/4$. Otherwise $k-1=a-x-2$ is comparable to $a$ and $k-1+y=b-2$, so use $g(k-1,y)$. For the other Gaussian the larger parameter is at most $b$ and the smaller at most $\min(a,y)$. The variance and Taylor estimates of G, (14), therefore give
\[
 \sigma^2\asymp LM^2,\qquad
 \frac{V(r e^{i\theta})}{V(r)}
   =\exp\{i\mu\theta-\sigma^2\theta^2/2+O(LM^3|\theta|^3)\}
                   \quad (|\theta|\le c/M).                       \tag{4}
\]
Only upper bounds are needed on the second Gaussian, valid also for bounded smaller parameter or the constant polynomial. Fix $c>0$ sufficiently small so the modulus in (4) is at most $\exp(-c'\sigma^2\theta^2)$.

For $F=P/V$ use (1). Each geometric sum $[j]_q$ with $1\le j\le b$ varies from its value at $r$ by a relative $O(M|\theta|)$ on this arc. This follows by bounding the mean of its exponents at $r$ by $\min(j,1/(e^t-1))$. Hence $F(q)/F(r)=1+O(M|\theta|)$ there, after reducing $c$.

### A uniform bound away from the arc

For any fixed integer $J\ge0$ we claim
\[
 \int_{c/M\le|\theta|\le\pi}(1+\sigma|\theta|)^J
               \frac{|P(r e^{i\theta})|}{P(r)}\,\sigma\,d\theta=o(1).
                                                                    \tag{5}
\]
In (2), the two unsigned summands at $r$, divided by $P(r)$, equal
\[
       \frac{[b]_r[y]_r}{[d]_r[S]_r},\qquad
       r^d\frac{[a]_r[x]_r}{[d]_r[S]_r},
\]
both $O(L+1)$. In fact $[y]_r/[d]_r\le 1+[x]_r$. In the first summand use $g(a,y-1)$ for decay. In the second use $g(b,x-1)$ if $x\ge\min(a,y)/4$, and $g(k,y)$ otherwise. Each selected factor has larger parameter $p\asymp b$ and smaller parameter $s\asymp\min(a,y)$, for large $a$. All other factors have normalized modulus at most one.

For each selected factor, the argument of G, (15), gives normalized modulus at most
\[
             C(L+1)\exp(-c_1 L)\qquad (c/M\le|\theta|\le\pi).      \tag{6}
\]
Here we detail the change from the prefactor $p+s+1$ in G. The independent Bernoulli sum there has mode $s$ and variance $O(L)$. For $st\le1$ the expectation is $O(s)$ by summing the odds $r^{j+1-s}(1-r^s)/(1-r^{p+1})$ over $0\le j<p+s$ and using $s\le p$. At $t=0$ this estimate uses the limit. For $st>1$ the odds are comparable to $\exp(-(j+1-s)t)$, and the variance is bounded by $C\sum_j\exp(-|j+1-s|t)=O(1/t)$. Chebyshev gives probability at least $1/2$ on $O(1+\sqrt L)$ consecutive integers, and the mode has probability at least the average there. The rest of the argument in G is unchanged.

If $M\le L^{10}$ then (6) proves (5). Otherwise it suffices for the range $|\theta|\le L^4/M$ after changing variables to $\sigma\theta$. For $M>L^{10}$ we have $s\asymp L$, and for larger angles use the identity
\[
        g(p,s)=h_s(1,q,\ldots,q^p)
          =\frac1{s!}\sum_{\pi\in S_s}
                   \prod_{\text{cycles }C\text{ of }\pi}[p+1]_{q^{|C|}} .
\]
At $r$ the identity permutation gives a lower bound $(c_2 M)^s/s!$. On the circle a singleton cycle contributes at most $C/|\theta|$, since $|1-r e^{i\theta}|\gtrsim|\theta|$. Any larger cycle contributes at most $C M$. There are at most $(s-f)/2$ such cycles when $f$ singletons are used. The normalized modulus is therefore bounded by
\[
       (C L)^s\left((M|\theta|)^{-s}+M^{-s/2}\right).
\]
Setting $u=M|\theta|$, it suffices to integrate the first term with weight $(1+u)^J$ from $L^4$ to infinity and the second up to $\pi M$, with at most a polynomial loss in $L$ from the change of variables and the ratios in (2). Both tend to zero even with that loss, since $s\asymp L$ and $M>L^{10}$. This proves (5).


### Extracting a single first difference

Let $u=D/2-K$, $\sigma_0=\sigma(0)$. Note $D-\deg V=2d-2$, and $b=o(\sigma_0)$ since $\min(a,y)\to\infty$. For $0\le u\le\sigma_0$ work at $t=0$ and center the polynomial at $D/2$. It is real and even on the unit circle after removal of this phase. By (4) and the estimate on $F$, uniformly on bounded $w=\sigma_0\theta$,
\[
    e^{-iD\theta/2}P(e^{i\theta})/P(1)
                 =e^{-w^2/2}+o(1).
\]
Indeed the difference in centering is $d-1=o(\sigma_0)$. By the exact sine identity G (17), writing $v=(u+1/2)/\sigma_0$ and using (5) with $J=2$,
\[
     [q^K](1-q)P
       =\frac{P(1)(u+1/2)}{\sqrt{2\pi}\,\sigma_0^3}
                         \big(e^{-v^2/2}+o(1)\big)>0               \tag{7}
\]
eventually. The scaled sine product is bounded by $w^2$, so the error is relative even for $u=0$.

For $u>\sigma_0$ choose $t>0$ with $\mu(t)=K$. This is possible and unique since $\mu(0)-K=u-d+1\ge\sigma_0/2$ eventually and $\mu$ decreases strictly to zero. Each Gaussian mean is at most $\sum_{j\ge1}j/(e^{jt}-1)\le C/t^2$, by integration. Hence $K\ge b-1$ forces $t=o(1)$. We have $t\sigma(t)\gtrsim1$ since either $bt\ge1$ and $tM=1$, or the variance along $[0,t]$ is comparable to $\sigma_0^2$ and its integral is at least $\sigma_0/2$. In the coefficient integral, on bounded $w=\sigma(t)\theta$, the phase-corrected ratio $e^{-iK\theta}P(q)/P(r)$ tends uniformly to $e^{-w^2/2}$. The extra factor
\[
            \frac{1-q}{1-r}=1-\frac{i r w}{(1-r)\sigma(t)}+o(1)
\]
has bounded linear coefficient, and the odd part integrates to zero. Its absolute value is $O(1+|w|)$ on the entire circle. Thus (4) and (5) give
\[
          [q^K](1-q)P=
          \frac{r^{-K}P(r)(1-r)}{\sqrt{2\pi}\,\sigma(t)}
                        (1+o(1))>0                               \tag{8}
\]
eventually, as in G Section 7.2. This excludes any failing subsequence with $y\to\infty$.

## 3. A fixed number of missing rows and a fixed gap

Suppose $x,y$ are fixed and $d=y-x\ge2$. Here the number of factors controlling concentration can stay bounded. We give a direct calculation which retains the first nonzero order at the center.

Set $h=x+y\ge4$. Let $\mathcal U$ be the multiset obtained by adjoining the lists $1,\ldots,x$ and $1,\ldots,y$ and removing one copy of $d$. Let $\mathcal H$ consist of all the integers $k,\ldots,b+x$ except $a,b$. Because $k=a-x-1$ and $b\ge a+2$, cancellation in (1) gives
\[
       (1-q)P(q)=\frac{\prod_{j\in\mathcal H}(1-q^j)}
                        {\prod_{j\in\mathcal U}(1-q^j)} .
\]
The lists have sizes $h$ and $h-1$ respectively. Write $H=h^{-1}\sum_{\mathcal H} j=a+O(1)$, $U=\sum_{\mathcal U} j$, $Z=\prod_{\mathcal U}j$. Then
\[
                             D+1=h H-U.                           \tag{9}
\]

Let $p(n)$ be the coefficient of the reciprocal denominator alone, zero at negative indices. Uniformly for $|n|\le C a$ with $C$ fixed,
\[
             p(n)=\frac{(n+U/2)_+^{h-2}}{(h-2)!\,Z}
                                +O(a^{h-4}),                     \tag{10}
\]
where $v_+=\max(v,0)$. Indeed the expansion at one starts with
\[
 \frac{(1-q)^{1-h}}{Z}
       \left(1+\frac{U-(h-1)}2(1-q)+O((1-q)^2)\right).
\]
The top two polynomial terms of its coefficients give precisely (10). At every nontrivial root of unity the pole order is at most $\lfloor x/2\rfloor+\lfloor y/2\rfloor\le h-3$ for $h\ge6$. For $h=5$ the only pair is $(1,4)$ and the order is at most two. For $h=4$ the pair is $(1,3)$ with $d=2$, leaving $1,1,3$ and order at most one. Partial fractions thus give error $O(a^{h-4})$. The shift of the positive part at finitely many negative indices costs only $O(1)$.

Use inclusion-exclusion over the numerator. In the leading term of (10), all sums of $l$ distinct members of $\mathcal H$ can be replaced by $lH$ after summation, with error $O(a^{h-4})$. Their deviations are bounded and have sum zero for fixed $l$, and the derivative of $v_+^{h-2}$ on this range has Lipschitz constant $O(a^{h-4})$, also for $h=4$. Therefore
\[
       [q^K](1-q)P
         =\frac{H^{h-2}}{Z}\,f_h'\left(\frac{K+U/2}{H}\right)
                                  +O(a^{h-4}),                   \tag{11}
\]
where $f_h$ is the density of the sum of $h$ independent uniform variables on $[0,1]$. Indeed inclusion-exclusion on the unit cube gives
\[
           f_h(v)=\frac1{(h-1)!}
                 \sum_{l=0}^h(-1)^l\binom hl(v-l)_+^{h-1}.
\]

By symmetry and convolution, $f_h'(v)=f_{h-1}(v)-f_{h-1}(v-1)>0$ on $0<v<h/2$, by induction from the triangular density for two variables. For $h\ge4$ also $f_h''(h/2)=2f_{h-1}'(h/2)<0$. Thus $f_h'(v)\ge c_h(h/2-v)$ for $1/2\le v\le h/2$. The argument in (11) lies in this interval for all large $a$ by $K\ge b-1$ and (9), and its distance to $h/2$ is
\[
                   ((D+1)/2-K)/H\ \ge\ 1/(2H).
\]
The main term in (11) is at least a positive constant times $a^{h-3}$, which dominates the error even at the central coefficient. This excludes the remaining subsequence and proves the theorem.

The calculation uses the hook formula specific to one part two followed by ones. Additional parts two give sums of characters for which neither (1) nor (2) has been established here.

