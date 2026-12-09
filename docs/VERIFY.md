# Reproducing the checks

## Inspect the Lean results

Install Lean through elan and put its `lake` and `lean` executables on your path. From the repository root, run

```sh
lake exe cache get
lake build ResearchResults
lake env lean -DwarningAsError=true ResearchResults.lean
```

The toolchain file selects **Lean 4.34.1**. The Lake manifest pins mathlib and its dependencies. The 63 required OpenAI Lean modules are [included with their license](../third_party/README.md). No separate checkout of the original investigation is needed. The entry point imports the proofs, prints the selected statements, and asks Lean to report the axioms of five headline declarations.

For a smaller build, name a module explicitly. For example, `lake build +Hooks.Finish` checks the small-third-part theorem and its imports. To rebuild all source and audit modules in the historical snapshot, use `lake build FixedRankSources`. The full development is substantially larger than a single example.

For a memory-constrained machine, the serial builder compiles one Lean module and one worker at a time. It uses the installed mathlib artifacts and starts a fresh output tree for the project sources. After fetching the mathlib cache, run

```sh
python3 scripts/build-serial.py --plan CubicTail.CubicBand
python3 scripts/build-serial.py CubicTail.CubicBand
```

Use `ResearchResults` instead of `CubicTail.CubicBand` for the full selection. The [module list](../verification/headline-modules.txt) records its local dependency closure. Historical scripts under `formal/` preserve the original build workflow and paths. The commands above use the standalone repository layout.

## Check the deposited evidence without Lean

```sh
python3 -B scripts/check.py
```

This verifies the archived file manifests, hashes all vendored sources, sums the independent degree-150 comparison by row count, and checks the degree-160 manifest chain, dimensions, characters and comparison totals. It requires Python 3 and runs offline. The [recorded output](../verification/package-checks.txt) is included. To regenerate the exhaustive coefficient tables, follow the [case instructions](../computations/ordinary-1016/REPRODUCE.txt).

## What was checked

- The original checkpoint contains 1,122 Lean files, including generated audit and reference modules. Its [verification records](../formal/verification/) and [SHA-256 manifest](../formal/verification/SHA256SUMS) are preserved. The original verification used a fresh core build and incremental extension builds. The last stage was SitePad at checkpoint 97.
- The theorem guide covers only the ranges in the formal statements. The definition of the full conjecture, and reductions taking unproved estimates as hypotheses, are distinguished from unconditional conclusions.
- Manifest verification checks file identity. Lean checks formal statements. Translating those statements to ordinary Schur multiplicities uses the project's [character model](../formal/FixedRank/Coefficients.lean) and [Schur expansion](../formal/FixedRank/Expansion.lean).

## Checks run while preparing this repository

A clean local Git clone reproduced [the package check output](../verification/package-checks.txt) and the [827-module dependency list](../verification/headline-modules.txt). Both the regular Lake build and the serial builder compiled `FixedRank.Exhaustion` from source.

Using Lean 4.34.1 with warnings treated as errors, we also recompiled `BoundedGain.Bulk`, `LargeGap.Coincidence`, and `CubicTail.CubicBand` from the deposited source. Their imports used the previously built dependency artifacts from the audited project. This check did not rebuild all 1,122 Lean files or regenerate the large coefficient tables.

Finally, `ResearchResults.lean` passed with warnings treated as errors using those three fresh module builds and the earlier audited imports. The [Lean transcript](../verification/ResearchResults.log) prints the statements. For each of the five selected theorems the axiom list is exactly `propext`, `Classical.choice`, and `Quot.sound`. None of the five depends on `sorryAx` or a project-specific axiom.
