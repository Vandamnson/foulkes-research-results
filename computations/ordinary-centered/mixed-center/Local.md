# A mixed local formula at the center of the upper rows

Local research draft. Use [Mixed](Mixed.md), with a fixed upper bound on $s$ and an arbitrary fixed $\delta>0$. Assume as $n\to\infty$ that
\[
       3\le r\le n^{1/100},\qquad
        \delta n\le d\le 2n,\qquad 0\le c\le n,\qquad
        \beta_1\le c,\qquad |\alpha|=nd+|\beta|.
\]
All implicit constants may depend on $\delta$ and the bound on $s$. Set
\[
 \begin{split}
  D&=\binom{d+r-1}{r-1},\quad \ell=\sum_{i=1}^{r-1}1/(d+i),\quad
  \sigma^2=\frac{d(d+r)}{r(r+1)},\quad V=n\sigma^2,\quad p=r^2-1,\\
  N&=n-r,\quad B_j=\beta_j+s-j,\quad z_j=B_j/(N+B_j),\qquad
  A(z)=\prod_j\frac{1-z_j}{1+z_j},\\
  y_i&=\alpha_i-|\alpha|/r+(r+1-2i)/2,\qquad
  c_r=\sqrt r(2\pi)^{-(r-1)/2}\prod_{i=1}^{r-1} i!.
 \end{split}
\]
Write $J_N(\beta)=s_\beta(1^N)$, $L_\alpha=s_\alpha(1^r)$, and $\epsilon=(-1)^c$.

**Proposition.** For the label of Mixed, uniformly in these parameters,
\[
 \begin{split}
 [s_\lambda]h_n[h_{d+c}]={}&
  \frac{D^n}{n!}\, e^{\ell|\beta|} J_N(\beta)L_\alpha c_r V^{-p/2}\\
 &{}\cdot\left[
     \exp\!\left(\frac{\epsilon n^2}{2D} A(z)
                         -\frac{\|y\|^2}{2V}\right)+O(n^{-1/10})\right].
                                                                    \tag{1}
 \end{split}
\]
The error is absolute inside the bracket. The factor $J_{n-r}(\beta)$ includes the loss from contractions. The exponent depending on parity comes from transpositions. All other nontrivial cycle lengths have negligible total effect in this range, since $D\ge c_\delta n^2$.

## 1. Scaling the lower alphabet

Write $X=(e^{it_i})$ and scale the other alphabet as $e^{-\ell}Y$. Extraction at degree $|\beta|$ then requires a compensating factor $e^{\ell|\beta|}$. Put $G(Y)=\prod_j(1-Y_j)^{-1}$, with $Y_j$ denoting individual letters. For $l\ge1$ let
\[
  U_l(t,Y)=\sum_{j\ge0} h_{d+j}(X^l)\,e^{-l\ell j} h_j(Y^l),
 \qquad
  F(t,Y)=[v^n]\exp\left(\sum_{l\ge1}
                     \epsilon^{l-1} v^l U_l(t,Y)/l\right).
\]
This is $F_n^\epsilon[W_d]$ at the scaled alphabets. The dimension $D_j=\binom{d+j+r-1}{r-1}$ satisfies
\[
      0\le1-D_j e^{-\ell j}/D\le C r j^2/d^2                     \tag{2}
\]
by comparing $\log(1+j/(d+i))$ with its linear term. In particular each $|U_l|/D\le G(|Y|^l)\le C_s$ on the complex polydisk $|Y_i|\le0.70$ for all real $t$, since $|h_j(Y^l)|\le h_j(|Y|^l)$. All series needed at this radius are analytic on a neighborhood of the closed polydisk.

## 2. Fixed angles near zero

Use $E=\{\sum t_i=0\}$ and $U=n^{1/16}/(d\sqrt n)$ as in [Local](../rectangular-labels/Local.md). For $t\in E$, $\|t\|\le U$, uniformly on the polydisk,
\[
 \begin{split}
      U_1/D &= G(Y)e^{-\sigma^2\|t\|^2/2}
                                      (1+O(n^{-1-1/4})),\\
      U_2/D &= G(Y^2)(1+O(n^{-1/2})).                              \tag{3}
 \end{split}
\]
To see the first identity, the degree $d+j$ normalized character is the characteristic function of a uniform composition. As in Local, it equals
\[
    1-\frac{(d+j)(d+j+r)}{2r(r+1)}\|t\|^2
                       +O((d+j)^3\|t\|^3)
\]
by Taylor's theorem for real phases, valid even with a large error. All bounded moments of $j$ against $h_j(|Y|)$ sum to constants depending only on moment order and $s$. Thus (2), replacing the variance by $\sigma^2$, the cubic remainder and exponentiating the quadratic cost altogether
$O(r/d^2+d U^2+d^3 U^3+d^4 U^4)=O(n^{-1-1/4})$. The same argument at $2t$ gives the second estimate, with the extra difference $1-e^{-\ell j}\le\ell j$ and with the quadratic term absorbed. Both $G(Y)$ and $G(Y^2)$ are bounded away from zero here.

In particular $|U_1|\ge c_s D$. For $l\ge2$ write
$w_l=\epsilon^{l-1}n^l U_l/(l U_1^l)$.
We have $|w_2|\le C$, and $\sum_{l\ge3}l^2|w_l|\le C/n$ by $D\ge c_\delta n^2$ and the uniform bounds on $U_l$. The exact expansion gives
\[
    \frac{n!F}{U_1^n}=\sum_{(m_l)_{l\ge2}}
               \frac{n^{\underline K}}{n^K}
                      \prod_{l\ge2}\frac{w_l^{m_l}}{m_l!},
              \qquad K=\sum_{l\ge2}l m_l ,
\]
with falling factorial zero at $K>n$. Replacing its normalized value by one costs $O(1/n)$ since the difference is at most $K^2/n$ and the unsigned exponential series has bounded second moment in $K$. Thus this expression is $e^{w_2}+O(1/n)$. By (3),
\[
            w_2=\frac{\epsilon n^2}{2D}A(Y)+O(n^{-1/2}),
                      \qquad A(Y)=G(Y^2)/G(Y)^2 .
\]
Also
\[
    P(X,e^{-\ell}Y)=G(Y)^{-r}(1+O_s(r(\ell+U)))
\]
by factoring $1-Y_j$ out of each term. Combining these estimates gives
\[
 P F=\frac{D^n}{n!}e^{-V\|t\|^2/2}G(Y)^N
                   \left(e^{\epsilon n^2 A(Y)/(2D)}
                               +O(n^{-1/4})\right).                \tag{4}
\]
The error in parentheses is analytic, symmetric and uniformly bounded as indicated throughout the polydisk, since we have divided only by nonvanishing factors. Apply [Extraction, (1)](Extraction.md) to the main function and the remainder separately. The entire expression after $[s_\beta]$ extraction is
\[
 \frac{D^n}{n!}J_N(\beta)e^{-V\|t\|^2/2}
             \left(e^{\epsilon n^2 A(z)/(2D)}+O(n^{-1/4})\right).   \tag{5}
\]
This step avoids paying the absolute sum of all contraction terms.

## 3. Outside the central ball

Use the quotient torus coordinates from [Local, Section 3](../rectangular-labels/Local.md). The expression after extracting $\beta$ is homogeneous of degree $nd+|\beta|$ in $X$, by the bidegrees in Mixed, so the same quotient is valid. Let $T_j=\max(1,B_j)/(N+\max(1,B_j))$ and take $|Y_j|=T_j$. These radii are at most $0.56$ for large $n$. Write $\delta(t)$ for the maximum circular separation. By the $j=0$ summand of $U_1$ and the bound (4) in Local we have
\[
  |U_1|\le D G(T)(1-c_s e),\qquad
                e=\min(1,d^2\delta(t)^2/r^2).
\]
Indeed (2) bounds all the other terms in absolute value by the corresponding summands of $D G(T)$. Majorize the unsigned cycle expansion using $D G(T)e^{-c_s' e}$ for the singletons and $C_s D$ for the other cycles. The former quantity is at least a constant times $D$. The same exponential series majoration as in Section 2 therefore gives
\[
             |F|\le C \frac{D^n}{n!}G(T)^n e^{-c_s'n e}.
\]
Here no lower bound on the actual $U_1$ is required. We have $|P|\le 2^{rs}$. Apply the coefficient integral at these radii to
$[Y^B]\Delta(Y) P F$, where $\Delta=\prod_{i<j}(Y_i-Y_j)$, which equals $[s_\beta] P F$. By [Extraction, (2)](Extraction.md), the normalized absolute bound after dividing by $D^n J_N(\beta)/n!$ is at most
\[
                    n^{C_s}\exp(C_s r-c_s' n e).
\]
Outside the central ball $\delta(t)\ge U/\sqrt r$, so $n e\ge n^{1/8}/r^3\ge n^{0.095}$. This dominates $r^2\log n$, as required for the Gaussian integral.

## 4. Upper alphabet

Extract $s_\alpha(X)$ in (5) by unitary character orthogonality. The scalar-compensated orbital identity, Gaussian evaluation and tail estimate in [Local, Sections 3–4](../rectangular-labels/Local.md) apply with $y=\alpha-|\alpha|\mathbf1/r+\rho$ and $V=n\sigma^2$. Only the scalar character changes with $|\alpha|$, and that character has already canceled. The error from (5) is bounded by $O(n^{-1/4})$ times the scalar Gaussian integral using $|s_\alpha|/L_\alpha\le1$. The replacement of the sine factors by one costs $O(r U^2)$ relative to that same integral. All other errors are exponentially small compared with $c_r V^{-p/2}$ since its log is $O(r^2\log n)$ in magnitude. Insert the compensating factor $e^{\ell|\beta|}$. This proves (1), weakening the error exponent for convenience.

