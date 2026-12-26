# A linear inserted factor at even consecutive powers

Research draft of 26 December 2026, developed with OpenAI Codex. The proof and earlier project inputs await independent mathematical review and formal verification. The [finite rank calculation](coefficients.py) is part of this argument. Work in characteristic zero.

## 1. Result

Let $b=a+1$ be even. For $\lambda\vdash ab$ with at most $a$ parts, pad through row $a$ and write
$$
                    S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$

**Theorem.** Choose any integers $m\ge0$ and $K\ge1$, and put
$$
 \begin{aligned}
       p&=b-m,\qquad \delta=\lambda_a,\qquad
              H=\sum_{i<a}(\lambda_i-b-K)_+,\\
       C&=\binom{m+K}{m+1},\qquad T_0=\max(5,m^2-\delta).
 \end{aligned}
$$
There is an injection from the ordinary source multiplicity space to the target in the signed model whenever
$$
        \boxed{\quad \lambda_{a-1}\ge p,\qquad
                 C+H+K(T_0-1)<p-\delta .\quad}                           \tag{1}
$$
Here $a\ge2$ is understood. In particular $S\le T$. Both offsets are allowed to vary. The [previous dimension-independent test](../uniform-minors/Proof.md) allowed deficits below $p$ but required a bound on the number of rows reaching $b$. There is no such bound in (1).

For $m=0$ and $K=1$ this gives the following simple criterion with **no upper bound on the row lengths**,
$$
          \lambda_{a-1}\ge b,\qquad
                       \#\{i<a:\lambda_i>b\}\ge6
                   \quad\Longrightarrow\quad S\le T .
$$
Indeed $\sum_{i<a}(\lambda_i-b)=b-\delta$ then, so $b-\delta-H$ is exactly the indicated count. The [one-deficit theorem](../one-deficit/Comparison.md#1-moving-boxes-out-of-the-last-row) already gives the inequality for $\lambda_{a-1}\ge b$ without this count or parity restriction. Here the conclusion in this subcase is about the particular linear map. The range of interest below the rectangle has $m\ge1$.

More generally with $\lambda_{a-1}\ge b-m$ the comparison holds eventually along any sequence with $\delta=o(a)$ and
$$
                  \binom{m+K}{m+1}+H+K(m^2+1)=o(a).
$$
This follows directly since the condition also implies $m=o(a)$. The unrestricted conjecture remains open here.

The key is to read two different coefficients of one map. The first limits the possible low types in a kernel. The second detects those types by a smallest-power calculation, after ordering the source components to restrict the other contributions. The second step uses the [binary test](Binary.md) in place of a dimension estimate.

## 2. Signed sites and the map

Let $\alpha$ be the list of positive excesses above $p$ among the first $a-1$ rows. By (1), $\delta<p$ and there are no deficits among these rows. Write
$$
         \Gamma=\alpha',\quad q=\max(m+2,\ell(\Gamma)),\quad
         U=\mathbb C^q,\quad F=\langle Y,X\rangle,\qquad
         |\Gamma|=ma+p-\delta .
$$
Use the [signed model](../sliding-window/Proof.md#3-the-model-and-the-tight-inequalities) on $a,b$ sites, with respective generators of size $i$ given by
$$
            X^{i-m}\otimes\bigwedge^i U,\qquad
            \operatorname{Sym}^{i-m+1}F\otimes\bigwedge^i U.
$$
Negative degrees are omitted. Use the free supercommutative algebra with parity $i-m$ since $b$ is even and $p=b-m$. The length tests hold since $\ell(\alpha)\le a-1$, with one deficit row on the source and two on the target. Impose row highest label $\Gamma$, core labels $p-\delta$ and $(p,p-\delta)$ and all equations from the odd derivations $B_j^Z=\partial_Z\otimes\iota_j$ for each available core letter $Z$ and row position $j$. The resulting dimensions are $S,T$. This is the same [combined alphabet model](../exterior-minors/Proof.md#2-shifting-the-site-sizes) with no additional deficit letters, also valid at $m=0,1$ by the same parity rule.

With a row volume $\Omega$ use the map
$$
        f\longmapsto\Pi_{(p,p-\delta)}
                 B_1^Y\cdots B_q^Y\big((Y^{q-m+1}\otimes\Omega)\Phi(f)\big) ,     \tag{2}
$$
where $\Phi$ inserts $Y$ once at each old site and $\Pi$ projects onto the indicated core type. The $X$ equations pass through the insertions and kill the added site. Anticommutation gives all the $Y$ equations, and the joint kernel is invariant under the core group. The volume cancels the inverse determinant on the contractions. The $Y$ degree is $a+q-m+1-q=p$ so the projected weight is highest. All of this uses the [earlier map calculation](../exterior-minors/Proof.md#2-shifting-the-site-sizes).

If $s$ old sites are hit, each is hit just once. The new site ends at size $s$ with pure $Y^{s-m+1}$, so $s\ge m-1$. An old site of size $i=m+d$ has output degree $d+1$ when untouched and $d$ when hit. An output with a specified list of sizes may be extracted before core projection. Use ordinary tensor powers within each output size by averaging, with signs for exterior generators.

## 3. Counting and the cubic coefficient

For an input component by sizes, write $l,e,t$ for the counts with old core degree $d$ zero, one and at least two respectively. We have
$$
             l+e+t=a,\quad \sum d=p-\delta,\qquad
             l=m-1+\delta+\sum_{d\ge2}(d-1) ,
$$
where the last sum counts positions. Old sites with $d=1$ are exterior. At most $C$ of them can use just the first $m+K$ row letters. Every other one costs at least one later letter. For the sites with $d\ge2$, the extra degree beyond $K$ also costs at least that many later letters. There are $H$ later letters by weight. Hence
$$
                  p-\delta\le C+H+Kt,\qquad
                  t\ge T_0,\qquad l\ge m^2+m-1 .                           \tag{3}
$$

Suppose $f\ne0$ maps to zero in (2). For $m\ge2$ extract the part with $m+2$ sites of size $m-1$. By the [cubic coefficient argument](../fixed-intervals/Proof.md#3-what-a-kernel-forces), every component of $f$ by sizes is killed by all size-$(m+2)$ contraction minors on the degree-$l$ low factor $\operatorname{Sym}^l(\bigwedge^m U)$. Here $l\ge m+2$. To recall the argument, at $s=m+2$ only old low factors are hit, and alternation gives the differential minors with the added cubic kept separate. Terms with $s>m+2$ have a higher pure power and $s-m-2$ additional old losses. The separation test detects each distinguished coefficient after projection.

For precision, the [arbitrary-degree separation proof](../fixed-intervals/Separation.md) with no later core letters works with $t\ge5$ here. After reducing old degrees to at most two and pairing off quadratics it needs $t$ ordinary cubics, $e\bmod2$ quadratics and $t-3+\delta$ linear positions. The general binary proof covers $t\ge6$ or $t=5$ with even $e$. The [small Gram calculation](../five-transfer/Binary.md#3-the-short-range) gives two positive eigenvalues at $t=5$, one quadratic and $\delta=0$. Tensor with $Y$ on the extra $\delta$ linear positions for larger $\delta$. This uses the same pairing on the placements of the residual cube. For $m=0,1$ no conclusion from the cubic coefficient is needed.

## 4. Choosing the component for the linear coefficient

Among all nonzero components of $f$ by sizes choose one with **least $t$**. At this $t$, choose the lexicographically greatest list of the $t$ old degrees at least two, sorted decreasingly. The remaining counts $l,e$ are then determined. Write $f_0$ for this component.

Extract the output sizes obtained from $f_0$ by taking $m$ low factors to size $m-1$ and inserting one factor of size $m$. In particular there are $m$ factors of degree zero in the output, then $l-m+1$ linear factors, $e$ quadratics and $t$ higher factors. For $m=0$ omit the zero-degree group. The higher degrees are $n_i=d_i+1$ for the selected old list. Note that
$$
                         l-m+1=\sum_{i=1}^t(n_i-2)+\delta .
$$

First suppose $s=m-1$ or $s=m$. In the first case the added site is one of the $m$ zero-degree factors, and in the second case it is a linear factor. In either event all old hits must be on low factors and the input sizes are forced to be those of $f_0$. The nonlinear factors are untouched. At $m=0$ just $s=0$ is possible in this step. The two contributions together are the [low map](Low.md) on the low variables and insertion of one $Y$ on each other factor. To see this with the graded signs, order the old low factors immediately after the new factor. The contractions here act on that initial product only, and every surviving linear generator commutes. The remaining factors retain their prescribed symmetries.

This tensor is nonzero. For $m\ge2$ this follows from Section 3 and the [low injectivity lemma](Low.md) with all remaining factors as coefficients. At $m=0,1$ the same statement holds on the whole low space. The core word on positive degrees has just one $Y$ at every position, so embedding into ordered powers gives this single word with a nonzero row tensor.

## 5. All other contributions

Suppose $s=m+r$ with $r\ge1$. The added site is the mark, of degree $r+1$ and pure $Y^{r+1}$. Exactly $m$ old low sites must be hit to give the degree-zero positions. The other $r$ hits give the losses of $Y$ at positive degrees. Compare the input counts giving this term to those of $f_0$ by reversing the hits.

* Remove the marked position from the positive output list. Its degree would have corresponded to old degree $r$.
* Treat each other position of output degree $d+1$ as old degree $d$, except that a loss there means old degree $d+1$. The degree-zero positions restore old low factors.

Thus if $u$ of the losses are on quadratics, the incoming count at old degrees at least two is
$$
                            t'=t-\mathbf1_{\{r\ge2\}}+u .                 \tag{4}
$$

For $r=1$ there is a single loss. A loss on a higher position would keep $t'=t$ and strictly increase the decreasing higher list, impossible by the choice of $f_0$. Thus the loss is linear or quadratic.

For $r\ge2$, minimality gives $u\ge1$. If $u=1$ then $t'=t$ and every loss is at a position of degree strictly below $r+1$. Indeed losing at output degree $d+1\ge r+1$ would replace some $d\ge r$ by $d+1$ while removing $r$ and adding a two from the quadratic loss. The sorted higher list would increase. The same argument uses the largest such $d$ when there is more than one increase.

If $u\ge2$ no ordering restriction is asserted. The [binary test](Binary.md) still kills all these terms. In its proof the only possible contributions with two or more quadratic losses have exactly two and no other nonlinear loss, by the separate degree bound three in the special higher variables. They use the prescribed zero coefficients $v_i$. This does not use the ordering of the lost positions.

All conclusions apply position by position in the ordered embedding, including when the original term arises from other input counts. Thus the binary test kills every competing term and detects the nonzero desired tensor of Section 4. It is highest of type $(p,p-\delta)$, so this gives nonvanishing after projection in (2), a contradiction. The theorem follows. $\square$

## 6. A family with many rows reaching the rectangle

Let $K\ge4$ be even, $v=K^2$, $b=4Kv+2$, $a=b-1$. Take
$$
            \lambda=((b+K)^{6v},\,b^{3Kv-6v},\,(b-2)^{Kv},\,2).
$$
There are $a$ parts. Among the first $a-1$ the net excess over $b$ is $6Kv-2Kv=b-2$, giving the required total. For $m=2$ we have $H=0$, $T_0=5$, and
$$
                 \binom{K+2}3+4K <4K^3-2=p-\delta
$$
since $\binom{K+2}3\le K^3$ and $K\ge4$. All parts are even, so [squared flag minors](../sliding-window/Proof.md#5-positive-source-at-the-lower-endpoint) give $T\ge S>0$ with the theorem. Three quarters of the first $a-1$ rows reach $b$. The upper offset is of order $a^{1/3}$, and the sum of excesses above any fixed upper edge $b+K_0$, divided by $a$, tends to $3/2$.
