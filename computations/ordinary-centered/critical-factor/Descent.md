# Full-height descent for a single marked extraction

Work over $\mathbb C$ on $m\ge2$ labelled donor vectors $X_j$, as polynomials separately homogeneous of degree $b\ge m-1$. Write $E_{w,j}=w\cdot\partial_{X_j}$ and
$$
          B_r=\prod_j E_{w,j}^{r_j},\qquad
          r_z=b-m+2,\qquad r_j=1\ (j\ne z).
$$
The total number of transfers is $b+1$. At $b=m-1$ no index is distinguished.

**Theorem.** At every such $m,b$, on all letter labels of length exactly $m$, the kernel of $B_r$ is precisely the rectangular component $(b^m)$. This holds for labelled donors without a permutation hypothesis.

At $b=m-1$ and on symmetric donors, the rectangular component occurs with multiplicity one if $b$ is even and zero otherwise, by its determinant character on the slots.

## 1. A determinant contraction lemma

Use a square $m$-by-$m$ matrix $X$ with donor columns $X_j$, and let $\Delta=\det X$. Write $V,U$ for the letter and slot spaces of the matrix generators. Introduce auxiliary variables $u_j$ transforming dually to the slot generators. For any polynomial $F(X,u)$ of $u$-degree $q\ge1$ put
$$
                       \nabla_w=\sum_j E_{w,j}\partial_{u_j}.
$$
It intertwines slot changes, with $w$ an independent letter vector. Then
$$
          \nabla_w^q(\Delta F)=0
                  \quad\Longrightarrow\quad
          \nabla_w^{q-1} F=0 .                                         \tag{1}
$$

In fact the kernel of $\nabla_w^q$ on degree-$q$ auxiliary polynomials consists precisely of the slot constituents of negative last entry. Assume $X$-degree $k$. For $k<q$ all slot types have negative total size. For $k\ge q$, Cauchy decomposes the domain and target as
$$
 \begin{aligned}
   &\bigoplus_{\lambda\vdash k}
         \mathbf S_\lambda V\otimes
             (\mathbf S_\lambda U\otimes\operatorname{Sym}^q U^*),\\
   &\bigoplus_{\mu\vdash k-q}
        (\mathbf S_\mu V\otimes\operatorname{Sym}^q V)
                \otimes\mathbf S_\mu U .
 \end{aligned}
$$
The common types are the pairs $\lambda,\mu$ with $\lambda/\mu$ a horizontal $q$-strip. Each occurs once by Pieri and duality. These are exactly all the polynomial slot types in the domain.

The contraction is nonzero on each common type. Indeed, on moving the auxiliary factor across the map by duality, the adjoint becomes, up to a nonzero scalar, the multiplication
$$
    \operatorname{Sym}^{k-q}(V\otimes U)\otimes
      (\operatorname{Sym}^q V\otimes\operatorname{Sym}^q U)
                          \longrightarrow \operatorname{Sym}^k(V\otimes U).
$$
This follows by testing on powers and taking the Fischer adjoint of directional differentiation. To see nonvanishing on each Pieri pair, realize the Cauchy summands as spaces of matrix coefficients of $\mathbf S_\mu X$ and $\operatorname{Sym}^q X$. Their products span all matrix coefficients of the tensor product, hence those of each $\mathbf S_\lambda X$ in its Pieri decomposition. These are polynomial identities, since invertible matrices are dense. This proves the kernel description.

If $\Delta F$ belongs to this kernel, all slot constituents of $F$ have last entry at most $-2$, since multiplication by $\Delta$ twists them by the determinant. But $\nabla_w^{q-1}$ has target consisting of polynomial slot types tensored with $U^*$. Their last entries are at least $-1$. This proves (1).

## 2. Deleting donors

Take a highest letter polynomial $f$ in the kernel of type $\lambda$ of length $m$. It uses only the first $m$ coordinates, and is divisible by $\Delta$ by the full-height condition, for example by the matrix Cauchy decomposition and determinant twist. Write $f=\Delta h$. Taking
$$
                    F=u^r h,\qquad q=b+1
$$
in (1) yields
$$
                 B_{r-e_i}h=0 \quad\text{for every }i.                 \tag{2}
$$
Indeed the hypothesis in (1) is the original equation times $(b+1)!$, and the coefficient of $u_i$ in its conclusion is $b!\,r_i B_{r-e_i}h$.

Choose any pair of distinct indices $i,j$ with $r_i=r_j=1$. In
$$
                     H=B_{r-e_i-e_j}h
$$
the three slots $w,X_i,X_j$ have equal degree $b-1$. By (2), both transfers into $w$ from $i,j$ kill $H$. The opposite transfers kill it too by the two-slot norm identity. Commuting implies $E_{i,j}H=0$. Now $E_{i,j}$ commutes with all the displayed transfers because neither $i$ nor $j$ is among their donors. Cancel these transfers. Process a repeated donor first if present. Its entire power is injective by the two-slot strings since the exponent is at most $b-1$, the initial degree difference. Then every remaining transfer is single from a donor of degree $b-1$ to a strictly smaller receiver. Thus
$$
                           E_{i,j}h=0.                                \tag{3}
$$
As $E_{i,j}\Delta=0$, (3) also holds on $f$.

At $b=m-1$ every pair is available, so all off-diagonal slot transfers kill $f$. This forces the determinant character of power $b$, proving the theorem in that case.

At $b\ge m$, every pair of unmarked donors is available. Therefore these $m-1$ donors support only the slot type $(b^{m-1})$. This also holds trivially when $m=2$. By matrix Cauchy, or by slot branching directly, adding the marked slot of degree $b$ gives only labels $\lambda$ with $\lambda_2\le b$, since the skew shape added to $(b^{m-1})$ must be a horizontal $b$-strip. The [narrow second-row theorem](../labelled-factors/Marked.md) then leaves only the rectangle. Conversely all rectangular polynomials are killed since there is no weight $b+1$ on a single slot in their letter-isotypic summand.

The pair argument also proves the following prolongation rigidity without symmetry. If every choice of $D+1$ among at least $D+2$ labelled donors of degree $D$ is killed by one common transfer from each chosen donor, then every pair of slot raises vanishes. To see this choose $D$ donors disjoint from the pair, transfer from them into $w$, and run the equal-degree and cancellation argument above.
