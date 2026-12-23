# A uniform linear deviation bound across the change of parity in ordinary Foulkes multiplicities

Research draft of 23 December 2026. We work over the complex numbers. This argument and its project inputs await independent mathematical review.

## 1. Comparison and scope

Let $2\le s\le a<b$ and $\lambda\vdash ab$. Write
$$
                S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
For $\ell(\lambda)>a$ the source vanishes by Pieri and the ordinary inequality follows. In every statement below assume $\ell(\lambda)\le a$, including for the positivity assertions. Pad with zeros to $a$ rows and put
$$
 \begin{gathered}
    q=b-a,\quad d=s+q,\quad c=b+s=a+d,\quad
    g_j=\binom{2j-1}j,\quad \epsilon=(-1)^c,\\
    w=\sum_{i=1}^{a-s}|\lambda_i-c|,\qquad \eta=10^{-150}.
 \end{gathered}
$$
All logarithms are natural. The constants below allow substantial slack.

**Theorem 1.** Suppose that
$$
       b\ge e^{2000},\qquad d\le10^{-40} b^{1/4},\qquad
                      w\le\eta b,\qquad g_d\ge 5b/2 .               \tag{1}
$$
Then for either parity of $c$,
$$
                    T\ge e^{b/4}S,\qquad T>0 .
$$
If $g_s\ge5b/2$, then $S>0$ as well.

**Corollary 2.** Each of the following conditions suffices for $S\le T$ at every gap and both parities.

* An explicit range is
$$
                b\ge e^{2000},\qquad s\le10^{-41}b^{1/4},
                          \qquad w\le\eta b .                       \tag{2}
$$
* For some absolute $C$ and all sufficiently large $b$, a range with no upper bound on $s$ other than the displayed condition and $s\le a$ is
$$
                    a-s\ge C\log b,\qquad w\le\eta b .              \tag{3}
$$

The point of (3) is that the same positive fraction works for every number of short rows as long as at least $C\log b$ rows remain close to width $b+s$ in total. Its additional input is the project's earlier asymptotic variation estimate. The onset and $C$ in (3) are unspecified. Neither statement covers general partitions. The full ordinary conjecture remains open in this work.

At $g_s\le .9b$ the [Fermat construction](../fermat-lifts/Fermat.md#1-a-fixed-fraction-independent-of-the-number-of-short-rows) gives a much larger linear allowance. It uses source vanishing at odd $c$ for small gaps. The [previous result with both powers](../exterior-ground/Exterior.md#1-the-comparison) uses at most one extra letter per occupied site and assumes $w\le\sqrt b/100$. Here we retain all placements and both contraction and raising factors. A matrix integral gives a lower bound even when the short rows form a very uneven partition of linear size. Section 8 includes positive sources at odd $c$ and discusses overlap with other bounds.

## 2. An exact integral

Let $\delta$ be the last $s$ rows and $\sigma,\theta$ the positive deficits and excesses from $c$ on the first $a-s$ rows, in decreasing order. Write $h=|\sigma|$, $v=|\theta|$ and $e=|\delta|$. Under the size conditions of (1),
$$
                    h+v=w,\qquad e+v-h=sd,\qquad
                           e\le sd+w\le 2\eta b<c.                 \tag{4}
$$
The identity follows by taking areas. Use $(j,n)=(s,a)$ or $(d,b)$ for the source or target respectively. Pad $\delta$ to $j$ parts. We use $H=\mathbb C^j$ and $U(j)$ with Haar probability. If $M$ is a matrix with eigenvalues $x_i$, $h_k(M)$ means the complete symmetric function of the eigenvalues, zero for $k<0$, and $p_l(M)=\operatorname{tr}M^l$.

Let $z$ be a real number in $(0,1)$. Define a pure product and a remaining coefficient by
$$
 \begin{aligned}
 P_j(M)&=\prod_{|\alpha|=j}(1-\epsilon z x^\alpha)^{-\epsilon},\\
 F_j(M)&=[s_\sigma(Z)s_\theta(X)]\mathcal H_j(M;Z,X),\\
 \log\mathcal H_j
 &=\sum_{l\ge1}\frac1l\bigg(
 \epsilon^{l-1}z^l
   \sum_{\substack{u,t\ge0\\u+t>0}}
       h_{j+t-u}(M^l)h_u(Z^l)h_t(X^l)\\
 &\hspace{28mm} -p_l(M^{-1})p_l(Z)-p_l(M)p_l(X)-p_l(Z)p_l(X)
                                                  \bigg).          \tag{5}
 \end{aligned}
$$
Here $\alpha$ runs through weak compositions in $j$ coordinates. Tail series need only degrees through $(h,v)$. Write $f^\beta$ for the number of standard tableaux of shape $\beta$ and put
$$
           \Lambda=\frac{f^\sigma f^\theta}{h!v!},
           \qquad D_j(\delta)=s_\delta(1^j).
$$
The multiplicity at $(j,n)$ is exactly
$$
  z^{-n}\int_{U(j)}\det(M)^{-c}s_\delta(M)
                              P_j(M) F_j(M)\,dM .                  \tag{6}
$$

Indeed use the [rational Cauchy identity and site weights](../mixed-center/Mixed.md) after dualizing the site representation and twisting by $\det^c$. In the positive alphabet the first $j$ parts are $c-\delta_j,\ldots,c-\delta_1$, followed by $\sigma$. The negative alphabet has type $\theta$. The total number of letters needed is at most $n$, since $j+\ell(\sigma)+\ell(\theta)\le n$. The positive degree minus the negative degree at one site is $j$ and the site character is $\operatorname{sgn}^c$. Splitting the positive alphabet into core and $Z$ gives the single-site characters $h_{j+t-u}(M)h_u(Z)h_t(X)$. The symmetric or exterior generating series gives the first terms in (5) and the pure product. The Weyl factors between the two positive alphabets give $\prod_{i,k}(1-Z_k/x_i)$. The mixed Cauchy factors are $\prod_{i,m}(1-x_i X_m)$ and $\prod_{k,m}(1-Z_kX_m)$. These are exactly the three negative terms of the logarithm. The internal Weyl factors are accounted for by Schur extraction and integration. The core complement pairs with $\det^{-c}s_\delta$.

In particular, there is no separate coefficient contour in $z$. In site degree $k$ after the two extractions the scalar degree in the core is $jk+v-h$, also for terms using the three prefactors. Including $\delta$ and the determinant gives $j(k-n)$ by (4). Integration eliminates all $k\ne n$. At fixed tail degrees the remaining pure series is absolutely convergent on the unitary group for $z<1$.

## 3. Estimates on a space of matrices

For the lower bound take $b\ge e^{2000}$ and use parameters
$$
       .99b\le n\le b,\quad j\le10^{-40}b^{1/4},\quad
             r=g_j\ge 5b/2,\qquad z=\frac{n}{r+\epsilon n}.
                                                                    \tag{7}
$$
Then $0<z\le2/3$ and $.7b\le rz\le 2b$. In the upper bound alone we can use a smaller core at the same $z$. Set
$$
 \|A\|_*^2=|\operatorname{tr} A|^2+
       \left\|A-\frac{\operatorname{tr} A}{j}I\right\|_{\rm HS}^2,
        \qquad R=10^{-32}.
$$
The Hilbert–Schmidt norm is at most $\|A\|_*$. In the complex domain
$$
        \|A\|_*\le2R,\qquad
        \lambda_{\max}((A+A^*)/2)\le .01/j                           \tag{8}
$$
we will control the first four derivatives with no rank factor. The second bound is one-sided. A negative eigenvalue can have magnitude larger than $.01/j$. When holomorphicity is stated on the closed set (8), we mean holomorphicity on an open neighborhood. All the nonvanishing and convergence estimates used there have strict margins. Write
$$
             \mathcal N(f)=\sum_{k=0}^4\|D^k f\|_{\rm op}/k!
$$
at a given point, using the multilinear norm for $\|\cdot\|_*$, with absolute value for $k=0$. This is submultiplicative by Leibniz. The same holds for values in a normed algebra with submultiplicative norm.

**Lemma 3.** Let $r_m=\binom{m+j-1}m$, $m\ge0$. In (8) for $1\le l$ and $0\le k\le4$,
$$
   \|D^k h_m(e^{lA})\|_{\rm op}
            \le r_m e^{.01lm/j}\big(20l(1+m/j)\big)^k .             \tag{9}
$$
The derivative is with respect to $A$, including the exponential.

**Proof.** Let $L_m$ be the derived representation on $\operatorname{Sym}^m H$. For Hermitian $B$ with $\|B\|_*\le1$ the fourth power of the normalized Schatten 4-norm of $L_m(B)$ is the mean of $(\alpha\cdot x)^4$ for uniform compositions of $m$ and the eigenvalues $x$ of $B$. Subtract their mean to obtain $x^0$. As in the [composition calculation](../exterior-ground/Exterior.md#2-a-determinant-estimate-for-either-power), the fourth derivative of $\prod_i(1-t e^{u x_i^0})^{-1}$ at $u=0$ yields the bound
$$
 \mathbb E(\alpha\cdot x^0)^4
      \le\left(\sum_{l\ge1}l^3 p^l
           +3\left(\sum_{l\ge1}l p^l\right)^2\right)\|x^0\|^4
      \le 9(1-p)^{-4},\quad p=m/(m+j-1).
$$
Indeed the coefficient ratio for a shift by $l$ in $(1-t)^{-j}$ is at most $p^l$. Since $(1-p)^{-1}\le2(1+m/j)$ and the scalar part contributes at most $m/j$ to the norm, the normalized 4-norm is bounded by $10(1+m/j)$. Splitting a complex direction into its two Hermitian parts costs a factor at most two.

Now $h_m(e^{lA})=\operatorname{tr}\exp(lL_m(A))$. Each intervening exponential at time $t$ has operator norm at most $\exp(.01tlm/j)$ by the bound on the Hermitian part, as follows by differentiating a squared norm. The $k$th derivative is a sum over the $k!$ orders of the inserted directions, integrated over the time simplex of volume $1/k!$. This follows by expanding the exponential, or by iterating the derivative integral. Normalized trace Hölder with at most four inserted factors in normalized 4-norm and the exponentials in operator norm gives (9). $\square$

Write $G(A)=\log P_j(e^A)$ using the power series at $z=0$. By (9),
$$
         \|D^kG\|_{\rm op}\le 10^{11} b \quad (1\le k\le4)           \tag{10}
$$
since $r z\le2b$, $ze^{.01}<.7$ and $\sum_{l\ge1}l^3(.7)^{l-1}<600$. At zero we have, for Hermitian $B$ of trace $\tau$ and traceless part $B_0$,
$$
 DG(0)[B]=n\tau,\quad
 D^2G(0)[B,B]=n(1+\epsilon n/r)
            \left(\tau^2+\frac{2j}{j+1}\|B_0\|_{\rm HS}^2\right).
                                                                    \tag{11}
$$
To see this, diagonalize $B$ and differentiate each factor in $P_j$. The mean of $\alpha\cdot x$ is $\tau$. On traceless $x$ the second moment is $\frac{2j}{j+1}\|x\|^2$, from the coefficient of $t^j$ in $t(1-t)^{-j-2}$ divided by $r$.

## 4. Extracting both tail partitions

**Lemma 4.** In (7) and (8) with $w\le\eta b$ the function
$$
                         L(A)=\log\frac{F_j(e^A)}{\Lambda b^w}       \tag{12}
$$
has a single holomorphic determination real on Hermitian matrices, with
$$
        |L(0)|\le4w,\qquad
                 \|D^kL\|_{\rm op}\le10^{60} w\quad(1\le k\le4).
                                                                    \tag{13}
$$
Also on the entire unitary group, for the same $z$ and in any core dimension $2\le i\le j$ using degree $i$ at the ground sites,
$$
                       |F_i(M)|\le\Lambda b^w e^{40w}.              \tag{14}
$$

**Proof.** We give the estimates and the deletion argument explicitly. The underlying group algebra identity is the [disjoint subsets calculation](../disjoint-cycles/Subsets.md#2-the-disjoint-subsets). We need a fixed positive proportion of letters, with derivatives in matrix directions.

Expand (5) in power sums. At total tail degree $k\ge1$ the sum of $\mathcal N$ of the logarithm's coefficients is bounded by
$$
                              b(10^{12})^k.                         \tag{15}
$$
For a site term with $k=l(u+t)$, $m=j+t-u\ge0$, we have $r_m/r\le2^{(m-j)_+}\le2^k$, $lm/j\le2k$ and $l(1+m/j)\le 3k$. Thus (9) bounds its contribution by $2b\,2^k e^{.02k}(1+60k)^4$. There are at most $(k+1)^2$ choices. The power-sum coefficients of each $h_u(Z^l)$ are nonnegative with sum one. The three prefactor terms together cost at most $3j e^{.01k}(1+k)^4$ by differentiating the ordinary trace exponential. These estimates imply (15), for example using $k\le 2^{k-1}$. For (14) the absolute coefficient version of (15) follows directly by dimension bounds, as $g_i z\le2b$.

The two linear coefficients of (5) are
$$
        A_- = z h_{j-1}(e^A)-\operatorname{tr} e^{-A},\qquad
        A_+ = z h_{j+1}(e^A)-\operatorname{tr} e^A.
$$
Divide them by $b$ to get $a_\pm$. At zero they lie between $.3$ and $4$, by $r_{j-1}\ge r/2$, $r\le r_{j+1}\le 2r$ and $j/b<10^{-150}$. By (15) the changes in (8) are at most $2R\cdot10^{12}$. In particular the reciprocals and the logs with real values at zero have $\mathcal N$ at most $10^{54}$. For example at each point expand in the part with zero constant term through degree four. The geometric majorant for the inverse is $5\sum_{l=0}^4(5\cdot10^{12})^l$, and the log satisfies the same bound.

Scale each $Z$ variable by $1/A_-$ and each $X$ variable by $1/A_+$. Subtract $p_1(Z)+p_1(X)$ from the resulting logarithm, writing $c_{\rho,\nu}$ for the remaining coefficients of $p_\rho(Z)p_\nu(X)$. All terms now have degree at least two. Take $h$ red and $v$ blue labels. For a subset $B$ with $i$ red and $l$ blue labels let
$$
           W(B)=i!l!\sum_{\rho\vdash i,\ \nu\vdash l}
                       c_{\rho,\nu}\operatorname{Av}_B(\rho,\nu)
$$
in the group algebra of permutations preserving colors. The average of the indicated conjugacy class fixes the complement. Use the sum of absolute coefficients as algebra norm. For $k=|B|\ge2$,
$$
                  \mathcal N(W(B))\le k! K^k b^{1-k},
                             \qquad K=10^{67},                      \tag{16}
$$
by (15) and the reciprocal estimates.

For a set $I$ let $J_I$ be the sum over unordered families of disjoint subsets of size at least two in $I$ of the products of their $W$'s. Include the empty product. It is central in the group on $I$ by relabeling. On the full set its scalar on the irreducible of type $(\sigma,\theta)$ is denoted by $J$. Then
$$
                       F_j=\Lambda A_-^h A_+^v J.                  \tag{17}
$$
In fact, tracing permutations gives the Schur coefficient of their power sums by Frobenius. Expanding the exponential, the number of assignments of successive disjoint subsets supplies $h!v!$ divided by the subset color factorials and the unused color factorials. The former cancel the factors in $W$, and the latter give the exponential of the two removed linear terms. Ordering the subsets and dividing by the factorial of their number gives (17).

For $a\in I$ separate the term containing $a$ to obtain
$$
            J_I=J_{I\setminus\{a\}}+\sum_{B\ni a} W(B)J_{I\setminus B}.
$$
Inductively each smaller one-label quotient has inverse of $\mathcal N$ at most two. Consequently
$$
 \mathcal N\left(J_I J_{I\setminus\{a\}}^{-1}-1\right)
     \le\sum_{k\ge2}\binom{w-1}{k-1} k! K^k b^{1-k}2^{k-1}
     \le 8 K^2 w/b<1/2 .                                           \tag{18}
$$
Here $w\ge1$ if the recursion is used. The intermediate quotient with $k-1$ missing labels telescopes into smaller inverses in their given order. The inequality closes the induction by the geometric series in the norm of derivatives through order four. There is no commutativity assumption on overlapping subsets.

Along a fixed chain of corner removals, each scalar ratio is an eigenvalue on the corresponding smaller type by one-box branching. Its deviation from one satisfies (18), including the derivatives, by restricting to that fixed summand with a unitary realization of the permutation group. The sum of the near-one logs therefore gives $\mathcal N(\log J)\le16K^2w^2/b$. This and (17) give (13), allowing the factor $4!$ for derivative bounds. In particular all the scalar ratios are positive on the real Hermitian slice. If there are no labels take $J=1$.

For (14) instead scale both alphabets by $1/b$ and use all the coefficients of the logarithm, including the linear terms. The families now partition the whole label set into nonempty blocks. There are no unused labels, since we have not extracted a separate linear exponential. The norm of a subset of size $k\ge1$ is at most $k!(10^{12})^k b^{1-k}$. Thus the family sum in this version has norm at most $(2\cdot10^{12})^{|I|}$ by the deletion recursion without division, now summing over all blocks containing the distinguished label, since $\sum_{k\ge1} k2^{-k}(w/b)^{k-1}\le1$. Taking the scalar gives (14). $\square$

## 5. Localization on the unitary group

Let $M$ have eigenvalues $z_1,\ldots,z_j$ on the unit circle. Put
$$
          D=\mathbb E_\alpha(1-\Re z^\alpha)
$$
for the uniform ground composition. Then
$$
               |P_j(M)|/P_j(I)\le\exp(-bD/10).                    \tag{19}
$$
Indeed for $\mu=n/r\le.4$, the squared relative modulus of each factor of $P_j$ is $(1+2\epsilon\mu(1+\epsilon\mu)(1-\Re z^\alpha))^{-\epsilon}$. For the symmetric sign use $\log(1+x)\ge x/(1+x)$ and $1+x\le4$, and for the exterior sign use $1-x\le e^{-x}$. Sum and use (7).

**Lemma 5.** Outside the $j$ charts $M=\zeta e^{iB}$ with $\zeta^j=1$, $B$ Hermitian and $\|B\|_*\le R$, one has $D\ge10^{-6}R^2$.

**Proof.** Define $\bar z=j^{-1}\sum z_i$ and $V=\sum|z_i-\bar z|^2$. Choose a matching of the coordinates with $\lfloor j/2\rfloor$ pairs such that the sum $U$ of squared chord lengths on the matched pairs is at least $V$. This follows by averaging uniformly, since the total over all pairs is $jV$.

Condition on the sums of the two parts of $\alpha$ in each pair and on any unmatched part. Within each pair the split is uniform and the splits are independent. With positive pair sum the conditional characteristic factor has modulus at most $1-|z_i-z_k|^2/12$ for the pair $(i,k)$. Indeed group successive phases in pairs, leaving at most one phase over. At least two thirds of the terms are paired, and a two-phase average has modulus $\sqrt{1-|z_i-z_k|^2/4}$. The sum of squared chord lengths over pairs with positive pair sum is at most $U$ and has expectation at least $U/2$ since a given coordinate is positive with probability $j/(2j-1)$. Thus with probability at least $1/3$ this sum is at least $U/4$. It follows that
$$
          D\ge(1-e^{-V/48})/3\ge\min(V,1)/300.
$$

If $V<R^2/100$, take arguments relative to the phase of $\bar z$ and subtract their mean to obtain $x$ with $\sum_i x_i=0$ and $\|x\|^2\le8V$. Indeed the sum of squared chords to that phase is $2j(1-|\bar z|)\le2V$ and arc lengths are at most twice chord lengths. Reduce the common phase modulo $2\pi/j$ so the angles have the form $x_i+\tau/j$ up to a scalar $j$th root, where $|\tau|\le\pi$. Outside the charts, $\tau^2\ge .92 R^2$. The mean-zero first moment and the second moment in (11) give
$$
      D\ge1-\cos\tau-\|x\|^2\ge2\tau^2/\pi^2-.08R^2>10^{-6}R^2.
$$
For $V\ge R^2/100$ the preceding matching estimate suffices. $\square$

These charts are disjoint. Two short angle lifts of the same list would differ by a common scalar shift modulo $2\pi$, with the same integral adjustment in all entries since they are small. Their traces differ by a multiple of $2\pi$ smaller than $2\pi$, forcing equality. The integrand in (6) is unchanged under all these shifts by its scalar degrees. Using (14), (19), Lemma 5 and $|s_\delta(M)|\le D_j(\delta)$, the absolute integral outside the charts, after dividing by $D_j(\delta)\Lambda b^w$ and omitting $z^{-n}$, is at most
$$
                      P_j(I)\exp(40w-10^{-71} b).                  \tag{20}
$$

## 6. A matrix critical point

For a matrix $A$ near zero with eigenvalues $a_i$ put
$$
   J_0(A)=\prod_{i<k}\frac{\sinh((a_i-a_k)/2)}{(a_i-a_k)/2},
   \quad \rho_i=(j+1-2i)/2,\quad
   B_\delta=\operatorname{diag}(\delta_i+\rho_i).
$$
This product and its log at one are holomorphic on $\|A\|_*<1/4$, including repeated eigenvalues. Indeed expand each logarithm in even powers and sum over pairs to obtain a series of symmetric polynomials in the eigenvalues. On that ball the log has modulus at most $j^2$ by the series for $\sinh$. Cauchy's estimate on polydiscs of radius $1/32$ in up to four unit directions gives derivative bounds $10^8 j^2$ in (8).

For Hermitian $B$ the orbital identity is
$$
  \frac{s_\delta(e^{iB})}{D_j(\delta)}J_0(iB)
       =\int_{U(j)} e^{i\operatorname{tr}(B U B_\delta U^*)}\,dU .   \tag{21}
$$
This follows from the [Harish-Chandra–Itzykson–Zuber integral formula](https://terrytao.wordpress.com/2013/02/08/the-harish-chandra-itzykson-zuber-integral-formula/) and the Weyl alternant, as in [the earlier orbital calculation](../random-corners/Fourier.md#1-exact-characteristic-functions). Dividing the determinant formula by its value at $\delta=0$ gives the normalized Schur character. The value at zero label is the product of sinc factors because the $\rho_i$ are equally spaced. Continuity handles repeated eigenvalues.

On the real vector space of Hermitian matrices use the Euclidean metric of $\|\cdot\|_*$, dimension $p=j^2$, and write $d\omega=(2\pi)^{-p/2}$ times this Euclidean volume. Thus $\int e^{-\|B\|_*^2/2}\,d\omega(B)=1$. Set
$$
 \begin{aligned}
 \Phi(A)&=G(A)+L(A)+\log J_0(A)
                            -c\operatorname{tr}A+\operatorname{tr}(B_\delta A),\\
 K_j&=\frac{j}{(2\pi)^j j!}
   \int_{\mathbb R^j}e^{-\|\operatorname{diag}x\|_*^2/2}
                              \prod_{i<k}(x_i-x_k)^2\,dx .
 \end{aligned}
$$
The central part of (6), omitting $z^{-n}$ and dividing by $D_j(\delta)\Lambda b^w$, equals
$$
                    K_j\int_{\|B\|_*\le R}e^{\Phi(iB)}\,d\omega(B).
                                                                    \tag{22}
$$
Indeed the Weyl density on the torus gives the squared ordinary Vandermonde times $J_0(iB)^2$. One factor is used in (21). Diagonalization of Hermitian matrices gives the squared ordinary Vandermonde on their eigenvalues, since a change of eigenvectors multiplies each complex off-diagonal direction by the eigenvalue difference. The changed metric rescales only the trace coordinate by a constant. Its normalization is therefore determined exactly by testing the Gaussian as in $K_j$. By conjugation invariance we can fix the direction of $B_\delta$ after integrating over matrices. The factor $j$ counts the charts. As in the [ground estimate](../exterior-ground/Exterior.md#2-a-determinant-estimate-for-either-power), $K_j\ge b^{-2p}$ by using $2i/b\le x_i\le(2i+1)/b$, where the Gaussian exceeds $1/2$.

**Lemma 6.** There is a real diagonal $Y$ with
$$
  D\Phi(Y)=0,\quad \|Y\|_*\le2\cdot10^{-85},\quad
         j\lambda_{\max}(Y)\le10^{-83},\quad
          \Phi(Y)\ge \log P_j(I)-10^{-145}b .                      \tag{23}
$$

**Proof.** Throughout (8) the third and fourth derivatives of $\Phi$ have multilinear norm at most $10^{12} b$, by (10), (13) and the bounds on $\log J_0$. The second derivative differs from $D^2G(0)$ by at most
$$
              2R\cdot10^{11}b+10^{60}w+10^8 j^2<.01 b.
$$
In particular for Hermitian directions $B$, even at complex points in (8),
$$
       \tfrac12 b\|B\|_*^2\le \Re D^2\Phi(A)[B,B]
                              \le 4b\|B\|_*^2.                     \tag{24}
$$
The first derivative at zero has dual norm at most $10^{-85}b$. In fact (11) cancels $n$ units of the determinant exponent, $c-n\le d$, the log of $J_0$ has zero linear part and $\|B_\delta\|_{\rm HS}\le e+j^{3/2}$. Use (1), (4) and (13).

On real diagonals start at zero and solve
$$
                       D\Phi(Y(t))=(1-t)D\Phi(0)
$$
by continuation for $0\le t\le1$. All off-diagonal derivatives vanish on diagonals by unitary diagonal conjugation. The inverse Hessian bound in (24) gives $\|Y'(t)\|_*\le2\cdot10^{-85}$. To check the one-sided condition in (8) write $y_i$ for its entries and $b_i=\delta_i+\rho_i$. The derivative difference of the symmetric part $\Phi-\operatorname{tr}(B_\delta A)$ between coordinates $i,k$ is $a_{ik}(y_i-y_k)$ with $a_{ik}\ge b/2$. Indeed integrate the Hessian on the segment to the diagonal with those entries interchanged, in direction $e_i-e_k$ of squared norm two. The segment stays in (8). The critical point equation along the path gives
$$
                     a_{ik}(y_i-y_k)=-t(b_i-b_k).
$$
Since $b_i$ decrease, $y_j$ is largest. Therefore
$$
     j y_j\le\operatorname{tr}Y(t)+2(e+j^2)/b\le10^{-83}.
$$
The norm and eigenvalue estimates leave a strict margin in (8). Local existence by the inverse function theorem, the speed bound and extension at a putative endpoint now give the path through $t=1$. This proves the first three claims including complex stationarity by holomorphicity. Convexity gives $\Phi(Y)\ge\Phi(0)-2\cdot10^{-170}b$, which implies the last estimate by (13). $\square$

## 7. A lower bound without a restriction on the shape of the last rows

Move the ball in (22) from $iB$ to $Y+iB$. The full homotopy $tY+iB$ stays inside (8). We spell out the boundary error. By convexity $\Phi(tY)\le\Phi(0)$, since $Y$ is stationary, and (24) gives
$$
        \Re\Phi(tY+iB)\le\Phi(tY)-b\|B\|_*^2/4.
$$
The derivative at $tY$ in imaginary directions is purely imaginary. By Stokes applied to the holomorphic volume form, the error in the integral without $K_j$ is at most
$$
            10^p\exp\big(\Phi(0)-bR^2/4\big).                       \tag{25}
$$
Indeed the side area after normalization is at most the area of the radius-$R$ sphere times $\|Y\|_*$, using the translation as the last tangent vector. The unit ball lies in a cube of volume $2^p$, so $p2^p R^{p-1}$ suffices before normalization.

Use an orthonormal basis for the indicated real metric and set $H_*=D^2\Phi(Y)$ in that basis. Put $r_0=100 j/\sqrt b<R$. For $\|B\|_*\le r_0$ we have
$$
    \Phi(Y+iB)=\Phi(Y)-\tfrac12 H_*[B,B]
              -\tfrac i6 D^3\Phi(Y)[B,B,B]+\mathcal E,\qquad
                 |\mathcal E|\le10^{12}b r_0^4\le10^{-140}.        \tag{26}
$$
The cubic is purely imaginary including its coefficient. For a real standard Gaussian $Z$ in $p$ dimensions and a real symmetric trilinear form $T_0$,
$$
 \mathbb E T_0[Z,Z,Z]^2
   =6\sum_{i,k,l}(T_0)_{ikl}^2+
             9\sum_l\left(\sum_i(T_0)_{iil}\right)^2
               \le15p^2\|T_0\|_{\rm op}^2 .                         \tag{27}
$$
The identity follows by pairing the six indices in the Gaussian moment. For the first sum fix two indices and take the squared norm of the remaining functional. For the second use the triangle inequality on the $p$ functionals. With $B=H_*^{-1/2} Z$ the mean absolute cubic error in the exponential is at most
$$
            \sqrt{15}\,p\,10^{12} b(2/b)^{3/2}/6 < .001
$$
by $|e^{it}-1|\le |t|$ for real $t$. Taking the signed sum before bounding is what allows the fourth-root range.

Both the omitted Gaussian mass and the shifted integrand beyond $r_0$ in the ball are bounded after dividing out $e^{\Phi(Y)}$ for the latter by
$$
                  e^{-b r_0^2/8}(4/b)^{p/2}
                       < .001(\det H_*)^{-1/2}
$$
using (24). Thus the shifted integral has real part at least $.9 e^{\Phi(Y)}(\det H_*)^{-1/2}$. The error (25) is less than $.01$ of this lower bound by (23), $\Phi(0)\le\log P_j(I)+4w$ and $p\log b\le10^{-80}b$. The exterior estimate (20) is also less than $.01$ of this lower bound after including $K_j\ge b^{-2p}$. In particular, under the size conditions of (1), whenever (7) holds at the chosen core,
$$
     \boxed{\quad\text{multiplicity at }(j,n)
       \ \ge\ z^{-n}D_j(\delta)\Lambda b^w P_j(I)\exp(-b/100)>0.\quad} \tag{28}
$$
Here the exact multiplicity is real by (6). The argument requires no bound on the largest part of $\delta$ beyond (4).

## 8. Applying the estimate

**Proof of Theorem 1.** Use (28) at $j=d,n=b$ with $r=g_d$ and $z=b/(r+\epsilon b)$. In (6) for the source use this very same $z$. By (14), $|P_s(M)|\le P_s(I)$ on unitaries and $|s_\delta(M)|\le D_s(\delta)$, we have
$$
           S\le z^{-a} D_s(\delta)\Lambda b^w P_s(I)e^{40w}.
$$
Since $g_s\le r/3$, $D_s(\delta)\le D_d(\delta)$, and $z<1$,
$$
 \begin{aligned}
   \log(P_d(I)/P_s(I))
      &=-\epsilon(r-g_s)\log(1-\epsilon z)\\
      &\ge (r-g_s) z/(1+z)
           \ge \frac{2b}{3}\frac r{r+2b} \ge \frac{10b}{27}.
 \end{aligned}
$$
This pays both errors and gives $T\ge e^{b/4} S$. If $g_s\ge5b/2$, apply (28) again at $j=s,n=a$ with its own value of $z$. $\square$

**Proof of (2).** Set $y=\log b$. If $q<2e^{280} y$, then $d\le10^{-40}b^{1/4}$. Indeed $2e^{280}y\le9\cdot10^{-41}e^{y/4}$ at $y=2000$ and $y e^{-y/4}$ is decreasing. If $g_s>.9b$, then $g_d>2.7b$ and Theorem 1 applies. Otherwise use the [linear deviation bound, Corollary 2](../fermat-lifts/Fermat.md#1-a-fixed-fraction-independent-of-the-number-of-short-rows).

If $q\ge2e^{280}y$, apply the [large-gap argument](../exterior-ground/Exterior.md#6-from-the-estimate-to-the-comparison). The missing area in the first $b$ columns is at most $sb+w\le(s+1)b$, and $s\le b^{1/4}/20000$ as required there. This uses [quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex) for $a\le\sqrt b$ and the [two order estimates](../orbit-orders/Orders.md#1-two-bounds) for the remaining pairs. $\square$

**Proof of (3).** We can assume $b\ge e^{2000}$. For $d\le10^{-40} b^{1/4}$ use Theorem 1 or the linear deviation bound as above. In the other range put $m=a-s=b-d$. After padding to length $b$, the first $m$ rows have total deviation from $a$ at least $md-w$. For each fixed $C>0$ and all sufficiently large $b$, both $m$ and $d$ are at least $C\log b$ and $md-w\ge md/2$ under the hypotheses. Since the total signed deviation is zero, Cauchy–Schwarz on the two groups yields
$$
          \sum_{i=1}^b(\lambda_i-a)^2
          \ge (md-w)^2(1/m+1/d)\ge bmd/4 .
$$
We have $\lambda_1-a\le d+w\le2b$. Consequently the variation in the [logarithmic comparison theorem](../logarithmic-bound/Comparison.md) satisfies
$$
 u_b=\frac{\sum_i(\lambda_i-a)^2+\sum_{i<k}(\lambda_i-\lambda_k)}
            {(b^2-1)\max(1,(\lambda_1-a)/b)^2}
       \ge\frac{md}{16b}\ge \frac{\min(m,d)}{32}.
$$
Choose $C$ at least $32$ times the absolute constant in that theorem. Its conclusion for sufficiently large $b$ gives the comparison. This last dependence on an earlier project draft is confined to (3). $\square$

### A family where the tilt matters

For even integers $s\ge4096$ and $\nu=0,1$ put
$$
 \begin{gathered}
       b=2\lfloor g_s/8\rfloor+\nu,\qquad a=b-1,\quad
       d=s+1,\quad c=b+s,\qquad m=\lfloor 10^{-152} b/s\rfloor,\\
       \lambda=\left((c+m+d)^s,\ c^{a-3s},\
                                     (c-2m)^s,\ sm,\ 0^{s-1}\right).
 \end{gathered}
$$
Here $b$ and $c$ have parity $\nu$. The area is $(a-s)c+sd=ab$. The long rows have $w=3sm+sd$, and the short partition has a single nonzero part $sm$. In particular $e/b\to10^{-152}$ and $w/b\to3\cdot10^{-152}$. Indeed $g_s=\tfrac12\binom{2s}s\ge2^{s-1}$, so $b\ge2^{s-4}$ and $g_s\ge5b/2$. For $s\ge4096$, $2^{s-4}\ge\max(e^{2000},10^{160}(s+1)^4)$ by checking the first value and comparing successive ratios. Thus $d$ satisfies (1), $sd\le 10^{-150}b/2$, $m>0$, and $sm<c-2m$. This verifies the shape and size conditions. Theorem 1 gives $S>0$ and $T\ge e^{b/4}S$ at both parities.

The family exceeds the [earlier linear criterion](../fermat-lifts/Fermat.md#1-a-fixed-fraction-independent-of-the-number-of-short-rows) on $g_s$ and the [previous fourth-root criterion](../exterior-ground/Exterior.md#1-the-comparison) on $w$. Choosing fewer short rows includes the part $sm$ or a zero, costing nearly $b$. Choosing more short rows in either earlier numerical range changes the reference width on the large middle block. The variation here is of order $\log b$, so its relation to a sufficient condition with unspecified constant times $\log b$ depends on that constant. No priority claim or assertion of disjointness from all earlier arguments is intended.
