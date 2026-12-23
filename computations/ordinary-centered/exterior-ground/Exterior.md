# A fourth-root range for short rows in the ordinary Foulkes comparison

Research draft of 23 December 2026. We work over the complex numbers. Independent mathematical review of this argument and its project inputs is pending.

## 1. The comparison

Let $1\le a<b$, $\lambda\vdash ab$, and set
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
A partition of length greater than $a$ has $S=0$ by Pieri. Pad a shorter partition with zeros to length $a$. For $2\le s\le a$ put
$$
 q=b-a,\qquad d=s+q,\qquad c=b+s=a+d,\qquad
 w=\sum_{i=1}^{a-s}|\lambda_i-c|,\qquad g_j=\binom{2j-1}{j}.
$$
Thus $w$ measures the deviation of the first $a-s$ rows from width $c$. All $s$ remaining rows may be empty. All logarithms are natural.

**Theorem 1.** Suppose
$$
             b\ge 10^{16}d^4,\qquad w\le\sqrt b/100.                \tag{1}
$$
If $g_d\ge 2b$, then
$$
                    T\ge \exp(b/2) S,\qquad T>0 .                  \tag{2}
$$
If $g_s\ge 2b$, then also $S>0$. If $g_d<2b$ and $c$ is odd, then $S=0$.

**Corollary 2.** For every gap $q\ge1$ and both parities,
$$
       \boxed{\quad b\ge\exp(1200),\qquad
         s\le b^{1/4}/20000,\qquad w\le\sqrt b/100
                                  \quad\Longrightarrow\quad S\le T.\quad} \tag{3}
$$

The very large onset in (3) comes from covering all gaps and all ground dimensions. Theorem 1 is independent of the large-gap estimates. Section 7 gives examples at both parities with $s$ empty rows of order $b^{1/4}$, deviations of order $\sqrt b$ and positive source. The hypotheses do not handle arbitrary partitions with $s$ empty rows. The unrestricted conjecture remains open here.

The [previous uniform power bound](../generic-ground/Ground.md#1-a-comparison-and-a-multiplicity-ratio) required $c$ even, $s\le b^{1/8}/8$ and $w\le b^{3/8}$. The [earlier exterior comparison](../exterior-rectangle/Comparison.md#1-a-bound-from-below-on-the-long-rows) used fixed parameters and a one-sided condition on the long rows. We keep just one extra letter at each occupied site outside a large symmetric or exterior power. We bound what survives the differential equations by estimating the determinant multiplicity before and after a letter is removed. The analytic step is a uniform estimate on a unitary torus. The fourth-root scale comes from summing the signed cubes of the phases and controlling that sum in the Gaussian integral.

## 2. A determinant estimate for either power

Let $j\ge2$, $H=\mathbb C^j$, $V=\operatorname{Sym}^j H$ and $r=g_j$. Write $P_+^N=\operatorname{Sym}^N$ and $P_-^N=\bigwedge^N$, with sign $\epsilon=+1,-1$ respectively. In this section and the next take
$$
 b\ge 10^{16}j^4,\quad r\ge2b,\quad .98b\le N\le b,\quad
 \mu=N/r,\qquad L=N(1+\epsilon\mu).
$$
In particular $.49b\le L\le1.5b$. Write
$$
 E_\epsilon(N)=\mu^{-N}(1+\epsilon\mu)^{\epsilon r+N},
 \qquad D_\epsilon(r,N)=\dim P_\epsilon^N(\mathbb C^r).
$$
Thus $D_+$ is $\binom{r+N-1}N$, and $D_-$ is $\binom rN$. In both cases $E_\epsilon(N)\ge D_\epsilon(r,N)$ by evaluating the generating series at $\mu/(1+\epsilon\mu)$.

For $u\in\mathbb R^j$ use
$$
 \tau=\textstyle\sum_i u_i,\qquad x_i=u_i-\tau/j,\qquad
 \kappa=2j/(j+1),\qquad Q(u)=\tau^2+\kappa\|x\|^2 .
$$
Put $\Delta(u)=\prod_{i<k}(u_i-u_k)$ and set
$$
 J_j(L)=\frac{j}{(2\pi)^j j!}\int_{\mathbb R^j}
                    e^{-LQ(u)/2}\Delta(u)^2\,du .                  \tag{4}
$$
Scaling gives $J_j(L)=L^{-j^2/2}J_j(1)$. Also $J_j(L)\ge b^{-2j^2}$. Indeed restrict to $2i/b\le u_i\le(2i+1)/b$ for $1\le i\le j$. Then $Q\le j\|u\|^2\le9j^4/b^2$, consecutive coordinates are at least $1/b$ apart, and the prefactor times the minimum Gaussian there exceeds $b^{-j^2}$.

For a nonzero finite-dimensional rational $\mathrm{GL}(H)$-module $U$, let $B(U)$ be the least constant such that
$$
 \frac{\operatorname{tr}_U(d\rho_U(X)^2)}{\dim U}
                       \le B(U)\|x\|^2,\qquad X=\operatorname{diag}(x),
                    \quad \sum_i x_i=0,\quad x_i\in\mathbb R .
$$
Here $d\rho_U$ is the derived action. The weights are real on these matrices. The trace of the first power is zero by permutation symmetry. For the normalized character $\widehat\chi_U=\chi_U/\dim U$, Taylor's inequality for each weight therefore gives
$$
        |1-\widehat\chi_U(e^{iX})|\le B(U)\|x\|^2/2.                \tag{5}
$$

**Lemma 3.** Assume every scalar $zI$ acts on $U$ by $z^{j(c-N)}$ for an integer $c$. Define
$$
        F_\epsilon(N,U)=[\det^c]\left(P_\epsilon^N V\otimes U\right).
$$
Then
$$
     F_\epsilon(N,U)\le 2 E_\epsilon(N)J_j(L)\dim U .
$$
If $B(U)j^2\le b/20$, then also
$$
     F_\epsilon(N,U)\ge \tfrac12 E_\epsilon(N)J_j(L)\dim U .       \tag{6}
$$

We first give the moment calculations needed to prove this lemma. They apply to both signs.

**Composition moments.** Write $\langle\,\cdot\,\rangle$ for the uniform average over weak compositions $\alpha$ of $j$ into $j$ parts. For $t=\alpha\cdot u$,
$$
 \begin{aligned}
 \langle t\rangle&=\tau,&\langle t^2\rangle&=Q,\\
 \langle t^3\rangle&=\tau^3+3\kappa\tau\|x\|^2+
                            K_j\textstyle\sum_i x_i^3,
       &0\le K_j&\le30,\qquad
              \langle t^4\rangle\le4000 Q^2.                       \tag{7}
 \end{aligned}
$$
Indeed differentiate $\prod_i(1-z e^{v x_i})^{-1}$ in $v$ at zero and take the coefficient of $z^j$ divided by $r$. In its logarithm the first derivative vanishes and derivative number $k$ is $\sum_i x_i^k\sum_{l\ge1}l^{k-1}z^l$. The second derivative of the product gives $\kappa$ by extracting $z^j$ in $z(1-z)^{-j-2}$. In the third and fourth derivatives each shift by $l$ in $(1-z)^{-j}$ costs a ratio at most $(2/3)^l$, since the successive ratios start at $j/(2j-1)$ and decrease. Thus $K_j\le\sum l^2(2/3)^l=30$. The fourth moment of $\alpha\cdot x$ is at most
$$
 \left(\sum_{l\ge1}l^3(2/3)^l+3\left(\sum_{l\ge1}l(2/3)^l\right)^2\right)
                                      \|x\|^4 =330\|x\|^4.
$$
Now use $(a+b)^4\le8(a^4+b^4)$ for real $a,b$.

**Averaging the cubic.** Under the probability law proportional to the integrand in (4),
$$
 \mathbb E Q=j^2/L,\qquad
           \mathbb E\,|\langle t^3\rangle|\le130j^2 L^{-3/2}.      \tag{8}
$$
The first identity follows by scaling. The variable $\tau$ is normal of variance $1/L$ and independent of $x$. To control the remaining cubic, take $y$ with density proportional to $e^{-\|y\|^2/2}\Delta(y)^2$ on $\mathbb R^j$. Then $y-\bar y{\bf1}$ has the law of $\sqrt{\kappa L}\,x$, independently of the centered normal variable $\bar y=j^{-1}\sum y_i$. Write $p_k=\sum_i y_i^k$. Integration by parts with $y_i^{k+1}f$ and summation over $i$ give, for a polynomial $f$ and $k\ge-1$,
$$
 \mathbb E(p_{k+2} f)=\mathbb E\left(f\sum_{l=0}^k p_l p_{k-l}
                     +\sum_i y_i^{k+1}\partial_i f\right).
$$
For $k=-1$ the first sum is empty. For $k\ge0$ the paired derivatives of the Vandermonde give the divided differences of $y^{k+1}$, with the missing diagonal supplied by differentiating $y_i^{k+1}$. Consequently
$$
 \begin{gathered}
 \mathbb E p_2=j^2,\quad \mathbb E p_1^2=j,\quad
 \mathbb E(p_1p_3)=3j^2,\quad \mathbb E p_4=2j^3+j,\\
                \mathbb E p_3^2=2j\mathbb E(p_1p_3)+3\mathbb E p_4
                                  =12j^3+3j .
 \end{gathered}
$$
Conditional expectation of $p_3$ given $y-\bar y{\bf1}$ equals the sum of cubes of those traceless coordinates. Thus $\mathbb E|\sum x_i^3|\le\sqrt{15j^3}/(\kappa L)^{3/2}$. Use (7), independence, $\mathbb E|\tau|^3\le2L^{-3/2}$ and $\kappa\mathbb E\|x\|^2\le j^2/L$ to obtain (8).

## 3. The torus estimate

**Proof of Lemma 3.** For $z_i=e^{i\theta_i}$ use probability measure
$$
             d\nu=\frac{|\Delta(z)|^2}{(2\pi)^j j!}\,d\theta
$$
on the full angle torus. Put $f(t)=(1+\epsilon\mu(1-e^{it}))^{-\epsilon}$. The exact identity we shall use is
$$
 \frac{F_\epsilon(N,U)}{E_\epsilon(N)\dim U}
   =\int \det(z)^{-c}\widehat\chi_U(z)
                        \prod_{|\alpha|=j} f(\alpha\cdot\theta)\,d\nu.  \tag{9}
$$
Here and below $z$ denotes the diagonal matrix as well. The measure extracts the trivial character by the Schur alternant formula, since the two alternating determinants have orthogonal Fourier terms except at matching weights. Expanding the product gives powers $P_\epsilon^k V$ weighted by $(1+\epsilon\mu)^{-\epsilon r}(\mu/(1+\epsilon\mu))^k$. Scalar degree forces $k=N$. The symmetric series converges absolutely.

The product has modulus at most
$$
          \exp\left(-\frac L5\,\langle1-\cos(\alpha\cdot\theta)\rangle
                   \right).                                         \tag{10}
$$
Indeed
$|f(t)|^2=(1+2\epsilon\mu(1+\epsilon\mu)(1-\cos t))^{-\epsilon}$.
For the positive sign use $\log(1+x)\ge x/(1+x)$ and $1+x\le4$ here. For the negative sign use $1-x\le e^{-x}$.

**Outside the central charts.** Write $D=\langle1-\cos(\alpha\cdot\theta)\rangle$. For any two coordinates $i,k$ we have $D\ge |z_i-z_k|^2/16$. Among the compositions at least half have $\alpha_i\ge1$. Replacing $\alpha$ by $\beta=\alpha-e_i+e_k$ on this set is injective, and
$$
      |z_i-z_k|^2=|z^\alpha-z^\beta|^2
                       \le2|1-z^\alpha|^2+2|1-z^\beta|^2 .
$$
Summing proves the bound. If some pair is separated by at least $1/(1000\sqrt j)$ in chord distance, (10) therefore gives at most $\exp(-b/(2\cdot10^8j))$. This is at most $J_j(L)/1000$, by (4), $j\le b^{1/4}/10^4$ and $\log b\le b^{1/4}$.

For the remaining points choose angle lifts close to the first angle. Subtract a common multiple of $2\pi/j$ so the resulting $u$ satisfies $|\tau|\le\pi$. Then $\|x\|\le.004$, using arc length at most twice chord length for each of the initial differences. For $|\tau|\ge.1$, use $|\langle e^{i\alpha\cdot x}\rangle-1|\le\kappa\|x\|^2/2$ by the vanishing first moment. This gives $D\ge1-\cos(.1)-.004^2>.004$, so the same negligible bound applies. For $|\tau|<.1$ the sharper fourth moment estimate in Section 2 gives
$$
 \langle t^4\rangle\le8\tau^4+2640\|x\|^4\le Q .
$$
Hence $D\ge Q/4$ by $1-\cos t\ge t^2/2-t^4/24$.

Set $R=100j/\sqrt b$. The central charts are the $j$ translates of $Q\le R^2$ by the scalar $j$th roots of unity. They are disjoint, since $\|u\|\le R<1/j$. For the remaining points of the preceding small-angle region with $Q>R^2$, use $|\Delta(z)|\le|\Delta(u)|$. The lifts cover a subset of $j$ copies of $\mathbb R^j$ with Jacobian one, apart from measure-zero boundaries. Their total absolute contribution to (9) is at most
$$
     e^{-LR^2/40} J_j(L/20)
             =e^{-LR^2/40}20^{j^2/2} J_j(L)< J_j(L)/1000.          \tag{11}
$$
Throughout we have used $|\widehat\chi_U|\le1$.

**On the central charts.** The scalar shift contributes one since the roots have order dividing $j$ and the scalar degree after the determinant twist is $-jN$. The character factor is exactly $e^{-iN\tau}\widehat\chi_U(e^{iX})$. Here $|t|\le jR\le10^{-6}$ for every composition. With the logarithm vanishing at zero,
$$
 \log f(t)= i\mu t-\tfrac12\mu(1+\epsilon\mu)t^2
       -\tfrac i6\mu(1+\epsilon\mu)(1+2\epsilon\mu)t^3+\rho(t),
          \qquad |\rho(t)|\le100\mu |t|^4 .
$$
For example, on the complex circle of radius $1/2$ the log series has modulus at most $\mu$, using $|e^{it}-1|\le e^{1/2}-1$ and $\mu\le1/2$. Cauchy's estimate and the geometric tail give the displayed remainder.

The linear term cancels exactly. The quadratic term gives $-LQ/2$. By (7) the summed remainder is bounded by
$$
             4\cdot10^5 b R^4\le .004 .
$$
The cubic is imaginary. By $|e^{iz}-1|\le |z|$ for real $z$, its integrated error relative to (4) is at most $130 b j^2/L^{3/2}<.001$ by (8). This uses the signed sum of cubes across all compositions. Bounding each absolute cube separately would lose a factor of order $j$ in the estimate.

The ratio $|\Delta(z)|^2/\Delta(u)^2$ is a product of squared sinc functions. By the elementary sine bound its difference from one is at most $\sum_{i<k}(u_i-u_k)^2=j\|x\|^2\le jR^2<.001$, with the quotient extended continuously. The Gaussian mass omitted outside $Q\le R^2$ is at most $2^{j^2/2}e^{-LR^2/4}<.001$ of the whole. For the lower estimate the error from (5) is at most $B(U)j^2/(2L)\le1/(40\cdot.49)$ of the whole.

Thus the absolute integral in (9) is at most $(e^{.004}+.003)J_j(L)$. Under the extra hypothesis, first discard the remainder at cost at most $(e^{.004}-1)J_j(L)$, then use the cubic, character, Vandermonde and tail estimates. The real part is at least $.9J_j(L)$. This proves both stated bounds. $\square$

We shall also use that, if $N+1\le b$, then
$$
   \frac{E_\epsilon(N+1)J_j((N+1)(1+\epsilon(N+1)/r))}
        {E_\epsilon(N)J_j(N(1+\epsilon N/r))}
      \le\frac{r+\epsilon N}{N}.                                   \tag{12}
$$
Indeed $N(1+\epsilon N/r)$ is nondecreasing up to $b$, and $\log E_\epsilon(N)$ is concave with derivative $\log((r+\epsilon N)/N)$.

## 4. Isolating one letter per site

Write $\delta$ for the last $s$ rows and $\sigma,\theta$ for the lists of strictly positive deficits and excesses, respectively, from $c$ among the other rows, sorted in decreasing order. Set $e=|\delta|$, $h=|\sigma|$ and $v=|\theta|$. Under (1),
$$
    h+v=w,\qquad e+v-h=sd,\qquad e\le sd+w\le .011\sqrt b<c.        \tag{13}
$$
Use $(j,n,p)=(s,a,d)$ for $S$ and $(d,b,s)$ for $T$, so $n+p=c$ and $jp=sd$. We take $\epsilon=(-1)^c$. Let $Z,X$ now denote letter spaces of dimensions $\ell(\sigma),\ell(\theta)$, respectively. We use $x_i$ for basis letters of $H$.

By the [mixed harmonic description](../rectangle-window/Comparison.md#2-matrix-and-polynomial-models), form the space of single sites
$$
  \mathcal W_j=\bigoplus_{u,t\ge0,\ j+t-u\ge0}
      \operatorname{Sym}^{j+t-u}H\otimes
      \operatorname{Sym}^u Z\otimes\operatorname{Sym}^t X.
$$
In $P_\epsilon^n\mathcal W_j\otimes\mathbf S_\delta H$, select the $\det^c$ type on $H$ and the joint highest weights $\sigma,\theta$ on $Z,X$. Count their simultaneous kernel under the three families acting inside one site and summed over sites,
$$
       A:\ x_i\partial_{Z_k},\qquad
       B:\ \partial_{x_i}\partial_{X_l},\qquad
       C:\ \partial_{Z_k}\partial_{X_l}.                            \tag{14}
$$
They act trivially on $\mathbf S_\delta H$. The dimension is $S$ or $T$ respectively.

Here is the identification in more detail. In the weight model with $n$ sites, dualize and twist by $\det^c$ on the site index. The difference in positive and negative degrees per site becomes $j$, and the site permutation character is $\operatorname{sgn}^c$. The first $j$ positive rows of the complemented weight are $c-\delta_j,\ldots,c-\delta_1$ with $\delta$ padded to length $j$. They precede $\sigma$ by the ordering of $\lambda$. The negative rows have type $\theta$. The sum of the numbers of rows of $H,Z,X$ is at most $n$. The two contraction families $B,C$ give the harmonic condition. The remaining cross raising operators between positive letters are $A$. Before tensoring with the auxiliary space we seek the core type $\det^c\otimes(\mathbf S_\delta H)^*$. Pairing with $\mathbf S_\delta H$ and selecting $\det^c$ does exactly this, since the common kernel is a core submodule. This is the [same complement as for symmetric sites](../hessian-slice/Jets.md#2-a-slice-for-either-multiplicity) with the sign retained.

Restrict the input to $N=n-w$ ground sites of type $V$, $h$ sites of type $V_-\otimes Z$ and $v$ of type $V_+\otimes X$, with
$$
          V_-=\operatorname{Sym}^{j-1}H,\qquad
          V_+=\operatorname{Sym}^{j+1}H .
$$
These are direct summands at the level of the graded power before imposing (14). Each nonground site carries exactly one tail letter, so $C$ vanishes there. Write $\lambda^{[\epsilon]}=\lambda$ for $\epsilon=+1$ and $\lambda^{[\epsilon]}=\lambda'$ for $\epsilon=-1$. Ordinary and exterior Cauchy give the following core space after selecting the two tail types,
$$
    P_\epsilon^N V\otimes U,\qquad
    U=\mathbf S_{\sigma^{[\epsilon]}}V_-
        \otimes\mathbf S_{\theta^{[\epsilon]}}V_+
        \otimes\mathbf S_\delta H.                                  \tag{15}
$$
Its factor $U$ has scalar degree $(j-1)h+(j+1)v+e=j(w+p)=j(c-N)$.

Keep the removed tail letter as a tensor factor to make each family of equations equivariant. A site contributing to $A$ becomes ground by the natural map $V_-\to V\otimes H^*$ given by $f\mapsto\sum_i x_if\otimes x_i^*$. For $B$ the map is $V_+\to V\otimes H$ given by $f\mapsto\sum_i(\partial_{x_i}f)\otimes x_i$. The ground factor joins the other $N$ ground sites, with the appropriate exterior signs when $\epsilon=-1$. Thus the two possible output spaces at the same tail types are $P_\epsilon^{N+1}V\otimes U_A$ and $P_\epsilon^{N+1}V\otimes U_B$. By Pieri, $U_A$ is (15)'s $U$ with the first factor replaced by
$$
         \bigoplus_{\eta\lessdot\sigma}
                    \mathbf S_{\eta^{[\epsilon]}}V_- \otimes H^* ,
$$
where $\eta\lessdot\sigma$ removes a corner. For $U_B$ replace the second factor by $\bigoplus_{\eta\lessdot\theta}\mathbf S_{\eta^{[\epsilon]}}V_+\otimes H$. Both have scalar degree $j(c-N-1)$, and an empty sum means zero. In particular the number of solutions in the restricted space is at least
$$
       F_\epsilon(N,U)-F_\epsilon(N+1,U_A)-F_\epsilon(N+1,U_B).       \tag{16}
$$
This estimate allows overlap between the two sets of equations. It does not require surjectivity.

## 5. The cost of the equations

Suppose $r=g_j\ge2b$. We have $r_-=\dim V_-=rj/(2j-1)\ge r/2$ and $r_+=\dim V_+\ge r$. Thus (15) is nonzero, even with transposed labels. By the hook-content formula, if $|\beta|=m\le D$, then
$$
 \sum_{\eta\lessdot\beta}
       \frac{\dim\mathbf S_\eta\mathbb C^D}
            {\dim\mathbf S_\beta\mathbb C^D}
   =\sum_{\eta\lessdot\beta}
       \frac{m f^\eta}{f^\beta(D+\operatorname{content}(\beta/\eta))}
   \le\frac{m}{D-m+1}.
$$
Here $f^\beta$ is the number of standard tableaux and the last box gives $\sum f^\eta=f^\beta$ for $m\ge1$. The inequality also holds for the empty label. Removal commutes with transposition, so
$$
       \frac{\dim U_A+\dim U_B}{\dim U}
          \le j\left(\frac{h}{r_--h+1}+\frac{v}{r_+-v+1}\right)
          \le 3jw/r.                                                \tag{17}
$$

We need the character bound for the input only. For a partition $\beta$ of $m$ in at most $D$ rows, $D\ge2$, one has
$$
    B(\mathbf S_\beta\mathbb C^D)
     =\frac{\sum_i\beta_i(\beta_i+D+1-2i)-m^2/D}{D^2-1}
     \le\frac{m(m+D)}{D^2-1}.                                      \tag{18}
$$
Indeed the normalized trace of the square on traceless Hermitian matrices is a multiple of the squared trace norm, by permutation symmetry on diagonal matrices and unitary conjugation. Sum over an orthonormal basis for $\operatorname{tr}(XY)$. The sum of the squares of the actions is $\sum E_{ik}E_{ki}-(\sum E_{ii})^2/D$, a central operator. Commuting the raising operators to the right on a highest vector gives the numerator in (18). This is also the trace calculation in the [symmetric ground proof](../generic-ground/Ground.md#4-how-much-of-a-symmetric-power-has-small-spread).

On $\operatorname{Sym}^t H$, (18) gives $t(t+j)/(j(j+1))$, at most $3$ for $t=j\pm1$. Each derived matrix on $V_\pm$ has trace zero for a traceless input. Applying (18) again in dimension $D=r_\pm$ gives a bound of $3Dm(m+D)/(D^2-1)\le6m$ for each corresponding factor of (15), since $m\le w\le D/2$ and $D\ge b$. The trace constants add on tensor products by the vanishing first traces. Therefore
$$
             B(U)j^2\le 6wj^2+2e(e+j)\le b/20,                      \tag{19}
$$
using (1) and (13).

Now $.98b\le N\le b$. When $w>0$, $N+1\le b$ and Lemma 3, (12) and (17) bound the sum of the two subtracted terms in (16) by the following fraction of the first term,
$$
               4\frac{r+\epsilon N}{N}\frac{3jw}{r}
                         \le18jw/N<1/2 .
$$
For $w=0$ there are no equations on the chosen summand. Hence either multiplicity for which $g_j\ge2b$ is at least
$$
            \tfrac14 J_j(L)E_\epsilon(N)\dim U
                  \ \ge\ \tfrac14 b^{-2j^2} D_\epsilon(g_j,n-w)>0.  \tag{20}
$$

## 6. From the estimate to the comparison

**Proof of Theorem 1.** A source monomial has $k\le w$ nonground sites. With exterior sites, $g_s\ge a-w$ is necessary for $S>0$, since the ground sites must be distinct. Since $g_{i+1}/g_i=4-2/(i+1)\ge3$, we have $g_d\ge3g_s$. Thus for $c$ odd and $g_d<2b$ the necessary condition fails, as $a-w\ge .98b$.

Assume now $r=g_d\ge2b$. Positivity follows from (20), applied on the target and also on the source if $g_s\ge2b$. It remains to compare the dimensions when $S>0$. Ignore the equations and highest conditions on the source. At fixed $k$, order the $k$ active sites and encode them by their letters separated by markers. Their total number of letters is $sk+2v$. Including an encoding for the auxiliary space of dimension at most $s^e$ takes at most $(s+3)w+e$ symbols, with a blank for padding and an alphabet of size at most $4b$. Thus
$$
 S\le (w+1)(4b)^{(s+3)w+e}
               \max_{0\le k\le w} D_\epsilon(g_s,a-k)
      \le e^{b/100}D_\epsilon(g_s,m),                               \tag{21}
$$
where $m=a-k$ realizes the maximum. For the numerical bound use (1), (13) and $\log(4b)\le b^{1/4}$. We have $.98b\le m\le b$ and $D_\epsilon(g_s,m)>0$.

For $\epsilon=-1$ the ratio $D_-(r,m)/D_-(g_s,m)$ is at least $3^m$, by comparing factors in the falling factorials. For $\epsilon=+1$, every factor $(r+i)/(g_s+i)$ with $0\le i<m$ is at least $(r+b)/(r/3+b)\ge9/5$. Set $N=b-w$. In changing $m$ to $N$ the loss on the larger space is at most
$$
       (r+b)^{|N-m|}\le (r+b)^{q+w}\le e^{b/100}.
$$
Indeed adjacent dimension ratios and their reciprocals are at most $r+b$ in this range. Use $r\le4^d$, $\log(r+b)\le\log(2b)+2d$ and (1). Also $4b^{2d^2}\le e^{b/100}$. Combining (20) and (21),
$$
          \log(T/S)\ge .98 b\log(9/5)-.03b>b/2 .
$$
This proves (2). $\square$

**Proof of Corollary 2.** Set $y=\log b\ge1200$. First suppose $q<2\exp(280)y$. Then $d\le b^{1/4}/10000$, since $2\exp(280)y\le\exp(y/4)/20000$ at $1200$ and $y\exp(-y/4)$ decreases thereafter. Thus (1) holds. The only remaining case is $g_d<2b$ and $c$ even.

Here $g_d\ge2^{d-1}$ gives $d\le2y$. For $d\ge32$ apply [the finite symmetric comparison](../generic-ground/Ground.md#1-a-comparison-and-a-multiplicity-ratio). Its bounds $b\ge 2^{18}d^8$ and $w\le b/(512d^5)$ follow from $d\le2y$ and $w\le\sqrt b/100$. For $d<32$ use [the Hessian comparison, Theorem 1, condition (2)](../hessian-slice/Jets.md#1-statement). The required bounds are $b\ge(500d^3)^3$, $b\ge(200d^3)^2g_s$ and $w\le b/(4d^3)$, immediate from $g_s\le4^{31}$ and $y\ge1200$.

Finally take $q\ge2\exp(280)y$. By [OpenAI's quadratic stabilization theorem](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex) we may suppose $a>\sqrt b$. The number $M=\sum_i(b-\lambda_i)_+$ of missing boxes in the first $b$ columns is at most $sb+w\le(s+1)b$. Use the [order estimates for the ordinary comparison](../orbit-orders/Orders.md#1-two-bounds).
* If $q\ge b/4$, then $q(ab-M)\ge b^2(a-s-1)/4\ge b^2\sqrt b/8\ge\exp(280)b^2 y^2$.
* Otherwise $a>3b/4$. The last $a-\lfloor b/2\rfloor$ rows give $\min(b,\lambda_{\lfloor b/2\rfloor+1})\ge b-4(s+1)\ge b/2$. Multiplication by $q$ gives at least $\exp(280)b y$.

The two alternatives meet the respective order bounds. $\square$

## 7. A family with many empty rows

For each even $s\ge128$ and $\eta\in\{0,1\}$ put
$$
 \begin{gathered}
 b=(20000(s+1))^4+\eta,\qquad a=b-1,\qquad d=s+1,\qquad c=b+s,\\
 u=\lfloor\sqrt b/1000\rfloor,\qquad l=u+sd/2,\\
            \lambda=((c+2)^l,\ c^{a-s-l-u},\ (c-2)^u,\ 0^s).
 \end{gathered}
$$
The area is $(a-s)c+2(l-u)=ab$ and $a-s-l-u>0$. Also $w=4u+sd\le\sqrt b/100$. Both $g_s$ and $g_d$ exceed $2b$, since already $2^{s-1}>2b$ at $s=128$ and the right side grows by a factor less than two per step thereafter. Theorem 1 therefore gives
$$
                         T\ge e^{b/2}S,\qquad S>0 .
$$
The reference parity is $\eta$. All nonempty rows reach $b$, so $M=sb$. Moreover there are $u$ rows below $c-1$. The number of empty rows and the deviation are respectively of order $b^{1/4}$ and $\sqrt b$. These examples eventually exceed both size allowances of the preceding uniform power bound. Changing the number of short rows cannot restore that bound. Eventually every $s'\le b^{1/8}/8$ has $s'<s$, so its deviation sum includes an empty row and is at least $b+s'$.
