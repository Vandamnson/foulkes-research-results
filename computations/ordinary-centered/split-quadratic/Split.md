# A second alternating image

Companion to [the comparison](Proof.md). Let $a=2k+1$ with $k\ge5$, $b=a+1$, $V=\mathbb C^r$ with $r\le a-6$, and put $W=V^*$. Use numerical columns $z_i\in W$, $w_i=(Y_i,X_i)$ at the $b$ sites. Write $uv$ for the symmetric product in $Q=\operatorname{Sym}^2 W$. The target equations are
$$
                          \sum_i z_i\otimes w_i=0 .
$$

**Lemma.** There is an injective row-equivariant map from $\bigwedge^a Q^*$ to the alternating target of [Section 2](Proof.md#2-using-width-a) at $\delta=0$, vanishing when any $z_i=0$.

## 1. Formula and restriction

For $F\in\bigwedge^a Q^*$ alternate over all $b$ sites the expression
$$
  [w_1,w_2]\,
  \left(\prod_{h=1}^{k}[w_{2h+1},w_{2h+2}]^2\right)
                F(z_1 z_2,z_3^2,\ldots,z_b^2),                          \tag{1}
$$
where brackets are two by two determinants. Use the signed sum over all permutations. This has the required equal degrees at each site, type $\det^a$ on the two core letters, and positive degree in every $z_i$. It gives a class in the target. To prove injectivity it suffices to evaluate on a subset of the equations.

Separate the sites into consecutive groups of size $k+1$, taking the $w$ values to be the first basis vector on the first group and the second on the second. The groups of $z$ values now have sum zero separately. For a group $v=(v_1,\ldots,v_{k+1})$ put
$$
      H(v)=\sum_{i=1}^{k+1}(-1)^{i-1}v_i\otimes
              v_1^2\wedge\cdots\wedge\widehat{v_i^2}\wedge\cdots
                       \wedge v_{k+1}^2\ \in W\otimes\bigwedge^k Q .
$$
For two groups $v,u$, expression (1) after alternation evaluates to a fixed nonzero constant times the pairing of $F$ with the image of $H(v)\otimes H(u)$ under
$$
            (x\otimes P)\otimes(y\otimes R)
                        \longmapsto (xy)\wedge P\wedge R .               \tag{2}
$$
Indeed every determinant must join opposite groups. Order the first pair with the first group first. Reversing it changes both signs. Once its two sites are chosen, permuting the remaining sites changes the sign of $F$ and the permutation sign equally. Every remaining squared bracket equals one for the allowed matchings. Moving the two initial sites to the front gives the two deletion signs up to a fixed sign. The multiplicity of each such choice, including the reversal, is $2^{k+1}(k!)^2$.

## 2. Dependent squares

Let $\mathcal H$ be the span of $H(v)$ on zero-sum groups. For arbitrary vectors it contains
$$
          x\otimes (yz)\wedge y^2\wedge z^2\wedge
                             u_1^2\wedge\cdots\wedge u_{k-3}^2.         \tag{3}
$$
To see this, take the first $k$ arguments to be independent scalar multiples of $x,y,z,u_1,\ldots,u_{k-3}$, and the last their negative sum. Extract multidegree $(1,3,3,2,\ldots,2)$ in the scalars. Only the deletion of $x$ contributes and the cross term in the last square gives (3) up to sign and factor two. Polynomial coefficients lie in the span of values over $\mathbb C$.

It follows that $\mathcal H$ contains $W$ tensored with every wedge of $k$ squares whose underlying vectors are dependent. Write one vector as a combination of the others and expand its square. Diagonal terms repeat a square and all remaining terms have form (3). By linearity it also contains $W$ tensored with any wedge of $k$ quadratic factors of which some $j$ belong to $\operatorname{Sym}^2 W_0$ with $\dim W_0<j$. Indeed the squares span each such symmetric power.

## 3. Which wedges suffice

We give details of the exterior character used here. In a basis $e_1,\ldots,e_r$ of $W$, draw a loop or edge $ij$ for $e_i e_j$ with $i\le j$. For a strictly decreasing list $h_1>\cdots>h_s>0$ of sum $a$ and $h_1\le r$, take the wedge on
$$
                         i\le j\le i+h_i-1,\qquad 1\le i\le s.           \tag{4}
$$
It is highest because lowering a letter index in any factor repeats a factor. Its weight $\rho$ has diagonal length $s$, with Frobenius arms $h_i$ and legs $h_i-1$. Indeed for $i\le s$ the weight at $i$ is $i+h_i$, and at $j>s$ it is the number of intervals reaching $j$. The interval ends are weakly decreasing, giving $\rho'_i=i+h_i-1$ for $i\le s$.

These vectors generate $\bigwedge^a Q$ under the general linear group. Here is a character verification. For all degrees together multiply the character by the Vandermonde $\Delta(x)=\prod_{i<j}(x_i-x_j)$ to get
$$
 \Delta(x)\prod_{i\le j}(1+x_ix_j)=
           \prod_i x_i^{r-1}(1+x_i^2)\ \Delta(x_i-x_i^{-1}).
$$
In the determinant on the right the column of degree $t$ in $x-x^{-1}$ can be replaced by a monic polynomial of degree $t$ in that variable. Choose it so after multiplying by $x^{r-1}(1+x^2)$ the column equals
$$
                       x^{r+1+t}+(-1)^t x^{r-1-t}.
$$
Indeed $(x^{t+1}+(-1)^t x^{-t-1})/(x+x^{-1})$ starts at $1,x-x^{-1}$ and satisfies the recurrence with next term equal to $(x-x^{-1})$ times the current term plus the preceding term. Expanding the determinant selects exponents $r\pm h$ for $1\le h\le r$ with one sign chosen for each $h$. With columns in decreasing $h$ order, each minus choice causes $h-1$ inversions, canceling its coefficient sign. Relative to $r-1,\ldots,0$, the plus choices insert $r+h$ and delete $r-h$. The resulting partition has exactly the arms and legs above, by the shifted exponent description of a partition. Dividing by $\Delta$ gives each such Schur character once, in total letter degree $2\sum_i h_i$. This proves the assertion.

## 4. Two disjoint groups

The span of (2) on $\mathcal H\otimes\mathcal H$ is invariant, so it suffices to obtain (4). We have $\sum_{i\ge2}h_i\ge6$. There are two disjoint sets of edges, each with more edges than vertices.

* If $s\ge4$, take the two sets $\{11,12,22\}$ and $\{33,34,44\}$.
* If $s=3$, then $h_2\ge4$ by strictness and the sum bound. Take $\{11,12,22\}$ and $\{33,13,23,14,24\}$.
* If $s=2$, then $h_2\ge6$, whence $2k+1\ge13$. Take $\{11,12,22\}$ and the six edges from $\{1,2\}$ to $\{3,4,5\}$.

The two sets fit in $k$ positions each. Complete them arbitrarily to groups of size $k$ with one edge left for $xy$. Each group contains the required dependent subset. Section 2 and (2) now give (4). Thus the span equals the full exterior power. The evaluation in Section 1 proves injectivity. $\square$
