# Ordinary comparison at and above the finite-density threshold

Research draft for review, 15 December 2026. In characteristic zero take fixed integers $r\ge2$, $q\ge1$, $l\ge0$, let $b=a+q$, and use
\[
    S=[s_\lambda] h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
\]
Suppose $0\le c\le a$, $d=a-c$ and
\[
   \lambda=(c+\alpha_1,\ldots,c+\alpha_r,\ c^{a-r-l},
                             \ c-\beta_l,\ldots,c-\beta_1)
                                   \ \vdash\ ab .                  \tag{1}
\]
Here $\alpha,\beta$ are decreasing nonnegative integer lists in the weak sense, $\beta_1\le c$ when present. We require $\alpha_r\ge\delta|\alpha|$ and, if $l>0$, $\beta_l\ge\delta a$ for fixed $\delta>0$. The area identity gives $|\alpha|=a(d+q)+|\beta|$.

**Theorem.** When $r=2$ assume also $c\ge\delta a$. For any $\delta_0>0$, for all sufficiently large $a$ we have $T\ge S$ if
\[
                         H_d=\binom{d+r-1}{r-1}\ge\delta_0 a.      \tag{2}
\]
Along sequences with $\liminf c/a>0$ and $S>0$ the proof gives $\liminf a^{-1}\log(T/S)>0$. In particular this covers three upper rows, a flat lower portion with $c=a-\lfloor\sqrt a\rfloor$, and arbitrary upper proportions bounded below by a fixed positive fraction. The earlier [centered variance argument](../centered-variance/Comparison.md) needs a growing normalized product for the corresponding log-rate calculation. No such growth is needed here.

## 1. Reduction and the source slice

Take any sequence in the theorem with $a\to\infty$ and $S>0$. Pass to a subsequence with $c/a\to\xi$. If $\xi=0$ we have $r\ge3$ and $\lambda_3\ge\delta a d$ with $d\sim a$. All parts following the first $r$ are at most $a$. The [third-row theorem](../separate-saddles/Third-row.md) applies. For $\xi>0$ take subsequences with
\[
   s_a=a/H_d\to s<\infty,\qquad
   \alpha/(ad)\to x,\qquad \beta/a\to y',\qquad \epsilon=(-1)^c
                                         \quad\text{constant}.
\]
Here $d\to\infty$, $x_i\ge\delta$ and $\sum_i x_i=1$. Set $p=q+l$, $\gamma=(c^q,\beta)$ and $y=(\xi^q,y')$. All entries of $y$ are positive. By [Mixed](../mixed-center/Mixed.md) the source and target equal respectively
\[
       M_a^\epsilon(\alpha,\beta)\text{ at degree }d+q,
       \qquad M_b^\epsilon(\alpha,\gamma)\text{ at degree }d.
\]
We use [Algebra](Algebra.md) for these coefficients.

For any fixed interior $v,w$ in the domain of [Extraction](Extraction.md), take $X_i=e^{v_i/d}$ and $Y_j=e^{w_j}$ at site variable $s_a$. In the source product use the old deficit variables $(Y_{q+1},\ldots,Y_p)$ at these same parameters. Write $\Psi_{{\rm src},a}$ for its logarithm divided by $a$. Its sum is as in Extraction with $t_1=\cdots=t_q=0$ and $|m|=d+q+|t|$, keeping $d$ in the exponential denominator. The source highest vector space is contained in the ordinary weight space before imposing contractions. Thus by nonnegativity of the symmetric or exterior monomial product,
\[
        \frac{\log S+a\log s_a}{a}
             \le \Psi_{{\rm src},a}(v,w)-v\cdot\frac{\alpha}{ad}
                                        -w\cdot(0^q,\beta/a).
\]
The limit of $\Psi_{{\rm src},a}$ is the part $\Psi_{\rm slice}$ of the target integral with $t_1=\cdots=t_q=0$. Indeed the extra $q$ at fixed $|t|$ changes neither the limiting simplex nor the limiting mass, and the same large-$|t|$ domination applies. Since $w_j<0$ for $j\le q$, using $y$ in place of $(0^q,y')$ gives the following upper bound for the limsup.
\[
                      \Psi_{\rm slice}(v,w)-v\cdot x-w\cdot y.      \tag{3}
\]

## 2. Target comparison

For $s=0$ or for the exterior sign, [Parameters, Sections 1–2](Parameters.md) give an interior solution to $\nabla\Psi=(x,y)$. In the exterior case with $s>0$ this uses $S>0$ through the support inequality. Apply [Extraction, (2)](Extraction.md) to the target at these parameters. Since $b-a=q$ is fixed and $\log s_a=O(\log a)$, the limit of $(\log T+a\log s_a)/a$ is
$\Psi(v,w)-v\cdot x-w\cdot y$.
The excess over (3) is at least the strictly positive $t=e_1$ summand of $\Psi$.

For the symmetric sign at $s>0$, take the fixed penalty parameter, interior point and list $z$ of [Parameters, Section 3](Parameters.md). Let $\rho$ be the rectangular reserve constructed there and $m=|\rho|/d$. By multiplication of harmonic highest vectors,
\[
                          T\ge M_{b-m}^+(\alpha-\rho,\gamma).
\]
The number of sites divided by $a$ tends to $1-\sum z_i>0$. The limiting slopes for Extraction are $(x-z,y)$, precisely the gradient at $v,w$. The degree identity $|\alpha-\rho|-|\gamma|=(b-m)d$ holds exactly. Thus
\[
     \liminf \frac{\log T+a\log s_a}{a}\ \ge\
        \Psi(v,w)-v\cdot x-w\cdot y+\sum_i z_i(v_i+\log s).
\]
By (3)–(4) of Parameters, the last sum is $-r\zeta$ and $\Psi-\Psi_{\rm slice}>r\zeta$. The excess over (3) is again strictly positive.

Every alleged failing sequence therefore gives a contradicting subsequence. The same reasoning excludes a nonpositive liminf in the stated regime, proving the theorem. This conclusion is a comparison of multiplicities. In particular it does not imply that any prescribed map has full rank.
