# Matching the occupation means in a mixed alphabet

This lemma concerns only the positive diagonal parameters in a symmetric or exterior character calculation. It gives two explicit sufficient tests which remain valid when some of the odd letters occur with probability arbitrarily close to one.

## 1. Statement

Fix integers $s\ge1$, $n\ge1$, $k\ge0$, $n+k\ge2$, and a real $b\ge1$. Use the set
$$
 \Omega=\{(\alpha,\beta)\in\mathbb Z_{\ge0}^n\times\{0,1\}^k
                 :|\alpha|+|\beta|=s\}.
$$
Take either sign $\epsilon\in\{1,-1\}$ and put $\epsilon_\omega=\epsilon(-1)^{|\beta|}$ at $\omega=(\alpha,\beta)$. Order the prescribed means within each alphabet so that
$$
 \mu_1\ge\cdots\ge\mu_n>0,\qquad
 1>\pi_1\ge\cdots\ge\pi_k>0,\qquad
 \tfrac12\le\mu_1\le1.02,\qquad
 \sum_i\mu_i+\sum_j\pi_j=s.
$$
Pad $\pi$ with zeros in any product below. Write
$$
 A_\gamma=\prod_{j=1}^s\max(\gamma,\pi_j),\qquad
 A=\min(32 A_{.40},512 A_{.26}).
$$

**Lemma.** Suppose $b A\le1/128$. For every $h\in[0,1]$ there are unique positive $x,y,z$ with $x_1=1$ such that, writing
$$
 u_\omega=z x^\alpha y^\beta,\qquad
 c_\omega=\frac{u_\omega}{1-h\epsilon_\omega u_\omega},
$$
the denominators are positive and
$$
       \sum_\omega c_\omega(1,\alpha,\beta)=b(1,\mu,\pi).
 \tag{T1}
$$
The parameters depend continuously on $h$ and are ordered within each alphabet with the prescribed means, including all ties. Put
$$
 H_l=\sum_{|\alpha|+|\beta|=l}x^\alpha y^\beta,\quad
 H=H_s,\quad P_\omega=u_\omega/(zH),\quad Q_\omega=c_\omega/b
$$
using the same even and odd restrictions in every degree. Then
$$
 \max_\omega P_\omega\le A,\qquad
 \max_\omega u_\omega < .01,\qquad
 .99b\le zH\le1.01 b,\qquad
 \frac{99}{101}\le\frac{P_\omega}{Q_\omega}\le\frac{101}{99}.
 \tag{T2}
$$
If $\eta=\min(1,\mu_n,\pi_k)$ and $d=1-\pi_1$ with the odd term omitted and $d=1$ when $k=0$, we also have
$$
         H_{s-1}/H\ge .328,\qquad
         x_n\ge\eta/2,\qquad
         .97\eta\le y_j\le4/d .
 \tag{T3}
$$
The value $h=0$ gives the usual degree-$s$ monomial law. At $h=1$ the $c_\omega$ are the means of geometric occupations with ratios $u_\omega$ when $\epsilon_\omega=1$ and of Bernoulli occupations with odds $u_\omega$ when $\epsilon_\omega=-1$.

For example, at a hook cut with top rows $\tau$, column heights $\nu$ below the cut and remaining area $B$, take $\mu_i=\tau_i/b+B/(nb)$ and $\pi_j=\nu_j/b$. The tests here require either $b A_{.40}\le1/4096$ or $b A_{.26}\le1/65536$.

## 2. Comparisons while the activities are small

We first estimate any solution of (T1) satisfying $h\max_\omega u_\omega\le .01$, a condition automatic at $h=0$. Swapping two letters of the same alphabet preserves $\epsilon_\omega$. On a pair interchanged by the swap, $c_\omega$ is strictly increasing in $u_\omega$. Pairing terms in the difference of the two prescribed means shows that the parameter ordering is exactly the same, since some monomial distinguishes the two letters. In particular $x_1=1$ is the largest even parameter.

Using $u_\omega=c_\omega(1-h\epsilon_\omega u_\omega)$ gives the bounds in (T2) on $zH$ and $P/Q$. Write
$$
 \widehat\mu_i=\mathbb E_P\alpha_i,\qquad
 \widehat\pi_j=\mathbb E_P\beta_j,\qquad
 L=101/99,\qquad M=1.042 .
$$
Every nonnegative expectation under $P$ is between $L^{-1}$ and $L$ times its value under $Q$, so $\widehat\mu_1\in[1/(2L),M]$. Moreover
$$
 \frac{\widehat\pi_j}{1-\widehat\pi_j}
 \le L\frac{\pi_j}{1-\pi_j},\qquad
 \frac{\widehat\pi_j}{\pi_j}
 \le 1+(L-1)(1-\widehat\pi_j)
 \le \exp\big(.021(1-\widehat\pi_j)\big).
 \tag{T4}
$$
For the first estimate compare the factors $1-h\epsilon_\omega u_\omega$ directly on the events $\beta_j=1$ and $\beta_j=0$. The common normalization cancels.

The coefficients $H_l$ are log concave in $l$, including after deletion of any letters. Indeed they are convolutions of geometric sequences and positive sequences supported on $0,1$. Their lower triangular Toeplitz matrices have nonnegative two by two minors, a property preserved under matrix products by Cauchy–Binet. For an alphabet with no letters interpret its sequence as supported on $0$ alone. Put
$$
 \xi=H_{s-1}/H,\qquad e_i=\xi x_i,\qquad
 \lambda_j=\xi y_j/(1+\xi y_j).
$$
Then $0<\xi<1$ since at least two letters are available, with the following exception. If $n=1$ and $s>k$, the first letter is forced. In this case $\mu_1\le1.02$ gives $s=k+1$ and $\sum_j(1-\pi_j)\le.02$. Consequently $A_\gamma\ge.98\gamma$ for both choices of $\gamma$, contradicting $b A\le1/128$. We exclude this case throughout.

Removing even letters one at a time gives
$$
 P(\alpha_i\ge l)=x_i^l H_{s-l}/H\le e_i^l,\qquad
 \frac{\widehat\mu_i}{1+\widehat\mu_i}\le e_i\le\widehat\mu_i,\qquad
 \widehat\mu_i\le x_i\widehat\mu_1.
$$
Hence $\xi\ge1/(2L+1)>.328$ and $x_n\ge\eta/(L M)>\eta/2$. With $H_l^{(-j)}$ denoting deletion of the $j$th odd letter,
$$
 \frac{\widehat\pi_j}{1-\widehat\pi_j}
       =y_j H_{s-1}^{(-j)}/H_s^{(-j)},\qquad
 \xi\le H_{s-1}^{(-j)}/H_s^{(-j)}\le1 .
$$
The lower bound follows by log concavity on adjoining the letter and the upper one by adjoining a copy of the first even letter to each monomial. These estimates give (T3), since $1-\widehat\pi_j\ge d/L$ and $\widehat\pi_j\ge\eta/L$. We will also use
$$
 \xi\widehat\pi_j\le\lambda_j\le\widehat\pi_j,\qquad
 1-\lambda_j\le(1-\widehat\pi_j)/\xi,\qquad
 \lambda_j\ge\widehat\pi_j/(1+\widehat\pi_j).
 \tag{T5}
$$
For the last inequality use $\widehat\pi_j=y_j H_{s-1}^{(-j)}/H\le y_j\xi$.

## 3. Bounding the largest monomial by a total at its mode

A largest monomial uses the first $l=\min(s,\#\{j:y_j>1\})$ odd letters and $r=s-l$ copies of the first even letter. Let $I=\{1,\ldots,l\}$ and
$$
 D=\sum_{j\in I}(1-\widehat\pi_j),\qquad
 T=r+D=\sum_i\widehat\mu_i+\sum_{j\notin I}\widehat\pi_j .
$$
The parameter $T$ is positive. Consider independent geometric variables with ratios $e_i$ and independent Bernoulli variables with success probabilities $\lambda_j$, all mutually independent. Let $N$ be their sum. Its masses are proportional to $\xi^a H_a$ in degree $a$, so $s-1$ and $s$ are modes by log concavity and the definition of $\xi$. The conditional law given $N=s$ is $P$. With $V=\operatorname{Var}N$ we have
$$
 \frac{1}{\Pr(N=s)}\le\frac43+\frac{16}3\sqrt V,\qquad
 V=\sum_i\frac{e_i}{(1-e_i)^2}+\sum_j\lambda_j(1-\lambda_j).
$$
Indeed an interval of length $4\sqrt V$ around the mean carries at least $3/4$ of the probability by Chebyshev's inequality.

Set $C_0=\prod_i(1-e_i)\prod_{j\notin I}(1-\lambda_j)$. The largest atom of $P$ is
$$
             P_{\max}= C_0\,\xi^r\prod_{j\in I}\lambda_j\,/\,\Pr(N=s).
$$
Two useful bounds on $C_0$ are
$$
 C_0\le\exp(-\kappa T),\qquad
 \kappa=\xi/M\quad\text{or}\quad\kappa=.685 .
$$
For the first use $e_i\ge\xi\widehat\mu_i/M$ and (T5). For the second, the bounds $e_i\ge\widehat\mu_i/(1+\widehat\mu_i)$ and $\lambda_j\ge\widehat\pi_j/(1+\widehat\pi_j)$ give the claim since $\log(1+M)/M>.685$ and $\log(1+v)/v$ decreases. To bound $C_0\sqrt V$, first cancel the factor $1-e_i$ in each geometric term. The bound for the remaining product is $\exp(-\kappa(T-\widehat\mu_i))$. In the second case $e^{\kappa\widehat\mu_i}\le1+M$. In the first case one only needs $e^{\kappa\widehat\mu_i}\le e$. Thus
$$
 C_0^2 V\le e^{-2\kappa T}
    \left(K^2 T+D/\xi\right),\qquad
 K=e\text{ for }\kappa=\xi/M,\quad K=1+M\text{ for }\kappa=.685.
$$
Here $\sum_i e_i+\sum_{j\notin I}\lambda_j\le T$ and $\sum_{j\in I}(1-\lambda_j)\le D/\xi$. Combining with (T4) gives
$$
 P_{\max}\le
 \left(\frac43+\frac{16}3\sqrt{K^2 T+D/\xi}\right)
 e^{-\kappa T+.021D}\xi^r \prod_{j\in I}\pi_j .
 \tag{T6}
$$

For $\kappa=\xi/M$ use $\xi e^{-\xi/M}\le e^{-1/M}<.40 e^{-.043}$ and $\xi/M-.021>.29$. Then, putting $v=.043r+.29D$,
$$
 P_{\max}\le
 \left(\frac43+\frac{16}3\sqrt{173v}\right)e^{-v} A_{.40}
 <32 A_{.40}.
$$
Indeed $K^2 T+D/\xi\le7.39r+10.44D\le173v$, and $\sup_{v\ge0}\sqrt v e^{-v}=1/\sqrt{2e}$. This finishes the first test.

## 4. A sharper test by inserting one letter

We show that $\xi^r\le9(M/(1+M))^r$. We can assume $r>0$, so all $y_j$ outside $I$ are at most one. For the same $x,y$ and total degree $p$, write $\mathbb E_p$ for expectation with probabilities proportional to the monomial weights. All individual means are nondecreasing in $p$. For even letters this follows from the tail formula and for odd ones from their odds formula, using log concavity. Their increments sum to one at each step.

Let
$$
 K_0=\sum_i\alpha_i+\sum_{j\notin I}\beta_j,\qquad
 F_0=\sum_i x_i(1+\alpha_i)+\sum_{j\notin I}y_j(1-\beta_j).
$$
Counting the insertion of a letter outside $I$ gives
$$
 H_p\mathbb E_p K_0=H_{p-1}\mathbb E_{p-1}F_0\qquad (p\ge1).
$$
Each even insertion is counted with the new multiplicity of its letter. Since $\mathbb E_s K_0=T$ and $\mathbb E_{s-1}F_0=T/\xi$, coordinatewise monotonicity gives
$$
 \mathbb E_{s-j}K_0\ge T-j,\qquad
 \mathbb E_{s-j-1} F_0\le T/\xi+j\qquad(0\le j<s).
$$
Let $a_j=P(\alpha_1\ge j)$, zero for $j>s$. It follows that
$$
 (T+\xi j)a_{j+1}\ge \xi(T-j)a_j\qquad(j\ge0).
$$
Use $a_{j+1}/a_j=H_{s-j-1}/H_{s-j}$ for $j<s$, and $T\le s$ otherwise. Put $\mu=\widehat\mu_1=\sum_{j\ge1}a_j$ and $\rho=\mu/(1+\mu)$. As $a_{i+j}\le a_i a_j$ by log concavity,
$$
 J=\sum_{j\ge1}j a_j\le\mu+\mu^2.
$$
Summing the last recurrence gives
$$
 T\big(\xi(1+\mu)-\mu\big)\le\xi(2J-\mu),
 \qquad T(\xi-\rho)\le\xi\rho(1+2\mu).
$$
Now $\rho\le\xi<1$. When $\xi>\rho$ the function $w\log(w)/(w-1)$ is increasing for $w>1$, so
$$
 T\log(\xi/\rho)\le
       (1+2\mu)\rho\frac{(\xi/\rho)\log(\xi/\rho)}{\xi/\rho-1}
       \le(1+2\mu)\mu\log(1+1/\mu)<\log 9 .
$$
For the last step use that $\mu\log(1+1/\mu)$ is increasing and $\mu\le M$. This proves the claimed bound on $\xi^r$ because $r\le T$.

Apply (T6) with $\kappa=.685$, using $e^{-.685} M/(1+M)<.26e^{-.01}$. Put $v=.01r+.664D$. Now $K^2 T+D/\xi\le4.17r+7.22D\le417v$, so
$$
 P_{\max}\le9\left(\frac43+\frac{16}3\sqrt{417v}\right)e^{-v} A_{.26}
 <512 A_{.26}.
$$
This proves $P_{\max}\le A$ under the provisional activity bound of §2.

## 5. Existence and continuation

At $h=0$ the law $P^0$ with the prescribed means exists and is unique within the monomial family. Indeed the convex hull of $\Omega$ is defined by $\alpha\ge0$, $0\le\beta\le1$ and total $s$. Each vertex has at most one coordinate away from a lower or upper bound and is integral. The prescribed means are in the relative interior. Minimize $\log H_s$ in logarithmic letter coordinates with the first coordinate fixed at zero, after subtracting the linear functional given by the means. The Hessian is the positive definite covariance matrix on these coordinates. Growth at infinity follows from the strictly positive minimum over unit directions of the maximum centered scalar product with $\Omega$. This gives $P^0$, and taking $z=b/H_s$ gives (T1).

By §§2–4 each $bP^0_\omega$ lies in $(0,1/128]$. For $h>0$ define
$$
 \Phi_{h,\omega}(w)=-\frac{1}{h\epsilon_\omega}
                   \log(1-h\epsilon_\omega e^w)
$$
where the argument is positive, with $\Phi_{0,\omega}(w)=e^w$. On the linear subspace
$$
 w_\omega=\log z+\sum_{i=2}^n\alpha_i\log x_i+\sum_j\beta_j\log y_j
$$
minimize
$$
       \sum_\omega\big(\Phi_{h,\omega}(w_\omega)-bP^0_\omega w_\omega\big).
$$
The displayed coordinates are independent as functions on $\Omega$, by varying one letter away from the first even letter. Each summand has strictly positive second derivative and tends to infinity at both ends of its interval. For an unbounded right endpoint when $h>0$, its limiting slope is $1/h-bP^0_\omega>0$. The minimum therefore exists in the interior and is unique. Its equations are exactly (T1), since the first even mean follows from total degree $s$. The implicit function theorem applied to the positive definite Hessian gives continuity with $h$, including the endpoints.

Along this path, whenever $h\max_\omega u_\omega\le.01$ we have
$$
 \max_\omega u_\omega=zH P_{\max}\le1.01 b A\le 1.01/128 <.01 .
$$
Thus $h\max_\omega u_\omega$ cannot first reach $.01$. This proves (T2) and (T3). $\square$
