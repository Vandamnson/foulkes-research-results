# Internal review of the single-two comparison

28 December 2026. This is a self-review of the draft and its computations. The project still needs independent mathematical review.

## Reduction to one hook

In the earlier two-column formula the lower limit $m+2$ exceeds $p=m+1$ when $l=1$. The tensor factor is $U_{m-1}=[m]$ and $r=p$. The apparent negative trivial multiplicity at $(4,7,3)$ belongs to the bare auxiliary character. [The check](neighbor.txt) reproduces the drop from $11$ to $10$ and the disappearance of the drop after multiplying by $[2]$.

The alternative derivation in [One-two](../super-characters/One-two.md) uses a different extraction. Its factorial denominator has $[k-1]!$, in agreement with combining $[k]$ and $1/[k]!$ in the present formula. The agreement includes the endpoints $k=1$ and $k=a-2$.

## Shorter gap and endpoints

Multiplying the proposed split by $[H][W][W-1]$ leaves the elementary identity $[d][W-1]-[d-1][W]=[H]$. The degree $N$ stays fixed when lowering $W$ and $r$ together. In the new denominator $[x+1]!$ replaces $[x]!$, so its coefficient is $[x+1]$, of highest weight $x$. The factor $G(t-1,y)$ is one at $r=2$. At $d=1$ the first term is exactly zero and the other equals the earlier gap-one product. The highest weight of that product at general $d$ is $2(d-1)$ below the highest weight of the full character.

## Classical group check

The symplectic determinant uses odd exponents on integral shifted weights. The orthogonal determinant uses even exponents on half-integral shifted weights. The first gives a factor $[v]$ and the second gives $[2v]$, accounting for the different multiplier in (5). Ranks are positive and the hook length in rows is at most the rank, including equality at the smallest gaps. [The determinant check](strings.txt) clears both denominators directly. The proof of Theorem 1 can also use the earlier exterior transfer alone.

## Scope

[Direct computations](ordinary.txt) agree on 18,840 legal top pairs by whole characters, with 1,169 of those pairs checked a second time using the full Weyl sum. These are finite checks. No cancellation of a genuine character from a representation inequality is used. Theorem 1 leaves open the general case with several twos at odd gaps and the full ordinary conjecture.
