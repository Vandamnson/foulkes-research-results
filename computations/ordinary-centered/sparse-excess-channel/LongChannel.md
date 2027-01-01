# A two-mode isometry up to the inverse attenuation scale

This sharpens the first [local isometry](../diffuse-channel/Operators.md#2-lowering-the-selected-excess-letter). It allows
$T=o(1/r)$ instead of requiring $rT^2\to0$ for negligible
cost, and controls the discarded derivative on occupations above
$\sqrt{1/r}$. The operator $y$ or $z$ means multiplication by
the indicated variable, and $\partial_y,\partial_z$ are adjoints
in the factorial inner product.

## 1. Statement

Let $0<r\to0$ and let $T\ge1$ be integral with $rT\to0$.
Fix $K=10^6$ and put $\gamma=1-r/2-Kr^2/4$.
There is a one-site isometry $V$ from the $y$ mode to the $y,z$
modes, adding one to the degree in $z$ minus the degree in $y$.
It only uses $z$ powers $0,1,4$. On the input occupations
$0,\ldots,T$ in normalized coordinates,
$$
  V^* z V=\sqrt r\,\partial_y,\qquad
  V^*\partial_y V=\gamma\partial_y,\qquad
  V^*y\partial_y V=(1-r)y\partial_y+3Kr^2I.                         \tag{1}
$$
In particular at occupation $t$,
$$
  \|(1-VV^*)\partial_y V |t\rangle\|^2
           =(1-r-\gamma^2)t+3Kr^2\le4Kr^2(t+1).                   \tag{2}
$$
One also has $V^*z\partial_z V=I-r y\partial_y+3Kr^2 I$
and $\|V^*\partial_z\partial_y V |t\rangle\|\le 2\sqrt r\,t$.
The last operator is diagonal.

## 2. Magnitudes

Write the amplitudes at the three powers as $a_t,b_t,c_t$,
increasing $y$ degree by $-1,0,3$ respectively, with $a_0=0$.
Recursively choose
$$
  a_t=\frac{\sqrt{rt}}{\overline{b_{t-1}}}\quad(t>0),\quad
  |c_t|^2=Kr^2+\frac{|a_t|^2-rt}{3},\qquad
                     |b_t|^2=1-|a_t|^2-|c_t|^2.                   \tag{3}
$$
These equations prescribe the phases of $a_t$ once the earlier
phases have been chosen. They already give the $z$ compression
and the degree identities in (1). For $\partial_z\partial_y$
only the $z=1$ term can project back, giving
$\sqrt t\,b_t\overline{a_t}$.

Write $d_t=|b_t|^{-2}-1$. By (3),
$$
 |b_t|^2=1-Kr^2-rt-\tfrac43rt\,d_{t-1}.
$$
Uniformly on the range, for small enough $r$,
$$
  rt\le d_t\le 2rt+2Kr^2,\qquad
                |d_t-d_{t-1}|\le 3r .
$$
Indeed the size bound follows by induction as $rT=o(1)$. Taking
differences then gives a recurrence for the absolute difference
bounded by $(1+o(1))r+o(1)|d_{t-1}-d_{t-2}|$.
Terms with negative indices are multiplied by zero.

It follows that $|b_t|=1-o(1)$ with successive moduli differing
by at most $3r$, and
$$
 Kr^2+\tfrac13r^2t(t-1)\le |c_t|^2\le Kr^2+r^2 t^2,\qquad
           \big||c_t|-|c_{t-1}|\big|\le 10r.
$$
For the last inequality divide the difference of squares,
bounded by $2r^2 t$ using (3), by the sum of the moduli.

## 3. The phases

Take $b_0,c_0$ positive. For $t\ge1$, assuming the earlier
steps, we need
$$
   A+b_t\overline{b_{t-1}}+\sqrt{1+3/t}\,c_t\overline{c_{t-1}}
           =\gamma,\qquad A=\sqrt{1-1/t}\,a_t\overline{a_{t-1}}.
$$
The other two moduli in the sum are $L=|b_tb_{t-1}|$
and $R=\sqrt{1+3/t}\,|c_tc_{t-1}|$, with $L=1-o(1),\ R=o(1)$.
Thus it suffices to check $L-R\le|\gamma-A|\le L+R$.

On every earlier step (2), divided by the occupation,
gives $|b_u-\gamma b_{u-1}|\le\sqrt{8K}\,r$ by taking
the coefficient in the $z=1$ slot. Therefore by (3)
$$
 \left|\sqrt{1-1/t}\,a_t-a_{t-1}\right|
             \le O(\sqrt{rt})\,O(\sqrt K r)=o(r).
$$
This also holds at $t=1$. In particular
$|\Im A|=o(r)$ and
$|\gamma-A|=\gamma-\Re A+o(r^2)$.

Define the squared error for aligned last two coordinates by
$$
 E_t=\big|\sqrt{1-1/t}\,a_t-a_{t-1}\big|^2+
 (|b_t|-|b_{t-1}|)^2+
 (\sqrt{1+3/t}|c_t|-|c_{t-1}|)^2 .
$$
It is at most $(10+(12+1.5\sqrt K/t)^2)r^2$, by the previous
bounds. In particular $E_t\le (.1K+2.5K/t)r^2$. Expanding
the three squares gives
$$
 2(L+R+\Re A-\gamma)
        =(K/2+3K/t)r^2-E_t .
$$
The right side is at least $.4K r^2$ and at most $3.5K r^2$,
while $4R\ge4K r^2$. Thus $|\gamma-A|$ is in the required interval
for small $r$. This constructs the phases and proves all assertions
inductively. The resulting map is an isometry since $t$ is recovered
from the difference of occupations. It can be continued by $z=1$
above $T$.
