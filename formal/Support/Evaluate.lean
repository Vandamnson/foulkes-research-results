import Semigroup.Highest

/-! A nonzero orbit sum of evaluations certifies occurrence. The tensor
before symmetrization need only be highest, with no permutation invariance.
The inner permutations contribute the same positive integer factor at every
evaluation in which all sites of each row receive the same vector. -/
namespace FixedRank.Radial.Words
noncomputable section
open Finset
variable {a b d : ℕ} {α : Type} [Fintype α] [DecidableEq α]

def RawHighest (l : Shape d) (f : Space α d) : Prop :=
  (∀ i, E i i f = (l i : ℂ) • f) ∧ ∀ i j, i < j → E i j f = 0

def contract (f : Space α d) (y : α → Ix d → ℂ) : ℂ :=
  ∑ w, f w * ∏ i, y i (w i)

def rowEval (f : GridFun a b d) (x : Fin a → Ix d → ℂ) : ℂ :=
  contract f (fun z => x z.1)

theorem rowEval_perm (f : GridFun a b d) (x : Fin a → Ix d → ℂ)
    (ρ : Equiv.Perm (Fin a)) (τ : Fin a → Equiv.Perm (Fin b)) :
    rowEval (fun w => f (w ∘ permGrid ρ τ)) x = rowEval f (x ∘ ρ) := by
  unfold rowEval contract
  apply Fintype.sum_equiv (permWords ρ τ)
  intro w
  apply congrArg (fun z => f (w ∘ permGrid ρ τ) * z)
  symm
  apply Fintype.prod_equiv (permGrid ρ τ)
  intro z
  rfl

theorem rowEval_sym (f : GridFun a b d) (x : Fin a → Ix d → ℂ) :
    rowEval (symGrid f) x =
      (Fintype.card (Fin a → Equiv.Perm (Fin b)) : ℂ) *
      ∑ ρ : Equiv.Perm (Fin a), rowEval f (x ∘ ρ) := by
  change (∑ w, symGrid f w * ∏ z, x z.1 (w z)) = _
  simp only [symGrid, sum_mul]
  rw [sum_comm, mul_sum]
  refine sum_congr rfl fun ρ _ => ?_
  rw [sum_comm]
  have h (τ : Fin a → Equiv.Perm (Fin b)) :
      (∑ w, f (w ∘ permGrid ρ τ) * ∏ z, x z.1 (w z)) = rowEval f (x ∘ ρ) :=
    rowEval_perm f x ρ τ
  simp only [h,sum_const,card_univ,nsmul_eq_mul]

theorem positive_of_raw {l : Shape d} (hl : IsShape a b l)
    {f : GridFun a b d} (hf : RawHighest l f) (hn : symGrid f ≠ 0) :
    0 < coeff a b l := by
  let p : Exponent d := fun i => l i
  let g : invariant a b d := ⟨symGrid f,symGrid_mem f⟩
  have hg : g ∈ (gridAction a b d).weight p := by
    intro i
    apply Subtype.ext
    change E i i (symGrid f) = (p i : ℂ) • symGrid f
    rw [E_symGrid, hf.1 i]
    funext w
    simp only [p, Int.cast_natCast, symGrid, Pi.smul_apply, smul_eq_mul, mul_sum]
  have hu : (⟨g,hg⟩ : (gridAction a b d).weight p) ∈ (gridAction a b d).highest p := by
    intro i j hij
    apply Subtype.ext
    change E i j (symGrid f) = 0
    rw [E_symGrid, hf.2 i j hij, symGrid_zero]
  let H : HighGrid a b p := ⟨⟨g,hg⟩,hu⟩
  have hw : ∃ w, symGrid f w ≠ 0 := by
    by_contra! h
    exact hn (funext h)
  obtain ⟨w,hw⟩ := hw
  have hi : Function.Injective (LinearMap.toSpanSingleton ℂ (HighGrid a b p) H) := by
    intro u v huv
    have he := congrArg (fun z : HighGrid a b p => z.val.val.val w) huv
    change u * symGrid f w = v * symGrid f w at he
    exact mul_right_cancel₀ hw he
  have hpos : 0 < Module.finrank ℂ (HighGrid a b p) := by
    have hle := LinearMap.finrank_le_finrank_of_injective hi
    rw [Module.finrank_self] at hle
    exact hle
  rw [grid_highest_coeff a b l hl]
  exact_mod_cast hpos

theorem positive_of_orbit {l : Shape d} (hl : IsShape a b l)
    {f : GridFun a b d} (hf : RawHighest l f) (x : Fin a → Ix d → ℂ)
    (hn : (∑ ρ : Equiv.Perm (Fin a), rowEval f (x ∘ ρ)) ≠ 0) :
    0 < coeff a b l := by
  apply positive_of_raw hl hf
  intro hz
  have he := rowEval_sym f x
  rw [hz, show rowEval (0 : GridFun a b d) x = 0 by simp [rowEval,contract]] at he
  exact (mul_ne_zero (Nat.cast_ne_zero.mpr Fintype.card_pos.ne') hn) he.symm

end
end FixedRank.Radial.Words
