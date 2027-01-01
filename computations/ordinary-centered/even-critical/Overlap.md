# What can extend the first type?

Retain the notation of [the three-receiver calculation](Third.md), with $P\ge3$ odd. Assume $G_2$ on $C=x,y,u,v$ has only
$$
                       \mu=(P,0,0,-P-2).
$$
We use the twist by $\det^{-d}$ throughout. All remaining slots of $I$ have weight $-2$. We analyze the addition of one and two such slots.

## 1. The isolated exception with one new slot

**Claim.** On $C+z$, every type of $G_2$ has just one negative part, with the possible exception
$$
             X=(P,q,0,-q-1,-P-3),\qquad q\ge1\text{ odd},\qquad
                          P=q(q+3)-1.                              \tag{1}
$$

Use $G_2=E_{uz}E_{vz}L$ as in [the forbidden-extension calculation](Forbidden.md), but now with the $\mathsf A$ restriction. The chain on $u,v,y,x$ is
$$
             (-1),\quad(0,-2),\quad(0,0,-P-2),\quad\mu.
$$
Interlacing gives a fifth row $(p,q,0,-h,-s)$, with
$p\ge P\ge q\ge0,\ 0\le h\le P+2\le s,\ h+s=p+q+4$.

The [two changes of order](../three-donors/Swaps.md#2-the-first-exchange) and the [missing three-slot type](../three-donors/TwoReceivers.md#2-an-impossible-three-slot-type) give the following constraint. The swap calculations are written there for even $P$. Their coefficient formulas use only $P\ge2$, including the bounds on the rising factorials. The missing-type argument uses only symmetric receivers, unchanged here.

For every $q\le a\le p,\ 1\le b\le h,\ P+2\le c\le s,\ b+c=P+a+4$, and every even integer $j$ with
$$
              \max(0,b-3)\le j\le\min(a,c-3),
$$
one needs
$$
                (P+1)(j+2)(j+3)=(a+3)(b-1)c.                      \tag{2}
$$
In particular two distinct such $j$'s are impossible.

Suppose $1\le h\le q+1$. Set $a=q,b=h,c=P+4+q-h$. The interval ends at $q$. For even $q\ge2$ use $q-2,q$, and for odd $q\ge3$ with $h\le q$ use $q-3,q-1$. If $q=0$ or $q=h=1$ then (2) fails at zero. Thus $q$ is odd and $h=q+1$. At $j=q-1$, (2) simplifies to $P=q(q+3)-1$. If $p>P$, choose $a=q+1,b=q+1,c=P+4$, which is allowed since $s=p+3$. The interval contains $q-1,q+1$. This proves (1) in this case.

Finally at $h\ge q+2$ take $a=q,b=q+2,c=P+2$. For even $q$ one has $q<P$, and (2) at $j=q$ requires $P=q$. For odd $q$, including $q=P$, use $j=q-1$. This would give $(P+1)(q+2)=(q+3)(P+2)$, impossible. The claim follows.

## 2. The only possible third negative part

On $C+z+z'$, a type with three negative parts forces (1) on both $C+z$ and $C+z'$, by interlacing and the uniqueness of $q$ for fixed $P$. The [conditional Casimir argument](../three-donors/Overlap.md#1-a-conditional-casimir-test) shows that $X$ must be the only middle row of its sum between $\mu$ and this type. We show that the top row must be
$$
                   Z=(P,q,q,-q-1,-q-1,-P-4).                      \tag{3}
$$
Indeed write it as
$$
        (P+a,b,l,-h,-r,-s),\quad a\ge0,\quad P\ge b\ge q\ge l\ge0,
        \quad 1\le h\le q+1\le r\le P+3\le s .
$$
If $r>q+1$, the fourth entry of $X$ can decrease. Hence its first, second and fifth entries cannot increase, forcing $a=0,b=q,r=P+3$. But then the sum of the top row is at most $-P+2q-7<-6$.

Consequently $r=q+1$, so the fifth entry of $X$ can increase. Its second cannot decrease, whence $l=q$. If $s=P+3$, the sum is now at least $-5$. Therefore $s>P+3$, and the fifth entry can decrease. The first, second and fourth cannot increase, so $a=0,b=q,h=q+1$. The sum then gives $s=P+4$, as required.

## 3. Excluding (3)

The vector in (3) has the chain of rows in Section 1 followed by $X,Z$, in the order $u,v,y,x,z,z'$. Its first part is $P$, exactly the $x$ weight. Thus we may branch first at $x$, removing the initial part $P$ from every row containing it. In the resulting order $u,v,y,z,z'$ the first three slots are in a dual symmetric power. The weight there determines a unique line. We may equivalently use the order $y,u,v,z,z'$ with that same weight.

The result also belongs to the image of $E_{vz}E_{vz'}$, since those factors in the definition of $G_2$ commute with all other extractions, and the full six-slot isotypic projection commutes with them. The [three-slot calculation](ZPath.md) proves that the indicated line has a nonzero component orthogonal to this image. This contradiction excludes (3). Thus every type on $C+z+z'$ has at most two negative parts. $\square$
