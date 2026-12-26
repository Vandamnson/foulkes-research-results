# An effective comparison with growing offsets at even consecutive powers

Research draft of 26 December 2026, developed with OpenAI Codex. Independent review and formal verification of this proof and its project inputs are pending. Work in characteristic zero.

## 1. Statement

Let $b=a+1$ be even and $\lambda\vdash ab$ have at most $a$ parts, padded by zeros. Set
$$
                S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],
          \qquad \delta=\lambda_a,\qquad g=\#\{i<a:\lambda_i\ge b\}.
$$
Choose **any** integers $m\ge2$, $K\ge1$. Put
$$
 \begin{aligned}
      p&=b-m,\quad E=\sum_{i<a}(p-\lambda_i)_+,\qquad
                  H=\sum_{i<a}(\lambda_i-b-K)_+,\\
      C&=\binom{m+K}{m+1} .
 \end{aligned}
$$

**Theorem.** The ordinary multiplicity spaces in the signed model admit a linear injection from source to target, and hence $S\le T$, whenever
$$
         \boxed{\begin{aligned}
                2g+m+2E+C+H&<a-1+\delta ,\\
                         C+H+K(2E+5)&<p-\delta .
         \end{aligned}}                                                     \tag{1}
$$
The test is finite and allows the two offsets and the number of row letters to vary. There is no need to restrict $\delta$ to $\{0,1,2\}$, although the [earlier comparison](../disjoint-transfer/Surplus.md) already handles $\delta\ge3$. The unrestricted conjecture remains open here.

**Consequences.** For example, suppose $\limsup 2g/a<1$, $\delta=o(a)$ and
$$
              m+\binom{m+K}{m+1}+H+K(E+1)=o(a) .
$$
Then the comparison holds eventually. With $m=2$, $E=0$ and $\delta\le2$ this includes $K=o(a^{1/3})$, $H=o(a)$. Section 3 gives a family at order $a^{1/3}$ itself. The [fixed-interval theorem](../fixed-intervals/Proof.md) has no restriction on $g$ but its constants may depend on the offsets.

## 2. Proof

We have $p-\delta>E$ by (1). Write $\alpha,\beta$ for the sorted positive excesses and deficits from $p$ through row $a-1$, and $\Gamma=\alpha'$. Then $\Gamma_m=g$ and $|\Gamma|=ma+p-\delta+E$. Take $q=\max(m+2,\ell(\Gamma))$, row space $U=\mathbb C^q$, old core $Z=\langle X,W_1,\ldots,W_{\ell(\beta)}\rangle$ and new core $\mathbb C Y\oplus Z$. Use the [signed model](../exterior-minors/Proof.md#2-shifting-the-site-sizes) with full row label $\Gamma$, core labels $\kappa=(p-\delta,\beta)$ and $(p,\kappa)$, and site counts $a,b$. Indeed $\delta<p$, so $1+\ell(\alpha)+\ell(\beta)\le a$. The site factors at size $i$ have exterior row degree $i$ and symmetric core degrees $i-m,i-m+1$ respectively, with parity $i-m$.

Choose a nonzero component of a source highest vector by full site sizes. Write $l,h,t$ for the numbers of old factors with $d=i-m$ equal to zero, one and at least two, respectively. Put $A=\sum d=p-\delta+E$, so $l+h+t=a$ and $h+2t\le A$.

Among the $h$ sites, those using just $X$ and the first $m+K$ row letters have at most $C$ choices and are exterior generators. The rest use a $W$ or a later row letter. At a site with $d\ge2$, the excess $(d-K)_+$ is at most the number of later row letters on that site. These are disjoint uses of the total $H$ later row letters. Thus
$$
              h\le C+E+H,\qquad A\le C+E+Kt+H .
$$
In particular (1) gives
$$
 \begin{aligned}
           2l&\ge2a-h-A\ge a+m-1+\delta-2E-C-H>2g+2m,\\
            Kt&\ge p-\delta-C-H>K(2E+5).
 \end{aligned}                                                              \tag{2}
$$

Now use the [transfer and coefficient test](../fixed-intervals/Proof.md#3-what-a-kernel-forces). Explicitly, multiply each old site by the new letter $Y$, add $Y^{q-m+1}$ on a row volume, apply all $q$ odd $Y$ contractions and project onto the new core type. This maps to the target by the determinant and anticommutation calculation there. If the vector maps to zero, every size-$(m+2)$ minor of contraction by the alternating form of partial derivatives on the degree-$l$ low factor kills the full size component. Indeed $l\ge m+2$ and $t\ge2E+6$ by (2), since $g\ge1$ by the total area and $\delta<b$. After extracting $m+2$ sites of size $m-1$, the [separation lemma](../fixed-intervals/Separation.md) applies to the $p-3$ remaining old sites with exactly $t$ degrees at least two. This step uses no bound on $q$.

The low variables have constant core, so we can use **all** of $\operatorname{Sym}^l(\bigwedge^m U)$ as the low ambient factor, without setting aside any later letters. By the [dimension-independent bound](Minors.md) every used low type $\xi$ satisfies $\xi_m\ge l-m$. Since the other factors are polynomial for the full row group and the chosen component is highest of type $\Gamma$, containment gives
$$
                         g=\Gamma_m\ge\xi_m\ge l-m ,
$$
contrary to (2). This proves injectivity. $\square$

## 3. A positive family escaping every fixed upper offset

Take even $K\ge8$, $v=K^2$, $b=(K+2)v+2$, $a=b-1$, and
$$
                      \lambda=((b+K)^{3v},(b-2)^{(K-1)v},2).
$$
There are $a$ parts. The total equals $(b-2)^2+3v(K+2)+2=ab$. At $m=2$ we have $E=H=0$, $g=3v$, $\delta=2$, and $C=\binom{K+2}3\le K^3/4$ for $K\ge 10$ (at eight use $C=120$ directly). Consequently (1) holds. Indeed for $K\ge10$ it suffices to use $6K^2+2+K^3/4<(K+2)K^2+2$ and $K^3/4+5K<(K+2)K^2-2$. Every part is even so the [squared minor construction](../sliding-window/Proof.md#5-positive-source-at-the-lower-endpoint) gives $T\ge S>0$.

For every fixed upper offset $K_0$, even after omitting any fixed number of bottom rows,
$$
                 \frac1a\sum_{i\le a-r}(\lambda_i-b-K_0)_+
                    =\frac{3v(K-K_0)}{(K+2)v+1}\longrightarrow 3 .
$$
Thus this is a family with a positive limiting cost per row above every fixed upper edge.
