# The constant term in the transition location

Use the notation and hypotheses of [the fixed-tail comparison, Section 6](Proof.md). In particular $\nu$ is fixed of size $d$, $\nu_1\ge2$, $A=A_\nu>0$, $C=C_\nu>0$, $b_0=\pi^2/3$ and $v_*=3\log h+\log(C/A)$. Define
$$
 B_2=[s_\nu]h_2^2\frac{h_1^{d-4}}{(d-4)!},\qquad
 B_3=[s_\nu]h_3\frac{h_1^{d-3}}{(d-3)!},
$$
with negative factorial indices giving zero. Here $h_j$ are the complete symmetric functions. Put
$$
   \Delta_\nu=\frac32\left(\frac AC-\frac{B_2}A\right)
              -\frac{B_3}A-2+\frac{3(3-d)}{b_0}.
$$

**Proposition.** In any fixed window $|a/h-v_*|\le M$ with $M>0$, for all sufficiently large $K$, the first integer with $J_K\ge I_K$ is
$$
  \left\lceil
      h v_*-\frac{v_*^2+2(d-2)v_*}{2 b_0}
          +\Delta_\nu+O_{\nu,M}\left(\frac{(\log h)^3}{\sqrt h}\right)
  \right\rceil .                                                        \tag{1}
$$
This means the error inside the ceiling can have either sign. When the displayed center is within the size of the error of an integer, the estimate alone need not decide the rounding. For $\nu=(2)$ the constant is $1+9/\pi^2$.

## 1. The two mixed expansions

Retain the circle $z=\exp(-1/h+i\theta)$, $u=h^{3/2}\theta$ and use $|u|\le\log h$. Set $\tau=1-z$ and $\Sigma=\sum_r M_r$. The logarithm of the mixed generating function in [Proof, Section 2](Proof.md) has transverse degree-one term $h_1/\tau$ and degree-two term
$$
         \frac{h_2}{\tau}+\frac{p_2}{2(1-z^2)}
           =\frac{(3/2)h_2-h_1^2/4}{\tau}+O(1),
$$
where $p_2=2h_2-h_1^2$ is the second power sum. This follows by expanding the logarithm of each geometric factor. At each fixed higher transverse degree the logarithm is $O(\tau^{-1})$ coefficient by coefficient. Here and below these bounds use absolute values of powers of $\tau$, with $|\tau|\asymp h^{-1}$.

For transverse degree $j\ge1$, exponentiate and multiply by $L(Z)=1-h_1+\dots$. The contribution at order $\tau^{-j}$ is $h_1^j/j!$. At order $\tau^{1-j}$ the coefficient is
$$
      \frac32 h_2\frac{h_1^{j-2}}{(j-2)!}
          -\frac{j(j+3)}4 \frac{h_1^j}{j!}.
$$
Indeed the corrections use either one quadratic term of the logarithm or the linear term of $L$. The remaining terms are $O(\tau^{2-j})$. Degree zero is exactly one.

In [Proof, equation (4)](Proof.md) the first two nonzero transverse degrees of the extra factor are $z^{-1}h_2$ and $z^{-1}h_3$. Consequently
$$
 \begin{aligned}
 U&= C\tau^{1-d}+C_1\tau^{2-d}+O(h^{d-3}),\\
 W-U&=z^{-1}\left(A\tau^{3-d}+A_1\tau^{4-d}\right)+O(h^{d-5}),\\
 C_1&=\tfrac32A-\tfrac{d(d+3)}4 C,\qquad
 A_1=\tfrac32 B_2+B_3-\tfrac{(d-2)(d+1)}4 A .
 \end{aligned}                                                         \tag{2}
$$

## 2. The finite products

Write $y=\exp(-a/h)$ and $\xi=h^3 y$. On the fixed window $y\asymp h^{-3}$. Expanding the products of [Proof, Section 4](Proof.md) one degree further gives
$$
 \begin{aligned}
   D_{1,r}&=1-\frac{z^a}{\tau}-r z^a+O(h^{-4}),\\
   D_{2,r}&=1-\frac{2z^a}{\tau}+(2-r)z^a+O(h^{-4}).
 \end{aligned}
$$
In fact their sums of excluded monomials start at $a-r$, respectively $a+2-r$ and $a$, and the tail beyond $2a-r$ costs $O(h y^2)$. Products of two or more excluded monomials contribute $O(h^2 y^2)$.

There is also a mixed cap correction in $F_2$. At its leading order all $d$ sites carry one transverse letter each, one site having exponent at least $a-1$. More precisely, after the factors $\tau L(Z)L(Z/z)$ and Schur extraction, the unrestricted mixed sum minus the capped one is
$$
                     d C z^a\tau^{1-d}+O(h^{d-5}).                  \tag{3}
$$
To see this, the scalar sum for a single linear site changes from $z^{-1}/\tau$ to $z^{-1}(1-z^a)/\tau$. Take ordered $d$-tuples and divide by $d!$. The difference, after multiplying by $\tau$ and extracting the Schur coefficient, gives (3), since $z^{-d}=1+O(h^{-1})$. Tuples with coincident scalar exponents and at least one over the cap are $O(y h^{d-1})$ in absolute generating weight before multiplication by $\tau$. They have at most $d-1$ independent geometric sums and one carries a tail starting at least at $a-d$. The same bound holds with fewer than $d$ sites, including nonconstant terms of $L(Z)L(Z/z)$. This also justifies including the factors $D_{2,r}=1+O(h^{-2})$ in (3).

In the $r z^a$ and $(2-r)z^a$ terms above only the leading mixed profiles with $r=d$ are needed. Subtracting therefore gives a net $2Cz^a\tau^{1-d}$ before (3). In the common product correction $-z^a(2W-U)/\tau$ we may replace $2W-U$ by $U$ by (2). Thus
$$
  F_2-F_1=W-U-\frac{z^a}{\tau}U
                  +(2-d) C z^a\tau^{1-d}+O(h^{d-5}).              \tag{4}
$$
Put $R_0=h\tau$ and $v=a/h$. By (2) and (4),
$$
\begin{aligned}
 h^{3-d}(F_2-F_1)
   ={}& A R_0^{3-d}+\frac{A+A_1}{h}R_0^{4-d}\\
      &-C\xi \exp(iuv/\sqrt h)R_0^{-d}
       +\frac{((2-d)C-C_1)\xi}{h}
                          \exp(iuv/\sqrt h)R_0^{1-d}+O(h^{-2}).
\end{aligned}                                                         \tag{5}
$$

## 3. The normalized integral

Let $\langle\cdot\rangle$ denote the normalized circle integral against $\Phi$ from [Proof, Section 5](Proof.md). We can discard the part $|u|>\log h$ at any polynomial accuracy as in Section 6 there. For any fixed integer $k$ and $|v|=O(\log h)$ we have
$$
  \langle R_0^k\exp(iuv/\sqrt h)\rangle
      =1+\frac{\mathcal E(k,v)}h+
         O\left(\frac{(1+|v|)^3}{h^{3/2}}\right),
 \qquad
 \mathcal E(k,v)=-\frac k2+
                  \frac{-(v-k)^2+k+4(v-k)}{2b_0}.                 \tag{6}
$$
Indeed $R_0=1-iu/\sqrt h-1/(2h)+O((1+u^2)h^{-3/2})$. Thus the integrand factor minus one has expansion
$$
  \frac{i(v-k)u}{\sqrt h}
       -\frac{k+((v-k)^2-k)u^2}{2h}
       +O\left(\frac{(1+|u|^6)(1+|v|)^3}{h^{3/2}}\right).
$$
Apply the expansion of $\Phi$ in Proof, Section 6. The odd cross term contributes $2(v-k)/(b_0 h)$, and the even term contributes $-k/(2h)-((v-k)^2-k)/(2b_0h)$. Since the constant one has been subtracted, the error $O((1+|u|^8)/h)$ inside the Gaussian multiplier of $\Phi$ contributes only at order $h^{-3/2}(1+|v|)^3$ here. The normalization differs from its leading Gaussian value by a relative $O(1/h)$, proving (6).

Using (5) and (6) yields
$$
\begin{aligned}
 \frac{J_K-I_K}{h^{d-3}p(K)}
 ={}& A-C\xi+
 \frac1h\left\{
    A(1+\mathcal E(3-d,0))+A_1
     - C\xi\,\mathcal E(-d,v)+((2-d)C-C_1)\xi
 \right\}
 +O\left(\frac{(\log h)^3}{h^{3/2}}\right).
\end{aligned}
$$
Write $s=a-hv_*$, with $s=O((\log h)^2)$ by the initial location in Proof, Section 6. Substituting $\xi=(A/C)\exp(-s/h)$ and simplifying gives
$$
     \frac{h(J_K-I_K)}{A h^{d-3}p(K)}
        = s+\frac{v_*^2+2(d-2)v_*}{2b_0}
                     -\Delta_\nu+O\left(\frac{(\log h)^3}{\sqrt h}\right).
$$
Strict increase in the window was proved in Proof, Section 6. Applying the last formula at the first nonnegative integer and its predecessor proves (1). $\square$
