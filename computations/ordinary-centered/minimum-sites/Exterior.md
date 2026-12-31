# Alternating bounds for arbitrarily many sites

Research draft developed with OpenAI Codex, for review. Work over the complex numbers. Use the notation of
[Adding sites](../polarized-quotient/Comparison.md), with $i>j\ge2$,
$\mu$ a nonempty tail, and $d=|\mu|$. Set $V_t=\operatorname{Sym}^t V$,
$P_c=\bigoplus_{t=1}^c V_t$, $P=P_\infty$, $H_c=\bigoplus_{t\ge c}V_t$.
All infinite expressions are taken one polynomial degree at a time.
Put $K=\prod_{x\in V}(1-x)$ in alphabet notation and define
$$
 G_{k,c}=K h_k[P_c],\qquad G_k=G_{k,\infty},\qquad
 A_{c,r}=e_r[H_c]-e_r[H_{c+1}]
$$
with all $G$ and $L$ terms of negative site count understood as zero. Thus $A_{c,r}$ is the character of $r$ exterior
sites of degree at least $c$, including at least one of degree $c$.
For $r\ge1$ define
$$
 R_r=[s_\mu]\big(A_{j,r}G_{i-r}-A_{i,r}G_{j-r}\big),
 \qquad Z_k=\sum_{r=1}^k(-1)^{r-1}R_r.
$$

**Proposition.** If $d+\mu_1\le(i-1)(j-1)+1$, then for all $k\ge1$
$$
 (-1)^k\big(B(i,j)-B(j,i)-Z_k\big)\ge0 .
$$
In particular $R_r\ge0$ for every $r\ge2$. Also $R_1\ge0$ under
the same hypotheses. Every even truncation gives a lower bound and
every odd truncation gives an upper bound. The bounds become exact
when no further large sites fit. Positivity of the full mixed
difference is not asserted.

## 1. Positive residual characters

Write $L_{k,c}=H^0(\operatorname{Sym}^k P_c)$ for the joint kernel of
the simultaneous derivatives on positive sites. If $k\ge1$ and
$|\eta|+\eta_1\le(k-1)c+1$, then
$$
 [s_\eta]G_{k,c}=[s_\eta] L_{k,c}.
$$
Indeed first-row Weyl extraction identifies the left side with the
difference of the corresponding counts on $k$ and $k-1$ unital sites.
An invalid first row short by one gives zero by coincident shifted
exponents. This includes the $k-1=0$ endpoint by direct calculation.
The constant-site sequence (4) and vanishing (6) of
[Adding sites](../polarized-quotient/Comparison.md) identify the
difference with the joint kernel. For $c=\infty$ take a sufficiently
large finite $c$ when $k\ge2$.

For $u,v$ equal to $i,j$ in either order, first-row extraction in the
same range gives
$$
 B(u,v)=[s_\mu]K\big(h_u[P_v]-h_u[P_{v-1}]\big)
        =[s_\mu]\sum_{r\ge1}(-1)^{r-1}A_{v,r}G_{u-r}.
$$
The second equality uses
$\sum_{n\ge0} h_n[P_c]z^n =
(\sum_{n\ge0} h_n[P]z^n)(\sum_{s\ge0}(-z)^s e_s[H_{c+1}])$.

## 2. Computing the remainder by polynomial forms

For each orientation let
$$
 J_k(u,v)=\sum_{s>k}(-1)^{s-k-1} A_{v,s} G_{u-s}.
$$
We compare its coefficient in the two orientations. Put $X=V_v$ and
$H=H_v$. Split the non-exterior sites into $H$ and $P_{v-1}$. For a
fixed total $\theta$ of sites from $H$, counting both exterior and
symmetric sites, the result is
$$
 J_k(u,v)=\sum_{\theta\ge k+1}
  \operatorname{ch} I_k(\theta;X,H)\,G_{u-\theta,v-1}.
 \tag{1}
$$
Here $I_k$ is the image of the polynomial de Rham differential $d$
from forms of exterior degree $k$ to degree $k+1$ and total degree
$\theta$, restricted to forms having at least one exterior $X$.
Indeed this subcomplex of $\Lambda^s H\otimes\operatorname{Sym}^{\theta-s}H$
is exact in degrees $s\ge2$. The full complex is exact since $\theta>0$.
The quotient is the ordinary de Rham complex on $H/X$ with polynomial
coefficients in $X$ and has cohomology only in degree zero. Thus the
alternating sum from $s=k+1$ counts precisely the indicated image when
$k\ge1$. Finite truncations of all alphabets suffice.

Every residual $G_{u-\theta,v-1}$ in (1) may be replaced by
$L_{u-\theta,v-1}$ at the requested coefficient. The exterior and
symmetric high sites consume degree at least $\theta v$, so a residual
label $\eta\subseteq\mu$ satisfies
$$
 |\eta|+\eta_1\le(u-\theta-1)(v-1)+1-\theta.
 \tag{2}
$$
If $u-\theta=0$ the term is therefore absent. The same argument works
when some high sites are specified individually.

## 3. A contraction estimate

Write $C_k(\theta-1;H)$ for all closed $k$-forms on $H$ of total
degree $\theta-1$. There is a $\mathrm{GL}(X)\times
\mathrm{GL}(H/X)$-equivariant injection, for a fixed splitting,
$$
 I_k(\theta;X,H)\ \hookrightarrow\ X\otimes C_k(\theta-1;H).
 \tag{3}
$$
Take an orthonormal basis of $H$ respecting $X$ and the Fock metric on
the symmetric powers, so that differentiation is adjoint to
multiplication. Contract the exterior factor successively with each
dual basis vector of $X$, recording the removed letter in $X$, and
project the result to closed forms. The orthogonal projection $\Pi$ on
the contracted space is $1-d^*d/(\theta-1)$ by the de Rham homotopy
identity. It is equivariant since $d^*$ is the canonical contraction
that moves an exterior letter into the symmetric tensor. For $y\in I_k$
closed, $d\iota_l y=\partial_l y$. Consequently
$$
 (\theta-1)\sum_{l\in X}\|\Pi\iota_l y\|^2
   =(\theta-1)\sum_{l\in X}\|\iota_l y\|^2-
                           \sum_{l\in X}\|\partial_l y\|^2
   \ge k\|y\|^2 .
$$
The first sum counts at least one exterior $X$ and the second counts
at most $\theta-k-1$ symmetric letters. This proves (3).

## 4. Comparing remainders

Apply (3) to the source $(u,v)=(j,i)$ with $H=H_i$ and $X=V_i$.
It gives an upper bound at type $\mu$ by
$$
 \sum_{\theta\ge k+1}
    V_i\otimes C_k(\theta-1;H_i)\otimes L_{j-\theta,i-1}.
$$
Replace $V_i\otimes L_{j-\theta,i-1}$ by
$V_j\otimes L_{i-\theta,i-1}$ via the linear-site transfer
of [Adding sites](../polarized-quotient/Comparison.md), equation (5).
It applies unchanged because at most $j-\theta$ linear sites are
present. The source index has $j-\theta\ge1$ by (2).

To see that the resulting bound is at most the target remainder,
write $H_j=U\oplus H_i$ with $U=\bigoplus_{j\le t<i}V_t$.
In (1) for $(u,v)=(i,j)$ fix $\theta-1$ sites from $H_i$ and
$\rho\ge1$ from $U$. Project the image of $d$ onto the part with
exactly one exterior $V_j$ and no other exterior $U$.
The projected image contains
$$
 V_j\otimes C_k(\theta-1;H_i)
                 \otimes\operatorname{Sym}^{\rho-1} U.
$$
Indeed start with one exterior $V_j$, $k-1$ exterior $H_i$, and
$\rho-1$ symmetric $U$. Differentiation in $U$ disappears on projecting.
Differentiation in $H_i$ produces all closed $k$-forms by exactness.
The image bound for each pair of counts may be multiplied by
$G_{i-\theta+1-\rho,j-1}$ by (2). Summing over $\rho$ then gives
$G_{i-\theta,i-1}$ multiplying the first two
factors, since the other $\rho-1$ sites are from $U$.
At the required type this last residual character equals that of
$L_{i-\theta,i-1}$ by Section 1, since the fixed high factors have
degree at least $(\theta-1)i+j$ and
$$
 d+\mu_1-(\theta-1)i-j
   \le(i-\theta-1)(i-1)+1.
$$
Thus $[s_\mu]J_k(i,j)\ge[s_\mu]J_k(j,i)$, which is the asserted
alternating bound. Adjacent bounds imply $R_r\ge0$ for $r\ge2$.
For $r=1$, directly transfer $V_i\otimes L_{j-1,\infty}$ to
$V_j\otimes L_{i-1,\infty}$. If $j=2$ the source term vanishes by
$d+\mu_1\le i$, and the target is nonnegative.

The contraction estimate degenerates at $k=0$. For example, the closed one-form
$d(z^2)$ for $z\in V_i$ contracts to linear zero-forms, which have
zero projection onto the closed zero-forms. For $k=0$, the image in
(1) would instead have to be replaced by the first cohomology of
the restricted de Rham complex, which is $\operatorname{Sym}^\theta
V_v$. Distinguishing that space from the higher differential images
is necessary to avoid a false proof of the full mixed comparison.
