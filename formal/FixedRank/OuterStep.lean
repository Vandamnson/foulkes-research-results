import FixedRank.OuterMap
import FixedRank.GridWeight

/-! An explicit inclusion of highest vectors after increasing the
outer degree by one. The new boxes are all in the first row. -/
namespace FixedRank.Radial.Words
noncomputable section
variable {a b d : ℕ}

def grow (b : ℕ) (p : Exponent d) : Exponent d :=
  fun i => (pureRow b d i : ℤ) + p i

theorem push_weight (p : Exponent d) (f : invariant a b d)
    (hf : f ∈ (gridAction a b d).weight p) :
    gridPush f ∈ (gridAction (a+1) b d).weight (grow b p) := by
  rw [grid_weight_iff] at hf ⊢
  intro w hw
  change push f.val w = 0
  rw [push_apply]
  apply Finset.sum_eq_zero
  intro q _
  split
  next h =>
    apply hf
    intro hbad
    refine hw ⟨(pack_spec w).1,(pack_spec w).2,fun i => ?_⟩
    rw [pack_delete q w,(pureAt_iff q w).mp h,Multiset.sum_cons,Pi.add_apply,Nat.cast_add,
      hbad.2.2 i]
    rfl
  next => rfl

def weightPush (a b : ℕ) (p : Exponent d) :
    (gridAction a b d).weight p →ₗ[ℂ] (gridAction (a+1) b d).weight (grow b p) :=
  gridPush.restrict (push_weight p)

theorem push_highest (p : Exponent d) (f : (gridAction a b d).weight p)
    (hf : f ∈ (gridAction a b d).highest p) :
    weightPush a b p f ∈ (gridAction (a+1) b d).highest (grow b p) := by
  intro i j hij
  apply Subtype.ext
  change E i j (push f.val.val) = 0
  rw [push_raise i j hij]
  have hz : E i j f.val.val = 0 := congrArg Subtype.val (hf i j hij)
  rw [hz,map_zero]

def highestPush (a b : ℕ) (p : Exponent d) :
    (gridAction a b d).highest p →ₗ[ℂ] (gridAction (a+1) b d).highest (grow b p) :=
  (weightPush a b p).restrict (push_highest p)

theorem highestPush_injective (a b : ℕ) (p : Exponent d) :
    Function.Injective (highestPush a b p) := by
  intro f g h
  exact Subtype.ext (Subtype.ext (gridPush_injective
    (congrArg (fun v : (gridAction (a+1) b d).highest (grow b p) => v.val.val) h)))

theorem grow_shape {l : Shape d} (hl : IsShape a b l) :
    IsShape (a+1) b (pureRow b d + l) := by
  constructor
  · intro i j hij
    apply Nat.add_le_add _ (hl.1 hij)
    rw [pureRow_apply,pureRow_apply]
    by_cases hj : j = 0
    · have hi : i = 0 := le_antisymm (hij.trans_eq hj) (Fin.zero_le _)
      simp [hi,hj]
    · simp [hj]
  · have he : ∑ i, pureRow b d i = b := mass_hist _
    simp only [Pi.add_apply,Finset.sum_add_distrib,he,hl.2]
    rw [Nat.add_mul,one_mul,add_comm]

theorem outer_step {l : Shape d} (hl : IsShape a b l) :
    coeff a b l ≤ coeff (a+1) b l := by
  have hc : coeff (a+1) b l = coeff (a+1) b (pureRow b d + l) := by
    unfold coeff
    refine Finset.sum_congr rfl fun σ _ => ?_
    have he : Config (a+1) b l σ = Config (a+1) b (pureRow b d + l) σ := by
      unfold Config Shift
      simp [pureRow_apply]
    rw [he]
  rw [hc,grid_highest_coeff _ _ _ hl,grid_highest_coeff _ _ _ (grow_shape hl)]
  have hg : (fun i => ((pureRow b d + l) i : ℤ)) = grow b (fun i => (l i : ℤ)) := by
    funext i
    simp [grow]
  rw [hg]
  exact Int.ofNat_le.mpr (LinearMap.finrank_le_finrank_of_injective
    (highestPush_injective a b (fun i => l i)))

end
end FixedRank.Radial.Words
