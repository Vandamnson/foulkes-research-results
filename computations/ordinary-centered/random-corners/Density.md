# A density estimate and an exclusion of large clusters

Local research draft. This is a stronger alternative to [Separation](Separation.md) for ranks small compared with $d$. It controls every interval of a specified length, which allows a direct estimate of small supports by the Weyl formula.

**Proposition.** There are absolute constants $c,\tau>0$ as follows. Let $\nu\vdash Rd$ have at least $4r$ parts in each of two intervals at distance at least $d$, padding to length $R$. Assume $R\le d^\tau$ and $r,d$ sufficiently large. Under fully balanced restriction to rank $r$, except with probability
\[
                   (Cd)^R \exp(-c r^2\log d),                     \tag{1}
\]
every interval of length $d^{9/10}$ contains fewer than $r/20$ parts of the resulting label. Under ordinary restriction the prefactor $(Cd)^R$ can be omitted.

## 1. A Gaussian calculation

Use the real Hilbert space $\mathcal H_r$ of Hermitian matrices with inner product $\operatorname{tr}(AB)$ and induced Lebesgue measure. Write $p=r^2$. For $L=4r$ one has
\[
     \int_{\mathcal H_r}\det(I+T^2)^{-L/2}\,dT\le (C r)^p .         \tag{2}
\]
In [Weyl integration on Hermitian matrices](https://www.dam.brown.edu/people/menon/publications/rmt-2021.pdf#page=27), the eigenvalue density for Lebesgue measure has factor $c_r \prod_{i<j}(t_i-t_j)^2$ using all of $\mathbb R^r$. For an elementary upper bound on $c_r$, integrate on $|t_i|\le 3r$. The full matrix ball of radius $3r^{3/2}$ contains this spectral region, so its volume is at most $(C r)^p$ by the Euclidean ball volume formula. The Vandermonde integral is at least one by taking $2i\le t_i\le 2i+1$. Thus $c_r\le(Cr)^p$. Finally $(t_i-t_j)^2\le(1+t_i^2)(1+t_j^2)$, so the remaining integral in (2) is bounded by $\pi^r$.

Let $G$ be a complex $r$ by $R$ matrix with independent entries of density $\pi^{-1}e^{-|z|^2}$. Write $\Lambda=\mathrm{diag}(\nu+\rho^{(R)})$ with the centered staircase of [Fourier](Fourier.md), and set
\[
                         P=GG^*,\qquad B=G\Lambda G^* .
\]
For $(T,S)$ in two copies of $\mathcal H_r$, the absolute characteristic function of $(P,B)$ is
\[
           \prod_{i=1}^R f(T+\Lambda_i S),\qquad
                    f(Z)=\det(I+Z^2)^{-1/2}.
\]
This follows by integrating each Gaussian column separately after unitary diagonalization. Pair $L$ distinct high indices with $L$ distinct low indices. Every gap is at least $d$ after the staircase shift. Discard other factors (all at most one) and use Hölder with $L$ factors. For each pair the integral before taking the $L$-th root is
\[
 \int f(T+\Lambda_i S)^L f(T+\Lambda_j S)^L\,dT\,dS
    =|\Lambda_i-\Lambda_j|^{-p}\left(\int f(Z)^L\,dZ\right)^2 .
\]
The determinant is the scalar two-by-two determinant on each of $p$ coordinates. Hence the joint characteristic function is integrable, and Fourier inversion gives a joint density bounded by $(C r^2/d)^p$.

## 2. Density of the continuous corner and smoothing the discrete one

Let $Y$ be the continuous $r$ by $r$ corner of [Fourier](Fourier.md). In the polar representation above $B=P^{1/2}Y P^{1/2}$ with $P$ independent of $Y$, as $P^{-1/2}G$ is uniform on orthonormal row frames conditional on $P$. The event $\operatorname{tr}P\le 2rR$ has probability at least $1/2$. On this event $\|P\|_{\rm HS}\le 2rR$, and the linear map $Y\mapsto P^{1/2}Y P^{1/2}$ on $\mathcal H_r$ has absolute Jacobian at most $(2rR)^p$ by its operator norm. Integrating the joint density over these $P$ and the images of any measurable set of corners gives
\[
                      \|f_Y\|_\infty\le ((C R)^C/d)^p .            \tag{3}
\]
Indeed the volume for $P$ is at most $(C r R)^p$, and the probability on the independent event is at least half the full probability for the corner set. All powers of $R$ on the right of (3) are absolute.

Let $X$ be the Haar orbit of the shifted discrete child under **ordinary** branching, and let $Z$ be an independent standard Gaussian in $\mathcal H_r$. Take $s=d^{2/3}$. For sufficiently small absolute $\tau>0$ the density of $X+sZ$ is bounded uniformly by
\[
                   \|f_{X+sZ}\|_\infty\le ((C R)^C/d)^p .          \tag{4}
\]
Indeed apply [Fourier, (1)](Fourier.md) at each density argument and multiply by $(2\pi s^2)^{-p/2}$. The main term is at most $2^{1+p/2}\|f_Y\|_\infty$, and the error is at most $(C R r^2/s^2)^p$. Both are as stated. The requirement $s\ge C' Rr^2$ holds if $\tau$ is small enough.

## 3. Excluding clusters

If the conclusion fails for the discrete label, $q=\lceil r/20\rceil$ of its parts are in an interval of length $d^{9/10}$. The centered staircase increases their range by at most $r$. With independent probability at least $1/2$ we have $\|Z\|_{\rm HS}\le2r$. On this event the eigenvalues of $X+sZ$ are in $[-3Rd,3Rd]$ by interlacing and perturbation by at most $2rs$ in operator norm. Some $q$ lie in an interval of length at most $2d^{9/10}$ for $\tau$ sufficiently small. Here we use the variational characterization of ordered eigenvalues.

The Lebesgue volume of this spectral event is at most
\[
        2^r (Cr)^p (6Rd)^p
                          (2d^{9/10}/(6Rd))^{q(q-1)} .
\]
Indeed use the Weyl formula again. Choose the $q$ indices, bound all pair differences by $6Rd$ with the indicated improvement among the chosen ones, and integrate over the whole box. Multiplying by (4) and by two gives an upper bound
\[
               \exp\big(C_1 p\log(2R)-c_1 p\log d\big)
\]
with fixed positive constants because $q(q-1)\ge c_2 p$ eventually. Choose $\tau$ sufficiently small and $d$ sufficiently large. This proves the ordinary estimate. Conditioning the entire uniform pattern on all weights equal to $d$ costs at most $(Cd)^R$ by maximality at balanced weight and the count of weak compositions, as in [Separation, Section 3](Separation.md). This proves (1).

