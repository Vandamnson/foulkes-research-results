# Forbidden extensions of the second type

Use the notation of [the three-receiver lemma](Third.md), putting
$m=d-1$, $3\le P\le m-2$, $b=m+1+P$ and $c=m-P$.
In ordinary polynomial degrees the type $\mathsf B$ on $C=x,y,u,v$ is
$\beta=(b,b,c,c)$. Fix any remaining donor $z\in I$.

**Lemma.** For each integer $0\le i\le P$ the projection of $G_2$ to $\mathsf B$ on $C$ and
$$
                     \gamma_i=(b+m-1-i,b,c+i,c,0)
$$
on $C+z$ is zero.

Twist all five slots by $\det^{-d}$ and work in one copy of the five-slot type. Its highest weight in this convention is
$$
                    (p,P,-P-1+i,-P-1,-m-1),\qquad p=P+m-1-i.
$$
The $\mathsf A$ type does not interlace this label. Thus projection on the five slots alone leaves only $\mathsf B$ on $C$. In the order $u,v,y,x,z$ the first four rows of its Gelfand–Tsetlin pattern are necessarily
$$
       (-1),\quad (P-1,-P-1),\quad (P,-P-1,-P-1),
                  \quad(P,P,-P-1,-P-1)
$$
by [Section 1 of the lemma](Third.md#1-pair-restrictions).

## 1. A missing three-slot component

This vector comes from $E_{uz}E_{vz}L$, where
$$
            L=D_{v,I-z}D_{u,I-z}g
$$
is projected to the same five-slot component. The two receivers are symmetric. On $u,v,z$, $L$ has weights $(-2,-2,0)$. We claim that the output cannot contain
$$
                           (P-1,-1,-P-2).                         \tag{1}
$$
Indeed project $L$ to (1). The projection commutes with the transfers and with pair projections on $u,v$. The input pair types are $(l,-4-l)$ with $l$ even by the exchange sign. Interlacing gives $-1\le l\le P-2$, so $0\le l\le P-3$.

Take the least $l$ with nonzero component. Its output has nonzero projection to $(l,-2-l)$. In fact the two transfers form the middle weight of a symmetric square. The map to the bottom constituent in its product with the input pair type is nonzero, since $E_{vz}^2$ can raise the second entry twice at fixed first-slot weight $-2$. Both steps interlace and their coefficients are nonzero by [Molev, Theorem 2.3](https://arxiv.org/pdf/math/0211289#page=11). For the middle weight the same constituent map is nonzero. Ignoring the determinant twists, it is a nonzero multiple of the second transvectant of a quadratic and a binary form of degree $2l+4$. Pairing $XY$ with $X^{l+2}Y^{l+2}$ gives a nonzero mixed derivative. No larger $l$ can contribute to this row, since adding a horizontal two-strip cannot decrease the first part. This contradicts the only allowed output row $(P-1,-P-1)$. It proves the claim.

## 2. Two changes of order

Suppose a nonzero vector with the indicated four rows exists. We show that it does have component (1). First exchange $x,z$ in the order, targeting the fourth row
$$
                        (P,-1,-P-1,-P-2).
$$
It interlaces the prescribed neighbors since $m\ge P+2$ and $-P-1+i\le-1$. Use the [divided powers and swap formula](../three-donors/Swaps.md#1-divided-powers). Only the first entry of the old fourth row can be raised. Set $N=p-P=m-1-i$, and write $(a)_h=a(a+1)\cdots(a+h-1)$. Up to a common nonzero factor the coefficient is
$$
       \sum_{j=0}^{N}(-1)^j\binom Nj
               (P+j+3)_{P-i}(2P+j+6)_{m-P-1}.                           \tag{2}
$$
Indeed at $T=P+j$ the one-step raise has coefficient $-(T-p)(T+P+3-i)(T+m+5)/(T+P+3)$. The divided lowering product gains the factor
$$
        \frac{(T+1-P)(T+P+3)(T+P+4)}
             {(T+1-P)(T+3)(T+P+4)(T+P+6)}.
$$
Including the sign and the new raising divisor $j+1$ gives exactly the ratio of successive terms of (2). The initial term is nonzero. The polynomial multiplying the signed binomial in (2) is monic of degree $N$, so (2) is $(-1)^N N!$.

Finally exchange $y,z$ to give the order $u,v,z,y,x$. This fixes the fourth row, so the other fourth rows from the previous exchange do not contribute. The old third row is $(P,-P-1,-P-1)$. In the reversed swap formula first lower, then raise. Only entries one and three can decrease, by at most one each. To reach (1) both must decrease. The only summand therefore lowers twice, to
$$
                       (P-1,-P-1,-P-2),
$$
then raises the second entry $P$ times. The divided-power coefficients are nonzero by interlacing. This proves the required nonvanishing, contradicting Section 1. $\square$
