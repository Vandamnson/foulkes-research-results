# Adding sites in the ordinary Foulkes comparison

[Six-page reading copy](output/pdf/Adding-sites.pdf) · [Proof](Comparison.md) · [Internal review](REVIEW.md)

18 December 2026. Research draft developed with OpenAI Codex, with the byline left blank for review. Independent mathematical review and Lean verification are pending. The unrestricted characteristic-zero conjecture remains open in this work.

For $b\ge a\ge2$ and $\lambda\vdash ab$, write $h=\ell(\lambda)$. The proposed finite theorem is

$$
    \lambda_2+\lambda_3\le a+h
          \quad\Longrightarrow\quad
          [s_\lambda] h_a[h_b]\le [s_\lambda]h_b[h_a].
$$

In particular, if $\lambda_2=a+s$ with $s>0$, the hypothesis is $\lambda_3\le h-s$. The number and lengths of the lower rows can vary subject to this inequality and the partition conditions. At $b=a+1$ and every odd $a\ge5$ the proof gives strict comparison with positive source for $(3a-3,a+1,(a-1)^{a-2})$. Here $ab-\lambda_1=a^2-2a+3$. This reaches a different range from the [redistribution proof](../redistribution/Comparison.md).

## What the transfer does

Hold the partition below the first row fixed. Take the difference of multiplicities in the number of sites and then in the cap at each site, writing $B(i,j)$ for that mixed difference. The ordinary comparison is a sum of comparisons of $B(i,j)$ with $B(j,i)$ for $i>a\ge j$. The proof covers each term whenever $\lambda_2+\lambda_3<i+j$, as well as all $j<h$.

If one site has degree $i$ and every other degree is less than $j$, remove that site. The remaining equation on $j-1$ positive sites treats constants as zero. Differentiating the donor of degree $i$ and multiplying by a linear site preserves this equation. Repeating $i-j$ times gives an injection with the new donor of degree $j$ and $i-1$ positive sites. Sections 3 and 4 prove that the input detects the required quotient and that the output lifts to the actual multiplicity. Section 7 isolates a remaining sum with at least two large degrees. A concrete example shows why the detection argument alone cannot be applied beyond its hypotheses.

The proof includes its translation and lifting calculations. The [earlier lifting argument](../sparse-increments/Sparse.md#6-the-capped-quotient) discusses the connection with Xuyang Peng's increment method. The proof here needs a second-cohomology bound as well. No rank assertion about the canonical map is used.

## Reproducing the checks

Use Python 3.10 or later with assertions enabled. Both calculations use the standard library. Run in this directory with the pipeline exit status checked.

~~~sh
set -e
set -o pipefail
python3 -B mixed.py | diff -u mixed.txt -
python3 -B singleton.py | diff -u singleton.txt -
shasum -a 256 -c SHA256SUMS
~~~

[Full characters](mixed.py) uses the entire padded partitions and a Weyl alternant. The [record](mixed.txt) includes the strict family at $a=5,7$. [Bracket matrices](singleton.py) independently constructs the translation kernels on positive sites and applies the transfer in them over the rationals. Its [record](singleton.txt) includes three examples with a second large degree. Neither check proves the uniform result.

To rebuild the PDF use Python with ReportLab and run `python3 -B reading_copy.py`. This uses TeX Live and the shared [typesetting header](../sparse-increments/reading_copy.py). The manuscript contains all of the mathematical arguments needed beyond standard representation theory.
