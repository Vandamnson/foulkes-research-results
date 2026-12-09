import BinaryLift.Orbit
import RankLayer.Range

/-! A single grid per label detects a family even after projection.
At every matching grid the raw tensor must give either zero or one.
The identity term makes the diagonal value nonzero. -/
namespace FixedRank.ColumnGrid
open Finset Radial Radial.Words RankLayer
noncomputable section
variable {a b d : ℕ} {ι : Type} [Fintype ι]

private theorem ones {κ : Type} [Fintype κ] (f : κ → ℂ)
    (h : ∀ i, f i ≠ 0 → f i = 1) (j : κ) (hj : f j ≠ 0) :
    ∑ i, f i ≠ 0 := by
  classical
  let s := univ.filter (fun i => f i ≠ 0)
  have hp : 0 < s.card := card_pos.mpr ⟨j,mem_filter.mpr ⟨mem_univ _,hj⟩⟩
  have he : ∑ i, f i = (s.card:ℂ) := by
    rw [← sum_filter_of_ne (p:=fun i => f i ≠ 0) (by exact fun _ _ hi => hi)]
    change ∑ i ∈ s, f i = _
    rw [sum_congr rfl (g:=fun _ => (1:ℂ)) (fun i hi => h i (mem_filter.mp hi).2)]
    simp [s]
  exact he.symm ▸ Nat.cast_ne_zero.mpr hp.ne'

omit [Fintype ι] in
theorem detects {f : ι → GridFun a b d} {w : ι → Grid a b d}
    (h : ∀ i j (ρ : Equiv.Perm (Fin a)) (τ : Fin a → Equiv.Perm (Fin b)),
      f i (w j ∘ permGrid ρ τ) ≠ 0 → i = j ∧ f i (w j ∘ permGrid ρ τ) = 1)
    (hp : ∀ i, f i (w i) ≠ 0) (i j : ι) :
    symGrid (f i) (w j) ≠ 0 ↔ i = j := by
  constructor
  · intro hn
    by_contra hij
    apply hn
    exact sum_eq_zero fun ρ _ => sum_eq_zero fun τ _ =>
      Classical.byContradiction fun hne => hij (h i j ρ τ hne).1
  · rintro rfl
    rw [symGrid,← Fintype.sum_prod_type' (fun ρ τ => f i (w i ∘ permGrid ρ τ))]
    exact ones _ (fun ⟨ρ,τ⟩ hv => (h i i ρ τ hv).2) (1,1) (hp i)

theorem dimension {l : Shape d} {f : ι → GridFun a b d} {w : ι → Grid a b d}
    (hf : ∀ i, RawHighest l (f i)) (hw : ∀ j, pureRow b d ∉ pack (w j))
    (h : ∀ i j, symGrid (f i) (w j) ≠ 0 ↔ i = j) :
    Fintype.card ι ≤ dim a b (d:=d) (fun i => l i) := by
  classical
  choose G hG using fun i => BinaryLift.sym_high (hf i)
  let p : Exponent d := fun i => l i
  let V := (view a b p).rangeRestrict
  have hi : LinearIndependent ℂ (fun i => V (G i)) := by
    apply Fintype.linearIndependent_iff.mpr
    intro c hc j
    have hv : view a b p (∑ i, c i • G i) = 0 := by
      have he : V (∑ i, c i • G i) = 0 := by
        rw [map_sum]
        simpa only [map_smul] using hc
      exact congrArg Subtype.val he
    have hx := (view_iff _).mp hv (w j) (hw j)
    let ev : HighGrid a b p →ₗ[ℂ] ℂ :=
      { toFun := fun x => x.val.val.val (w j)
        map_add' := fun _ _ => rfl
        map_smul' := fun _ _ => rfl }
    change ev (∑ i, c i • G i) = 0 at hx
    rw [map_sum,sum_eq_single_of_mem j (mem_univ j)] at hx
    · rw [map_smul,smul_eq_mul] at hx
      exact (mul_eq_zero.mp hx).resolve_right (by
        change (G j).val.val.val (w j) ≠ 0
        rw [hG]
        exact (h j j).mpr rfl)
    · intro i _ hij
      rw [map_smul,smul_eq_mul]
      change c i * (G i).val.val.val (w j) = 0
      rw [hG,not_ne_iff.mp (mt (h i j).mp hij),mul_zero]
  exact hi.fintype_card_le_finrank

end
end FixedRank.ColumnGrid
