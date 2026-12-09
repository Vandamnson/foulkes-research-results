import SitePad.Fibers
import SitePad.PurePad
import SitePad.Result
import Lean.Util.CollectAxioms
#check FixedRank.SitePad.uniform
#print axioms FixedRank.SitePad.uniform
#check FixedRank.SitePad.load_total
#print axioms FixedRank.SitePad.load_total
#check FixedRank.SitePad.card_pads
#print axioms FixedRank.SitePad.card_pads
#check FixedRank.SitePad.counts_extend
#print axioms FixedRank.SitePad.counts_extend
#check FixedRank.SitePad.pure_high
#print axioms FixedRank.SitePad.pure_high
#check FixedRank.SitePad.join_high
#print axioms FixedRank.SitePad.join_high
#check FixedRank.SitePad.padded_high
#print axioms FixedRank.SitePad.padded_high
#check FixedRank.SitePad.weight_eq
#print axioms FixedRank.SitePad.weight_eq
#check FixedRank.SitePad.padded_counts
#print axioms FixedRank.SitePad.padded_counts
#check FixedRank.SitePad.own
#print axioms FixedRank.SitePad.own
#check FixedRank.SitePad.supported
#print axioms FixedRank.SitePad.supported
#check FixedRank.SitePad.result
#print axioms FixedRank.SitePad.result

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`SitePad).isPrefixOf mod.module then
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
  unless count == 3 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"SitePad audit passed for {total} theorem declarations in {count} modules"
