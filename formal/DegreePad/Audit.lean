import DegreePad.Spread
import DegreePad.Match
import DegreePad.Balance
import DegreePad.Degrees
import DegreePad.Fill
import Lean.Util.CollectAxioms
#check FixedRank.DegreePad.stubs
#print axioms FixedRank.DegreePad.stubs
#check FixedRank.DegreePad.spread
#print axioms FixedRank.DegreePad.spread
#check FixedRank.DegreePad.apart
#print axioms FixedRank.DegreePad.apart
#check FixedRank.DegreePad.pairing
#print axioms FixedRank.DegreePad.pairing
#check FixedRank.DegreePad.base_sum
#print axioms FixedRank.DegreePad.base_sum
#check FixedRank.DegreePad.total_large
#print axioms FixedRank.DegreePad.total_large
#check FixedRank.DegreePad.color_small
#print axioms FixedRank.DegreePad.color_small
#check FixedRank.DegreePad.pad_exists
#print axioms FixedRank.DegreePad.pad_exists
#check FixedRank.DegreePad.hit_sum
#print axioms FixedRank.DegreePad.hit_sum
#check FixedRank.DegreePad.sum_mask
#print axioms FixedRank.DegreePad.sum_mask
#check FixedRank.DegreePad.mask_le
#print axioms FixedRank.DegreePad.mask_le
#check FixedRank.DegreePad.sum_probe
#print axioms FixedRank.DegreePad.sum_probe
#check FixedRank.DegreePad.column_le
#print axioms FixedRank.DegreePad.column_le
#check FixedRank.DegreePad.probe_le
#print axioms FixedRank.DegreePad.probe_le
#check FixedRank.DegreePad.pad_ne
#print axioms FixedRank.DegreePad.pad_ne
#check FixedRank.DegreePad.fill
#print axioms FixedRank.DegreePad.fill
#check FixedRank.DegreePad.filled_bound
#print axioms FixedRank.DegreePad.filled_bound

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`DegreePad).isPrefixOf mod.module then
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
  unless count == 5 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"DegreePad audit passed for {total} theorem declarations in {count} modules"
