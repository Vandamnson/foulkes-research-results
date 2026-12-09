import CapSlice.Rank
import CapSlice.Restore
import FixedRank.Narrow

/-! A rank formula for one step in the inner degree. -/
namespace FixedRank.CapSlice
open Radial Radial.Words Module
noncomputable section
variable {a b d : ℕ}

theorem divide_surjective (a b : ℕ) (p : Exponent (d+1)) :
    Function.Surjective (divide a b p) := by
  intro g
  let f : (gridAction (a+1) (b+1) (d+1)).highest (shift (a+1) p) :=
    ⟨⟨⟨restore g.val.val.val,restore_invariant _⟩,restore_weight p _ g.val.property⟩,
      fun i j hij => Subtype.ext (restore_highest _ g.val.val.property i j hij
        (congrArg Subtype.val (g.property i j hij)))⟩
  have hf : f ∈ LinearMap.ker (probe a (b+1) (shift (a+1) p)) := by
    rw [LinearMap.mem_ker]
    apply Subtype.ext
    apply Subtype.ext
    funext w
    rw [probe_apply]
    apply restore_missing _ _ 0
    simp [row,insertOne,hist,Multiset.count_replicate]
  exact ⟨⟨f,hf⟩,Subtype.ext (Subtype.ext (Subtype.ext (cut_restore _ g.val.val.property)))⟩

theorem cap_exact (a b : ℕ) (p : Exponent (d+1)) :
    finrank ℂ ((gridAction (a+1) (b+1) (d+1)).highest (shift (a+1) p)) =
      finrank ℂ ((gridAction (a+1) b (d+1)).highest p) +
      finrank ℂ (LinearMap.range (probe a (b+1) (shift (a+1) p))) := by
  let e := LinearEquiv.ofBijective (divide a b p)
    ⟨divide_injective a b p,divide_surjective a b p⟩
  rw [probe_rank a (b+1) (shift (a+1) p),
    e.finrank_eq,add_comm]

theorem shift_shape (a : ℕ) {l : Shape d} (hl : IsShape a b l) :
    IsShape a (b+1) (pureRow a d + l) := by
  have h := grow_shape (a:=b) (b:=a) (l:=l) ⟨hl.1,hl.2.trans (Nat.mul_comm _ _)⟩
  exact ⟨h.1,h.2.trans (Nat.mul_comm _ _)⟩

theorem cap_step {l : Shape (d+1)} (hl : IsShape (a+1) b l) :
    coeff (a+1) (b+1) l = coeff (a+1) b l +
      (finrank ℂ (LinearMap.range (probe a (b+1) (shift (a+1) (fun i => l i)))) : ℤ) := by
  have he : tail l = tail (pureRow (a+1) (d+1) + l) := by
    funext i
    simp [tail,pureRow_apply]
  rw [coeff_eq_of_tail (a+1) (b+1) he,grid_highest_coeff _ _ _ (shift_shape _ hl),
    grid_highest_coeff _ _ _ hl]
  have hp : (fun i => ((pureRow (a+1) (d+1) + l) i : ℤ)) =
      shift (a+1) (fun i => l i) := by
    funext i
    simp [pureRow_apply,shift,add_comm]
  rw [hp,cap_exact,Nat.cast_add]

theorem cap_bound {l : Shape (d+1)} (hl : IsShape (a+1) b l) :
    0 ≤ coeff (a+1) (b+1) l - coeff (a+1) b l ∧
    coeff (a+1) (b+1) l - coeff (a+1) b l ≤
      (weightCount a (b+1) (residual (b+1) (shift (a+1) (fun i => l i))) : ℤ) := by
  rw [cap_step hl,add_sub_cancel_left]
  refine ⟨Int.natCast_nonneg _,Int.ofNat_le.mpr ?_⟩
  rw [← grid_weight_count]
  exact Submodule.finrank_le _

end
end FixedRank.CapSlice
