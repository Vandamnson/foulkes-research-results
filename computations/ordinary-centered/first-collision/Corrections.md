# A cancellation between the two degree limits

Research note. Use the notation of [the comparison through $3a$](../triple-degree/Comparison.md). We compute ordinary multiplicities in characteristic zero. No hypothesis on the rank of any polarization enters this calculation.

## 1. Exact expansion at every degree

Write $H=\sum_{q\ge0}h_q$, $H_{\ge c}=\sum_{q\ge c}h_q$ and $W=\sum_{q\ge0}(-1)^q e_q$. Use $I_j=W h_j[H]$, with $I_j=0$ for $j<0$ and $I_0=W$. For $j\ge1$ this is the character series of the invariant ring of $j$ centered sites. Write $\Delta_j=I_j-I_{j-1}$ for $j\ge1$. We use products of series degree by degree.

For a legal padded partition $(mc-L,\mu)$ with $|\mu|=L$, the ordinary multiplicity is the $s_\mu$ coefficient of
\[
          W h_m[H-H_{\ge c+1}]
          =\sum_{i=0}^m(-1)^i e_i[H_{\ge c+1}] I_{m-i}.            \tag{1}
\]
The left side is the first-row Weyl extraction from [cap separation, Section 2](../cap-separation/Separation.md). The right side follows by multiplying the generating series for symmetric powers of $H$ by the inverse series for $H_{\ge c+1}$.

For $p=a$, $n=p+1$ and $B=H_{\ge n}$, the difference of the adjacent multiplicities $M_{n,p}-M_{p,n}$ is therefore the coefficient of
\[
  \sum_{i=0}^n(-1)^i
       \big(e_i[B] I_{n-i}-e_i[B-h_n] I_{p-i}\big).               \tag{2}
\]
For $i\le p$ each summand inside the parentheses can be rearranged as
\[
        e_i[B-h_n]\Delta_{n-i}
       +\sum_{j=1}^{i}e_j[h_n]e_{i-j}[B-h_n]I_{n-i}.
\]
In particular the $i=2$ positive term is exactly
\[
     e_2[B-h_n]\Delta_{p-1}
        +\big(e_2[h_n]+h_n H_{\ge n+1}\big)I_{p-1}.                \tag{3}
\]
The remaining centered coefficient here is on $p-1$ sites even though the two marked sites of the inner calculation would separately leave only $p-2$.

## 2. The first two corrections

Let $p\ge6$, $L\le3p+2$ and suppose the two adjacent shapes are legal. In (2) the terms with $i\ge3$ start at $3n=3p+3$. The first term in (3) starts at $2(n+1)+p-1=3p+3$ since $\Delta_{p-1}$ has minimum degree $p-1$. Write $P$ for the free character series on generators of degrees at least two, and define
\[
 B_0=\Delta_n-\sum_{q\ge n}h_q\Delta_p-h_n I_{p-1}
                  +\big(e_2[h_n]+h_n H_{\ge n+1}\big)P .
\]
This is the expression obtained from the two separate formulas in the preceding degree. In (3), $I_{p-1}$ still equals $P$ through degree $p-1$. It first differs at degree $p$, by $-h_p$. Consequently the adjacent difference is given by
\[
 \begin{cases}
  [s_\mu] B_0 & L\le3p+1,\\
  [s_\mu](B_0-e_2[h_n]h_p) & L=3p+2 .
 \end{cases}                                                       \tag{4}
\]

One can see the cancellation at $3p+1$ directly when diagonal padding is legal. Counting the two forbidden outer degrees separately makes the correction $+e_2[h_n]h_{p-1}$ necessary in $K_n$. In the inner increment the two marked sites leave $p-2$ positions. Replacing the free degree $p-1$ by $I_{p-2}(p-1)=P_{p-1}-h_{p-1}$ gives the very same positive correction in $C_n$. These disappear in $K_n-C_n$. At $3p+2$ the common correction is
\[
         e_2[h_n]s_{(p-2,2)}+h_n h_{n+1}h_{p-1}.
\]
This uses $\Delta_{p-1}(p)=s_{(p-2,2)}$ from the positive profiles. The inner increment additionally gains $e_2[h_n]h_p$, as in (4).

The [direct check](corrections.py) compares (4) with grouped Newton counts on [1,698 tails](corrections.txt) including the preceding layer. Both individual increments are tested whenever the diagonal is legal, in 1,689 instances. This is a test of identities. Even the unchanged expression at $3p+1$ needs a new estimate, because the [first derivative](Transfer.md) has an additional kernel there.
