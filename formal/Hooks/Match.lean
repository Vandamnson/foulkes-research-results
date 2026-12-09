import Hooks.Extract
import Hooks.Profile
import Hooks.ProfileSign
import Hooks.LabelCard

/-! At minus one all surviving compressed configurations have the
same sign, which cancels the sign of the column extraction. -/
namespace FixedRank.Hooks
open Radial.Words Finset
noncomputable section

abbrev Survivors (a b : ℕ) (x y : ℤ) (k : ℕ) :=
  {s : PaletteConfig a b x y k 1 // Clean s.val}

theorem profile_total {a b k : ℕ} {x y : ℤ} (s : PaletteConfig a b x y k 1) :
    s.val.sum 2 = k := by
  have he := s.property.2.2.2.2
  change (∑ i : Fin 1, s.val.sum i.succ.succ) = k at he
  rw [Fintype.sum_unique] at he
  exact he

theorem column_survivors (a b : ℕ) (x y : ℤ) (k : ℕ) :
    column a b k x y = (Nat.card (Survivors a b x y k) : ℤ) := by
  classical
  let _ := paletteConfig_finite a b x y k 1
  let _ := Fintype.ofFinite (PaletteConfig a b x y k 1)
  refine column_count a b x y k (fun s : PaletteConfig a b x y k 1 => profilePoly s.val)
    (fun s => Clean s.val) ?_ ?_
  · intro d
    rw [profile_card,Nat.cast_sum]
    apply sum_congr rfl
    intro u _
    rw [profilePoly_nat,ProfileLabel,prodLabel_card]
  · intro s
    rw [profilePoly_neg,profile_total]

end
end FixedRank.Hooks
