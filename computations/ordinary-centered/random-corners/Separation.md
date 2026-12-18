# Separation of the rows at a smaller rank

Local research draft. Write $D_R(\nu)$ and $K_R(\nu)$ for the full dimension and the multiplicity of $(d^R)$ for a partition $\nu\vdash Rd$ of length at most $R$.

**Proposition.** There is an absolute $\beta>0$ with the following property. Fix $0<\eta<1/8$. Suppose $r=2h$ tends to infinity, $R\ge 2r$, $R\le d^{\eta/100}$, and at least $r$ parts of $\nu$ lie in each of two intervals a distance at least $d$ apart. Then the ordinary label $\mu$ at rank $r$ satisfies
\[
        \mu_{\lceil\beta r\rceil}
                   -\mu_{r+1-\lceil\beta r\rceil}\ge d^{1-\eta}    \tag{1}
\]
except with probability $\exp(-c\eta r^2\log d)$, for an absolute $c>0$ and all sufficiently large $r,d$. Under fully balanced restriction the failure probability is at most
\[
                 (C d)^R\exp(-c\eta r^2\log d).                     \tag{2}
\]
The independence of $\beta$ from $\eta$ is useful below. The proof counts the cost of a small number of exceptional eigenvalues only to the resolution required in (1).

## 1. Nets for a scalar plus a low-rank matrix

Use $X,Y$ of [Fourier](Fourier.md). Write $\mathcal A$ for the set of $r$ by $r$ Hermitian matrices $zI+L$ with $|z|\le 3Rd$, $\|L\|_{\rm op}\le 6Rd$, and $\operatorname{rank}L\le l=\lceil 2\beta r\rceil$. For $0<t\le d$ this set has a Hilbert–Schmidt $t$-net of size at most
\[
                        (C r^2 R d/t)^{C(lr+1)}.                   \tag{3}
\]
Indeed take a mesh of spacing $t/(10r)$ for $z$ and the at most $l$ nonzero eigenvalues of $L$. Take a Euclidean net of mesh $t/(100r Rd)$ for each unit eigenvector, using the volume bound $(1+2/\mathrm{mesh})^{2r}$ from disjoint balls. Each rank-one projection changes by at most twice the vector displacement. One may take centers in the covered set by doubling the radius and starting with a finer mesh. The same bound applies to $h$ by $h$ complex matrices of rank at most $l$ and operator norm at most $B\ge t$, with $Rd$ replaced by $B$, using singular values and two lists of vectors.

## 2. A bound on the continuous corner

Let $u=d^{1-\eta/2}$. We show
\[
       \Pr\{\operatorname{dist}(Y,\mathcal A)\le 2u\}
                        \le \exp(-c_0\eta r^2\log d)                \tag{4}
\]
with $c_0$ independent of $\eta$ and all sufficiently small $\beta$. Put $\Lambda=\operatorname{diag}(\nu+\rho^{(R)})$. Use a standard complex Gaussian matrix $G$ of size $r$ by $R$ with independent entries of density $\pi^{-1}e^{-|z|^2}$. Let $P=GG^*$. Its polar factor $P^{-1/2}G$ has the law of the first $r$ Haar rows, independent of $P$, by right unitary invariance and uniqueness of the invariant probability on orthonormal row frames. Thus one can realize
\[
                G\Lambda G^*=P^{1/2}Y P^{1/2}.
\]
The event $\|P\|_{\rm op}\le 2rR$ has probability at least $1/2$ by the expected trace, and is independent of $Y$.

On this event and the event in (4), round the scalar $z$ to a grid of mesh $u$ in $[-3Rd,3Rd]$ (extend by one mesh at the ends). For one of at most $C Rd/u$ grid points $z'$,
\[
             G(\Lambda-z'I)G^*
\]
is within Hilbert–Schmidt distance $T=C r^2 R u$ of a matrix of rank at most $l$ and operator norm at most $B=C r R^2 d$. This follows by conjugating the approximation by $P^{1/2}$, with rounding error at most $\sqrt r\,u$ before conjugation. Take just the top right $h$ by $h$ block, writing $G$ as two independent blocks of $h$ rows $G_1,G_2$. By (3) for complex matrices, this puts
\[
                  G_1(\Lambda-z'I)G_2^*
\]
in one of at most $(C r^2 B/T)^{C(lr+1)}$ balls of radius $2T$ for that grid point. Here $T<B$ for large $d$. The centers are deterministic.

For any fixed grid point, at least $r$ diagonal entries of $\Lambda-z'I$ have modulus at least $d/2$, since the staircase only increases the original intergroup gap. Select $r$ such indices. Conditionally on $G_1$, the columns of the block are independent complex Gaussians of covariance
\[
        \Sigma=G_1(\Lambda-z'I)^2G_1^*\succeq (d/2)^2 W W^*,
\]
where $W$ is the $h$ by $r$ submatrix of $G_1$ on the selected indices. Their joint density is at most $\pi^{-h^2}\det(\Sigma)^{-h}$. Moreover
\[
      \mathbb E\det(WW^*)^{-h}
            =\prod_{i=1}^h
                 \frac{\Gamma(r-i+1-h)}{\Gamma(r-i+1)}\le 1 .
\]
To see this, apply Gram–Schmidt to the rows. Each squared residual norm conditional on the earlier rows is the sum of $r-i+1$ independent mean-one exponentials. Its negative moment is the displayed gamma ratio, finite since $r=2h$. The determinant is the product of the squared residual norms. Thus each ball costs at most $(C T/d)^{2h^2}$ after averaging, by Euclidean volume. The density estimate was made without any conditioning on $P$.

As $R\le d^{\eta/100}$ we have $CT/d\le d^{-2\eta/5}$ for large $d$. The log count of all grid points and balls is at most $C_2(lr+1)\eta\log d$ with $C_2$ absolute. Take $\beta$ sufficiently small. The exponent $2h^2=r^2/2$ pays this cost and the factor of two for the independent event involving $P$. This proves (4).

## 3. Returning to the discrete spectrum

If (1) fails, all except at most $2(\lceil\beta r\rceil-1)$ entries of $\mu$ lie in an interval of length $d^{1-\eta}$. All its parts are bounded by $Rd$ by interlacing. The orbit matrix $X$ therefore lies within $\sqrt r(d^{1-\eta}+r)$ of $\mathcal A$, since the centering staircase has norm at most $r$ in each coordinate. Put $s=d^{1-3\eta/4}$. This distance is at most $s/2$ for large $d$, and $s\ge C'Rr^2$.

Use the net (3) at radius $s/2$ with centers $A$ in $\mathcal A$. At a single center, [Fourier, (1)](Fourier.md) implies
\[
  \Pr\{\|X-A\|\le s\}\le e^{1/2}
   \left(2\Pr\{\operatorname{dist}(Y,\mathcal A)\le 2u\}
                  +2 e^{-u^2/s^2}+(C Rr^2/s)^{r^2}\right).
\]
Here $u^2/s^2=d^{\eta/2}$ dominates $r^2\log d$, and the last term is at most $d^{-r^2/2}$. The log net size is at most $C_3(lr+1)\eta\log d$. Decrease the absolute $\beta$ if necessary so that this is absorbed by half the saving in (4). This proves the ordinary probability estimate.

Finally uniform full patterns conditioned to have every weight equal to $d$ give exactly the balanced chain. This event has probability $K_R(\nu)/D_R(\nu)\ge (Cd)^{-R}$ since the balanced weight is maximal and there are $\binom{Rd+R-1}{R-1}$ possible weak compositions. This proves (2).

