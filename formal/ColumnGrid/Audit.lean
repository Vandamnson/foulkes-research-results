import ColumnGrid.Detect
import ColumnGrid.Support
import ColumnGrid.Tensor
import ColumnGrid.Transport
import Lean.Util.CollectAxioms
#check FixedRank.ColumnGrid.detects
#print axioms FixedRank.ColumnGrid.detects
#check FixedRank.ColumnGrid.dimension
#print axioms FixedRank.ColumnGrid.dimension
#check FixedRank.ColumnGrid.wedge_perm
#print axioms FixedRank.ColumnGrid.wedge_perm
#check FixedRank.ColumnGrid.wedge_support
#print axioms FixedRank.ColumnGrid.wedge_support
#check FixedRank.ColumnGrid.wedge_iff
#print axioms FixedRank.ColumnGrid.wedge_iff
#check FixedRank.ColumnGrid.wedge_injective
#print axioms FixedRank.ColumnGrid.wedge_injective
#check FixedRank.ColumnGrid.wedge_lt
#print axioms FixedRank.ColumnGrid.wedge_lt
#check FixedRank.ColumnGrid.wedge_unique
#print axioms FixedRank.ColumnGrid.wedge_unique
#check FixedRank.ColumnGrid.wedge_forced
#print axioms FixedRank.ColumnGrid.wedge_forced
#check FixedRank.ColumnGrid.wedge_even
#print axioms FixedRank.ColumnGrid.wedge_even
#check FixedRank.ColumnGrid.bundle_word_update
#print axioms FixedRank.ColumnGrid.bundle_word_update
#check FixedRank.ColumnGrid.bundle_update
#print axioms FixedRank.ColumnGrid.bundle_update
#check FixedRank.ColumnGrid.E_bundle
#print axioms FixedRank.ColumnGrid.E_bundle
#check FixedRank.ColumnGrid.bundle_high
#print axioms FixedRank.ColumnGrid.bundle_high
#check FixedRank.ColumnGrid.columns_high
#print axioms FixedRank.ColumnGrid.columns_high
#check FixedRank.ColumnGrid.make_grid
#print axioms FixedRank.ColumnGrid.make_grid
#check FixedRank.ColumnGrid.counts_grid
#print axioms FixedRank.ColumnGrid.counts_grid
#check FixedRank.ColumnGrid.direct
#print axioms FixedRank.ColumnGrid.direct

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`ColumnGrid).isPrefixOf mod.module then
      count := count + 1
      let mut localCount : Nat := 0
      for c in data.constants do
        if c.isAxiom then throwError "Project axiom {c.name}"
        if c.isTheorem then
          for dep in ← collectAxioms c.name do
            unless #[`propext, `Classical.choice, `Quot.sound].contains dep do
              throwError "Unexpected dependency {dep} in {c.name}"
          total := total + 1
          localCount := localCount + 1
      logInfo m!"Audited {mod.module}, {localCount} theorem declarations"
  unless count == 4 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"ColumnGrid audit passed for {total} theorem declarations in {count} modules"
