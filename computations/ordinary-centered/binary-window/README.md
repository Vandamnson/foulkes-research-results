# Missing rows and the second row in ordinary Foulkes multiplicities

[Seven-page paper](output/pdf/Window.pdf) · [Proof](Window.md) · [Internal review](REVIEW.md)

Byline-free research draft of 21 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification are pending. The unrestricted ordinary conjecture remains open here.

## Finite result

For $\lambda=(A,B,\nu)\vdash ab$ with $b>a$ and $4\le L=\ell(\lambda)\le a$, put $q=\lambda_3$, $h=a-L$ and $m=b-L$. Take any even $2\le r\le q$. Pad the rows with zeros through $b$ and let $D=\sum_{j=3}^b|\lambda_j-r|$.

[Theorem 1](Window.md#1-a-finite-criterion) proposes the ordinary comparison if

* $r+2(q-r)+D+2{\bf1}_{r=2}\le a$,
* $B>q+am$ or at least $m$ lower rows equal $q$,
* $A-B\ge\lfloor(h+m)^2/4\rfloor$ or $b-a$ is even.

For $a=13$, $b=14$, $\lambda=(120,43,3,2^8)$, the [two calculations](Window.md#7-a-strict-comparison-and-a-negative-intermediate-coefficient) give ordinary multiplicities $1{,}040{,}100$ and $3{,}792{,}950$. A different example has a negative coefficient in a virtual intermediate character. That layer cancels in the comparison.

## A consequence for growing width

[Corollary 2](Window.md#1-a-finite-criterion) allows $D\le\epsilon a$ with an absolute positive constant when $m\le a/(10^9(\log a)^2)$ and $a$ is sufficiently large. This consequence permits any positive integer reference width and arbitrary second row. For $r\ge(\log a)^2$ the bound on $m$ follows from the linear allowance after decreasing $\epsilon$. There is no restriction on the number of nonzero rows changed. The constants and onset in the corollary are implicit. See also the complementary [column splitting argument](../column-splitting/README.md).

## Reproduction

From this directory, run the following with Python 3.10 or later and assertions enabled.

~~~sh
python3 -B reproduce.py
~~~

The script checks [the hashes](SHA256SUMS) and reproduces three records.

* [Incidence calculation](incidence.py) tests 49 layers and compares 257 ordinary multiplicity pairs in the stated range. See [output](incidence.txt).
* [Gaussian differences](gaussian.py) checks all adjacent differences through $d=40$ and a separate string calculation through $d=8$. See [output](gaussian.txt).
* [Endpoints](endpoints.py) tests the shuffle restrictions and the arithmetic threshold. A second character calculation reproduces both examples of Section 7 using the transposed tail at reference width zero. See [output](endpoints.txt).

Keep the shared modules in their repository locations. The incidence check uses [mixed](../common-roots/mixed.py), [cluster](../common-roots/cluster.py), [weights](../common-roots/weights.py) and [full](../common-roots/full.py). The endpoint calculation uses [the subset formula](../fixed-columns/characters_fixed.py) and [shared character routines](../sum-bound/characters.py). These checks do not establish the geometric or asymptotic results.

To rebuild the PDF, use `python3 -B reading_copy.py` with pdfLaTeX, ReportLab and the [shared template](../sparse-increments/reading_copy.py). The recorded hash refers to the PDF built in the original environment.
