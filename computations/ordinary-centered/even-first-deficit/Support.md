# Repeated sites under a capacity bound

Use the notation of [the main argument](Proof.md). Here $b$ denotes the second part of the Schur label, independently of the power parameter. This is a refinement of the [restriction argument for adjacent powers](../adjacent-tail-a/Proof.md#3-transposition-and-a-support-lemma).

## A top-row support lemma

Consider a polynomial $A(t,Y)$ of total degree $as$, homogeneous of degree $s$ at each of $a$ sites. Suppose its entire letter action is in the isotypic summand of type
$$
            \eta=(q+1,b,\eta_3,\ldots),\qquad q=a+s,\qquad b\le s.
$$
Assume $A$ is highest of lower-letter type
$$
            \rho=(q+1-B,b,\eta_3,\ldots)
$$
and has $t$ degree $B\ge2$. Put $d=q+1-b\ge a+1$, so $B\le d$.

**Conclusion.** If $A\ne0$, some $t$-profile $\mathbf r$ of $A$ has a repeated site. Moreover for any integer $M\ge2$ for which every distribution of $q+1$ objects over the $a$ sites, with no site receiving more than $s$, satisfies $\sum_i\min(u_i,M)\ge B$, the profile may be taken with all $r_i\le M$.

To prove this, polarize all $as$ letter positions in their fixed groups of $s$ per site. The highest line for $\rho$ and $t$-degree $B$ in $\mathbf S_\eta$ is unique by branching. Thus the polarized tensor is that line vector tensored with a nonzero vector $v$ in the Specht module of $\eta$. Use an invariant Hermitian product on this Specht module. Denote by $e_\xi^K$ the orthogonal central projection to Specht type $\xi$ under permutations of the positions $K$.

For any $B$-subset $I$, extract $t$ on $I$ and lower letters elsewhere. The extraction vanishes on our tensor exactly when $e_\rho^{I^c}v=0$. Indeed on the full Specht multiplicity space the extraction map is equivariant for permutations of $I^c$, and its image has type $\rho$ there by lower-letter highestness. The restriction of $\eta$ to those positions contains this type exactly once because $\eta/\rho$ consists of a single row. The map on that copy is nonzero, since all choices of $I$ are conjugate and the full tensor has $t$ degree $B$. Nonzero extraction gives a nonzero site profile by symmetry inside each site.

Put $\theta=(b,b,\eta_3,\ldots)$, dropping zero parts, and for each $d$-subset $J$ let
$$
                          v_J=e_\theta^{J^c}v .
$$
At least one of these vectors is nonzero, because the common kernel of the projections is a proper symmetric-group submodule of the irreducible Specht module. Every $B$-subset $I\subseteq J$ for such a $J$ has nonzero extraction. The only restriction path from $\eta$ to $\theta$ deletes first-row boxes, so
$$
                  e_\theta^{J^c} e_\rho^{I^c}=e_\theta^{J^c}.
$$
Since $d>a$, each such $J$ contains a pair from a repeated site. This proves the claim without caps.

For the capped assertion take a $J$ with $v_J\ne0$ maximizing
$$
           C(J)=\sum_i\min(u_i,M),
          \qquad u_i=\#\{\text{positions in }J\text{ at site }i\},
$$
and among these choose one maximizing $\|v_J\|$. If $C(J)<B$, some site has $u_i>M$, since otherwise $C(J)=d$. Fix $j$ from that site. The one-box content rule yields
$$
                    \sum_{k\notin J}(j\,k)v_J=b\,v_J .             \tag{1}
$$
Indeed under restriction to $J^c\cup\{j\}$ the only possible intermediate diagram above $\theta$ is $\theta$ with one first-row box added, and that box has content $b$. Equivalently subtract the central sums of transpositions on $J^c\cup\{j\}$ and $J^c$.

Pair (1) with $v$. The right side is $b\|v_J\|^2$. On the left each $(j\,k)v_J$ belongs to the projected space for $J'=(j\,k)J$, so it pairs with $v_{J'}$. If $k$ is at a site with $u_i<M$, the capacity strictly increases and $v_{J'}=0$. Otherwise the capacity is unchanged and the absolute value of the pairing is at most $\|v_J\|^2$. Hence
$$
                      b\le\sum_{i:u_i\ge M}(s-u_i).
$$
One could therefore place another $b$ objects at already saturated sites without changing $C(J)$ or exceeding site bound $s$. This produces a distribution of $d+b=q+1$ objects violating the assumed capacity bound. The contradiction proves $C(J)\ge B$. Keep a repeated pair and fill the chosen subset to size $B$ inside $J$ within the caps, which is possible since $M\ge2$. The nonzero extraction property completes the proof.

## Consequences

For $\lambda_a=B-1$ the total deficit is exhausted by the last row, hence $\rho_2\le s$ as required. Apply the lemma to a nonzero $A$ in the kernel of $A\mapsto A'$. That is the unique possible total label by horizontal Pieri. The dimension is bounded by the entire $\eta$-multiplicity, since the lower highest line occurs just once in $\mathbf S_\eta$.

* At $g=1$, each $r_i\le1$. The uncapped argument precludes the kernel.
* In the [three-site tests](Three.md) use the stated values of $M$. In their respective ranges, $M\ge2$ and $3M+1\ge B$. If $M\ge s$ the capacity requirement holds trivially. Otherwise $q+1=a+s+1\ge3s+1$ forces capacity at least $3M+1$, by concentrating objects in as few slots of maximum size $s$ as possible. This yields exactly the required capped repeated profile.
