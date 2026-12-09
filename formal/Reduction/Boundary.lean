import Reduction.Current
import Boundary.Exclusion

/-! Remaining estimates after accounting for the first quadratic correction. -/
namespace FixedRank
open Sample

def Sample.Unresolved {d : ℕ} (x : Sample d) : Prop := Beyond Outstanding x

theorem schur_iff_no_unresolved_escape :
    (∀ rank : ℕ, 0 < rank → SchurAsymptotic rank) ↔
      ∀ d : ℕ, ¬ Escape (Failing (@Unresolved d)) Sample.a r s := by
  rw [schur_iff_no_outstanding_escape]
  apply forall_congr'
  intro d
  have he : Failing (@Outstanding d) = Failing (@Unresolved d) :=
    failing_beyond (P:=@Outstanding d) (fun _ h => ⟨h.1.1,h.2⟩)
  rw [he]

theorem schur_of_unresolved_estimates (H : ∀ d, RestrictedEstimates (@Unresolved d)) :
    ∀ rank : ℕ, 0 < rank → SchurAsymptotic rank :=
  schur_iff_no_unresolved_escape.mpr fun d =>
    no_escape_of_restricted (fun _ h => h.1.1.1.1) (H d)

end FixedRank
#check FixedRank.schur_iff_no_unresolved_escape
#check FixedRank.schur_of_unresolved_estimates
#print axioms FixedRank.schur_iff_no_unresolved_escape
#print axioms FixedRank.schur_of_unresolved_estimates
