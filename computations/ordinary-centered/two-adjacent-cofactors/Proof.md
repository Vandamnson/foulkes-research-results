# The adjacent comparison with bottom pair (3,1) at odd order

Research draft of 1 January 2027, developed with OpenAI Codex. Proposed proof in characteristic zero, pending independent mathematical review and formal verification.

**Theorem.** For odd $n\ge5$ and $\lambda\vdash n(n+1)$ of length $n$,
$$
       \boxed{\quad
       \lambda_n\ge2\ \text{or}\ \lambda_{n-1}\ge3
       \quad\Longrightarrow\quad
          [s_\lambda]h_n[h_{n+1}]\le[s_\lambda]h_{n+1}[h_n].
       \quad}
$$
The [previous argument](../adjacent-cofactors/Proof.md) covered both parities with threshold four on the penultimate part. Here the new bottom pair is $(3,1)$, with arbitrary leading rows. For example this covers $(n+5,(n+3)^{n-3},3,1)$ for every odd $n\ge5$.

## Proof

It remains to take $\lambda_n=1$ and $\lambda_{n-1}=3$. Put
$\mu=\lambda-(1^n)$, so $\mu_{n-1}=2$.
By [the alternating reduction](../adjacent-cofactors/Proof.md#2-removing-the-full-column),
it is enough to prove that no nonzero highest polynomial $F$ of type
$\mu$, alternating in $n$ slots $x_i$ of degree $n$, is killed by
$$
                 B_n F=D_{u,[n]}F+\sum_{i=1}^n s_{ui}D_{u,[n]-i}F,
\qquad D_{u,J}=\prod_{j\in J} u\cdot\partial_{x_j}.
$$
Here $u$ is a fresh slot, $s_{ui}$ exchanges $u,x_i$, and one
can use exactly $n-1$ letters. Let $p_i$ be the determinant of the
$n-1$ derivative columns other than $i$ in increasing order, with sign
$(-1)^{i-1}$.

Suppose $B_n F=0$. Because $\mu_{n-1}=2$, it is enough to show that
every product of two of these cofactors kills $F$. The [two-edge
identity](Path.md#1-the-identity) relates the repeated and distinct
products to one another. It also gives the same alternating map
$B_{n-2}$ on a smaller set of slots.

1. Fix $h$. Applying $p_h^2$ to the equation leaves a critical
   common transfer on the $n-1$ slots other than $h$, in degree
   $n-2$. The [odd critical theorem](../alternating-critical/Proof.md)
   leaves just one possible type there, a two-row rectangle. The
   [binary calculation](Binary.md) evaluates the two-edge identity
   on a plane, keeping two slots free until after differentiation.
   The resulting scalar equation is impossible at every odd $n\ge5$.
   Hence $p_h^2 F=0$.
2. For $h\ne p$ the [distinct-omission argument](Path.md#2-distinct-omissions)
   now forces $p_h p_p F=0$ by opposite swap signs.

This proves $F=0$, and hence the theorem. $\square$

In this criterion at length $n$ the two bottom pairs $(1,1),(2,1)$
remain outside the odd-order statement. The even-order result in the
previous argument still has threshold four. This is an ordinary
multiplicity result. The unrestricted conjecture remains open here.
