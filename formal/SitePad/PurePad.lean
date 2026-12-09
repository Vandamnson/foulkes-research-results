import ColumnGrid.Transport

/-! Adjoin a set of padding sites carrying only the first letter.
Their contribution to the highest weight is concentrated in row one. -/
namespace FixedRank.SitePad
open Finset Radial Radial.Words
noncomputable section

/-- The single-word tensor on an arbitrary finite set of sites. -/
def spike {β : Type} [Fintype β] {d : ℕ} (w : Word β d) : Space β d :=
  fun v => if v = w then 1 else 0

theorem pure_high (β : Type) [Fintype β] [DecidableEq β] (d : ℕ) :
    RawHighest (pureRow (Fintype.card β) d) (spike (fun _ : β => (0 : Ix d))) := by
  let z : Word β d := fun _ => 0
  change RawHighest _ (spike z)
  constructor
  · intro i
    funext w
    rw [E_apply,Pi.smul_apply,smul_eq_mul,pureRow_apply]
    by_cases hw : w = z
    · subst w
      by_cases hi : i = 0
      · subst i
        have hu (s : β) : Function.update z s (0 : Ix d) = z := Function.update_eq_self s z
        have ht (s : β) : (if z s = 0 then spike z (Function.update z s 0) else 0) =
            spike z z := by rw [ite_eq_left (show z s = 0 from rfl),hu]
        rw [ite_eq_left (rfl : (0 : Ix d) = 0)]
        simp only [ht,sum_const,card_univ,nsmul_eq_mul]
      · have hn (s : β) : z s ≠ i := Ne.symm hi
        simp [hi,hn]
    · rw [show spike z w = 0 by simp [spike,hw],mul_zero]
      apply sum_eq_zero
      intro s _
      by_cases hs : w s = i
      · rw [ite_eq_left hs,← hs,Function.update_eq_self]
        simp [spike,hw]
      · exact ite_eq_right hs
  · intro i j hij
    funext w
    rw [E_apply,Pi.zero_apply]
    apply sum_eq_zero
    intro s _
    have hn : Function.update w s j ≠ z := by
      intro he
      have hj : j = 0 := (Function.update_self s j w).symm.trans (congrFun he s)
      exact (lt_of_le_of_lt (Fin.zero_le i) hij).ne hj.symm
    simp [spike,hn]

theorem join_high {α β : Type} [Fintype α] [Fintype β] [DecidableEq α] [DecidableEq β]
    {d : ℕ} {l p : Shape d} {f : Space α d} {g : Space β d}
    (hf : RawHighest l f) (hg : RawHighest p g) : RawHighest (l+p) (joinSites f g) := by
  constructor
  · intro i
    rw [E_joinSites,hf.1 i,hg.1 i]
    funext w
    simp only [joinSites,Pi.add_apply,Pi.smul_apply,smul_eq_mul,Nat.cast_add]
    ring
  · intro i j hij
    rw [E_joinSites,hf.2 i j hij,hg.2 i j hij]
    funext w
    simp [joinSites]

theorem padded_high {α : Type} [Fintype α] [DecidableEq α]
    (β : Type) [Fintype β] [DecidableEq β] {d : ℕ} {l : Shape d} {f : Space α d}
    (hf : RawHighest l f) :
    RawHighest (l + pureRow (Fintype.card β) d)
      (joinSites f (spike (fun _ : β => (0 : Ix d)))) :=
  join_high hf (pure_high β d)

end
end FixedRank.SitePad
