# The last letter in a common transfer

Research draft of 1 January 2027, developed with OpenAI Codex. We work over $\mathbb C$. Independent review and formal verification are pending.

## 1. Statement

Let $b\ge n\ge2$. Write $F$ as a polynomial on $n$ vector slots $v_i$ in an $n$-letter alphabet, symmetric in the slots and of degree $b$ in each. For a new slot $u$ put
$$
 E_{u,i}=u\cdot\partial_{v_i},\qquad D_{u,S}=\prod_{i\in S} E_{u,i},
 \qquad DF=D_{u,[n]}F .
$$
Let $e$ denote the last coordinate direction. Our raising operators on polynomials replace later letters by earlier ones.

**Theorem.** The map $F\mapsto\partial_{u,e} DF$ is injective on the sum of all isotypic components of length $n$. In particular every nonzero highest vector with $n$ rows has a receiver coefficient using the last letter.

The earlier [interpolation theorem](../pointed-interpolation/Pointed.md#7-how-many-letters-must-come-from-the-last-row) establishes this for last part at least two. The [pair-order theorem](../pair-orders/Orders.md) gives the remaining case under a degree or shape bound. We finish the case of last part one. The argument first restricts to a dependent set of slots. It then lifts the remaining terms through the adjoint map by an explicit polynomial on a frame.

It suffices to check highest vectors. The kernel is stable under diagonal scalings and under adding earlier coordinate rows to later ones in all old slots, since the transfer intertwines letter changes and these substitutions preserve independence of the last receiver coordinate. Any nonzero stable subspace contains a highest vector by taking a maximal weight.

At last part one a highest vector has the form
$$
 F=\det(v_1,\ldots,v_n) H(x_1,\ldots,x_n),
$$
where $x_i$ consists of the first $n-1$ coordinates of $v_i$. This follows from the matrix Cauchy decomposition and determinant twist. Here $H$ alternates and has degree $d=b-1$ in each slot. Write $w$ for the first $n-1$ coordinates of $u$ and $p_i$ for the cofactors of the last row in the square determinant. Then $\sum_i p_i x_i=0$. At most one derivative in $D$ can hit the determinant since two columns replaced by $u$ coincide. Consequently
$$
        \partial_{u,e} DF=A_n H,\qquad
        A_n H:=\sum_{i=1}^n p_i D_{w,\widehat i}H,                     \tag{1}
$$
where $\widehat i=[n]\setminus\{i\}$ and the transfers on the right use $x_i$.

We prove that (1) is injective on **all** alternating polynomials of degree $d\ge n-1$ per slot on $n$ vectors in $\mathbb C^{n-1}$.

## 2. Restriction to a dependent set of slots

Induct on $n$ at fixed $d$. For $n=2$ an alternating polynomial of equal degrees on two one-dimensional slots is zero. Assume $n\ge3$ and $A_n H=0$.

Constrain $x_1,\ldots,x_{n-1}$ to a fixed hyperplane $U$ in $\mathbb C^{n-1}$, keeping $x_n$ and $w$ free. In (1) the cofactor $p_n$ vanishes. The other cofactors are the corresponding cofactors $\bar p_i$ on $U$ times the same nonzero linear form in $x_n$, by expansion in coordinates adapted to $U$. Cancel this common factor. We obtain
$$
 E_{w,n}
   \left(\sum_{i<n}\bar p_i
    \left.D_{w,[n-1]\setminus\{i\}}H\right|_{x_1,\ldots,x_{n-1}\in U}\right)=0 .
$$
The expression in parentheses has degree $n-2$ in $w$ and $d\ge n-1$ in $x_n$. Hence this transfer is injective. Indeed the squared norm of $E_{w,n} f$ minus that of $E_{x_n,w} f$ is $(d-n+2)\|f\|^2$ in the factorial monomial metric.

Only now take $w\in U$. All remaining derivatives are tangent, yielding (1) on the restricted polynomial for $n-1$ points, with $x_n$ as a parameter. Induction gives its vanishing.

Varying $U$, we obtain vanishing whenever $p_n=0$. The same holds for each $p_i$. These distinct irreducible determinants are relatively prime in pairs, so
$$
             H=P K,\qquad P=\prod_i p_i,\qquad \deg_{x_i}K=d-n+1 .     \tag{2}
$$

## 3. Turning the remaining equation into an interpolation problem

For $G_i$ of degree $d$ at $i$ and $d+1$ elsewhere put
$$
 LG=\sum_i D_{w,\widehat i}G_i .
$$
We have
$$
                    L((p_i H)_i)=A_nH .                               \tag{3}
$$
Indeed two derivatives on a cofactor give identical columns and zero. If just one hits a cofactor, the terms at $i,j$ and $j,i$ cancel since $E_{w,j}p_i=-E_{w,i}p_j$ and the other derivatives of $H$ are identical.

In the factorial monomial metric the adjoint acts on a polynomial $C(x,w)$ of degree $d$ at every old slot and $n-1$ in $w$. Its $i$th entry is
$$
               (L^* C)_i=\left(\prod_{j\ne i} x_j\cdot\partial_w\right) C .
$$
It suffices to prove $(p_i P K)_i\in\operatorname{im}L^*$. By (1)–(3) this tuple is in $\ker L$, hence its squared norm will be zero.

We use the [frame calculation](../pointed-interpolation/Pointed.md#5-a-rectangular-obstruction-and-its-symmetry). On the dense set of frames with every $p_j\ne0$ put
$$
                   w=\sum_j t_j p_j x_j .
$$
The $t_j$ are determined up to simultaneous translation. Each $p_jp_l(t_j-t_l)$ is a polynomial in $x,w$. In fact set $t_l=0$ and use Cramer's rule in the frame omitting $l$. The result is a signed determinant on $w$ and the slots other than $j,l$.

In these coordinates
$$
   [\prod_{j\ne i}t_j]\, C\big(x,\sum_j t_j p_j x_j\big)
                        =\frac{P}{p_i}(L^* C)_i .                     \tag{4}
$$
The coefficient on the left is the coefficient of a squarefree monomial, so there is no factorial. For a prescribed single entry $p_i P K$ we want the coefficient $P^2 K$ in (4), with zero at the other squarefree monomials. We can construct $C$ separately for each $i$.

## 4. Clearing the denominators

First let $n$ be odd. Pair all the indices other than $i$. Use
$$
          C=P^2K \prod_{\{j,l\}\text{ paired}}
                         \frac{(t_j-t_l)^2}{-2} .                       \tag{5}
$$
This is polynomial by the determinant formula. The desired squarefree coefficient is $P^2K$, and the others vanish since $t_i$ is absent.

Now let $n$ be even. Under a slot permutation the cofactors permute with an extra sign. Thus $P$ is symmetric and $K$ is alternating. If $d=n-1$, then $K$ is a constant and must vanish. Otherwise for the fixed $i$ write $K$ as a sum of terms $\ell(x_i)R$ for linear forms $\ell$. Since $\sum p_jx_j=0$,
$$
           P^2\ell(x_i)R=-\sum_{k\ne i}
                        \frac{P^2 p_k}{p_i}\ell(x_k)R .                \tag{6}
$$
For each term on the right choose two further distinct indices $j,l$ outside $i,k$, possible since $n\ge4$. Multiply this term, including its sign, by
$$
     \frac{(t_k-t_j)^2(t_k-t_l)}{2}
           \prod_{\{r,s\}\text{ paired}}\frac{(t_r-t_s)^2}{-2} ,      \tag{7}
$$
where the pairs cover the indices outside $i,k,j,l$. The triple has coefficient one at $t_k t_j t_l$ after division by two. Each pair also contributes coefficient one. There is no $t_i$, so the required squarefree coefficients follow on summing (6).

The triple consumes three powers of $p_k$, two of $p_j$ and one of $p_l$, all available in $P^2p_k/p_i$. The pairs have two powers available at each endpoint. Thus again we have a polynomial.

Finally, at fixed $w$, rescaling any one old slot by a scalar multiplies every $p_j x_j$ by that scalar. Each difference of $t$'s therefore has degree $-1$ there. The degree of $P^2 K$ in each old slot is $d+n-1$, also the degree of every term in (6). The $n-1$ differences in (5) or (7) leave degree $d$ at every old slot and supply degree $n-1$ in $w$. Formula (4) gives precisely the desired entries of $L^*C$. All identities extend from the dense set by polynomiality.

This proves the assertion about (1) and the theorem. $\square$
