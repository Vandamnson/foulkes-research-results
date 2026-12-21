# Absolute bounds on the rows of a Foulkes counterexample

Research draft of 20 December 2026. Independent review and formal verification are pending.

We propose bounds in terms of the smaller degree alone. Once the first two rows are set aside, the number of boxes needed to make the other rows equal is at most a constant times the smaller degree to the power $3/2$. Starting at the fourth row brings the exponent down to $4/3$, and the pattern continues at every fixed index. The proof combines a multiplicity formula at small residual degree with removal of rectangular summands at large gaps.

## 1. A product and a family of bounds

Over $\mathbb C$ write
$$
          S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],
                 \qquad 1\le a<b,\quad \lambda\vdash ab.
$$
We can take $\ell(\lambda)\le a$ since otherwise $S=0$. Pad with zeros through position $b$. A counterexample means $S>T$.

**Theorem 1.** Fix an integer $r\ge3$ and $\eta>0$. There are constants $M,a_0$ depending only on $r,\eta$ such that, for $a\ge a_0$ and every $b>a$,
$$
   \boxed{\quad \lambda_r\ge a^{1+\eta},\qquad
          \prod_{i=2}^{r}(\lambda_i/a)\ge M a
                         \quad\Longrightarrow\quad T\ge S.\quad}            \tag{1}
$$
The first row has no size hypothesis. Write $U_r=a^{-1}\prod_{i=2}^r(\lambda_i/a)$. At bounded $b/a$, if $a\to\infty$, $\lambda_r\ge a^{1+\eta}$ and $U_r\to\infty$, then $T>0$ eventually and $S=o(T)$.

**Corollary 2.** For any fixed $r\ge3$ there is a constant $C_r$ such that every sufficiently large counterexample satisfies, for some integer $0\le c\le2a$,
$$
             \boxed{\qquad \sum_{i=r}^b|\lambda_i-c|
                           \le C_r a^{1+1/(r-1)}.\qquad}                     \tag{2}
$$
The same choice of $c$ works at each fixed index. One may take $c=0$ if $b\ge2a$. In particular for $b\ge2a$ all rows below the first two together contain $O(a^{3/2})$ boxes.

The [previous product test](../row-products/Rows.md#1-two-comparisons) uses the normalization $\lambda_i/b$, a fixed positive power of slack on the product and a lower bound on $\lambda_1/b$ above $\sqrt a$. Its total error below the second row is $b a^{1/2+o(1)}$. The constants in (1) and (2) are implicit and can grow with the index. The unrestricted comparison remains open here.

**An example at gap one.** Let $b=a+1$, $L=\lfloor a^{1/3}\log a\rfloor$. Give rows five through $a$ length $a-L$ and split the remaining boxes as evenly as possible among the first four rows. Each upper part divided by $a$ is asymptotic to $L/4$. Thus $U_4\sim(\log a)^3/64$. The coefficient formula below gives
$$
                         \log(T/S)\sim a\log 4                              \tag{3}
$$
and both coefficients are positive eventually. We give the details in Section 7.

**Plan.** Sections 2 through 6 keep the fixed-point factors of the permutation expansion inside each minimized exponent. This allows their product to be exponentially small on a scale smaller than $a$. Section 7 proves the bounded-ratio assertion. Sections 8 through 11 treat arbitrarily large ratios by keeping a smaller diagram in the target. For $b\ge a^2$ we can use [OpenAI's quadratic stabilization theorem](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex). Thus $a\to\infty$ in any sequence of counterexamples with $b\to\infty$.

## 2. The multiplicity formula

Let $n\asymp d\to\infty$ and let $(\alpha,\beta)\vdash nd$ have a fixed number $s\ge3$ of upper rows $\alpha$ and a lower list $\beta$ of length at most $N=n-s$. Pad by zeros. Use
$$
 \begin{aligned}
    \mu&=|\beta|/N,\qquad D=d-\mu,\qquad
                  J=\dim\mathbf S_\beta\mathbb C^N,\\
    \kappa_N(\beta)&=\sum_i(\beta_i-\mu)^2+
                                    \sum_{i<j}(\beta_i-\beta_j).
 \end{aligned}
$$
Take $D>0$. Suppose the upper proportions in $|\alpha|$ converge, with $h$ positive limits, and the pairwise ratios of upper lengths have extended limits. Set $d_i=D$ on the first $h$ rows. Group the others by positive finite limiting ratio and set their $d_i$ equal to the first length of their group divided by $n$. Write
$$
              A=\min_i d_i,\qquad B=\frac{D^{h-1}}{(h-1)!}
                                                  \prod_{i>h}d_i .
$$
Our hypotheses are
$$
   1\le \sigma\le C\sqrt n,\quad \kappa_N(\beta)\le C n^2\sigma^2,\quad
      \frac{A}{\sigma\log n}\longrightarrow\infty,\qquad
      \frac Bn\longrightarrow\infty.                                         \tag{4}
$$
In particular $D\to\infty$ and $|\alpha|=nD+s\mu\sim nD$. We allow $D/(\sqrt n\,\sigma)\to0$. This is the range in which the earlier [separation of scales](../row-products/Rows.md#8-a-separate-scale-for-the-lower-rows) may no longer bound the quadratic remainder in the fixed-point factors by a constant.

Put $E=\{w:\sum_{i\le h}w_i=0\}$ with the Euclidean metric on the real space. Take $X_i=e^{w_i/d_i}$, with $w_i<0$ on the real locus for $i>h$. Use the [contours around the upper letters](../intermediate-rows/Contour.md#1-contours) and define
$$
 \begin{aligned}
   \mathcal D(F)&=\frac{1}{2\pi\mathrm i}
          \int_\Gamma\frac{u^{D+s-1}F(-\log u)}{\prod_i(u-X_i)}\,du,
                 &H&=\mathcal D(1),\\
   f(w)&=n\log H-\sum_i(\alpha_i+s-i-\mu)w_i/d_i,
                 &\Delta(X)&=\prod_{i<j}(X_i-X_j).
 \end{aligned}
$$
All logs near one use the branch vanishing at one. Let $w_{\ast}$ be the local minimum of $f$ on the real ball specified below and let $\mathcal B$ be the Hessian of $\log H$ on $E$ at $w_{\ast}$. In a determinant on $E$ use an orthonormal basis.

**Proposition 3.** With the positive trace $\mathcal Z$ defined in Section 4, under (4) one has
$$
 \begin{aligned}
 [s_{(\alpha,\beta)}]h_n[h_d]
   &\sim \frac{\mathcal Z}{n!}
          \frac{\sqrt h\,D^{1-h}\prod_{i>h}d_i^{-1}}
               {(2\pi n)^{(s-1)/2}\sqrt{\det\mathcal B}}\,
                                 \Delta(X(w_{\ast}))>0,\\
 \log\mathcal Z
   &=\log J+f(w_{\ast})+O\left(n^2/B+n\sigma^2/D^2\right).
 \end{aligned}                                                              \tag{5}
$$
The equivalence retains the full trace. The second line is a logarithmic estimate and its error can diverge.

**Contour estimates.** On compact sets of the scaled parameters with the stated real signs and bounded imaginary parts, the log variable $z=-\log u$ satisfies
$$
     |z|\le C/A,\qquad \int e^{cD|z|}\,|d\mathcal D|\le C B,\qquad
     H/B\longrightarrow G(w)=
       \mathbb E\exp\left(\sum_{i\le h}w_i V_i\right)
                                   \prod_{i>h}(-w_i)^{-1},                   \tag{6}
$$
where $V$ is uniform on the simplex of $h$ proportions. Indeed the first circle has radius $C/D$ and yields the displayed limit by scaling $u-1$ by $D$. Each later contour of scale $d_i$ costs at most $CB e^{-cD/d_i}$ by the pole distances and its negative scaled real part. This is the proof in [the centered integral](../centered-variance/Integral.md#1-contours-and-true-degree-rules), requiring here only divergence of the scales and separation between successive groups. It gives convergence of fixed derivatives on smaller neighborhoods.

The limit of $f/n-\log B$ is $\log G$ minus a linear form with coefficients $\lim\alpha_i/(n d_i)$. The top coefficients are positive and sum to one and all the others are positive. Hence there is a unique limiting critical point as in [the finite tilt argument](../intermediate-rows/Contour.md#2-the-finite-tilt). The first gauge uses the strictly positive simplex covariance, and the other equations give the negative reciprocals of the coefficients. Take a fixed small closed ball about this point on $E$. The Hessian is uniformly positive there, and $w_{\ast}$ exists in the interior and converges to the center. Use slightly larger complex neighborhoods where $H/B$ is bounded away from zero.

## 3. The signed integral at the smaller scale

Let $V_\beta=\mathbf S_\beta\mathbb C^N$ and write $V_K$ for the weight space of a content $K$, with coordinate stabilizer $S_K$. For $k\ge0$ put
$$
          x(k)=|k-\mu|/A,\qquad v(k)=|k-\mu|/D,\qquad
          \delta=\sqrt{\sigma\log n/A}.
$$
A coordinate is good if $x(k)\le\delta$. Thus $\delta\to0$ and $\delta A/\sigma$ grows faster than $\log n$. A good content has all coordinates good. We use two probability laws on contents, with weights $\dim V_K/J$ or, more generally, $\operatorname{Tr}_{V_K}W/\operatorname{Tr}W$ for the operator in Section 4.

**Moment input.** For either law and every subset $I$ the [centered weight estimate](../centered-variance/Weights.md) gives
$$
          \mathbb E_W \exp\left(\frac{c_0}{\sigma}
                   \sum_{i\in I}|K_i-\mu|\right)\le C_0^{|I|}.               \tag{7}
$$
Use the test scale $\sqrt n\,\sigma$ there, and take $W=1$ for the dimension law. We verify the other operator hypotheses in Section 4. As in [the unsigned expansion](../centered-variance/Weights.md#3-shapes-in-the-unsigned-expansion) this also holds with the ordinary law at rank $n$ of $\nu\subseteq\beta$ with at most $sn$ boxes removed, using the same $\mu$. Padding increases $\kappa$ by $s|\beta|+|\beta|^2(1/N-1/n)=O(n^2)$. The removals cost $O(n^2)$ in the linear sum and at most double the old centered square sum plus $O(n^2)$, by testing the old mean. The mean changes by $O(1)$.

Two consequences will be useful. For every fixed $C_1$ one has $\mathbb E_W e^{C_1\sum_i x(K_i)}\le e^{O(n\sigma/A)}$ by log convexity in (7). Also, writing $I_0(K)$ for the bad coordinates, for every fixed $L>0$,
$$
  \mathbb E_W\left[\mathbf1_{I_0\ne\varnothing}
             \exp\left(C_1\sum_{i\in I_0}(1+x(K_i))\right)\right]
                                                       =O_L(n^{-L}).        \tag{8}
$$
For each possible nonempty $I_0$ use half the coefficient of (7) to pay the exponential and the other half for the restrictions $|K_i-\mu|>\delta A$. The sum is bounded by $(1+C_2 e^{-c\delta A/\sigma})^N-1$ at rank $N$.

**Fixed and moved sites.** Use the Laurent character
$$
    R(X)=[s_\beta(Y)]\prod_{i,j}(1-Y_j/X_i)\, h_n[h_d(X,Y)] .
$$
Here $Y$ is a second alphabet of sufficient length. By the Weyl denominator, $[s_\alpha]R$ is the required multiplicity. At a fixed site the rule is $h_{d-k}(X)$, taken as zero for $k>d$. For a cycle of length $l$ with common content $k$ use $h_{d-k}(X^l)$ with the same convention. On all phases at the given real radii,
$$
                       |h_{d-k}(X^l)|\le C^l B e^{Cl v(k)}.                   \tag{9}
$$
Indeed the residual degree is at most $D(1+v(k))$. Sum the secondary letters geometrically and bound the choices on the first block at fixed remaining sum by $C D^{h-1}(1+v(k))^{h-1}$. For fixed sites the extended rule $\mathcal D(e^{(k-\mu)z})$ agrees with the actual one through the cap. Its error above the cap is at most $CB e^{C x(k)}$ by (6).

For a complex normalizer $|H_0|\asymp B$ and $a_0=O(1/D)$ put $c_H=H/H_0$, $b_j=-\log X_j-a_0$. Take $t_j\ge0$ with $y=\sum_j t_j\le1$. Define
$$
 \begin{aligned}
  p_k&=H_0^{-1}e^{-a_0(k-\mu)}h_{d-k}(X),\\
  q_k(t)&=p_k-c_H\sum_{j=1}^s t_j e^{(k-\mu)b_j},\\
  g_l(k)&=H_0^{-l}e^{-l a_0(k-\mu)}h_{d-k}(X^l)\qquad(l\ge2),\\
  U_K(t)&=\sum_{\pi\in S_K}\pi\prod_{\pi i=i}q_{K_i}(t)
                                  \prod_{c:\,|c|\ge2}g_{|c|}(k_c).
 \end{aligned}
$$
The last product runs over moved cycles and $k_c$ is their common content. With ordinary simplex volume we have
$$
   \frac{n!R(X)}{H_0^n\prod_i X_i^\mu}
       =\frac{n!}{N!}c_H^s\int_{y\le1}
             \sum_K\operatorname{Tr}_{V_K} U_K(t)\,dt+O(J e^{-c n}).          \tag{10}
$$
Fractional powers on the left use the chosen logs. This assertion is on compact sets as in (6). The normalizer can be chosen independently of $H$ at zeros of the latter.

**Justification of (10).** The algebra is [the signed simplex identity](../signed-integral/Integral.md#1-an-algebraic-identity) with [marked cap corrections](../tilted-weights/Cap.md) in the normalization of [the centered formula (4)](../centered-variance/Integral.md#2-a-normalization-also-valid-at-zeros-of-the-contour-integral). For $f_0$ moved and $p$ marked sites there are $F=n-f_0-p$ extended sites, with $M=F-s$ after subtraction. The identity is exact through total log degree $M$ for $M\ge0$. The functional on the centered extended logs has mass $c_H$, giving $c_H^s$ and the subtraction coefficient $c_H$ by homogeneity, also at zero by polynomial continuity. The factor $F!/M!$ times the ratio of counts of the moved and marked sites at the two ranks is $n!/N!$. The common centering exponent vanishes since $|\beta|=N\mu$. Tracing the moved cycles in the weight basis and summing the choices of marks yields the actual capped rules in (10).

We detail the errors since $D$ may be smaller than $\sqrt n$. A cycle profile with $f_0$ moved sites in $j$ nontrivial cycles has weight at most $C^{f_0}B^{j-f_0}$ before counting permutations and the content factors in (9). The sum including the counts of permutations is at most
$$
          \exp\left(\sum_{l\ge2} C^l n^l B^{1-l}/l\right)
                              =\exp(O(n^2/B))=e^{o(n)} .
$$
The tail $f_0\ge n/4$ is at most $e^{-c n\log(B/n)}$ by inserting $(B/n)^{f_0/4}$ in the sum. The same count applies to subgroups.

For $F\ge n/2$ use the log dilation circle of fixed radius $R_0>1$ from [the Taylor remainder proof](../centered-variance/Integral.md#3-error-in-4). After recombination the extended and subtracted logs are bounded by $C R_0/A$. Remove the subtracted letters first in taking absolute values. This costs at most $e^{C n}J$ in unsigned dimensions by [dual Pieri](../square-sum/Cycles.md), giving precisely the rank-$n$ shapes covered after (7). The removed monomials and their inverse centering cost $e^{O(R_0 n/A)}$. On ordinary letters the normalized product, apart from the profile factor, costs at most $C^n e^{C R_0\sum_i x(K_i)}$. In (9) a root cycle uses the average of the exponents on its sites, so its displacement times its length is at most the sum of theirs. On the simplex side the same exponential bound holds in rank $N$ by the individual factors. Both expected exponentials cost $e^{o(n)}$ for each fixed $R_0$ by (7). The factor $C^n$ is independent of $R_0$. Cauchy's bound above $M\ge n/3$ now pays the entire exponential cost, including $2^n$ choices of marks, by choosing $R_0$ large first.

For $F<n/2$ use the actual dilation one. Each marked site has $|K_i-\mu|>D$. Using half the coefficient of (7) on those sites saves $e^{-c pD/\sigma}$ in addition to an $e^{O(n)}$ cost. This holds in both unsigned expansions. Either $p\ge n/4$ or $f_0\ge n/4$, so the saving or the profile tail suffices. This argument includes missing simplex terms when $M<0$. It proves (10).

## 4. Putting the fixed factors into the exponent

Locally put $H_0=H$ and $a_0=\mathcal D(z)/H$. On good sites the cap is inactive and
$$
               p_k=1+O(v(k)^2),\qquad
               q_k(t)/p_k=1-y+O(\delta y).                                  \tag{11}
$$
For the first formula expand $e^{(k-\mu)(z-a_0)}$ under $\mathcal D/H$ using (6). The linear term is zero. For the second, $|(k-\mu)b_j|\le C\delta$. All estimates hold on a fixed complex neighborhood.

On the group $I_k$ of sites of given content $k$, assign the identity weight one at fixed sites and cycle weights
$$
               u_l(k)=g_l(k)/p_k^l\quad(l\ge2)
$$
for good $k$. For bad $k$ set these cycle weights to zero without dividing. Write $L_K$ for the sum over the groups of the central logarithms of these class sums. Since $|u_l|\le C^l B^{1-l}$, the [central logarithm estimate](../separate-saddles/Minima.md#1-central-logarithms) gives norm $O(j^2/B)$ on a group of size $j$ and change $O(j/B)$ on deleting a site. To recall why, isolate the cycle containing the last site and divide by the class sum on the other sites. Induction bounds the resulting ratio minus the identity by $\sum_{l\ge2} C^l (2j/B)^{l-1}=O(j/B)$ using the inverse ratios of smaller subgroups. Logarithms along a nested chain commute and sum to a central logarithm by analytic continuation from zero moved weights. Varying the cycle weights by at most $C^l B^{1-l}u$ changes the logarithm by $O(j^2 u/B)$ by Cauchy's estimate along a line.

For a stabilizer isotypic component $\rho$ on $V_K$ let $\ell_{K,\rho}$ be the scalar of $L_K$ there. Our new exponent on this component is
$$
 \begin{aligned}
         R_K(w)&=\sum_{i\notin I_0(K)}\log p_{K_i}(w),\\
         F_{K,\rho}(w)&= f(w)+R_K(w)+\ell_{K,\rho}(w),\\
         W|_{V_{K,\rho}}&=\exp\left(\min_w F_{K,\rho}(w)\right) I,
                    \qquad \mathcal Z=\operatorname{Tr}_{V_\beta} W .
 \end{aligned} \tag{12}
$$
Use logs near one for $R_K$ and the closed real ball of Section 2 for the minima. Goodness is determined solely by the fixed scales and content. The exponents are analytic in $w$ near the ball and real on its real locus. Uniformly, with fixed derivatives on smaller neighborhoods,
$$
               |R_K|+|\ell_{K,\rho}|
                    \le C(n\delta^2+n^2/B)=o(n).                              \tag{13}
$$
Consequently the minima are interior and unique for large $n$, and all the minimizing points $w_{K,\rho}$ have distance $o(1)$ from $w_{\ast}$.

**Transfer under the new operator.** The positive weight $W$ preserves contents and is permutation invariant. For any two sites $i,j$ omit their terms from $R_K$ and remove them from all stabilizer groups in $L_K$, retaining $f$ and the same parameters. Minimize on the joint reduced eigenspaces to form $W^{ij}$. Full and reduced families commute on each weight space by centrality and the subgroup inclusion. On common eigenvectors the change before minimization, and hence also between the two minima, is $O(\delta^2+n/B)=o(1)$ by (11) and the deletion bound. Thus $e^{-o(1)}W\le W^{ij}\le e^{o(1)}W$.

The reduced families depend only on the other contents and permutations away from the pair. They commute with $E_{ij},E_{ji}$ and the off-diagonal blocks for this pair in the square of the [centered coupling](../centered-variance/Weights.md#1-centering-the-block-matrix). Those maps change only the two contents and commute with all permutations off the two sites. They therefore preserve the joint reduced eigenvalue functions, and intertwine their minima. This proves the hypotheses of (7) for $W$. Bounding the whole omitted sum by $O(n\delta^2)$ in this step would be insufficient.

**Size of the trace.** To improve (13) in the logarithm of the sum, bound $|R_K|$ by $C\sum_{i\notin I_0}v(K_i)^2$. Under ordinary weights (7) gives $\mathbb E v(K_i)^2=O(\sigma^2/D^2)$. For any fixed $C_3$ on good coordinates,
$$
        e^{C_3v(k)^2}-1\le C_4(\sigma/D)^2
                                         e^{c_0 |k-\mu|/\sigma}.
$$
This follows from $v(k)\le\delta$ and boundedness of $z^2e^{-c_0 z}$ on $z\ge0$. Expanding the product and using (7) gives an upper cost $e^{O(n\sigma^2/D^2)}$. Jensen gives the corresponding lower bound with negative exponent. Apply these bounds to the scalar minima in (12), using $|\ell|\le Cn^2/B$, to obtain the second line of (5).

## 5. Local amplitudes and exceptional weights

Fix a sufficiently small constant $y_0>0$. Let $U_{K,\rho}(t)$ denote the scalar of $U_K(t)$ on the indicated component. Define the amplitude
$$
         A_{K,\rho}(w)=\frac{n!}{N!}
            \int_{y\le y_0} U_{K,\rho}(t)e^{-R_K-\ell_{K,\rho}}\,dt .
$$
It is analytic and symmetric in the upper letters within each scale group by the corresponding permutation of the integration variables.

**Good contents.** Uniformly on a fixed complex neighborhood, for $y\le y_0$,
$$
    U_{K,\rho}(t)e^{-R_K-\ell_{K,\rho}}
        =(1-y)^N \exp\left(O\left((\delta+n/B)ny\right)\right).               \tag{14}
$$
Indeed extract the product of all $q_k(t)$. Dividing by the $p_k$ gives the fixed factors in (11) and their product has the stated form. The remaining class logarithms use $g_l/q_k(t)^l$ in place of $g_l/p_k^l$. The whole interpolation between denominators stays away from zero. The change in cycle weights is at most $C^l B^{1-l}y$, so the sum of log changes is $O(n^2y/B)$ by Section 4. This proves (14), even when $\sum_i v(K_i)^2$ is unbounded.

In particular $A_{K,\rho}=1+o(1)$ uniformly for good contents. The full integral of $(1-y)^N$ is $N!/n!$. Its part at $y>y_0$ is exponentially small after normalization. On the retained part use (14) first for bounded $ny$ and then dominate by $e^{-cny}$ with volume element $y^{s-1}dy/(s-1)!$.

**All contents.** For good coordinates alone the same computation retains $(1-y)^{N-|I_0|}$. On bad groups sum the absolute coefficients. By (9) and the bounds on the subtracted terms, each bad site costs at most $C e^{C x(K_i)}$ in addition to the moved profile factors. The profile sum within these groups costs $e^{C |I_0|^2/B}$. The missing powers of $1-y$ cost at most another constant per bad coordinate. Consequently throughout the neighborhood
$$
   |U_{K,\rho}(t)e^{-R_K-\ell_{K,\rho}}|
          \le e^{-cny}\exp\left(C\sum_{i\in I_0}(1+x(K_i))\right).
$$
Integrating gives a majorant $M_K=C'\exp(C\sum_{i\in I_0}(1+x(K_i)))$ for the amplitudes. By (8),
$$
     \mathbb E_W M_K=O(1),\qquad
          \mathbb E_W[\mathbf1_{I_0\ne\varnothing} M_K]=O_L(n^{-L})           \tag{15}
$$
for every fixed $L$, also with the ordinary law. This is why the correction is included in the minimum even though the exceptional event is defined using only the contents.

**Large simplex mass.** The part with $y>y_0$ in (10) costs $O(J e^{-c n})$ locally. On good fixed sites $|q_k(t)|\le1-y_0/2$ by (11), valid for the fixed factors up to $y=1$. With fewer than $n/4$ moved sites extract this saving on all fixed sites, charging the missing decay and the factors on bad sites to the exponential in (8). Good moved sites cost $C^l B^{1-l}$ on each cycle. Sum using the ordinary law and the profile bound $e^{o(n)}$. Larger supports use the profile tail directly. Thus the local expansion of the left side of (10) is
$$
        \sum_{K,\rho} \dim V_{K,\rho}\ e^{R_K+\ell_{K,\rho}} A_{K,\rho}
                                                        +O(J e^{-c n}).      \tag{16}
$$

## 6. Integration and division at ties

We specify the absolute error controls and the relative normalization. Homogeneity permits fixing the physical phase $\theta_h=0$. Subtract the first-block mean phase and use scaled angles $u_i$ equal to $d_i$ times the remaining angles, with principal representatives for the secondary differences. The [Fourier measure](../intermediate-rows/Fourier.md#1-removing-the-common-phase) is
$$
                \frac{\sqrt h}{(2\pi)^{s-1}}
                   D^{1-h}\prod_{i>h}d_i^{-1}\,du
$$
with Euclidean measure on $E$. The first $h-1$ coordinate directions project onto the first gauge with Gram determinant $1/h$. The other directions are translated and scaled. The only fractional powers are local normalizations after removing the common phase.

**Exterior angles.** Let $\delta_H$ be the maximum circular distance in the first block and let $U$ be the maximum of $D\delta_H$ and the $d_i|\theta_i|$ for $i>h$. When $U$ stays bounded, the scaled differences stay bounded. Outside the fixed local ball about zero, (6) gives $|H(w_{\ast}+\mathrm i u)|\le(1-2\varepsilon)H(w_{\ast})$ with some fixed $\varepsilon>0$. The limiting simplex and independent exponential densities have no constant phase on the gauge except at zero. Use (10) with $H_0=(1-\varepsilon)H(w_{\ast})$ and $a_0=0$. Now $|c_H|\le1$. On good fixed sites $q_k=c_H(1-y)+O(\delta)$ by (6). The product costs at most $e^{O(n\delta)}$ there, and (8) for ordinary weights pays for the other sites after extracting the profiles. Thus the normalization gain $(1-\varepsilon)^n$ gives exponential decay.

For $U$ above a sufficiently large fixed constant use the actual formulas before (10). At a fixed site the bound in (9) improves to $CB e^{C v(k)}/U$. For a maximal first-block separation, sum the two separated letters at fixed combined degree, costing at most $C e^{C v(k)}/\delta_H$ by the geometric sum. For a maximal secondary angle use that letter and letter $h$ instead, costing $C e^{C v(k)}/|\theta_i|$. The other free choices give respectively $D^{h-2}\prod_{i>h}d_i$ or $D^{h-1}\prod_{j>h,j\ne i}d_j$ up to $C e^{C v(k)}$, as in [the exterior calculation](../centered-variance/Extraction.md#3-exterior-angles). With the unsigned dimension cost $e^{O(n)}J$ as in Section 3, the content expectation costs $e^{o(n)}$ by (7). At fewer than $n/4$ moved sites choose the fixed cutoff for $U$ large enough to pay all these costs. At larger supports use the profile tail. Both exterior bounds give $O(J e^{f(w_{\ast})-cn})$ before division by $n!$ and up to polynomial factors.

**Translation.** The local integral after (16) is a sum of integrals of
$$
              e^{F_{K,\rho}(w_{\ast}+\mathrm i u)}
                      A_{K,\rho}(w_{\ast}+\mathrm i u)\Delta(X(w_{\ast}+\mathrm i u))
$$
over a fixed small ball in $E$, with component dimensions, the Fourier measure and $1/n!$ outside. The absolute error in (16) is harmless since $\operatorname{Re} f(w_{\ast}+\mathrm i u)\le f(w_{\ast})-c n\|u\|^2$ locally. Translate each real center to $w_{K,\rho}$ by integrating along the segment, converting the derivative by the Cauchy–Riemann equations to an integral over the boundary sphere. The displacement is $o(1)$, so (13) and the Hessian bound give an upper bound $f(w_{\ast})-c'n$ for the real part of the exponent there. The ordinary version of (15) sums the amplitude bounds to $O(J)$, and $\mathcal Z\ge J e^{f(w_{\ast})-o(n)}$ absorbs the errors. On the translated balls the real part decreases at least quadratically from each minimum in imaginary directions. By (15) the total contribution from bad contents is now $O_L(\mathcal Z n^{-L})$ for every $L$ before common factors.

**The alternant.** Write $G_{K,\rho}=\log H+(R_K+\ell_{K,\rho})/n$. This function after subtracting $\log B$ and its fixed derivatives converge uniformly on smaller neighborhoods to the corresponding limits from (6). For an upper pair in the same scale group with equal limiting parameters and $i<j$, at either the shifted or unshifted minimum $w$ one has
$$
       \frac{\alpha_i-\alpha_j+j-i}{n d_i}
        =(w_i-w_j)\,\frac12\int_0^1
           (e_i-e_j)^{\mathsf T} G''_{\mathrm{loc}}(w(t))(e_i-e_j)\,dt,            \tag{17}
$$
where $w(t)$ joins the transposed point to $w$ and $G_{\mathrm{loc}}$ is $G_{K,\rho}$ or $\log H$ respectively. Subtract the two gradient equations and use symmetry. Both integrals have the same positive limit. Hence the two differences have ratio $1+o(1)$ even at equal row lengths. For distinct limiting parameters in one group the ordering follows from strict convexity of the symmetric limiting log transform along the transposition segment. Across groups $(X_i-X_j)d_j$ tends to a positive number for $i<j$. Thus the alternants have ratio $1+o(1)$ uniformly and the original alternant is positive and at least $n^{-C}$.

For clarity on the order of approximation set $Q(w)=\Delta(X(w))\prod_{i<j}d_j$. It is holomorphic and uniformly bounded on a smaller neighborhood. In a good component rescale $u=z/\sqrt n$ and use its critical equation. After removing the real exponential and common factors the integral over $\|z\|\le n^{1/16}$ is the value at $w=w_{K,\rho}$ of
$$
 \int_{\|z\|\le n^{1/16}} e^{n[G_{K,\rho}(w+\mathrm i u)-G_{K,\rho}(w)
                  -\mathrm i\langle\nabla_E G_{K,\rho}(w),u\rangle]}
                       A_{K,\rho}(w+\mathrm i u)Q(w+\mathrm i u)\,dz .
$$
The discarded tail is exponentially small in $n^{1/8}$. Uniformly for complex $w$ near the limiting point the last display equals
$$
        \frac{(2\pi)^{(s-1)/2} A_{K,\rho}(w)Q(w)}
                {\sqrt{\det(G_{K,\rho}''(w)|_E)}}+O(n^{-1/2})
$$
by Taylor expansion with cubic error $O(\|z\|^3/\sqrt n)$ and the Gaussian bound. The error alternates on every tied group. Divide holomorphically by the product of the tied differences. On a fixed complex line direction in $E$ separating each such pair, a small circle around any point of a smaller neighborhood keeps all these differences bounded away from zero. The maximum principle retains the $O(n^{-1/2})$ bound after division, as in [analytic division at ties](../row-scales/Integration.md). Hence the error at the shifted point is $O(n^{-1/2} Q(w_{K,\rho}))$. The amplitudes tend to one, the Hessian determinants have ratio tending to one with $\det\mathcal B$, and the good components carry $(1-o(1))\mathcal Z$ by (15). Restoring the measure proves (5).

## 7. Applying the formula at bounded ratios

Assume $1<b/a\le C$ and the sequence hypotheses of Theorem 1. Decrease $\eta$ if necessary so $0<\eta<1/4$. Suppose the asserted conclusion fails along a subsequence. We can discard any instance where the [clipping theorem](../clipped-variance/Clipping.md#1-a-test-at-every-gap) or the [row count](../row-products/Rows.md#1-two-comparisons) at exponent $\xi=\eta/100$ applies. Both give $T>0$ and $T\ge b^{b-a} S$.

As in [the earlier choice of scales](../row-products/Rows.md#9-bounded-ratios-in-the-product-criterion), for some fixed $R\ge r$ the tail beyond $R$ has total deviation from a common integer $c\le2a$ of order $O(a^{1+2\xi})$ and maximum deviation $O(a^{1+\xi})$. Indeed the rows above $b(\log b)^{40}$ number $O((\log b)^4)$ and those after $R$ are below $b a^\xi$, while the sum of deviations of the other rows is $O(b(\log b)^{84})$. This includes the padded zeros.

Pass to limits of $\log\max(1,\lambda_i/a)/\log a$ for $i\le R$. Take $\tau\in(3\xi,4\xi)$ avoiding those finitely many limits and let $s$ count the limits greater than $\tau$. Then $s\ge r$ and for some fixed $\nu>0$ all selected parts are at least $a^{1+\tau+\nu}$ eventually. Split after $s$ at both ranks $n=a,b$ with $d=ab/n$. The lower list has $\kappa_{n-s}=O(a^{2+2\tau})$. For the tail beyond $R$ test $c$ for the squares, multiplying the total and maximum deviations, and bound the linear sum by the rank times the total deviation. The finitely many intervening entries have deviations $O(a^{1+\tau})$ and the same argument applies. Removing zeros cannot increase either variance numerator.

After taking subsequences to separate scales, at both ranks
$$
     D_n=\frac{|\alpha|-s d}{n-s}\asymp\lambda_1/a,\quad
     A_n\ge c_1 a^{\tau+\nu},\quad
     B_n\asymp\prod_{i=2}^s(\lambda_i/a),\quad B_n/n\to\infty.
$$
Indeed the first $r$ parts supply the required product and all added factors diverge. Thus (4) holds with $\sigma=a^\tau$ and both multiplicities are eventually positive. Here we are on the subsequence left after the two initial tests.

**Vanishing first share.** Suppose $\lambda_1=o(ab)$. Write $g=b-a$ and $J_n=\dim\mathbf S_\beta\mathbb C^{n-s}$. Since $|\beta|\sim ab$, the total deviation bound for the lower list implies $c/a\to1$, then $b/a\to1$ by the $g$ zeros. By (5),
$$
                     \log(T/S)=\log(J_b/J_a)+o(ag).                         \tag{18}
$$
Indeed both normalized critical values $f_n(w_{\ast,n})/n-\log B_n$ have the same limit by (6), including the linear term since $\mu/(n d_i)\to0$. Also $D_b/D_a=1+O(g/a)$ by the displayed formula and the intermediate scales have ratio $a/b$. The critical values therefore differ by $O(g\log a)+o(a)$. The factorials cost $O(g\log a)$, the scale and alternant logs are $O(\log a)$, and both errors in the second line of (5) are $o(a)$.

In fact $\log(J_b/J_a)=(\log 4+o(1))ag$ by [the Weyl dimension argument](../centered-variance/Comparison.md#4-the-dimension-gain). At each rank $a-s\le l<b-s$ the normalized increment is
$$
            \frac1a\sum_{i=1}^l\log\left(1+\frac{\beta_i}{l+1-i}\right).
$$
The sum of $|\beta_i-a|$ is $o(a^2)$ uniformly. For denominators at least $\varepsilon a$ replace $\beta_i$ by $a$ at cost $o(1)$ for fixed $\varepsilon$. For smaller denominators sortedness gives $\beta_i=O(a)$ and both end sums are $O(\varepsilon(1+|\log\varepsilon|))$. This gives the integral $\int_0^1\log(1+1/x)\,dx=\log 4$. This proves the contradiction in this branch. For the example of Section 1 use $s=h=4$, $D_n\sim L$, $B_n\sim L^3/6$ and $\sigma=O(1)$ in (4). Only the target has a padded zero, and it contributes $O(a^2)$ to $\kappa$. Thus (18) gives (3) directly.

**Positive first share.** Otherwise pass to a positive limiting first share. Now $D_n\asymp a$, so the earlier [formula (19)](../row-products/Rows.md#8-a-separate-scale-for-the-lower-rows) applies with $\sqrt n a^\tau\le D_n$ and $a^\tau=o(A_n)$. Use its minimized trace, which omits $R_K$. The [comparison at identical letters](../row-products/Rows.md#9-bounded-ratios-in-the-product-criterion) gives
$$
                          \log(T/S)\ge g\log(B_b/b)-O(g).                    \tag{19}
$$
We emphasize the hypotheses there. Extend each lower weight by zeros and test the source minimum at the target letters. The class logarithms change by $O(ga/B_a)$, using the central deletion and degree difference estimates with $D_n\asymp a$. The unperturbed exponent increases by at least $g\log B_b-O(g)$, and the scale and alternant ratios stay bounded above and below by positive constants. These steps use $B_n/n\to\infty$ and no power margin. Since $B_b/b\to\infty$, (19) is also a contradiction. This completes the bounded-ratio assertion.

## 8. Rectangles and the area of the first columns

We now work with $2a\le b<a^2$. The first step is useful independently of (1). For $u\ge1$ write
$$
             E_u(\lambda)=\sum_i\min(\lambda_i,u).
$$
We show that for some fixed $C$ every sufficiently large counterexample in this range has
$$
             E_{\lceil a\log a\rceil}(\lambda)\le C a(\log a)^2.              \tag{20}
$$
The earlier [area bound](../shifted-layers/Layers.md#1-the-area-bound) gives $E_b=O(b\log b)$ in this range. It will be used at a smaller rank.

**Uniform rectangles.** There is an absolute integer $M_0$ such that for all sufficiently large $a$ and every $1\le i\le a$,
$$
                  [s_{((M_0a)^i)}]h_{M_0i}[h_a]>0 .                         \tag{21}
$$
To see this, first take $i$ large. Choose $d=i$ or $i+1$ with the parity of $a$, so $d\le a$. Use the area theorem at smaller and larger parameters $d,2i$ and the rectangle $((2d)^i)$. Its area in the first $2i$ columns is $2i^2$ and $2i-d\ge i-1$, so the theorem gives a positive target for all sufficiently large $i$. This gives an invariant at degree $d$ per site on $2i$ sites of dimension $i$. It has determinant weight $2d$ and is symmetric in the sites.

For any number $w$ of sites divisible by $i$ there is a nonzero symmetric polynomial of degree two at each site with determinant weight $2w/i$. Sum over partitions of the sites into groups of size $i$, multiplying squared determinants within the groups. The resulting polynomial is positive at real configurations in general position. Multiplying the previous invariant by the appropriate power raises $d$ to $a$ and gives width $2a$ on $2i$ sites. Here multiplication is in the polynomial algebra of the same sites.

For the finitely many smaller $i$ use the [discriminant argument](../dual-count/Complement.md#4-filling-an-arbitrary-residual-diagram-with-degree-k-sites) at degree three. In dimension $i\ge2$ the locus of singular cubics is an irreducible hypersurface. Indeed the incidence of the vanishing first derivatives is a vector bundle over projective space with fiber codimension $i$, and $\sum_{j=2}^i x_j^3$ has a single singular point. Its equation supplies a determinant line in $\operatorname{Sym}^{w_i}(\operatorname{Sym}^3\mathbb C^i)$ for some positive $w_i$. Take its $i$th power to get $i w_i$ sites with width $3w_i$. The same squared-determinant construction handles all higher odd degrees on those sites. Even degrees follow directly from the squares, and height one is immediate. Take $M_0$ a common multiple of two and the finitely many $w_i$.

This last enlargement uses multiplication in $\operatorname{Sym}(\operatorname{Sym}^a V)$, which adds site counts and highest weights. It also shows that if we remove any collection of rectangles from the column counts of $\lambda$, each of width $M_0 a$ and arbitrary height, then the residual label $\gamma$ has size $am$ for some integer $m$, and
$$
                   T\ge [s_\gamma]h_m[h_a].                                 \tag{22}
$$
Indeed a highest vector in dimension $i$ on the initial coordinates is also highest in larger dimension. Multiplication by a fixed product of these nonzero vectors is injective by the domain property. Removal at height $i$ decreases just the difference $\lambda_i-\lambda_{i+1}$.

**Retaining the first columns.** Put $H=\log a$ and $L=\lceil C_1 a H\rceil$ with a large absolute constant $C_1$. Set $E=E_L(\lambda)$ and $t=\#\{i:\lambda_i\ge L\}$. If $b<L$, then $E_b\ge bE/L$, so the area theorem gives $E=O(L H)$ on counterexamples. Take $b\ge L$. Reserve the first $L$ columns, of area $E$. At each of the remaining heights $i\le t$ remove as many full rectangles of width $M_0 a$ as possible. The rank left is at most $E/a+M_0t(t+1)/2$. If below $L$, restore rectangles until it first reaches $L$. This is possible since the original rank is $b\ge L$. The resulting $m$ satisfies
$$
        L\le m\le L+M_0 a+E/a+M_0 t^2,\qquad E_m(\gamma)\ge E .              \tag{23}
$$
The bound on the right allows for overshoot by one rectangle. The estimate is valid for $t=0$ as well.

Take $C_2$ sufficiently large. If $E\ge C_2 L H$, then $E\ge C_3 m\log m$ for any prescribed absolute $C_3$ by taking $C_1,C_2$ sufficiently large in that order. Indeed $t^2\le at\le aE/L$ and $\log m\le2H$. The area theorem therefore gives
$$
     [s_\gamma]h_m[h_a]\ge e^{G/2}D_a(\gamma),\qquad
     G=\log\frac{D_m(\gamma)}{D_a(\gamma)}
                 \ge \frac{(m-a)E}{2m}\ge E/4,                              \tag{24}
$$
where $D_j(\omega)=\dim\mathbf S_\omega\mathbb C^j$. Only the first $t$ rows were shortened, so by cancelling Weyl factors
$$
       S\le D_a(\lambda)\le D_a(\gamma)(1+ab)^{ta}
                                 \le D_a(\gamma)e^{3taH}.
$$
Since $E\ge t L$, taking $C_1>24$ suffices to pay this loss. By (22) this rules out a counterexample. We have proved $E=O(L H)$ and hence (20).

## 9. A bounded number of exceptional rows at the smaller degree

We claim that for every fixed $0<\zeta<1/4$, in counterexamples with $b/a\to\infty$,
$$
                     \#\{i:\lambda_i\ge a^{1+\zeta}\}=O_\zeta(1).             \tag{25}
$$
Let $L=\lceil a^{1+\zeta}\rceil$, $t=\#\{i:\lambda_i\ge L\}$ and $\rho=(\lambda_{t+1},\ldots,\lambda_a)$. By (20) there are $O(\log a)$ rows longer than $\lceil a\log a\rceil$, and all the others have total area $O(a(\log a)^2)$. Consequently $t=O(\log a)$ and $E_L=O(a^{1+\zeta}\log a)=o(a^2)$.

Reserve these $L$ columns and reduce the other column counts modulo $M_0a$ as in Section 8. The remaining rank is at most $E_L/a+M_0t^2=o(a)$. Restore rectangles until $m\ge K a$ for a fixed large integer $K$. Now $m\le K a+M_0 t\le(K+1)a$ eventually. The first $t$ rows of $\gamma$ still have lengths at least $L$, and $\rho$ is unchanged.

Take $P$ large enough for [the dimension lower bound (17)](../row-products/Rows.md#7-proof-of-the-row-count) at exponent $\zeta/2$ and $P\ge 40/\zeta$. If $t\ge P$ then $\gamma_P\ge m a^{\zeta/2}$ eventually. Since $a<m<a^2$ we get
$$
     T\ge\frac{D_m(\gamma)}{2(Ca)^{m-1} m!},\qquad
     D_m(\gamma)\ge D_{a-t}(\rho)(1+L/m)^{t(m-a)} .
$$
Keep the factors internal to $\rho$ and all pairs from the first $t$ positions to the new zeros. Thus the log gain over $D_{a-t}(\rho)$ is at least
$$
             (\zeta t/4-3)m\log a\ge(\zeta t/8)m\log a .
$$
Taking $K>32/\zeta$ contradicts $S\le D_{a-t}(\rho)e^{3ta\log a}$. This proves (25). The bound also holds uniformly on $2a\le b<a^2$ by the earlier row count at exponent $\zeta/2$ for $b\le(K+1)a$ and this argument above that ratio. All constants can be chosen before taking $a$ large.

## 10. An upper bound by multisets

Here is a finite estimate for the source when the product in (1) grows slowly. For a fixed $t\ge2$ let $\rho$ denote the list after row $t$. Set
$$
          P_a=\prod_{i=2}^t(1+\lambda_i/a).
$$
If $P_a\ge a$, then
$$
               S\le D_a(\rho)\exp\{a\log(P_a/a)+O_t(a)\}.                    \tag{26}
$$
Restrict to the first $t$ diagonal weights and the lower general linear group. Each highest vector of the required type has the upper weights $\lambda_1,\ldots,\lambda_t$ and is highest of type $\rho$ in the lower letters. Work first in the ordered tensor product of $a$ copies of $\operatorname{Sym}^b$. Group the summands by the ordered exponent vectors on letters two through $t$ at the sites. An invariant vector on one orbit is determined by its component at one ordering, so only multisets of these vectors need be counted. This uses the [restriction before symmetrization](../arbitrary-leading-rows/Blocks.md#1-two-estimates-with-matching-smaller-factors) with a different choice of which exponents to record.

For a fixed ordering, the degree left at a site goes to the first letter and the lower alphabet. Choosing the lower degrees determines the first exponents. The sum of multiplicities of $\rho$ over the allowed lower degrees is bounded by $D_a(\rho)$ by matrix Cauchy, since each list gives the corresponding weight multiplicity. Thus a single multiset has this bound even with ties.

Take $x_i=\lambda_i/(a+\lambda_i)$ for $2\le i\le t$, and $z=a/(2P_a)\le1/2$. The number of multisets of size $a$ with the required sums is bounded by
$$
       z^{-a}\prod_{i=2}^t x_i^{-\lambda_i}
                     \prod_{v\in\mathbb Z_{\ge0}^{t-1}}(1-z x^v)^{-1}.
$$
Omit zero-weight letters. The spatial factor is at most $e^{(t-1)a}$ and the logarithm of the infinite product is at most $2z\prod_i(1-x_i)^{-1}=a$. This proves (26).

When $|\rho|=O(a^2)$ we also have
$$
                          D_a(\rho)\le D_{a-t}(\rho)e^{O_t(a)}.               \tag{27}
$$
At rank $j=a-t,\ldots,a-1$ the product of the new Weyl numerators is at most $(|\rho|/j+(j+1)/2)^j$ by the arithmetic-geometric mean inequality. Divide by $j!$ and sum logarithms.

## 11. Finishing the product criterion

It remains to rule out a sequence of counterexamples with $b/a\to\infty$, $\lambda_r\ge a^{1+\eta}$ and $U_r\to\infty$. As in Section 7 take $\eta<1/4$. Fix $\zeta=\eta/10$. By (25) there are only boundedly many rows reaching $a^{1+\zeta}$. Pass to a fixed count and take limits of their exponents $\log(\lambda_i/a)/\log a$. Choose $\tau\in(2\zeta,3\zeta)$ distinct from those limits. Let $t$ count the limits above $\tau$. Then $t\ge r$ and, for a sufficiently small fixed $\nu>0$,
$$
       \lambda_t\ge a^{1+\tau+\nu},\qquad
       \lambda_{t+1}\le a^{1+\tau-\nu},\qquad
       |\rho|=O(a^{1+\tau-\nu}\log a)                                       \tag{28}
$$
for the suffix $\rho$ after $t$. The last estimate uses (20) again.

Write $h_i=\lambda_i-\lambda_{i+1}$ for $1\le i\le t$. Some $h_j/a^2\to\infty$ on a subsequence since $|\rho|=o(a^2)$, $t$ is fixed and $b/a\to\infty$. Choose an integer $K>10t/\eta$. At height $j$ keep $Ka^2$ columns plus the least nonnegative residue of $h_j-Ka^2$ modulo $M_0 a$. At every other height $i\le t$ keep all columns if $h_i<a^2$, and otherwise keep $a^2$ plus the residue of $h_i-a^2$ modulo $M_0 a$. Leave all greater heights unchanged. These are removals of the form (22). Their result has
$$
 \begin{gathered}
       Ka\le m\le C_{K,t} a,\qquad
       \gamma_i\ge\min(\lambda_i,a^2)\quad(1\le i\le t),\\
       (\gamma_{t+1},\ldots,\gamma_a)=(\lambda_{t+1},\ldots,\lambda_a) .
 \end{gathered}                                                             \tag{29}
$$
Indeed if a row changes then some contributing height retains at least $a^2$ columns. For the upper bound on $m$ include $t\lambda_{t+1}+|\rho|=o(a^2)$ as well as the retained short columns. Here the first part has a positive share since $\gamma_1\ge K a^2$.

Use Proposition 3 at $n=m,d=a$ with $s=t$. The lower shape is $\rho$, padded to $m-t$. By (28) its centered quantity is bounded by $(\lambda_{t+1}+m)|\rho|=O(a^{2+2\tau})$. Take $\sigma=a^\tau$. All upper scales are at least a fixed positive multiple of $a^{\tau+\nu}$ after decreasing $\nu$ if necessary, and $D\sim a$. Pass to subsequences with limiting upper ratios. Put
$$
                 U'=\frac1a\prod_{i=2}^t(\gamma_i/a).
$$
Then $B/m\asymp U'$. Whenever $U'\to\infty$, (5), $f(w_{\ast})=m\log B+O(m)$ and (22) imply
$$
            T\ge D_{a-t}(\rho)\exp\{m\log U'-O_{K,t}(a)\}.                   \tag{30}
$$
Here $D_{m-t}(\rho)\ge D_{a-t}(\rho)$ by Weyl dimension. Constants in the error may also depend on the subsequential scale limits.

If $\lambda_2\ge a^2$, then $\gamma_2\ge a^2$ and $\gamma_3\ge a^{1+\eta}$. Hence $U'\ge a^\eta$. Equation (30) beats $S\le D_{a-t}(\rho)e^{3ta\log a}$ by the choice of $K$. If $\lambda_2<a^2$, every height above one has been left unchanged. Thus $U'\ge U_r\to\infty$ and $P_a/a\asymp U'$. Equations (26) and (27) give $S\le D_{a-t}(\rho)\exp\{a\log U'+O_t(a)\}$. Now $m\ge Ka$ makes (30) sufficient even for arbitrarily slow divergence. These contradictions prove (1) by the sequence criterion. Failure of uniform constants would allow $a$ and $U_r$ to tend to infinity on counterexamples.

## 12. Deductions and limits of the result

Fix $r\ge3$. With $\eta=1/(3(r-1))$, either $\lambda_r<a^{1+\eta}$ or (1) bounds $(\lambda_r/a)^{r-1}$ by $Ma$ in a counterexample. Thus $\lambda_r=O_r(a^{1+1/(r-1)})$. To sum the deviations at $b<2a$, use the [earlier row count and clipping](../row-products/Rows.md#7-proof-of-the-row-count) at exponent $\eta$. Outside boundedly many initial entries the total error about the lower median of the clipped list is $O_r(a^{1+\eta})$. For $b\ge2a$ take $c=0$. Equations (20) and (25) show that after boundedly many initial rows the area is $O_r(a^{1+\eta}\log a+a(\log a)^2)$. In either range the remaining bounded number of rows from position $r$ cost $O_r(\lambda_r+a)$. This proves (2).

For any subsequence of counterexamples with simultaneous limits
$$
           u_i=\lim\frac{\log\max(1,\lambda_i/a)}{\log a}
$$
we obtain the additional restriction
$$
                    \min(1,u_2)+\sum_{i\ge3}u_i\le1.
$$
Indeed if $u_3>0$, apply (1) to every fixed partial product ending at a positive limit, taking $\eta$ below that limit. If $u_3=0$ all later terms vanish. This concerns the sum of the limiting exponents. No exchange of a limit with an infinite sum of lengths is needed.

The argument leaves open the regime where $U_r$ stays bounded for every fixed $r$. In the example of Section 1 replacing $L$ by $\lfloor a^{1/3}\rfloor$ keeps $B/n$ bounded, and the proof of (5) loses its small parameter for the central logarithms. The number of parts of order $a^{1+o(1)}$ can also grow. Neither the shape bound nor the multiplicity formula resolves these remaining regimes.

## 13. A correction of unbounded size

Here is a check on the scale of (5) which isolates the effect of $R_K$. Take an integer $u\to\infty$ and
$$
             N=u^3,\quad s=8,\quad n=N+8,\quad d=N+u-1,\quad
                           \beta=(N^{N-1},0).
$$
Divide the remaining area as evenly as possible among the eight upper rows. Thus $\mu=N-1$, $D=A=u$, $B=u^7/7!$, $\kappa_N(\beta)=O(N^2)$ and (4) holds with a bounded $\sigma$. The class logarithms have norm $O(n^2/B)=o(1)$. Nevertheless
$$
              \log\mathcal Z-\log J-f(w_{\ast})=-(7+o(1))u.                  \tag{31}
$$
Omitting the fixed-site logarithms from (12) would give an error of diverging magnitude in the logarithm.

Indeed $\mathbf S_\beta\mathbb C^N$ is the $N$th determinant power times the dual of the $N$th symmetric power. Its ordinary weights have $K_i=N-U_i$ with $U$ a uniform weak composition of $N$ into $N$ parts. The limiting critical point is zero. At $w=0$ the contour has value $H(D)=\prod_{j=1}^7(D+j)/7!$ by the residue at one, and $a_0=-\partial_D\log H$. Thus with $v=U_i-1$,
$$
          \log p_{K_i}(0)=
             \sum_{j=1}^7\left[\log(1+v/(D+j))-v/(D+j)\right]\le0.             \tag{32}
$$
The tangent gradient of $f$ at zero is $O(1/D)$ by near equality of the upper parts and symmetry of $H$. Uniform convexity gives $f(0)-f(w_{\ast})=O(1/(nD^2))$.

For the upper bound test each minimum at zero. Fix $R$ and keep only coordinates with $U_i\le R$, all good eventually. Under the ordinary law
$$
  \frac1N\sum_i (U_i-1)^2\mathbf1_{U_i\le R}
         \ge \sum_{k=0}^R(k-1)^2 2^{-k-1}-\varepsilon
$$
outside probability $e^{-c_{R,\varepsilon}N}$ for fixed $\varepsilon>0$ and large $N$. The law comes from independent geometric variables of masses $2^{-k-1}$ conditioned on sum $N$, an event of probability $\binom{2N-1}{N}2^{-2N}\asymp N^{-1/2}$. Apply the exponential bound for an average of bounded independent variables before conditioning. By (32) all other included terms are nonpositive. Expand the bounded terms to second order, use $N/D^2=u$, then let $R\to\infty$ and $\varepsilon\downarrow0$. The series tends to two, giving upper limit $-7$ after division by $u$.

For the lower bound, (7) and (8) justify the same expansion in expectation with cubic remainder $O(N/D^3)$ over the good sites. The marginal converges to the geometric law by counting compositions and has uniformly bounded exponential moments. Hence $\mathbb E R_K(0)=-(7+o(1))u$. On a smaller neighborhood (11) and Cauchy's estimate bound the gradient of $R_K$ at zero by $C\sum_i(U_i-1)^2/D^2$. Its expected squared norm is $O(N^2/D^4)$ by fourth moments. Each minimum of $F$ is at least $F(0)-C\|\nabla_E F(0)\|^2/n$ by the same convexity as above. The expected cost is $O(N/D^4)+o(1)=o(u)$ including the class and linear terms. Jensen's inequality under the dimension law, with components weighted by dimension, proves the lower bound in (31).
