import Hooks.ColumnSum

/-! Sum over all distributions of a fixed total among the available
colors. Peeling the first coordinate includes the case of zero colors. -/
namespace FixedRank.Hooks
open Finset
noncomputable section

def paletteVectors (k t : ℕ) : Finset (Fin t → ℕ) :=
  (univ.image (fun v : Fin t → Fin (k+1) => fun i => (v i).val)).filter
    (fun v => mass v = k)

@[simp] theorem mem_paletteVectors {k t : ℕ} {v : Fin t → ℕ} :
    v ∈ paletteVectors k t ↔ mass v = k := by
  rw [paletteVectors, mem_filter]
  refine ⟨And.right, fun h => ⟨?_, h⟩⟩
  exact mem_image.mpr ⟨fun i => ⟨v i, Nat.lt_succ_of_le ((slot_le_mass v i).trans_eq h)⟩,
    mem_univ _, rfl⟩

def palette (F : Family) (k t : ℕ) : ℤ :=
  ∑ v ∈ paletteVectors k t, F t (fun i => (v i : ℤ))

theorem palette_zero (F : Family) (k : ℕ) :
    palette F k 0 = if k = 0 then F 0 (fun _ => 0) else 0 := by
  by_cases hk : k = 0
  · subst k
    have he : paletteVectors 0 0 = {fun _ => 0} := by
      ext v
      rw [mem_paletteVectors, mem_singleton]
      exact iff_of_true (by simp [mass]) (Subsingleton.elim _ _)
    simp [palette, he]
  · have he : paletteVectors k 0 = ∅ := by
      ext v
      rw [mem_paletteVectors]
      simp [mass, Ne.symm hk]
    simp [palette, he, hk]

/-- Group the vectors by the multiplicity of their first color. -/
theorem palette_head (F : Family) (k t : ℕ) :
    palette F k (t+1) = ∑ i ∈ Icc 0 k, palette (fix F i) (k-i) t := by
  have hs : ∀ v ∈ paletteVectors k (t+1), v 0 ∈ Icc 0 k := by
    intro v hv
    exact mem_Icc.mpr ⟨Nat.zero_le _, (slot_le_mass v 0).trans_eq (mem_paletteVectors.mp hv)⟩
  unfold palette
  rw [← sum_fiberwise_of_maps_to (g := fun v : Fin (t+1) → ℕ => v 0) hs]
  apply sum_congr rfl
  intro i hi
  have hik := (mem_Icc.mp hi).2
  symm
  refine sum_bij (fun v _ => (Fin.cons i v : Fin (t+1) → ℕ)) ?_ ?_ ?_ ?_
  · intro v hv
    refine mem_filter.mpr ⟨mem_paletteVectors.mpr ?_, by simp⟩
    have hm := mem_paletteVectors.mp hv
    have ht : tail (Fin.cons i v : Fin (t+1) → ℕ) = v := by
      funext j
      simp [tail]
    rw [mass_tail, Fin.cons_zero, ht]
    omega
  · intro v _ w _ he
    funext j
    simpa only [Fin.cons_succ] using congrFun he j.succ
  · intro v hv
    obtain ⟨hm, h₀⟩ := mem_filter.mp hv
    have he := mem_paletteVectors.mp hm
    rw [mass_tail] at he
    refine ⟨tail v, mem_paletteVectors.mpr (by omega), ?_⟩
    funext j
    cases j using Fin.cases with
    | zero => rw [Fin.cons_zero, h₀]
    | succ j => simp [tail]
  · intro v _
    unfold fix
    apply congrArg (F (t+1))
    funext j
    cases j using Fin.cases <;> simp

theorem palette_step {F : Family} (hf : Regular F) (k t : ℕ) :
    palette F k (t+1) =
      palette F k t + ∑ i ∈ Icc 1 k, palette (fix F i) (k-i) t := by
  have he : Icc 0 k = insert 0 (Icc 1 k) := by
    ext i
    simp only [mem_Icc, mem_insert]
    omega
  have hfix : fix F 0 = F := by
    funext n v
    simpa only [fix, Nat.cast_zero] using hf.zero v
  rw [palette_head, he, sum_insert (by simp), Nat.sub_zero, hfix]

end
end FixedRank.Hooks
