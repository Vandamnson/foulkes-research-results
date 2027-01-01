# Raw targets modulo transverse support

All column heights are allowed. Let $q=\nu_1$, $M=N-q$, and $Y=S_\nu V_N^*$. For $1\le j\le N$ let $A_j(L)=\dim L^{\mathfrak S_{N-j}}$. For $0\le T\le M-j+1$, write $Y_T=Y/F_T(N)$, where $F_T$ is spanned by raw tensors supported on at most $T$ site labels, then projected by centering. Work in the exterior column description with $g=\mathbb C^q$ and take column highest type $\nu'$.

**Lemma.** Use $N-1$ independent coordinate labels by eliminating one fixed label via the sum relation, and mark another $j-1$ labels. The remaining $N-j$ labels are freely permuted. Among the raw invariants on these independent labels, the entire sum of the components with

* at least $T$ freely permuted labels of degree at least two,
* total support greater than $T$

injects into $Y_T^{\mathfrak S_{N-j}}$ after selecting type $\nu'$. In particular, its multiplicity of type $\nu'$ costs at most $A_j(Y_T)$. The first condition may be omitted if $T=0$.

**Proof.** It suffices to prove disjointness from $F_T(N)^{\mathfrak S_{N-j}}$ before taking column highest type. In this latter space we can use generators without freely permuted singleton labels. To eliminate such a singleton fix the other used labels, sum its occurrence over unused freely permuted ones and use the sum relation to replace it by minus the sum over the fixed and already used labels. Then average again. Each term uses fewer freely permuted labels, without increasing total support, so induction gives these generators.

For the eliminated fixed label at degree $v>0$, each generator uses at most $T-1$ freely permuted high labels. Replacing that label by minus the sum of the others produces a leading part with $v$ fresh freely permuted singleton labels. Enough fresh labels exist since
$$
                       T-1+v\le M-j+q=N-j.
$$
This leading term is injective at given $v$. It replaces the exterior factor $\bigwedge^v g$ by the corresponding alternating singleton factor on the free labels, with every other high or marked factor unchanged. On exterior basis wedges this assigns the $v$ distinct column slots to distinct fresh labels and sums the injections with a common nonzero normalization, and the slots of the free singletons recover the eliminated wedge. Thus a nonzero combination of generators with largest eliminated degree $v>0$ has a nonzero component with fewer than $T$ freely permuted high labels. Without the eliminated label total support is at most $T$. Both alternatives are excluded in the claimed raw target. This proves the lemma. $\square$
