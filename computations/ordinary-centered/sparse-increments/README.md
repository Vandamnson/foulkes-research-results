# Pairs, triples and ordinary Foulkes multiplicities

Research drafts dated 18 December 2026, prepared with OpenAI Codex. The bylines are blank for review. The arguments have had an internal mathematical and computational check. Independent mathematical review and formal verification are pending. No priority claim is made.

For $b\ge a\ge2$, $\lambda\vdash ab$, put $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$ in characteristic zero. The question is whether $S\le T$. No statement of injectivity of the canonical map is needed. The unrestricted ordinary conjecture remains open here.

## The finite comparison

Start with [Foulkes multiplicities by pairs and triples](output/pdf/Pairs-and-triples.pdf) or its [editable source](Blocks.md). It gives a proposed proof of the ordinary comparison for

\[
                       ab-\lambda_1\le 2a+1 .
\]

The argument uses all heights and includes adjacent degrees. The five-site base case of the induction is given as explicit integer determinants in Appendix C. The proof of the theorem uses Sections 1 to 4 and Appendices A and C. Sections 5 and 6 give a strict family. For $a\ge10^6$, $b>a$ and $t=\lfloor \sqrt a/10\rfloor$, the proposed gap is at least $2^t$ for
\[
       \lambda=(ab-2a,2a-|\nu|,\nu),\qquad
             \ell(\nu)\le t,\qquad 2\le\nu_1\le t .
\]
Even parts of $\nu$ also give a positive source. Section 7 derives the exact correction at $ab-\lambda_1=2a+2$. Two submodules necessarily vanish under the map at this degree. The [one-weight test](Critical.md) verifies that these are the entire kernel for $4\le n\le7$, where $n=a+1$, and in at most three letters for $n=8,9$. It remains to decide whether more are lost in general or, if so, whether the extra quotient dimensions cover them.

## Removing the height restriction

The second paper, [Ordinary Foulkes multiplicities at arbitrary height](output/pdf/Sparse-increments.pdf), combines the three editable notes [Comparison](Comparison.md), [Sparse](Sparse.md) and [Surplus](Surplus.md). This is a different range. It gives eventual comparison for any sequence with $a\to\infty$, $b\ge a$ and, for some fixed $K\ge1$,

\[
                    \lambda_2=O(a),\qquad \lambda_{K+2}=o(a).
\]

No lower bound on the height is required. The explicit theorem with $2\le k\le B$, $B\ge4096$ and $a\ge B^{2000}$ is in Part I. The onset is very large. The proof uses the companion [separated coordinate argument](../separated-coordinate/Projection.md) and its [reading copy](../separated-coordinate/output/pdf/Separated-coordinate.pdf). For $k=1$ it invokes the earlier [distributed shear proof](../distributed-shear/Comparison.md), also included as a [reading copy](../distributed-shear/output/pdf/Distributed-shear.pdf). The finite paper is self-contained and has neither dependency.

## Reproduction

Read the [internal review](REVIEW.md) for the evidence and its limitations. Extract the full archive, keeping the sibling directories in place. From the directory containing this file run

~~~sh
python3 -B reproduce.py --jobs 3 --previous
~~~

Python 3.10 or newer with assertions enabled is sufficient. The command verifies all files against the manifest, replays twelve new scripts and also runs the separated coordinate checks. Omit the last flag to run just the new computations. The distributed shear proof is included for reference, and its separate historical test suite is outside this archive. The hash paths are relative to the parent directory named ordinary-centered.

The recorded outputs use integer arithmetic or the indicated prime. The only probabilistic choices are deterministic seeded test samples. Regenerating the reading copies with reading_copy.py requires ReportLab and TeX Live with newpx fonts. That step is separate from the proof computations and changes the PDF hashes. Running package.py after intentional edits updates the current manifest and review ZIP.
