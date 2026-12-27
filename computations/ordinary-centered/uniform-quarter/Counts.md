# Saving half of the length deficit

Keep the notation of [the main proof](Proof.md#2-reduction-and-source-counts). At odd $b$ with $D\ge0$ each of the following conditions suffices for the ordinary comparison. For the second take $e<13(d-1)$.
$$
 \begin{aligned}
      b&\ge 4g-D/2+20\sqrt{dg}+30d,                                             \tag{A}\\
      b&\ge \ell+\max(r,g)+9D/2+24\sqrt{dg}+90d .                                \tag{B}
 \end{aligned}
$$

The first improves the saving in [the earlier count](../beyond-quarter/Saving.md#3-the-count). The second applies the first construction on the positions outside a [shared determinant](../shared-columns/Exchange.md). We give the count for (A) in a form that permits this use.

## 1. Mixed lists

Use $k,k_m$ for the total and mixed site counts of the source list, with $s>0$ defining mixed **in this note**, at reference width $b+1$. Write
$$
 x=k-\ell,\quad x_m=k_m-\ell,\quad n=\#\{t=1\},\quad y=g-n,\quad
 B=\sum(t-2)_+,\quad B_m=\sum_{s>0}(t-2)_+ .
$$
The total positive degree is $h=g+\ell$ and the negative degree is $v=h+d-e$. With $v_p$ the pure negative degree,
$$
 \begin{aligned}
    D&=2x+y+B,\qquad k=2g+d-e-x-y-B,\qquad v=3g+2d-2e-D,\\
    v-v_p&=2k_m-n+B_m,\qquad
         g-x_m=\sum_{s>0}(s-1).
 \end{aligned}
$$
All lists used have a column alternating in $\ell$ positive positions. Put $a_2,a_3$ for the counts of $(2,2),(3,2)$, $w$ for the number with $s=t+1$, and $w_3$ for those of the latter with $t\ge3$. Write $L_0=\sum\min(s,t)$. Then
$$
  2w\le 2g-y-x_m,\qquad L_0=h-n-a_3-w_3,\qquad
                   y\le x_m+a_2+2a_3+2B_m+w_3 .
$$
Indeed a site counted by $w$ beyond the lows costs at least two extra positions, and for $s>0,t\ge3$ one has $s-1\le 2(t-2)+\mathbf1_{s=t+1}$. In particular
$$
                  D\le 2(2x+B+B_m+a_2+a_3+w_3).                               \tag{C}
$$

## 2. A uniform count

Apply [the two-group construction](../beyond-quarter/Saving.md#2-selecting-and-assembling-the-groups) with $m_1,m_2$ grouped sites of types $(2,1),(2,2)$ respectively, $m=m_1+m_2$. Put $W_0=y+x_m-a_2$. For the moment charge $2m+W_0$ to the groups and remaining raising equations. The required count on the other sites is the maximum of the three terms in (4) of that construction. Write $k'=k-m$.

* For the first term at even $d$, including the charge and padding, use
$$
 k+2w+m_2+W_0+5d\le4g-x-y-B+6d\le4g-D/2+6d .
$$
Here $m_2\le a_2$. At odd $d$, with $u'$ remaining sites having $t>s$, use
$$
 2m+2(k'-u')+m_1+W_0+8d\le3g+8d\le4g-D/2+9d .
$$
Indeed $k'-u'\le g-x_m-m$, $m_1\le g-y$ and $D\le2g+d$.
* For the term with $2d-1$ use $k_m+v_p\le v$, $m\le n+a_2$, giving at most $v+g+x_m+2d\le4g-D/2+4d$.
* For the last term, **retain the mixed excess $B_m$**. The total is
$$
 \begin{aligned}
 k_m+v_p+L_0-m_2+W_0
   &=v+g-x_m-B_m-a_3-w_3-m_2+W_0\\
   &\le4g+2d-2x-B-B_m-a_2-a_3-w_3\\
   &\le4g-D/2+2d
 \end{aligned}
$$
by (C).

The threshold for both types is $U_0=4d+\lceil\sqrt{dg}\rceil$. There are $j\le g/U_0$ long rows in total since their positions are disjoint. Besides $W_0$ there are at most $1+2U_0+4dj$ columns for raising, counting the remaining first column, the short columns and all row remainders. The groups themselves need at most $2(d+2)j$ extra sites and the two other even reserves beyond the column count use at most $2d+4$. Thus the extra cost including the $9d$ above is at most
$$
       9d+1+2U_0+4dj+2(d+2)j+2d+4\le20\sqrt{dg}+30d .
$$
The site parity and the even character padding are exactly as in that construction. This proves (A).

## 3. Using the same count on a remainder

Select $m_*$ first-column positions of each of types $(2,1),(1,2)$ by [the common selection](../shared-columns/Proof.md#3-which-factors-enter-the-shared-determinant), with
$$
  m_*=4d\left\lfloor\frac{\max(0,\min(g-D,g+d-e-2D))}{4d}\right\rfloor .
$$
Apply the [shared determinant lemma](../shared-columns/Exchange.md#1-the-map-to-be-lifted) to those positions together. If empty take the identity. It uses an even site count $n_0\le 2m_*+\max(r,m_*)+7d+2\lceil\sqrt{m_*}\rceil+5$, with the same determinant exponent. On the other positions we have
$$
     g'=g-m_*,\qquad \ell'=\ell-2m_*,\qquad k'=k-2m_*,\qquad n'=n-m_* .
$$
The mixed count also decreases by $2m_*$. The selected positive and negative degrees are both $3m_*$. All of $x,x_m,y,B,D$ are unchanged, with $D=2g'+d-e-\ell'$. There is a remaining column of length $\ell'$, possibly empty. All pure sites and the external factor remain.

To justify composition, expand the full column into the alternating tensor on all $2m_*$ selected positions and the alternating tensor on the remaining positions, summing over the distribution of letters. Apply the sharing lemma's spanning construction to the selected extra letters. In the remaining tensor use the markings and row decompositions of Section 2 on its own column and extra letters. These operations only require the column alternation and the indicated site types. The rest of the input may be arbitrary, including its correlations with the selected positions. Take sections on the **combined** family of patterns for each full mixed list, before adjoining its pure sites, as in [the direct summand argument](../pencil-lift/Proof.md#direct-summands-for-recovery). The images after the positive highest projection span by the two expansions. All choices and costs except the remaining core coefficients are fixed within a summand, independently of its pure lists. Use the inverse exchange operator on the marked shared positions, and the final positive projection after multiplication.

For recovery both constructions kill the same brackets with positive letters and no negative letter or bidegree $(1,1)$. The shared part after this test has its original mixed degree and mixed count. At greatest original mixed negative degree and then least mixed count, Section 2's construction keeps exactly its leading term by [the recovery with two groups](../beyond-quarter/Saving.md#2-selecting-and-assembling-the-groups). Use the same freely variable core functional per mixed type on the two parts. The resulting mixed product is the image of the combined pattern times nonzero polynomial factors, which multiply in a domain. They are common within each summand, so the direct summand separation, followed by the pure projection argument of the cited proof, applies. The remaining target has odd site count $b-n_0$ and combined character exponent $b-n_0+1$, exactly the difference required for Section 2.

Consequently a sufficient count is
$$
     n_0+4g'-D/2+20\sqrt{dg'}+30d .
$$
Use $g'\le 16d+2D$, $2m_*+4g'= \ell+D-d+e+2g'$, and $e<13(d-1)$. The displayed count is at most the right side of (B). This proves (B). $\square$
