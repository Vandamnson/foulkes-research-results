# Shorter offsets and a sharper width test

The [two-site comparison](TwoSites.md) holds under
$$
  d\ge3,\quad m\ge48,\quad q\ge\max(2D+2,D+14),\qquad
                 k\ge2D,\quad N+C\ge5D .
$$
Use the same notation and in particular the same parity convention
for $D$. There is no additional lower bound on $m$.

## 1. Testing the first transverse row

Use the character proof with $d\ge2,m\ge46$ and $d$ for $D$ as
there. Now $N\ge7d/2$, $f\ge5d/2$, $R\ge11d/2$.
The calculation with a frozen exceptional site at twist $c$
still gives
$$
             q\le 2c+2d-r-(z-1)(c-1).
$$
Thus $z\le2$, since $z\ge3$ would give $q\le2d-r+2\le2d+1$.
We show that $c\ge5$ by using the higher ordinary degrees as well.

Use the determinant extraction in
[the exceptional-site proof §2](../growing-above-mean/Exceptional.md#2-a-bound-from-double-sites)
at shear degree zero. Keep $E,l,a_0$ as there.
For $3\le j\le c$ let $n_j,b_j$ count ordinary sites of degree
$j$ carrying one or no $Y$ respectively. Let $b_*$ count the
exceptional sites carrying no $Y$. Put $b_0=b_*+\sum_j b_j$,
so $a_0+b_0\le c+t-E$.

The $n_j$ sites contribute
$\bigwedge^{n_j}(U_{c-j}\otimes\operatorname{Sym}^{j-1}X)$,
since the determinant in $Y$ reverses their symmetry.
Their combined width is therefore at most
$(j-2)n_j+c-j+1$. Indeed at most $c-j+1$ exterior
factors can put all $j-1$ letters in the first coordinate of $X$.
At an ordinary site with no $Y$ use the trivial bound $j$.
For exceptional sites simply count the available letters of $X$.
Their total is their excess over two plus $z+b_*$.
Combining with the singleton and double bounds gives
$$
 \begin{aligned}
 q-1&\le c-1+2a_0+(r+1-a_0-b_0)
           +E+z+b_*+2\sum_j b_j+\sum_{j=3}^c(c-j+1)\\
    &\le c+r+E+z+a_0+b_0+\binom{c-1}2\\
    &\le 2c+d-1+z+\binom{c-1}2 .
 \end{aligned}
$$
For $c\le4$ this gives $q\le d+13$, impossible.

Thus in the two-site proof use $g\ge5$ throughout.
This suffices for the one-site estimates. At $s\le R$ any
nonzero $z=2$ term requires $d\ge c+2\ge7$, so there is
still no outgoing differential into the positive sections terms.
All other arguments through the last comparison are unchanged.

## 2. Two strings through shift five

In [the two-factor estimate](TwoStrings.md) one may allow
$h\le s-5$. The scalar shift assertion on $F$ remains valid:
when $5\le n=s-2-i\le8$, interchange its two Gaussian indices
to use [the symmetric shift theorem](../folded-products/Proof.md#1-claims).
Indeed $i\ge s-10\ge40$ and it suffices to check $x\ge i$.
In this range $D=x+y\ge81$ and $D+h\ge9$.

For $L=D,D+2$ we need monotonicity after multiplication
by $F$ for the exterior powers $E_j^L$. In this small-$n$
range we assert it only when the lower of the two
indices, after reflection into $[0,(L-1)/2]$, is at most
$(L-1)/2-2$. This suffices: in §1 of that proof every nonzero
subtracted exterior power of width $D$ has index at most $x-i$,
and in §2 the lower comparison indices for width $D+2$
are at most $x-i+3$. The last section needs only shifts on $F$.

For the restricted assertion use
[the exterior classification](../exterior-drops/Proof.md#3-the-exterior-differences).
Every consecutive difference except the very last is a genuine
character plus a symmetric Laurent polynomial with nonnegative
coefficients supported through $L+1$. Indeed the first difference
is $U_{L-1}-1$, and other listed losses away from the last
are at $r=L-1$ or $2$, with a copy at $r+2$.
Use $U_{r+2}-U_r=z^{r+2}+z^{-r-2}$.
The last two differences together are genuine by Lemma 4 there.
Thus the required comparisons follow by the shifts on $F$.

## 3. Pair bounds at $R\ge11\alpha/2$

Use §§2–3 of [the expanded proof](../growing-above-mean/Expanded.md), writing
$\alpha$ for the excess. The bounds $m\ge48$ and
$R\ge11\alpha/2$ suffice there. Indeed the long overlap
still uses $M>\alpha$ when $B\le\alpha-1$, by
$m\ge9\alpha/2$. At the $r=3$ endpoint $B>\alpha$ still holds.

For shorter lengths, $R\le(h+1)B+h-6$ now gives
$$
               11\alpha\le2(h+1)B+2h-12 .
$$
At $h\ge5$ the inequality $(h-3)B\ge3h-5+\alpha$
follows if $(9h-35)B\ge35h-67$, immediate at $h\ge6$
since $B\ge h+3$, and at $h=5,B\ge11$.
At $h=5$ the remaining $B=9,10$ give $\alpha\le5,10$
respectively by $R\le6B-1$ and $m\ge48$, also sufficient.

At $h=4$, $5B\ge R+2\ge\max(50+\alpha,11\alpha/2+2)$
still gives $B\ge11$ and $4B\ge2\alpha+21$.
At $h=3$, $4B\ge R+3\ge\max(51+\alpha,11\alpha/2+3)$
gives $B\ge\alpha+5$ by integrality. The previous choice
of $q$ works if $m_*\le2B$ since $q\ge B$.
Otherwise $i=1$, $k=B+1$ and $m_*=2B+1$.
Here $q_0,S-1-m_*\ge2B-\alpha-1\ge B+4$,
so use $q=B+1,B+2$ by parity.

For two steps with $u=4,5$ we obtain
$$
          11q_2\ge(9h-35)B-46h+133\ge9h^2-54h+28.
$$
Thus $u q_2\ge h(h-1)$ at $h\ge8$.
At $h=7$, $B\ge11$ the first inequality gives $11q_2\ge119$.
With $h=7$, $B=10$, $R\le67$ gives $\alpha\le12$, so
$q_2\ge40-28+11-12=11$. At $h=6$ use the same endpoint
as before. The auxiliary bounds $k\le S$ and $m_*\le S-1$
in the one-step and two-step cases still follow from the
displayed bound on $11\alpha$ and $B\ge h+3$.

Finally when two sites occur we have $d\ge7$ by §1,
so all offsets in (8) and (10) there are at least five as required
in §2 above. This proves the stated comparison. $\square$

The [supplementary arithmetic checks](short_offsets.py) include
the new width and pair bounds. Reproduce the
[output](short_offsets.txt) by
`python3 -B short_offsets.py | diff -u short_offsets.txt -`.
