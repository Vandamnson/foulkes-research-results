# Thinning concentrated deficit occupations

Research draft, 1 January 2027. This is a variant of the local isometries and the extra-letter step in [Operators](../diffuse-channel/Operators.md) and [Tags](../diffuse-channel/Tags.md). We use the [three-power isometry](LongChannel.md). The remainder of the argument is in the [main proof](Proof.md).

## 1. Hypotheses and scales

Use $a$ sites with deficit letters $X_1,\ldots,X_h,Z$ and excess letters $Y_1,\ldots,Y_j,W$, with $Z,W$ denoting all remaining letters, and $y=Y_j$. Suppose $g,h=a^{o(1)}$, $1\le j\le a^{.003}$. Start with harmonic highest vectors of types $\omega,\nu$ and total degree at most $a^{1+o(1)}$, at a prescribed common signed degree with a permutation character on any subset of the sites. Assume
$$
 \omega_h\ge.6a,\quad \omega_1\le(1+o(1))a,\quad
 \omega_h-\omega_{h+1}\ge a^{1-o(1)},\quad
 \nu_j\ge a^{.998},\quad \nu_j-\nu_{j+1}\ge a^{.997}.
$$
Use normalized monomials in the factorial inner product. Restrict to a subspace on which the projection to the monomials violating either of the next bounds at any site has operator norm at most $a^{-50}$.
$$
            \sum_{i\le h}x_i\le B=a^{.54},\qquad t\le B_y=a^{.437}, \tag{1}
$$
where $x_i$ and $t$ are the occupations of $X_i$ and $y$ there. Use the initial projection to these bounds, as in Operators §4. It preserves exactly every equation involving only untouched letters. In using an old annihilating equation on this capped space, allow the norm on the discarded tail. Every such operator costs only $a^{1+o(1)}$ individually, and there are polynomially many. The space retains its dimension.

Set
$$
       r=a^{-.44},\quad P=a^{-.45},\quad D=r\nu_j,\quad T=a^{.001}.
$$
Thus $a^{.558}\le D\le a^{.56+o(1)}$. Introduce $g$ new deficit letters $z_1,\ldots,z_g$. Write $X^+$ for the enlarged leading alphabet $X,z_1,\ldots,z_g$ and $M_{A,B'}=\sum_{i\in A,l\in B'} E_{il}^*E_{il}$ for the sum of squared raises from $B'$ to $A$. Write $M_A$ for all ordered distinct pairs within $A$.

We construct a product of one-site isometries adding $g$ to each signed degree. They are independent of the site and preserve the exact equations on untouched letters, including the earlier excess highest conditions, raises from $W$ to earlier excess letters, low highest conditions and low-low contractions. In squared norm on every unit vector in the image, the following weight bounds hold except on a part of size $o(1)$.
$$
 \begin{aligned}
 .5aP\ \le\ \omega_i-w(X_i)&\le 1.5aP\quad(1\le i\le h),\\
 w(z_i)&=a-D/g+o(D/g),\\
 w(y)&=\nu_j-D+o(D/g).
 \end{aligned}                                                       \tag{2}
$$
On these unit vectors before any further projection, the quadratic forms obey
$$
 \begin{aligned}
 M_{X^+}&\le a^{1.098+o(1)},&
 M_{X^+,Z}&\le a^{1.54+o(1)},\\
 M_{\{y\},W}&\le a^{1.437+o(1)},&
 M_{Y_{<j},\{y\}}&\le a^{.557+o(1)} .
 \end{aligned}                                                       \tag{3}
$$

First apply LongChannel with cutoff $\lceil B_y\rceil+3$. Write this isometry as $V$ and denote its intermediate new letter by $z$ with occupation $s\in\{0,1,4\}$. It adds one to the signed degree, lowers the expected $y$ occupation by $rt-O(r^2)$, and gives the compressions
$$
                     V^*zV=\sqrt r\,\partial_y,\qquad
                     V^*\partial_y V=\gamma\partial_y ,
$$
with $1-\gamma=O(r)$. Its discarded squared derivative in $y$ is $O(r^2(t+1))$.

## 2. Laws for the number of lowered letters

Put $p=hP$ and $\Delta=10000(h+g)$. Conditional on choosing coordinate $i$ with probability $1/h$, we lower $b$ units of this coordinate with law $p_b(l)$ at occupation $l=x_i$. Suppress $i$ in the notation. The law will satisfy
$$
 \begin{aligned}
 \mathbb E b&=pl+O(a^{-100}),\\
 \mathbb E b^2&=O(p^2l^2+\Delta pl),\\
 \sum_b\sqrt{p_b(l)p_b(l-1)}\sqrt{1-b/l}
                &=1-p/2+O(\Delta p/T)\qquad(l\ge1).                     \tag{4}
 \end{aligned}
$$
All estimates are uniform for $0\le l\le B+2$ and $b\le l$. In this note factors $a^{o(1)}$ may occur in estimates involving the ranks, but (4) holds with absolute constants.

For $l\le T$ use a Bernoulli variable of probability $pl$. For $l\ge2T$ use this second law. Take a Poisson variable $K$ of mean $\lambda$ determined by
$$
              \Delta\lambda+(1000i+100)(1-e^{-\lambda})=pl.
$$
The left side is continuous strictly increasing from zero to infinity. Set $b=0$ at $K=0$. At $K>0$ choose equally between
$$
                         b_\pm=\Delta K+1000i+100\pm8.                  \tag{5}
$$
If $b_+>l/2$, use zero instead for both. For $T<l<2T$, mix the two laws with respective weights $\cos^2 u,\sin^2 u$ where $u=\pi(l/T-1)/2$.

Before truncation the second law has the indicated mean and second-moment bound by the first two moments of $K$.

The truncation changes all fixed moments by less than any inverse power of $a$, since it needs $K\gg l/\Delta\ge a^{.001-o(1)}$ and $\lambda\le pl/\Delta$. For instance use $\mathbb P(K=k)\le(e\lambda/k)^k$.

The first law has last expression in (4) equal to
$$
                  \sqrt{(1-pl)(1-p(l-1))}+p(l-1)
                          =1-p/2+O(p^2)
$$
whenever both neighbouring laws are Bernoulli. For $l>T$ the sum of squared differences of square roots of the two laws at $l,l-1$ is $O(p/T)$. Indeed the Bernoulli contribution uses $O(p/l+p^2)$ in the range where it occurs. The Poisson affinity is $\exp(-(\sqrt\lambda-\sqrt{\lambda'})^2/2)$ at the two means, and their difference is at most $p/\Delta$ with $\lambda\asymp pl/\Delta$. The squared distance between the two mixing vectors $(\cos u,\sin u)$ is $O(T^{-2})$, which by itself is too large. Instead identify both zero outcomes before estimating. The square-root vector of **positive** outcomes has norm $O(\sqrt{pl})$ on the transition interval and the two positive supports are disjoint. Thus the change of mixing angle contributes $O(T^{-2}pl)=O(p/T)$ to the squared distance there. The zero component follows since both positive norms are $o(1)$ on the transition. Endpoints and truncation satisfy the same estimates.

For the last claim in (4), set $v_b=\sqrt{p_b(l)}, w_b=\sqrt{p_b(l-1)}$, $d_b=\sqrt{1-b/l}$. Then
$$
  \sum_b v_bw_bd_b
      =1-\tfrac12\|v-w\|^2+\sum_b v_b^2(d_b-1)
                                      +\sum_b v_b(w_b-v_b)(d_b-1).
$$

The middle sum is $-p/2+O(p^2+\Delta p/T)$ by the first two moments and $|\sqrt{1-u}-1+u/2|\le u^2$ for $0\le u\le1$. The final sum is $O(\sqrt{p/T}\sqrt{p^2+\Delta p/T})$ by Cauchy–Schwarz. This proves (4).

## 3. Encoding a lowered coordinate

On each site take the following isometry $U$. At $b=0$ use the unchanged output with squared amplitude
$$
                              p_0(x)=h^{-1}\sum_i p_0(x_i).
$$
Positive outcomes transferring on $i$ have squared amplitude $p_b(x_i)/h$. Use real nonnegative amplitudes except for phases specified below.

* If $b=1$, lower $X_i$ by one and set the new $z$ degree to one of a pair of odd values $q_{i,s,\pm}$, equally weighted, differing by two. For coordinate $i$ use $1000(i-1)+9,1000(i-1)+11,\ldots,1000(i-1)+19$, pairing them successively. Increase $y$ by $\delta_{i,s,\pm}=q_{i,s,\pm}-s-1$. Use the phases of Operators §3 at the current $y$ degree, so that compression of $y$ annihilation is exact. These exponents are below the first pair in (5).

* If $b$ is from (5), lower $X_i$ by $b$ and raise $z$ by $b$, leaving $y$ unchanged. Use phases specified below, independent of all occupations other than $s$.

Finally replace every resulting $z$ power of degree $q$ by a unit vector of total degree $q+g-1$ on the new letters. If $g=1$ use the identity and set $\delta_g=0$. If $g>1$, with $e_i$ denoting the unit exponent vectors, use
$$
 \begin{gathered}
  \phi_q=|(g-1+q)e_g\rangle\quad(q\ne1),\qquad
  \phi_1=\sum_i\sqrt{(1+\delta_i)/g}\,|g e_i\rangle,\\
  \delta_i=\frac{(1-1/g)D}{a-D}\quad(i<g),\qquad
  \delta_g=-(g-1)\delta_1 .
 \end{gathered}
$$
All coefficients are defined eventually, and $\delta_i=o(1)$. This replacement is part of $U$.

In the Poisson branch (5) take phase one except at $s=1$, where we choose phases $e^{\mathrm i\phi_\pm'}$ depending only on $i,K,\pm$, with
$$
              \tfrac12\sum_\pm e^{\mathrm i\phi_\pm'}\sqrt{g+b_\pm}
                           =\sqrt{1+\delta_g}.                       \tag{6}
$$
The two lengths differ by at most $16/(2\sqrt{\Delta})<1$ and are both greater than two, so the triangle condition holds for large $a$. The phases also apply when $g=1$.

The output determines $q$ by the total new degree. This decodes the branch and all its indices, including $s$, treating the zero outcome as a single branch. Thus $U$ is isometric with disjoint monomial supports, including under composition with $V$. The allowed $q$ avoid residues $30,\ldots,90$ modulo $1000$. The only adjacent $q$ are the $s=0,1$ pairs for the unchanged and Poisson branches. Extend by using only the unchanged branch and replacement when $\sum x_i>B+2$. All signed degree changes are as required.

## 4. Weight bounds

On any one input monomial the choices are independent over sites. General inputs yield mixtures by orthogonality of supports. Conditional on the initial monomial, the total $X_i$ loss has mean $P\omega_i+o(1)$ and variance at most
$$
        O\big((hP^2B+\Delta P)\omega_i\big)\le a^{.64+o(1)}
$$
by (4). This suffices for the first part of (2) by Chebyshev.

The probability of $s=0$ in $V$ is $rt(1+O(rB_y+r^2))$ by LongChannel (3), and the sum of probabilities of $s=4$ is at most
$$
                   O(a r^2+r^2B_y\nu_j)\le a^{.557+o(1)} .
$$
The number with $s=0$ has mean $D+o(D/g^4)$ and variance at most $a$. The second step adds expected total $z,y$ degree before replacement at most $O(hP|\omega|)=o(D/g^4)$ by (4) and the unit branch cost. By Chebyshev and Markov, except on an event of vanishing probability,

$$
      \#\{q=0\}=D+o(D/g^3),\qquad
      \sum_{\mathrm{sites}:\ q>1}q=o(D/g^3),\qquad
      w(y)=\nu_j-D+o(D/g^3).
$$
If precisely $D$ sites had $q=0$ and all others $q=1$, the expected weight of every new letter after the replacement would be $a-D/g$, by the choice of $\delta_i$ and the sum over letters. The errors therefore change these means by $o(D/g)$, uniformly. Conditional on all $q$, the sum of variances for any one new weight is at most $ag^2$ since only $q=1$ contributes. This proves (2).

For later use, with $p$ here indexing sites, put $m_p=\sum_i x_{ip}$ on the input and $u_p=q_p+g-1$ on the output. Conditional on that input monomial,
$$
    \mathbb E u_p\le O(g+1+hP m_p),\qquad
    \mathbb E u_p^2\le O(g^2+h^2)+O((hP^2 B+\Delta P)m_p) ,
$$
by (4) and the unit branch bound. In particular $\sum_p\mathbb E u_p^2\le a^{1+o(1)}$.

## 5. Compressions

Write $a_i=\partial_{X_i}$ and $a_z=\partial_z$ for operations on a single site. On the stated range the following estimates are pointwise multipliers on the indicated ladder transitions of normalized monomials.
$$
 \begin{aligned}
 U^*a_i U&=(1-P/2+O(\Delta P/T))a_i,\\
 U^*a_i^*a_l U&=(1-P+O(\Delta P/T))a_i^*a_l\quad(i\ne l),\\
 U^*z_g U&=(\sqrt{1+\delta_g}+O(hPT))a_z^*,\\
 U^*z_g a_i U&=(\sqrt{1+\delta_g}+O(hPT))a_z^*a_i .
 \end{aligned}                                                       \tag{7}
$$
The first two multipliers depend only on $X$ occupations, as do the last two on their unique possible transition $s=0$ to $s=1$. Replacement of $z_g$ by any $z_k$ for $k<g$ gives zero. Moreover $U^*\partial_y U=\partial_y$ exactly.

For the first two identities, pretend first that the unchanged outcomes for the $h$ coordinate choices are separate. A transition changing one coordinate then uses (4) when that coordinate was chosen and the identity otherwise. For the root changing two coordinates the two changes contribute separately, since only one coordinate can be lowered. The phases cancel because they use the same branch and $y$ degree. For the $y$ derivative itself the unit branch phase pairs give the exact coefficient upon summing.

Merging the unchanged outcomes alters these coefficients by at most
$$
           \frac1{2h}\sum_k(\sqrt{p_0(x_k)}-\sqrt{p_0(x'_k)})^2
                               =O(P/T).
$$
Indeed the change is the difference between the product of norms and the inner product of the two vectors of unchanged amplitudes. Apply §2 on the changed coordinates, noting that in the small Bernoulli range the change in the square root at zero is only $O(p)$ with $p=hP$ as there.

For the last two identities of (7), multiplication between allowed degrees uses only $s=0,1$. The unchanged branch contributes with coefficient $\sqrt{1+\delta_g}$ and the Poisson branches use (6). These formulas are exact on each such branch whenever the lowered coordinate's occupation does not change. If this occupation changes from $l$ to $l-1$, use
$$
       \tfrac12\sum_\pm e^{-\mathrm i\phi_\pm'}
                   \sqrt{g+b_\pm}\sqrt{1-b_\pm/l}
                =\sqrt{1+\delta_g}+O((\Delta K+1000i+100)/l) .
$$
Indeed take the average of the last two square roots $\sqrt{1-b_\pm/l}$ as common coefficient, using (6), and bound their difference by $O(1/l)$ since $b_+\le l/2$. We have used $g\le\Delta$.

Summing the error against the geometric means of the two probabilities costs $O(p)$ by the arithmetic-geometric mean and (4). The plain probability overlap has error $O(p/T)$ on the large range and $O(p)$ on the small one. The unit branches do not contribute, and their entire probability is at most $2pT$ per site. The off-diagonal operations between two new letters have compression zero because they preserve total new degree and no two monomials within $\phi_q$ differ by one transfer. This finishes the compression estimates.

## 6. Norm estimates

For a product of one-site isometries the squared norm under a sum of single-site operators equals the squared norm under the compressed sum plus the sum of discarded one-site squared norms by orthogonality (Operators (1)). Apply this directly to the composite $UV$. For an inserted diagonal multiplier of size $\epsilon$ on old roots or contractions, we use the bound $a^{1+o(1)}\epsilon$ in norm. This follows by factoring through the annihilation column and a creation or annihilation row, valid also for a low index summed in squares when the corresponding annihilations form the column (Operators §1).

### Leading deficit roots

For ordered off-diagonal $X$ roots the second formula of (7) leaves a residual squared cost at most
$$
                         a^{2+o(1)}(\Delta P/T)^2=a^{1.098+o(1)} .
$$
The scalar multiples of the original roots have squared norms at most $a^{1+o(1)}$ by the highest equations and commutators. The discarded squared cost per site from $X_l$ to $X_i$ is at most $O(P)(x_i+1)x_l$. Indeed the one-site squared norm before compression is at most $(x_i+1)x_l$, because each occupation decreases or stays fixed. The compressed one is at least $(1-O(P))(x_i+1)x_l$ by (7), independent of $s,y$ for this root. Both quadratic forms are diagonal on monomials. Summing costs at most $a^{1+o(1)}PB=a^{1.09+o(1)}$.

For $E_{z_g,X_i}$ the error multiplier in (7) acquires a factor $\sqrt r$ by further compression through $V$, and the main term gives a multiple of the old zero contraction $L_{X_i,y}$. Thus the residual squared norm is at most
$$
                           a^{2+o(1)}r(hPT)^2=a^{.662+o(1)} .
$$
Other new letters gave zero compression. The discarded costs for these roots are bounded by the sum over sites of the one-site expected products $\mathbb E[(u_p+1)x_{ip}]$. By §4 this sum is at most $a^{1+o(1)}(1+PB)$. The reverse roots have the same bounds up to $a^{1+o(1)}$ by commutation. Finally the roots within the new letters have zero compression and total one-site squared cost at most $g^{O(1)}\sum_p\mathbb E(u_p+1)^2\le a^{1+o(1)}$. This proves the first bound in (3).

For the raises from $Z$ to $X,z_i$, compression gives scalar multiples of the old zero raises and contractions plus errors controlled by (7) with the same residual estimates as above, summed in squares over $Z$. The discarded costs sum to at most $a^{1+o(1)}(B+O(h+g))$, using the maximum possible leading occupation on a site times the total low deficit degree. This proves the second bound.

### Excess roots

All earlier raises $E_{Y_i,y}$ for $i<j$ compress to exactly $\gamma$ times the original ones. The discarded one-site squared cost for $y$ annihilation is a diagonal form bounded by
$$
                          O(r^2(t+1)+h^2PT).
$$
The first term follows from LongChannel (2). The second bounds the added expected $y$ degree of $O(h)$ on a unit branch of probability at most $2hPT$. For $t_p$ the original $y$ occupation and $v_p$ the combined earlier excess occupations, the full earlier raising bound thus costs at most
$$
 \begin{aligned}
  O\Big(\sum_p [r^2(t_p+1)+h^2PT](v_p+j)\Big)
  &\le O\big(r^2[(B_y+1)|\nu|+j(a+\nu_j)]
                       +h^2 PT[|\nu|+ja]\big)\\
  &\le a^{.557+o(1)}+a^{.554+o(1)}=o(D).
 \end{aligned}
$$
The raises from $W$ to $y$ again compress to scalar multiples of old ones, with discarded costs at most $(B_y+O(h))$ times the total low excess degree. This proves the remaining two bounds in (3).

The exponents in (3) allow projection by the nested Casimir bounds of [the earlier occupation test](../diffuse-channel/Proof.md#3-fitting-the-upper-boundaries-exactly). The leading deficit error is at most $a^{.5495}+a^{.541+o(1)}=o(aP)$ after Markov at thresholds $a^{1.099},a^{1.541}$. For the excess $y,W$ cut a threshold $a^{1.438}$ gives at most $O(a^{.441})=o(D)$ excess in the first row. The earlier excess cut still admits threshold $.2D$ and gives zero overshoot. These conclusions concern the stated isometric space before any additional tagging or interpolation.

### Finite checks

The [finite check](x_channel_check.py) tests the Poisson and unit branches on normalized one-site monomials. It exercises the zero, Bernoulli, mixed and Poisson laws, including up to six new letters. It checks branch decoding, forbidden residues, signed degree, normalization, one-site $y$ compression, unwanted matrix elements, and samples the scaled bounds of (4) and (7). These floating-point tests illustrate local identities and estimates. They do not establish an asymptotic onset.
