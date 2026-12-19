# Ordinary Foulkes comparison through $3a-1$ boxes below the first row

[Read the 16-page draft](output/pdf/One-more-box.pdf) · [Main proof](Comparison.md) · [Review and checks](REVIEW.md)

18 December 2026. Research draft developed with OpenAI Codex. The byline is left blank for review. Independent mathematical review and Lean verification are pending. No priority claim is made.

## Proposed result

For $b\ge a\ge1$ in characteristic zero, write $L=ab-\lambda_1$ for the number of boxes below the first row of $\lambda\vdash ab$. The proposed comparison at every height is

$$
             L\le3a-1\quad\Longrightarrow\quad
             [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].
$$

The [previous manuscript](../cap-separation/Separation.md), cited as S, treats $L\le3a-2$. The extension concerns the next degree $L=3a-1$. For example, for $(a,b)=(9,10)$ the multiplicity of $(64,11,8,7)$ increases from $11{,}373$ to $17{,}463$. The [calculation](allocation.txt) also gives the two individual increments.

The unrestricted conjecture remains open in this work. This argument uses ordinary multiplicities and makes no claim about the canonical Foulkes–Howe map.

## Guide to the proof

| Part | Purpose |
|---|---|
| [A. Comparison](Comparison.md) | Compare the two increments at a fixed tail for $a\ge9$. Check the remaining small degrees by exact enumeration. |
| [B. Derivative](Next.md) | Extend the first derivative kernel to coefficient degree $2n-4$ and the symmetric double polarization to excess $n-4$. |
| [C. Four free sites](Four.md) | Add a fourth position in the separation argument. Symmetry in the last two positions reduces the required degree cutoff by one. |
| [D. Explicit class](Obstruction.md) | Construct a nonzero class of shape $(p-1,p-2)$ killed by every partial polarization test on $p-2$ sites. |
| [E. Exact loss](Detection.md) | For $p\ge9$, identify the whole loss as one copy of that shape. Use two equal high degrees to replace it in the adjacent comparison. |

The last two parts address the main obstruction. Simply extending the detection lemma of S by one degree would give a false statement. The proposed proof uses an additional family at distinguished degree $p+1$ to compensate for the missing copy at degree $p+2$. At the first later step the missing copy and the two-row demand have disjoint support.

## Reproduction

With Python 3.10 or newer, run the following from this directory with assertions enabled. Keep the sibling directories in the published tree.

~~~sh
python3 -B reproduce.py --jobs 2
~~~

The script checks the manifest and reruns twelve standard-library calculations. Use the default of one job to reduce simultaneous resource use. The transfer ranks and orbit calculations can take several minutes. The [review record](REVIEW.md) lists the ranges, exact counts and limits. Only the [small-degree enumeration](finite.py) is needed as a finite step in the new proof.

* Use `--hashes-only` for a fast integrity check.
* Add `--extended` for a thirteenth check covering the larger orbit calculations on macOS or Linux with a C++17 compiler. Running `python3 -B extended.py --python` gives the same calculation using only Python and can take much longer.
* The [previous proof package](../cap-separation/README.md) has its own ten checks.

The PDF is included. To rebuild the reading copy with ReportLab and TeX Live with New PX fonts, then refresh the manifest and portable archive, run the following in a working copy.

~~~sh
python3 -B reading_copy.py
python3 -B package.py
~~~

The archive is written to the parent directory. It includes the previous paper and its check files. PDF metadata can change the byte hash on rebuilding.
