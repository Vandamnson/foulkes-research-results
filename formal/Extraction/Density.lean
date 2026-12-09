import Extraction.Alternating
import Extraction.Upper

/-! A single irreducible contributes to the ordinary weight with its
highest weight. Dividing by the positive character gives a useful
upper bound on its normalized contribution at any positive diagonal. -/
namespace FixedRank.Extraction
open Finset Concentration
noncomputable section
variable {d a g : ℕ}

def H (a g : ℕ) (x : Fin (d+2) → ℝ) : ℝ := charSum (@basisWeight d g x) a

theorem H_pos (a g : ℕ) (x : Fin (d+2) → ℝ) (hx : ∀ i, 0 < x i) : 0 < H a g x := by
  have z : Letters d g := ⟨fun _ => 0, by simp⟩
  let _ : Nonempty (Sym (Letters d g) a) := ⟨Sym.replicate a z⟩
  exact sum_pos (fun s _ => (mass_fullSum x s).symm ▸ mon_pos x (fullSum s) hx) univ_nonempty

theorem H_diag (a g : ℕ) (q : ℝ) (y : Fin d → ℝ) :
    H a g (Fin.cons 1 (Fin.cons q y)) = charSum (@letterWeight d g q y) a := by
  unfold H
  rw [show @basisWeight d g (Fin.cons 1 (Fin.cons q y)) = letterWeight q y from
    funext (basisWeight_diag q y)]

theorem full_one (a g : ℕ) (l : Shape d) :
    Nat.card (Full a g l 1) = weightCount a g (fun i => (l i : ℤ)) := by
  unfold weightCount Full
  congr 2
  funext s
  apply propext
  refine and_congr_right fun _ => and_congr_right fun _ => ?_
  refine forall_congr' fun i => ?_
  change s.sum i + i.val = l i + i.val ↔ (s.sum i : ℤ) = (l i : ℤ)
  omega

theorem scaled_coeff_le {l : Shape (d+1)} (hl : IsShape a g l)
    (x : Fin (d+2) → ℝ) (hx : ∀ i, 0 < x i) :
    mon x l * (coeff a g l : ℝ) ≤ H a g x := by
  have hu := weighted_hit_sum (a := a) (g := g) x hx l 1
  have hone : ratio x 1 = 1 := div_self (mon_pos x _ hx).ne'
  rw [hone, one_mul, full_one] at hu
  have hc : (coeff a g l : ℝ) ≤ weightCount a g (fun i => (l i : ℤ)) := by
    exact_mod_cast coeff_le_weightCount hl
  apply (mul_le_mul_of_nonneg_left hc (mon_pos x l hx).le).trans
  rw [← hu]
  apply sum_le_sum_of_subset_of_nonneg (filter_subset _ _)
  intro s _ _
  rw [mass_fullSum]
  exact (mon_pos x _ hx).le

def density (a g : ℕ) (l : Shape (d+1)) (x : Fin (d+2) → ℝ) : ℝ :=
  mon x l * (coeff a g l : ℝ) / H a g x

theorem density_bounds {l : Shape (d+1)} (hl : IsShape a g l)
    (x : Fin (d+2) → ℝ) (hx : ∀ i, 0 < x i) :
    0 ≤ density a g l x ∧ density a g l x ≤ 1 := by
  unfold density
  have hc : (0 : ℝ) ≤ coeff a g l := by exact_mod_cast coeff_nonneg hl
  exact ⟨div_nonneg (mul_nonneg (mon_pos x l hx).le hc) (H_pos _ _ x hx).le,
    (div_le_one (H_pos _ _ x hx)).mpr (scaled_coeff_le hl x hx)⟩

theorem density_mul (a g : ℕ) (l : Shape (d+1)) (x : Fin (d+2) → ℝ)
    (hx : ∀ i, 0 < x i) : density a g l x * H a g x = mon x l * (coeff a g l : ℝ) :=
  div_mul_cancel₀ _ (H_pos _ _ x hx).ne'

end
end FixedRank.Extraction
