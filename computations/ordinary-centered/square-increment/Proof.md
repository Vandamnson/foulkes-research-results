# A square multiplicity and arbitrary deficit tails

Research draft of 26 December 2026, developed with OpenAI Codex. The proofs and the earlier project inputs await independent mathematical review and formal verification. Work over $\mathbb C$ for the ordinary characteristic-zero conjecture.

## 1. A linear allowance below the rectangle

Let $a\ge2$, $b=a+1$, $\lambda\vdash ab$, with zeros appended through row $a$ if necessary. Put
$$
          S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],
          \qquad g=\sum_{i<a}(b-\lambda_i)_+ .
$$
The last row is excluded from $g$.

**Theorem 1.** For either parity,
$$
                      \boxed{\quad b\ge21g+4\quad\Longrightarrow\quad S\le T.\quad}
$$
There is no bound on individual long rows or on the number of short rows besides their total cost. In particular the last row can be empty and the penultimate row can be shorter than $a$ by an amount linear in $a$. This provides a different range from the [hook argument](../hook-projection/Proof.md), which handles $\lambda_{a-1}\ge a$ at all widths.

For example, at $b=42m+4$ take $a=b-1$ and the shape
$$
              (2b+2m,b^{a-3},b-2m,0)
$$
with $m\ge1$. Its entire extra deficit sits in one row. One can instead distribute that same $2m$ among any number of the intermediate rows. The [earlier repeated-parts estimate](../repeated-parts/Window.md#1-a-linear-increment-at-fixed-gap) at gap one used $b\ge749+264K$ for total moved mass at most $b+K$. In the notation here the total moved mass for a shape of at most $a$ rows is $b+g-\lambda_a$. Thus $b\ge21K+25$ suffices for that same mass condition. Indeed $\lambda_a\ge2$ in length $a$ is already treated, and otherwise $g\le K+1$.

The main calculation at even $b$ identifies a kernel, computes its character and shows how to cover it with the multiplicity gained by inserting one row of length $b$. This yields a positive lower bound on $T-S$ for many shapes. The proof is uniform in the deficit partition and does not require an enumeration of small cases. The unrestricted conjecture remains open in this work.

## 2. The intermediate square

By Pieri assume $\ell(\lambda)\le a$. By [four slots](../four-slot-transfer/Four.md#1-statements) take $\delta=\lambda_a\le1$. At $g=0$ use [one deficit](../one-deficit/Comparison.md#1-moving-boxes-out-of-the-last-row). At odd $b$ apply [the alternating comparison](../binary-rows/Comparison.md#1-the-ordinary-comparison), Corollary 2, with $K=g-\delta$ when $g\ge1$. The required width follows from $21g+4\ge8g+10$ and the sharper $8K+10$ at $\delta=0$.

Take $b\ge21g+4$ even, $g\ge1$. Let $\alpha$ list the positive excesses above $b$ and $\gamma$ the positive deficits from $b$ in the first $a-1$ rows, sorted decreasingly. Thus
$$
    r=\ell(\alpha),\quad p=\ell(\gamma),\quad s=\gamma_1,\qquad
    \beta=(b-\delta,\gamma),\quad
    |\alpha|=|\beta|=b+j,\quad j=g-\delta,\quad |\gamma|=g .
$$
Write $\lambda^+$ for $\lambda$ with a part $b$ inserted, and define
$$
                      C=[s_{\lambda^+}]h_b[h_b].
$$
The [mixed quotient](../hook-projection/Proof.md#3-adding-a-site-before-projection) applies with $p$ rows $Z$ of type $\gamma$. Explicitly the excess array $X$ has $r$ rows, required highest type $\alpha$ and column variables in the letter space $V=\mathbb C^r$. The positive rows form the array $B$. Impose $BX^{\mathsf T}=0$ by quotient. Take simultaneous site invariants in all three cases.

| Multiplicity | Sites | Positive rows | Highest type | Degree of $B_i$ minus degree of $X_i$ |
|:---|---:|:---|:---|---:|
| $S$ | $b-1$ | $Y,Z$ | $\beta$ | 0 |
| $C$ | $b$ | $Y,Z$ | $\beta$ | 0 |
| $T$ | $b$ | $A,Y,Z$ | $(b,\beta)$ | 1 |

The numbers of rows fit since $r+p\le b-2$. Multiplication by a constant site in the [harmonic realization](../harmonic-products/Algebra.md#2-a-product-inequality) gives $S\le C$. If $C>0$ then
$$
                 r\le\lfloor(b+j)/2\rfloor,\qquad
                 N=b-r\ge N_0=b/2-\lfloor g/2\rfloor .
$$
Indeed [source restriction](../repeated-parts/Window.md#2-the-range-requiring-a-proof) removes all occupied sites of degree one in the upper bound on $C$. Pieri requires at least $r$ occupied sites.

Map the square space to the target by multiplying by $\prod_i A_i$ and projecting to the indicated highest type. The map respects the quotient, site degrees and site permutation symmetry. With $X$ general, the positive arguments range over $L=\ker X$. Write $U=L^*$ and $\ell_i$ for the coordinate forms there. They are general up to change of basis since every quotient of the coordinate space arises in this way. On this fiber the map is
$$
  P_{D,m}:\mathbb S_{(m,\gamma)}U\longrightarrow\mathbb S_{(b,m,\gamma)}U,
       \qquad f(Y,Z)\longmapsto
        \operatorname{pr}_{(b,m,\gamma)}\bigl(D(A)f(Y,Z)\bigr),
       \qquad D=\prod_i\ell_i,\quad m=b-\delta .                       \tag{1}
$$
General fibers determine the quotient classes by the [reduced incidence model](../one-deficit/Comparison.md#2-the-two-multiplicities-on-matrices) and density, as one can perturb $X$ to full rank keeping the positive rows fixed.

## 3. Two calculations of characters

The [projection theorem](Projection.md) gives injectivity in (1) when $\delta=1$. Thus $T\ge C$ in that case. For $\delta=0$ it gives a direct sum with one summand per site. In the summand at $i$ the input on a general fiber has the form
$$
      \ell_i(Y)^b \,\eta_i\left(Z-\frac{Z_{\cdot i}}{\ell_i(Y)}Y\right),         \tag{2}
$$
where $\eta_i$ has highest type $\gamma$ on $p$ arguments in $L\cap\{Y_i=0\}$. A column times a row in (2) denotes an outer product. These are polynomials because each of the $s$ column determinants of the diagram uses the correction at most once.

For alphabets $V,W$ set
$$
   L_{\alpha,\gamma}=[s_\alpha(V)s_\gamma(W)]\,
                   h_b(V)\,\operatorname{Sym}\left[
                              \sum_{l\ge2} h_l(V)h_l(W)\right],
                 \qquad\operatorname{Sym}[F]=\sum_{n\ge0}h_n[F].
$$

**Two claims.** At $\delta=0$ and $C>0$ the map from the square has kernel of dimension $L_{\alpha,\gamma}$. In all cases
$$
                      C-S\ge\mathbf 1_{\delta=0} L_{\alpha,\gamma}.       \tag{3}
$$

The [kernel calculation](Kernel.md) proves the first claim, including extension across exceptional matrices. The [increment calculation](Increment.md) proves (3) by giving a positive formula for $C-S$ in which the entire kernel character at $\delta=0$ occurs as a subrepresentation. We conclude for $C>0$ that
$$
                    T\ \ge\ C-\mathbf 1_{\delta=0}L_{\alpha,\gamma}
                       \ \ge\ S .
$$
The case $C=0$ follows from $S\le C$. This proves Theorem 1. $\square$

**Strictness.** For every partition $\gamma$ of $g\ge2$ and every even $b\ge21g+4$, take $\delta=0$ and $\alpha=(b,\gamma)$. The [increment calculation](Increment.md#3-the-kernel-inside-the-increment) gives $C-S\ge L_{\alpha,\gamma}+1$, so $T>S$. These are diagrams with matched excess and deficit lists. The statement does not require a rank assertion for the canonical Foulkes–Howe map.
