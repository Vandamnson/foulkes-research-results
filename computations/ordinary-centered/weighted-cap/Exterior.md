# A positive comparison at each exterior degree

Companion to [the weighted argument](Proof.md), using the same
notations. Research draft of 31 December 2026, developed with
OpenAI Codex. Independent mathematical review and formal verification
are pending.

In characteristic zero take integers $n>m\ge2$ and
$1\le j\le m-1$. Put
$$
 P=\bigoplus_{u>0}\operatorname{Sym}^u W,\qquad
 U_d=\bigoplus_{u\ge d}\operatorname{Sym}^u W,
$$
using the same symbols for the graded characters. Define
$$
 \begin{aligned}
 K&=\prod_{w\in W}(1-w),\qquad G_r=K h_r[P],\\
 A_{m,j}&=e_j[U_{m+1}]-e_j[U_{m+2}].
 \end{aligned}
$$

**Proposition.** The graded difference
$$
          R_j=A_{m,j}G_{n+1-j}-A_{n,j}G_{m+1-j}
$$
is Schur-positive without a bound on the size or height of the
extracted label.

## Proof

Let $V_d=\operatorname{Sym}^d W$. The representation for $A_{n,j}$
consists of wedges of $j$ factors from $U_{n+1}$ that use $V_{n+1}$
at least once. There is an equivariant injection
$$
           A_{n,j}\hookrightarrow
                V_{n+1}\otimes\bigwedge^{j-1}U_{n+1}.
$$
Apply exterior comultiplication and project the distinguished factor
onto $V_{n+1}$. Wedging again acts by the number of factors from
$V_{n+1}$ on each corresponding summand, a strictly positive integer.

Using the centered realization of $G_r$ for $r\ge2$, apply
the transfer of [Section 2](Proof.md) to
$$
 V_{n+1}\otimes G_{m+1-j}\longrightarrow
 V_{m+1}\otimes G_{n+1-j}.
$$
The number of linear sites on the left is at most $m+1-j$.
The donor can therefore supply $n-m$ new ones injectively.
Finally wedge $V_{m+1}$ into the unchanged exterior factor. This
is injective because $m+1<n+1$, and it lands inside $A_{m,j}$.
The composite gives the result.

The argument compares the two orientations at the **same** exterior
degree. In the mixed difference (4) of the main proof the degrees
alternate in sign. In particular the second term is subtracted.
The proposition neither makes the sum positive nor supplies a bound
on cancellations between different degrees. When $m+1-j<2$ the
character $G_{m+1-j}$ need not have the centered realization used
in the argument.
