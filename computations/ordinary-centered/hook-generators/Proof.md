# A hook formula for the last adjacent twist

Research draft, 28 December 2026. Work over the complex numbers. Independent review is pending. The comparison uses earlier drafts with finite exact calculations. The character identities proved here do not require a finite check.

## 1. Ordinary multiplicities

Let $\nu=(\sigma,2^w,1^f)$ where $\sigma$ has $v\ge1$ parts all at least three. Put
$$
  q=\sigma_1,\quad e=|\sigma|-3v,\quad l=v+w,\quad
  m=l+f,\quad L=m+2,\quad p=|\nu|.
$$

**Theorem 1.** Suppose $w>e$ and one of the following holds.

1. $\sigma=(3^v)$ and $f\ge1$.
2. $\sigma=(4^e,3^{v-e})$, $1\le e<v$ and $2f>v+1$.
3. $\sigma$ is arbitrary and $f\ge v+e+q-3$.

For every $1\le a\le b$ and $\lambda=(A,B,\nu)\vdash ab$, $A\ge B\ge q$,
$$
                    [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].               \tag{1}
$$

In particular the comparison holds at **every gap** for tails of threes, twos and ones with each present, including $A=B$. There is no upper bound on any of the three multiplicities. The unrestricted ordinary conjecture remains open here.

Let $U_i=\operatorname{Sym}^i\mathbb C^2$ and $G(d,j)=\operatorname{Sym}^j U_d$, zero for $j<0$. Use binary special linear characters, writing $P\succeq0$ when $P$ is genuine, meaning that all irreducible multiplicities are nonnegative. Recall the [free decomposition](../occupied-splitting/Proof.md#1-ordinary-comparison) for $n\ge1$, $c\ge q-1$ under these hypotheses,
$$
 \begin{aligned}
 K_{n,c}&=\sum_{\substack{A+B=nc-p\\A\ge B\ge q}}
            [s_{(A,B,\nu)}]h_n[h_c]U_{A-B}\\
        &=\sum_{s=L}^{\min(p,n)}\sum_{g=2}^s
                M_{s,g}\,G(s,c-g)\,G(c,n-s).
 \end{aligned}                                                               \tag{2}
$$
Here $M_{s,g}$ are genuine and independent of $n,c$. These are the generating spaces in degree $g$ for the occupied module on $s$ sites.

**Theorem 2.** Under the hypotheses of Theorem 1, for $L\le s\le p$ one has
$$
          M_{s,s}=0,\qquad M_{s,s-1}=U_f\,J_s,\qquad J_s\succeq0.             \tag{3}
$$
For $\sigma=(3^v)$ there is a single hook formula. With $j=m+l-s$ it reads
$$
 J_s=\begin{cases}
     \mathbf S_{(j+1,1^{v-j-1})}U_3&0\le j<v,\\
     0&\text{otherwise}.
     \end{cases}                                                             \tag{4}
$$
Schur functors with too many rows are zero. In general the coefficient for $J_s$ is given in Section 4.

**Deduction of Theorem 1.** The diagonal gives equality, $a<L$ gives zero source by Pieri and $b\ge a+2$ follows from the [mixed-tail comparison](../occupied-splitting/Proof.md#1-ordinary-comparison). Take $a\ge L$ and $b=a+1$. The target-only term $s=b$ in (2), when present, is genuine. For $s\le a$ use $x=a-s$, $t=s-g$. The factor multiplying $M_{s,g}$ in the difference is
$$
  G(s+x,x+1)G(s,x+t)-G(s+x+1,x)G(s,x+t+1).
$$
At $t=0$ it vanishes. By [the adjacent theorem](../adjacent-twists/Proof.md#1-the-result) the only possible problem is $t=1$, where the factor is always a sum of a genuine character and a genuine multiple of $U_2-U_0$. Here $s\ge5$. Clebsch–Gordan gives
$$
             U_f(U_2-U_0)=U_{f+2}+U_{f-2}\succeq0
             \qquad(f\ge1,\ U_{-1}=0).
$$
Thus (3) gives positivity term by term, proving (1).

## 2. Evaluating the occupied series at two negative twists

Write $\mu=\nu'=(m,l,\theta)$, where $\theta$ has $q-2$ parts and $N=|\theta|=v+e>0$. Introduce a site variable $u$, a binary torus variable $z$, and the transverse alphabet $X=(x_1,\ldots,x_q)$. For a representation $V$ write $S_y(V)$ and $E_y(V)$ for the symmetric and exterior power series respectively. The argument $y$ records the exponent. Use
$$
 F_{t,r}(y)=
 \begin{cases}
    S_{uy}(U_{t+r-1})&r\text{ odd},\\
    E_{uy}(U_{t+r-1})&r\text{ even}.
 \end{cases}
$$
Put $x_I=\prod_{i\in I}x_i$. For $t=0,1$ define the following finite coefficient, using the Schur expansion in $X$,
$$
 Y_t(u)=[s_\mu(X)]
  \frac{\prod_{\varnothing\ne I\subseteq\{1,\ldots,q\}} F_{t,|I|}(x_I)}
       {\prod_{i=1}^q(1+zx_i)(1+z^{-1}x_i)}.                                 \tag{5}
$$

**Lemma 3.** In the range of Theorem 2,
$$
   [u^s]Y_0=M_{s,s},\qquad
   [u^s]Y_1=M_{s,s-1}+U_s M_{s,s}.                                          \tag{6}
$$

**Proof.** At large positive $c$ the occupied shear Euler characteristic on $s$ sites is $\sum_g M_{s,g}G(s,c-g)$ by [Sections 2–4 of the free decomposition](../occupied-splitting/Proof.md#2-separating-the-pure-sites). Apply the symmetric function involution in the transverse letters before specializing to $q$ variables. On each site of transverse degree $r\ge1$ we have $\bigwedge^r X$ paired with the binary character
$$
              \frac{z^{c-r+1}-z^{-c+r-1}}{z-z^{-1}} .
$$
In this formula and in functors on an alphabet we use the vector space with the indicated torus weights. Identical sites give symmetric powers when $r$ is even and exterior powers when $r$ is odd. The cochain Euler factor becomes $S_{-1}(U_1\otimes X)$, the reciprocal denominator in (5). These rules follow from the involution on power sums, as in [the site calculation](../occupied-splitting/Proof.md#32-the-two-smaller-widths).

For clarity, extend the identity algebraically in $c$. With $z$ indeterminate, both sides are Laurent polynomials in $Z=z^c$ over $\mathbb Q(z)$. Indeed in the cycle expansion a cycle of length $d$ uses the binary character at $z^d$, hence $Z^d$ in place of $Z$. On the free side $G(s,c-g)$ is the coefficient of $y^{c-g}$ in
$$
                 \prod_{i=0}^s (1-y z^{s-2i})^{-1}
$$
and partial fractions give the required continuation. Infinitely many positive $c$ therefore suffice for the identity at every integer $c$.

At $c=-1-t$ the site character becomes $-U_{t+r-1}$. Replacing a character by its negative interchanges symmetric and exterior powers with the sign of their degree, by the cycle formula. Removing $(-1)^s$ on the occupied side gives exactly (5) at $u^s$. For a negative index $d=c-g$, the continued coefficient of the last displayed product is minus its coefficient at $y^d$ in the expansion at infinity, term by term in partial fractions. The product of the $s+1$ weights is one and inversion permutes them. Thus this continuation equals $(-1)^sG(s,-s-1-d)$. The upper bound $g\le s$ gives (6). $\square$

## 3. Eliminating the first two transverse variables

We prove a coefficient identity requiring only
$$
                   m\ge l>N>0.
$$
The strict inequality $l>N$ is exactly $w>e$. Write $X'=(x_3,\ldots,x_q)$ and let $V_r=U_r\otimes\bigwedge^r X'$, $W_r=U_{r+2}\otimes\bigwedge^r X'$. Set
$$
 T_r(V,h)=\begin{cases}
   E_1(V)S_h(V)& r\text{ odd},\\
   S_1(V)E_h(V)& r\text{ even}.
   \end{cases}
$$
All series are taken by transverse degree. Define
$$
 \Phi_\theta(u)=[s_\theta(X')]
       \prod_{r=1}^{q-2}T_r(W_r,u^{-1})
       \prod_{r=2}^{q-2}T_r(V_r,u).                                         \tag{7}
$$

**Lemma 4.** With the indicated inequalities, for the full polynomials (5),
$$
              Y_0(u)=0,\qquad
              Y_1(u)=u^{m+l}U_{m-l}\,\frac{\Phi_\theta(u)}{1+u^{-1}} .        \tag{8}
$$

**Proof.** Multiply the series in (5) by $\Delta(X)=\prod_{i<j}(x_i-x_j)$ and take exponents $\mu_i+q-i$. The factor $\Delta(X')$ is common, so in the remaining series we need only total degree $N$ in $X'$. Work over $\mathbb Q(u,z)$. Write the single-variable denominator as
$$
 D_t(x)= (1+zx)(1+z^{-1}x)
               \prod_{\alpha\in A_t}(1-\alpha x),
 \qquad A_0=\{u\},\quad A_1=\{uz,uz^{-1}\}.
$$
For a pole $1/\alpha$ the partial fraction contribution at power $d$ is $\alpha^d$ times evaluation at $1/\alpha$ after cancelling $1-\alpha x$.

First extract $x_1^{m+q-1}$. Before division by $D_t(x_1)$, the degree in $x_1$ is at most
$$
                    q-1+(t+2)+N.
$$
The first term comes from the Vandermonde, the second from $F_{t,2}(x_1x_2)$, and any other use of $x_1$ costs at least one degree in $X'$. In particular this argument expands every interaction with $X'$ first. Since $D_t$ has degree $t+3$, the polynomial part cannot contribute. We may use only its poles.

After the first evaluation, the Vandermonde supplies $1-\alpha x_j$ for $j>1$, apart from a constant. The remaining one-variable factor for such $x_j=x$ becomes
$$
    \frac{(1-\alpha x)F_{t,2}(x/\alpha)}{D_t(x)} .
$$
Here is the cancellation explicitly, with $a=\pm1$.
$$
\begin{array}{c|c|c}
 t&\alpha&\text{remaining factor}\\ \hline
 0&u&1\\
 0&-z^a&(1-u z^{-2a}x)/(1+z^{-a}x)\\
 1&uz^a&(1+z^{-3a}x)/(1-u z^{-a}x)\\
 1&-z^a&(1-u z^{-3a}x)/(1+z^{-a}x)
\end{array}
$$
Now extract $x_2^{l+q-2}$. The remaining Vandermonde involving $x_2$ has degree $q-2$, and all interactions with $X'$ again cost at least one transverse degree per use of $x_2$. The table has numerator degree at most denominator degree. The polynomial part therefore has degree at most $q-2+N$, strictly less than the desired power. The first row contributes nothing. The other rows force the second pole $1/\beta$ from the same pair as the first.

Consider first $\alpha=-z^a$, $\beta=-z^{-a}$. For each subset $I$ of the remaining indices of size $r\ge1$ and $y=x_I$ the product
$$
        F_{t,r}(y)F_{t,r+1}(y/\alpha)F_{t,r+1}(y/\beta)
             F_{t,r+2}(y/(\alpha\beta))                                      \tag{9}
$$
is one. Indeed the exterior and symmetric factors cancel by
$U_{t+r}U_1=U_{t+r-1}+U_{t+r+1}$ and $E_{-y}S_y=1$ on the same space. The shear denominators for the remaining single variables cancel against the two Vandermonde factors. Thus no positive degree $N$ survives.

It remains to take $t=1$, $\alpha=uz^a$, $\beta=uz^{-a}$. For $r\ge2$ the product (9) now gives the factors of (7) at this subset. For example, for odd $r$ it is
$$
             S_{uy}(U_r)\,E_y(U_r)\,
             S_{y/u}(U_{r+2})\,E_y(U_{r+2}).
$$
For even $r$ interchange $S$ and $E$. For $r=1$ the first two factors cancel against the Vandermonde and shear denominator. This leaves exactly (7) in the remaining variables.

For the scalar of this evaluation, the Vandermonde contributes powers $\alpha^{-(q-1)}\beta^{-(q-2)}$ in addition to the linear factors used above. The coefficient powers therefore leave $\alpha^m\beta^l$. The pair factor $F_{1,2}(1/(\alpha\beta))$ divided by the two shear denominators is
$$
 \frac{(1+u^{-1})(1+z^2/u)(1+z^{-2}/u)}
      {(1+u^{-1})^2(1+z^2/u)(1+z^{-2}/u)}
          =\frac1{1+u^{-1}}.
$$
The pole factor $1-\beta/\alpha$ remains from the first evaluation. Summing the two orders gives
$$
       \sum_{a=\pm1}\frac{(uz^a)^m(uz^{-a})^l}{1-z^{-2a}}
                  =u^{m+l}U_{m-l}.
$$
This proves (8). $\square$

## 4. Positivity after division

We claim that
$$
            J_s=[u^{s-m-l}]\frac{\Phi_\theta(u)}{1+u^{-1}}                    \tag{10}
$$
is genuine at every $s$. In fact for any space $V$ and total degree $d>0$ in its vectors, the part of $E_1(V)S_h(V)$ in that degree is
$$
 \sum_{i=0}^d h^i\bigwedge^{d-i}V\otimes\operatorname{Sym}^i V
       =(1+h)\sum_{j=0}^{d-1}h^j\mathbf S_{(j+1,1^{d-j-1})}V.                \tag{11}
$$
This is Pieri's rule, with each hook occurring at consecutive indices. For $S_1(V)E_h(V)$ reverse the powers of $h$ on the left, obtaining the same divisibility with a genuine quotient. Both $1+u$ and $1+u^{-1}$ give a genuine quotient after division by $1+u^{-1}$.

Separate the terms of (7) according to the total degree in each individual factor's vectors. Since $N>0$, at least one such degree is positive. Divide using (11) on the first such factor in a fixed order. Every remaining factor is genuine. Taking the Schur coefficient for $\theta$ preserves this positivity since it selects a multiplicity space. This proves the claim, including Laurent polynomial divisibility. Equations (6) and (8) give (3).

For width three there is just one factor $E_1(W_1)S_{u^{-1}}(W_1)$ on a one-letter alphabet $X'$. Its required degree is $v$. Thus (11) gives precisely (4). This finishes Theorem 2.

### Boundary

At $l=N$ the second polynomial part can reach the requested exponent. For $\nu=(4,3,2,1,1)$ we have $\mu=(5,3,2,1)$, and the [direct calculation](characters.txt) gives $\sum_{s=L}^p\dim M_{s,s}=10$. Thus the vanishing in (3) cannot simply be extended to this boundary. The failure concerns the generator formula.
