import TripleChart.Flip
import TripleChart.Realize
import TripleChart.Signed
import TripleChart.Frame
import TripleChart.Anchors
import TripleChart.OrbitEval
import TripleChart.Stable
import TripleChart.UniformForm
import TripleChart.Coordinates
import TripleChart.PureTerm
import TripleChart.Motion
import TripleChart.Survivors
import TripleChart.Invisible
import TripleChart.OrbitTest
import TripleChart.Exponential
import Lean.Util.CollectAxioms
#check FixedRank.TripleChart.atA
#print axioms FixedRank.TripleChart.atA
#check FixedRank.TripleChart.atB
#print axioms FixedRank.TripleChart.atB
#check FixedRank.TripleChart.atW
#print axioms FixedRank.TripleChart.atW
#check FixedRank.TripleChart.chart_other
#print axioms FixedRank.TripleChart.chart_other
#check FixedRank.TripleChart.chart_top
#print axioms FixedRank.TripleChart.chart_top
#check FixedRank.TripleChart.split_outer
#print axioms FixedRank.TripleChart.split_outer
#check FixedRank.TripleChart.Pair.outer
#print axioms FixedRank.TripleChart.Pair.outer
#check FixedRank.TripleChart.no_pair
#print axioms FixedRank.TripleChart.no_pair
#check FixedRank.TripleChart.lost
#print axioms FixedRank.TripleChart.lost
#check FixedRank.TripleChart.Good.free
#print axioms FixedRank.TripleChart.Good.free
#check FixedRank.TripleChart.outer_chart
#print axioms FixedRank.TripleChart.outer_chart
#check FixedRank.TripleChart.pair_form
#print axioms FixedRank.TripleChart.pair_form
#check FixedRank.TripleChart.dimension
#print axioms FixedRank.TripleChart.dimension
#check FixedRank.TripleChart.exponential
#print axioms FixedRank.TripleChart.exponential
#check FixedRank.TripleChart.cancel_missing
#print axioms FixedRank.TripleChart.cancel_missing
#check FixedRank.TripleChart.labels_small
#print axioms FixedRank.TripleChart.labels_small
#check FixedRank.TripleChart.pad_pos
#print axioms FixedRank.TripleChart.pad_pos
#check FixedRank.TripleChart.invisible
#print axioms FixedRank.TripleChart.invisible
#check FixedRank.TripleChart.detects_pow
#print axioms FixedRank.TripleChart.detects_pow
#check FixedRank.TripleChart.coord_const
#print axioms FixedRank.TripleChart.coord_const
#check FixedRank.TripleChart.moved
#print axioms FixedRank.TripleChart.moved
#check FixedRank.TripleChart.discarded
#print axioms FixedRank.TripleChart.discarded
#check FixedRank.TripleChart.orbit_lift
#print axioms FixedRank.TripleChart.orbit_lift
#check FixedRank.TripleChart.row_linear
#print axioms FixedRank.TripleChart.row_linear
#check FixedRank.TripleChart.orbit_test
#print axioms FixedRank.TripleChart.orbit_test
#check FixedRank.TripleChart.pure_term
#print axioms FixedRank.TripleChart.pure_term
#check FixedRank.TripleChart.unit
#print axioms FixedRank.TripleChart.unit
#check FixedRank.TripleChart.Lift.mul
#print axioms FixedRank.TripleChart.Lift.mul
#check FixedRank.TripleChart.Lift.pow
#print axioms FixedRank.TripleChart.Lift.pow
#check FixedRank.TripleChart.product
#print axioms FixedRank.TripleChart.product
#check FixedRank.TripleChart.single
#print axioms FixedRank.TripleChart.single
#check FixedRank.TripleChart.triple
#print axioms FixedRank.TripleChart.triple
#check FixedRank.TripleChart.odd_mul
#print axioms FixedRank.TripleChart.odd_mul
#check FixedRank.TripleChart.odd_sum
#print axioms FixedRank.TripleChart.odd_sum
#check FixedRank.TripleChart.below
#print axioms FixedRank.TripleChart.below
#check FixedRank.TripleChart.odd_detects
#print axioms FixedRank.TripleChart.odd_detects
#check FixedRank.TripleChart.reindex
#print axioms FixedRank.TripleChart.reindex
#check FixedRank.TripleChart.survivor
#print axioms FixedRank.TripleChart.survivor
#check FixedRank.TripleChart.lift_form
#print axioms FixedRank.TripleChart.lift_form

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`TripleChart).isPrefixOf mod.module then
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
  unless count == 15 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"TripleChart audit passed for {total} theorem declarations in {count} modules"
