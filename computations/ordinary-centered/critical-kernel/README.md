# Polarized products and ordinary Foulkes multiplicities

[Read the 14-page manuscript](output/pdf/Critical-kernel.pdf) · [Sections 1–6](Kernel.md) · [Sections 7–12](Next.md) · [Review and checks](REVIEW.md)

Research draft of 18 December 2026, developed with OpenAI Codex. The byline is blank for review. The arguments have undergone internal review and reproducible finite checks. Independent mathematical review and formal verification are pending. No priority claim is made.

## Proposed comparison

Let $b\ge a\ge2$ be integers and $\lambda$ a partition of $ab$. In characteristic zero the paper proposes the following partial result.

$$
ab-\lambda_1\le 2a+3 \quad\Longrightarrow\quad
 [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
$$

The quantity on the left counts boxes below the first row. There is no additional height bound. For example, at $(a,b)=(6,7)$ the partition $(27,12,2,1)$ is on the boundary and the multiplicities are $31$ and $35$.

**The unrestricted ordinary Foulkes conjecture remains open here.** The results concern multiplicities. They make no assertion that the canonical Foulkes–Howe map is injective.

## Two kernels

Let $V_j=\operatorname{Sym}^j V$ and let $R_n$ be the symmetric polynomial ring on $n$ vector arguments with sum zero, with symmetry under permutations of the arguments. Polarize a form of degree $n$ on these arguments and multiply by an element of $(R_n)_D$. The proposed kernel descriptions for this map on $V_n\otimes(R_n)_D$ are as follows.

| Degree | Sites | Kernel as a letter representation |
|---|---|---|
| $D=n$ | $n\ge4$ | $\bigwedge^2 V_n\oplus S_{(n,n)}V$ |
| $D=n+1$ | $n\ge6$ | $S_{(n+1,n)}V\oplus S_{(2n-2,2,1)}V$ |
| $D=n+1$ | $n=5$ | The previous row with an additional $S_{(7,4)}V$ |

Equation (15) in [the second part](Next.md) uses a **free** algebra of power sums. Its extra $h_nh_{n+1}$ is already lost on passing to the centered ring. Equation (14) gives an explicit three-letter relation which survives that passage. A separate binary calculation proves the comparison at this exceptional type.

## Reading and reproducing the argument

The [pairs and triples paper](../sparse-increments/output/pdf/Pairs-and-triples.pdf) supplies the comparison through $2a+1$, the quotient interpretation and the block tests. Its Section 7 asks the kernel question addressed in the present paper. The [arbitrary height argument](../sparse-increments/Comparison.md) covers another range and is independent of this extension.

Keep the sibling directories together. From this directory use Python 3.10 or newer, with assertions enabled.

~~~sh
python3 -B reproduce.py --jobs 3 --previous
~~~

The command verifies the SHA-256 manifest, replays seven programs here and runs the 21 checks from the two companion suites. Omit the last flag to run only the seven new programs. Proof checks use the Python standard library. The scripts compare the output with the supplied transcripts byte for byte. See the [review record](REVIEW.md) for which computations enter the proof.

The hash paths are relative to the parent directory. The optional reading copy builder uses ReportLab and TeX Live with the newpx fonts. After intentional edits, running reading_copy.py and then package.py rebuilds the PDF, manifest and portable review archive. Rebuilding the PDF can change its hash.
