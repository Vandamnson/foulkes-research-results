# Compressing a band of linear generators

Let $a\to\infty$, $2\le w=o(a)$ and $p\le2a$. Fix $\eta>0$, independent of $a$. In the notation of [Minors](Minors.md), consider either $\mathcal A$ or $\mathcal A\mathcal E$. Thus linear generators have levels $t=1,2,\ldots$ and the higher generators have levels $d_0,d_0+1,\ldots$ for $d_0=0$ or $-1$. At any fixed $Y$-degree $\le p$, decompose into summands by the occupation numbers of all generator types at all levels. We allow tensoring with additional polynomial representations, counting their size against $p$. The argument applies on the $\nu$-isotypic space for any $\nu$ of width $w$.

**Lemma.** Suppose the number $c_t$ of linear generators at level $t$ satisfies
\[
             \sum c_t\ge\eta a,\qquad \sum t c_t=o(a^2)
                                                                    \tag{1}
\]
uniformly over the input summands. There is an equivariant injection of the indicated isotypic spaces into at most $a$ copies of the same product with grades lowered by at least
\[
                       D=\xi_\eta\,a^2/w                            \tag{2}
\]
for some constant $\xi_\eta>0$. The additional tensor factors are unchanged. The bound is for all sufficiently large $a$.

## Finding a band

We may assume $0<\eta\le1$. Since the linear generators at level $t$ give $h_{c_t}$, we have $c_t\le w$ by Pieri on any contributing summand. Let $T$ range over positive powers of two including one, and let
\[
 R_T=\lceil\sqrt{a/T}\rceil,\qquad
         N_T=\sum_{T\le t<2T,\ c_t\ge R_T} c_t .
\]
There is a $T$ with
\[
 \frac{\eta a}{16w}\le T\le\gamma a,\qquad
              N_T\ge\frac{8a}{R_T},\qquad
              T N_T\ge\frac{\eta^2 a^2}{1000 w},                   \tag{3}
\]
where $\gamma=(\eta/1000)^2$. Indeed bands below the left cutoff contain at most $\eta a/8$ linear generators and those above the right cutoff contain $o(a)$ by (1). The levels omitted in forming $N_T$ lose at most $\sqrt{aT}$ in each band. Bands failing the first lower bound on $N_T$ lose at most another $8\sqrt{aT}$ each. Their combined losses are bounded by $36\sqrt\gamma\,a$ by geometric summation. Finally, summing $1/T$ above the left cutoff shows that bands failing the last bound lose at most $32\eta a/1000$. In total this is less than $\eta a$. Take the first band satisfying (3).

## The injection

Fix this $T$ and abbreviate $R=R_T$. Shift all generators of types $\operatorname{Sym}^j V$ with $j\ge R$ up by $T$ levels. This costs at most $Tp/R\le T N_T/4$ in grade. For each level $T\le t<2T$ with $c_t\ge R$ replace the entire linear contribution there by **one generator** of type $\operatorname{Sym}^{c_t}V$ in the free slot at level
\[
                              d_0+t-T .
\]
The input is already a single copy of $\operatorname{Sym}^{c_t} V$ as a representation. There is no multiplication into an occupied type. The saving per such level is $t c_t-(d_0+t-T)\ge T c_t/2$, since $R\ge2$. The total net saving is at least $T N_T/4$. This proves (2) with $\xi_\eta=\eta^2/4000$.

Recovery uses the first $T$ slots of the higher types $j\ge R$. Each occupied slot identifies both $t$ and $c_t$. Clear those slots, restore exactly those linear powers and undo the shift. Distinct occupation lists with this $T$ therefore have distinct image lists. Keeping $T$ as a copy index costs at most $a$ copies, including all the input grades. Polynomial representations in external tensor factors are unaffected. This proves the lemma.

