# Summing the binary differences

Use the notation of [Flags](Proof.md), displaying the parameter $a$ in $G_j(a,b;B)$. Put $D=G_0$, extending to the axes by zero, and
$$
    M(a,b;B)=G_1(a,b;B)-G_1(a-1,b;B).
$$
Let all illegal coefficients be zero before taking differences. Antisymmetry gives $D(a,b;B)=-D(b,a;B)$ and $D(a,a;B)=0$. For $b\ge a\ge1$ one has
$$
 \begin{aligned}
 D(a,b;B)&=\sum_{i=a+1}^b G_1(a,i;B),\\
 G_1(a,b;B)
  &=\sum_{i=a+1}^b G_2(a,i;B-b+i)
      +\sum_{d=1}^{a-1}G_2(d,d+1;B-b+d+1).
 \end{aligned}
$$
For $y=B-2b$ the next identity is
$$
 \begin{aligned}
 G_2(a,b;B)
  ={}&\sum_{i=a+1}^b G_3(a,i;y+2i)\\
    &+\sum_{d=1}^{a-1}\left(
            G_3(d,d+1;y+2d+2)+M(d,d+1;y+2d+1)\right).
 \end{aligned}
$$
These formulas follow by telescoping at fixed $B$, $B-b$ and $B-2b$, respectively. At the diagonal the needed identities are
$$
 \begin{aligned}
 G_1(a,a;B)&=G_1(a-1,a;B),\\
 G_2(a,a;B)&=G_2(a-1,a;B)+M(a-1,a;B-1).
 \end{aligned}
$$
Both follow by substituting the definitions and using antisymmetry. The axis at $a=1$ contributes zero because the two plethysms agree.

Thus the third binary difference and the adjacent ordinary mixed difference suffice as inputs to an exact summation for $D$, with nonnegative coefficients. The third difference itself can have either sign. The [sharp family](Second.md) shows that the resulting positive and negative terms have to be compared. The [finite checks](recurrence.txt) include examples with a negative second or third difference.
