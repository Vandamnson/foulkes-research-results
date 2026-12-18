# Restriction with the first row separated

Local research draft. Here $b$ is a global size parameter and $H=\log b$. We allow an intermediate number $n\le b$ of sites and a fixed cap $1\le a\le b$. We require $\lambda=(L,\rho)$ to be a partition of $an$ of length at most $n$. Pad the tail to $r=n-1$ parts and write
\[
  \xi=|\rho|/r,\quad G=a-\xi=(L-a)/r,\quad
  x=v_r(\rho),\quad B=\max(1,\max_i|\rho_i-\xi|/r),\quad
  F\ge B,\quad w=x/F^2.
\]
Use $D=D_r(\rho)$ for the dimension of the tail module. Write $K$ for the weight multiplicity of $a^n$ in the **full** Schur module and $\chi$ for the character of site permutations on this balanced space. All these quantities refer to the current label, and $w\le C r$ by the spread bound.

## 1. An exact path probability

Start with the ordinary dimension chain on $\rho$. A step from rank $r$ to $r-1$ selects an interlacing label $\nu$ with probability $D_{r-1}(\nu)/D_r(\rho)$. Set $d=|\rho|-|\nu|$. Keep the step only if
\[
                     d\le a,\qquad L'=L-a+d\ge\rho_1.             \tag{1}
\]
The new full label is $(L',\nu)$. Continue with the same cap to one site, where the full label is $(a)$ and the tail is empty of dimension one. Then
\[
                        K/D=\Pr(\text{all steps kept}).            \tag{2}
\]
Indeed branching the full module away from one fixed site of weight $a$ gives precisely the full interlacing children $(L',\nu)$ satisfying (1). They occur once. Divide the resulting sum of smaller balanced dimensions by $D$ and iterate. In particular $K\le D$ for every such label.

With a permutation of support $k$, keep the moved sites until there are $m\ge k$ sites. Under the dimension path measure conditioned on survival all the way, $\chi/K$ is the expectation of $\chi_m/K_m$ at rank $m$. This follows by the same branching identity for traces. Any exceptional event on the initial segment has conditioned probability at most its ordinary dimension probability times $D/K$. This uses no independence assumption on the later path.

## 2. Uniform lower bound in the range of interest

There is an absolute $A_0$ such that, for large $b$,
\[
       w\ge H,\qquad G\ge A_0\sqrt{x\log H}
            \quad\Longrightarrow\quad
           \log(K/D)\ge -C n/H^3,\qquad
                         p:=\Pr(X_1>a)\le H^{-12},                 \tag{3}
\]
where $X$ is the weight in the rank $r$ tail under dimension probability. The cap $a$ can exceed the number of sites in this statement.

As in Section 1 of [Repair](Repair.md), put $u=\lceil(\rho_1-a)_+/r\rceil\le F+1$ and $A=a-u$. Free the last site by raising its degree to $a+ru$, and lower the other $r$ degrees to $A$. Balancing back and using differences with the last site shows $K/D\ge\Pr(\max_i X_i\le A)$. Here $g=A-\xi\ge G/2>0$ for large $H$. By the moment bound (2) of [Chain](../balanced-flags/Chain.md),
\[
           q=\Pr(X_1>A)\le \exp[-c\min(g^2/x,g/F)]\le H^{-12}
\]
by taking $A_0$ sufficiently large. The coordinate variance is at most $x$, so Cauchy–Schwarz gives $\mathbb E(X_1-A)_+\le\sqrt{xq}$. For $n\le H^6$ use $\Pr(\max X_i\le A)\ge1-rq$ and $\log(1-rq)\ge-2rq$.

If $n>H^6$, with probability at least $1/2$ the following two conditions hold:
\[
  k_0+\frac1g\sum_i(X_i-A)_+\le n/H^4,\qquad
                    \#\{i:X_i\le A-g/2\}\ge r/2,                  \tag{4}
\]
where $k_0=\#\{i:X_i>A\}$. The first follows by Markov from the preceding estimates, and the second by the coordinate variance bound and Markov applied to the count above $A-g/2$. No independence of the coordinates is needed.

Select all the $k_0$ offending coordinates and $\lceil 2\sum_i(X_i-A)_+/g\rceil$ coordinates below or at $A-g/2$. By (4) there are enough. Their combined mean is at most $A$. Balance them to their floor and ceiling degrees, leaving the other entries fixed. The result satisfies all caps, with weight multiplicity at least the original one by two-coordinate strings. Choose the selection and placement deterministically. At most $4n/H^4$ positions change, and each input degree is at most $ab\le b^2$. Thus each output has at most
\[
                  \sum_{s\le 4n/H^4}\binom ns(b^2+1)^s
                                         \le e^{C n/H^3}
\]
preimages. Summing multiplicities proves (3), including the factor $1/2$ since $n>H^6$.

## 3. A preliminary estimate for every support size

Under the same hypotheses as (3),
\[
                  |\chi(\pi)|/K\le\exp(C n/H^3-c k w)
                             \qquad (k\ge2).                      \tag{5}
\]
To check this, use [Cap-complex](Cap-complex.md) before taking site invariants. The Euler trace equals the balanced trace by the degree-zero identification there, equivariantly for $S_n$. Only subsets $I$ fixed as sets by $\pi$ contribute. For $j=|I|<n$ the signed term is the trace on the rank $r$ tail in $\mathbb C^I\oplus H_{n-j}$ with every marked degree above $a$, times a sign. The term for $j=n$ is zero by total degree. We bound the absolute normalized trace of each term after dividing by $D$.

If a diagonal phase is inserted on each marked direction, the unitary before applying the Schur functor has dispersion at least $c k$, uniformly **for $j\le n/4$**. Indeed if an unmarked site is fixed the modulus of the trace is at most $n-k-1$, and otherwise it is at most $j+1$. For larger $j$ we will need a separate observation below.

For $j\le n/4$ let $t$ marked sites be moved and $j-t$ fixed. Branch away the fixed marked sites imposing their degree conditions. The dimension probability of these conditions is at most $p^{j-t}$ by the last paragraph of [Marked](Marked.md). The probability of losing at least half the variance is at most $2e^{-c r w}$ by [Upper, (2)](Upper.md). On all other rows the normalized width is at most $C F$, and the residual unitary has trace $r-j+t-k$, hence dispersion at least $k/2$. Fourier projection of the $t$ marked moved degrees costs at most $(C H)^t$. Indeed the normalized integral of the modulus of a sum of consecutive circle monomials of length at most $b^2+1$ is $O(H)$ by integrating $\min(b^2+1,C/|\theta|)$ on $[-\pi,\pi]$. By [Relative, (1)](../balanced-flags/Relative.md) the term is bounded by
\[
                       p^{j-t}(C H)^t e^{-c k w}+2e^{-c r w}.
\]
Summing over all subsets, including nonstable ones in the bound, costs at most $(1+p)^n(1+C H)^k e^{-c k w}+2^{n+1}e^{-c r w}$.

For $j>n/4$ there is always the dimension bound $p^j\le H^{-3n}$ from the same negative dependence. Also the trace of the phased unitary is at most $n-k+1$ in modulus, by including the possible subtraction of the constant line. Thus for $k\ge4$ its dispersion is at least $k-2\ge k/2$ since the ambient rank is $n-1$. Projecting all $j$ marked degrees by Fourier inversion bounds the term by $(C H)^j e^{-c k w}$. The geometric mean with the dimension bound gives $e^{-c' k w}e^{-c' n\log H}$ even after summing $2^n$ terms. If $k=2,3$, the dimension bound by itself suffices since $w\le C n$.

Combine both ranges, use $p\le H^{-12}$, $w\ge H$ and then (3) to obtain (5), reducing $c$ as needed. Neither the dimension nor the projection estimate on large subsets alone would justify discarding their contribution at every support size.

