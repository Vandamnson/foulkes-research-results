import Hooks.Tighten
import Quadratic.Proof

/-! Joint reduction to all remaining comparisons. This statement records
the open obligations explicitly. -/
namespace FixedRank
open Sample

def Sample.Outstanding {d : ℕ} (x : Sample d) : Prop :=
  x.Remaining ∧ 2*x.a + 3 ≤ mass (tail x.l) + x.s ∧ 2 ≤ x.s

theorem schur_iff_no_outstanding_escape :
    (∀ rank : ℕ, 0 < rank → SchurAsymptotic rank) ↔
      ∀ d : ℕ, ¬ Escape (Failing (@Outstanding d)) Sample.a r s := by
  rw [schur_iff_no_remaining_escape]
  apply forall_congr'
  intro d
  have he : Failing (@Remaining d) = Failing (@Outstanding d) :=
    failing_restriction (P:=@Remaining d) (fun _ h => h.1.1)
  rw [he]

theorem schur_of_outstanding_estimates (H : ∀ d, RestrictedEstimates (@Outstanding d)) :
    ∀ rank : ℕ, 0 < rank → SchurAsymptotic rank :=
  schur_iff_no_outstanding_escape.mpr fun d =>
    no_escape_of_restricted (fun _ h => h.1.1.1) (H d)

end FixedRank
#check FixedRank.schur_iff_no_outstanding_escape
#check FixedRank.schur_of_outstanding_estimates
#print axioms FixedRank.schur_iff_no_outstanding_escape
#print axioms FixedRank.schur_of_outstanding_estimates
