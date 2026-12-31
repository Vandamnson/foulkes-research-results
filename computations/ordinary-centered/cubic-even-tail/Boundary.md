# The boundary where the first row equals the cubic outer degree

Addendum to [Cubic plethysm with an even tail](Proof.md), 31 December 2026. Research draft developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending.

**Theorem.** Let $m\ge1$ and $\lambda=(m,2\tau)\vdash3m$, with $\tau\vdash m$. Then
$$
                       [s_\lambda]h_m[h_3]>0
$$
except for the following two families, both of multiplicity zero.
$$
       (m,2^m) \quad (m\ge2), \qquad
       (m,4,2^{m-2})\quad (m\ge4).
$$
Together with the main note this gives the support for all partitions of $3m$ with first part at least $m$ and even remaining parts.

## 1. Setup

Use the notation of the [main proof](Proof.md). Write the column heights of $\tau$ as
$$
                  C=(h_1,\ldots,h_n,1^q),\qquad
                  h_1\ge\cdots\ge h_n\ge2,\qquad
                  b=\sum_{i=1}^n(h_i-2).
$$
The label is $\Lambda_0(C)$. Its first part is at least the second precisely when $q\le b$. In particular $n\ge1$. Our desired positivity assertion is $P_0(C)$.

For $n=1$ and $2\le q\le h_1-2$ the construction in Section 3 of the main proof applies. The two exceptions correspond to $n=1$ with $q=0,1$. We treat their vanishing in Section 5. For the rest of the construction assume $n\ge2$.

## 2. A polynomial with all residual orders on one variable

Let $h\ge k\ge2$, $d=h+1$. Take formula (5) of the main proof,
$$
 \Omega_{w z x y_1\cdots y_{k-2}}^2
       \left(R_d(w,z,x)\prod_{i=1}^{k-2}F_{k+1}(y_i)\right),
$$
and after differentiation identify $x$ and the $y_i$ with a single variable $X\in V_{k+1}$. The $w,z$ orders have been exhausted. This gives a polynomial $P(X)$ of order $p=h+k-4$ and coefficient degree $h+k$. Its transformation under an upper triangular $g$ is
$$
              g P(X)=\Delta_{h+1}^2\Delta_{k+1}^2 P(gX),
$$
where the left side acts on the coefficients.

Under the radial specialization $F_d(s,u)=s^3+3s\sum_i u_i^2$ we claim the **whole polynomial** has the value
$$
   P(X)= A X_0^p,\qquad
   A=6^{k-2}(k-2)!\binom{k}{2}8(h+1)(h+2).                         \tag{B1}
$$
As in Section 4 of the main proof, axis 0 denotes the first axis. In formula (6) there, every term of degree $j$ in the transverse variables $u$ of $x$ contains at least $j$ factors from $w_0,z_0$ counted with repetition. Thus a nonzero summand of the two determinant expansions must use at least $j$ axis-0 derivatives on $w,z$. At least $2-j$ of the two derivatives on $x$ must also use axis 0. There are just two axis-0 derivatives available. Consequently all $u$ powers are differentiated away, and both derivatives on each $y_i$ use transverse coordinates. The transverse Hessian of $F_{k+1}(y_i)$ is $6(y_i)_0 I$. After identification only the monomial $X_0^p$ can remain, and evaluating at the first basis vector gives exactly (8) of the main proof. This proves (B1).

## 3. Adding further heights

Assume $b\ge2$. The two largest heights have $h_1+h_2-4\ge2$, so (B1) starts the construction with $p\ge2$. Suppose the current polynomial $P$ has residual order $p\ge2$ and value $A X_0^p$ with $A\ne0$ at the same radial specialization. For the next height $\ell\ge2$, restrict $X$ to $V_{\ell+1}$ and use
$$
        \Omega_{X t_1\cdots t_\ell}^2
         \left(P(X)\prod_{i=1}^{\ell} F_{\ell+1}(t_i)\right),
                   \qquad t_i\in V_{\ell+1}.
$$
After differentiation again identify all residual variables. This restriction is permitted because heights decrease weakly and every initial space is preserved by $g$. The coefficient degree increases by $\ell$, the determinant factor acquires $\Delta_{\ell+1}^2$, and the new order is $p+\ell-2$.

At the radial specialization both derivatives on $X$ must be on axis 0. The other columns of the two determinant expansions therefore pair identical transverse indices, since the transverse Hessian is scalar. The $\ell!$ surviving assignments have positive product sign. The new value is
$$
                   A\,6^\ell\ell!\,p(p-1)X_0^{p+\ell-2}.
$$
Thus the induction applies to every remaining height at least two, including repetitions. At its end the order is $b$, the degree in the coefficients is $\sum_i h_i$, and the determinant factor is $\prod_i\Delta_{h_i+1}^2$.

It remains to add $q\le b$ ones. Restrict to binary variables, writing them as $(s,t)$. At our specialization,
$$
          F=s^3+3st^2,\qquad B=s^2-t^2,\qquad J=-6s^2t-2t^3.
$$
For $q$ even let $G=B^{q/2}$, including $G=1$ at $q=0$. For odd $q\ge3$ let $G=J B^{(q-3)/2}$. Then $G$ has coefficient degree $q$, order $q$, determinant factor $\Delta_2^q$ and nonzero coefficient of $t^q$. Apply
$$
                        \Omega_{XY}^q\big(P(X)G(Y)\big)
$$
and evaluate at the first basis vector. Only derivatives along axis 0 of $X$ can survive. The value is the product of the current nonzero constant, $b!q!/(b-q)!$ and that nonzero coefficient of $t^q$.

When $q=1$ use $\Omega_{XY}^2(P(X)F(Y))$ and evaluate. Its value is the current constant times $6b(b-1)$, again nonzero. In all cases the degree in the coefficients is $m$ and the final character is
$$
                 \Delta_1^{b-q}\Delta_2^{2q}\prod_i\Delta_{h_i+1}^2.
$$
The first part is $b-q+2q+2n=m$, and the remaining parts give $2\tau$. This proves $P_0(C)$ when $n\ge2$ and $b\ge2$.

## 4. The short residual orders

When $b=0$ all heights equal two and $q=0$. Group them into pairs, using one triple if their number is odd. When $b=1$ the list of heights at least two has the form $(3,2^{n-1})$ and $q\in\{0,1\}$. Take the group $(3,2,1^q)$ for even $n$ and $(3,2,2,1^q)$ for odd $n$. All remaining heights form pairs $(2,2)$. Products suffice by (1) of the main proof.

The pairs with no ones follow from (B1). For completeness the four other small labels in this argument have the following direct weight counts. Here $(m,\ldots)$ is the whole partition $\lambda$, and $E,O$ are the sums for even and odd permutations, respectively.

| Column heights | $\lambda$ | $E$ | $O$ | $E-O$ |
|---|---|---:|---:|---:|
| $2,2,2$ | $(6,6,6)$ | 265 | 264 | 1 |
| $3,2,1$ | $(6,6,4,2)$ | 1759 | 1758 | 1 |
| $3,2,2$ | $(7,6,6,2)$ | 4617 | 4616 | 1 |
| $3,2,2,1$ | $(8,8,6,2)$ | 8273 | 8271 | 2 |

Here is a finite recurrence giving the table. Enumerate the weakly increasing triples in $1,\ldots,r$, $r=\ell(\lambda)$, in lexicographic order. Let $\alpha_j$ be the sum of the three corresponding unit vectors for triple $j$. Set $W_0(0)=1$, other initial values zero, and compute
$$
              W_j(\beta)=\sum_{i=0}^8 W_{j-1}(\beta-i\alpha_j)
$$
for nonnegative indices of size at most 24, interpreting negative indices as zero. The final $W$ gives weight multiplicities in degrees at most eight by the product of the geometric series. For each permutation $\pi$ of $1,\ldots,r$ add $W((\lambda_i+\pi(i)-i)_i)$ to $E$ or $O$ according to its sign. By the Weyl alternant $E-O$ is the required multiplicity. The [reproduction script](boundary.py) implements the recurrence and checks the differences a second way.

## 5. Vanishing

At $n=1,q=0$ the label has $m+1$ rows, impossible by Pieri for $m$ factors of row length three. At $n=1,q=1$ the label has $m$ rows. Removing a full column gives
$$
                     \mu=(m-1,3,1^{m-2}).
$$
The original multiplicity equals that of $\mu$ in $\bigwedge^m\operatorname{Sym}^2 V$. Indeed by matrix Cauchy it is the trivial site permutation multiplicity in weight $(3^m)$ of $\mathbf S_\lambda\mathbb C^m$. The determinant twist from $\mu$ to $\lambda$ identifies this with the sign multiplicity at weight $(2^m)$ of $\mathbf S_\mu\mathbb C^m$. Applying Cauchy again gives the asserted exterior power.

We give the needed exterior obstruction directly. Set $\Delta=\det(x_i^{m-j})_{1\le i,j\le m}$. The identity
$$
 \det\left(x_i^{m-j}+(-1)^{j-1}x_i^{m+j}\right)_{1\le i,j\le m}
                =\Delta\prod_{i\le j}(1+x_ix_j)                         \tag{B2}
$$
follows by divisibility. In fact the row polynomials $M_j(x)=x^{m-j}+(-1)^{j-1}x^{m+j}$ vanish at $x^2=-1$ and satisfy
$$
           M_j(-1/x)=(-1)^{m-1}x^{-2m}M_j(x).
$$
This gives every factor $1+x_i x_j$ as well as the usual Vandermonde factors from alternation. They are pairwise coprime, counting $1+x_i^2$ as the two distinct linear factors over $\mathbb C$. The degree bound $\sum_{j=1}^m(m+j)$ equals the degree of the right side, and the lowest homogeneous part on both sides is $\Delta$.

The product on the right of (B2) after removing $\Delta$ is the character of the full exterior algebra on the symmetric square. For $\mu$ the required total degree is $2m$, so one is extracting exterior degree $m$. The desired exponents of the alternant are $\mu_i+m-i$, all positive. The last determinant column on the left offers only exponents 0 and $2m$. A nonzero coefficient would require exponent $2m$, whereas the largest required exponent is $2m-2$. This proves the second vanishing and completes the proof. $\square$

## 6. Checks

Run the following with Python 3.10 or later and assertions enabled. The script uses only the standard library.

```sh
python3 -B boundary.py
```

[The script](boundary.py) computes the four direct weight counts of Section 4. It also performs the following additional checks, with [recorded output](boundary.txt).

* Expand the bordered determinant by its rows and evaluate the two determinant operators by separate permutations. Compare the resulting polynomials at the radial assignment with (B1) for $2\le h\le7$, $2\le k\le\min(h,5)$. All coefficients of the residual variable are compared. For $p\ge2$ append lists of up to two further heights between 2 and $k$ and test all allowed binary contractions.
* Expand both sides of (B2) as polynomials for ranks one through five.
* Verify the boundary multiplicities through $m=15$ by a power-sum recurrence. In Newton's identity for the cubic alphabet use
$$
              6p_j[h_3]=p_j^3+3p_jp_{2j}+2p_{3j}.
$$
  On the Weyl alternant a power sum $p_r$ is handled by subtracting $r$ from each possible single exponent, discarding negatives and repetitions, and sorting the remaining exponents with sign. Removing the staircase gives the new label. Shortening its trailing zeros is valid by stability. This computes all 488 labels in the range, including the four labels of Section 4. Exactly the predicted 26 vanish.
