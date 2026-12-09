import Transition.Restriction

/-! Restrict the domain of the original four estimates without assuming
any estimates on the excluded part. -/
namespace FixedRank.Transition
open Sample Allocation
variable {d : ℕ}

def Remaining (P : Sample d → Prop) (x : Sample d) : Prop :=
  P x ∧ (x.a < x.belowTwo * (3 * (width d + 5)) ∨ LargeSecond x)

theorem restrict_remaining {P : Sample d → Prop} (hp : ∀ x, P x → x.Admissible) :
    (¬ Escape (Failing P) Sample.a r s) ↔
      ¬ Escape (Failing (Remaining P)) Sample.a r s := by
  obtain ⟨N,hN⟩ := residual d
  apply restrict_escape
  refine ⟨N,?_⟩
  intro x hx
  constructor
  · rintro ⟨h,bad⟩
    refine ⟨⟨h,?_⟩,bad⟩
    exact or_iff_not_imp_left.mpr fun hle => hN x (hp x h) hx bad (le_of_not_gt hle)
  · exact fun h => ⟨h.1.1,h.2⟩

theorem no_escape_of_remaining {P : Sample d → Prop} (hp : ∀ x, P x → x.Admissible)
    (h : RestrictedEstimates (Remaining P)) : ¬ Escape (Failing P) Sample.a r s :=
  (restrict_remaining hp).mpr (no_escape_of_restricted (fun x hx => hp x hx.1) h)

end FixedRank.Transition
