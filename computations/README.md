# Exact computations and computer-assisted arguments

| Degrees | Size | Partitions with at most ten rows | Strict | Equal | Violations |
|---|---:|---:|---:|---:|---:|
| $(10,15)$ | 150 | 128,005,367 | 128,002,147 | 3,220 | 0 |
| $(10,16)$ | 160 | 210,440,370 | 210,437,106 | 3,264 | 0 |

These are recorded exhaustive comparisons of ordinary Schur multiplicities. For more than ten rows the source multiplicity vanishes by the Pieri rule. The totals above count only partitions through ten rows. Code, bounds, verification methods and expected outputs are included for [the first case](ordinary-1015/full/README.txt) and [the second case](ordinary-1016/README.txt). Run the cases in that order, keeping the two directories as siblings. [Full reproduction instructions](ordinary-1016/REPRODUCE.txt) describe the compiler, dependencies, disk requirements and independent checks. The generated multi-gigabyte coefficient tables are omitted.

## Written arguments with finite checks

The following folders contain the original proof notes, scripts and expected transcripts. The finite checks can be replayed separately from assessing the deductions covering infinitely many degrees. These packages have not been formalized here as Lean theorems.

- [Ordinary Foulkes multiplicities and degree caps](ordinary-centered/README.md), including the [proposed bound of $3a$ boxes below the first row at every height](ordinary-centered/triple-degree/README.md), the [preceding degree](ordinary-centered/next-derivative/README.md), its [cap separation precursor](ordinary-centered/cap-separation/README.md), [three finite tests and a strict family](ordinary-centered/block-restriction/README.md), the [proposed comparison through $2a+3$ boxes below the first row](ordinary-centered/critical-kernel/README.md) and [height estimates](ordinary-centered/sparse-increments/README.md)
- [Two-row parity unimodality](two-row-parity/README.txt)
- [Three rows with third part 8](third-part-8/README.txt), [9](third-part-9/README.txt) and [10](third-part-10/README.txt)
- [Three rows with third parts 11 through 16](third-parts-11-16/README.txt)
- [Further families and propagation results in the degree-150 package](ordinary-1015/README.txt)

The degree-cap drafts have their own [reproduction commands](ordinary-centered/README.md#reproduction). The repository-wide quick check covers the earlier manifests and the two recorded exhaustive totals. A fresh exhaustive comparison requires the arithmetic reproduction steps.
