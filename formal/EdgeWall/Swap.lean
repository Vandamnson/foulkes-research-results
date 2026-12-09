import EdgeNormal.Joint

/-! Antisymmetrization at the first two rows of a three-row shape. -/
namespace FixedRank.EdgeWall
open Finset Conditioned Extraction Coupling
noncomputable section

def swaps : Finset (Equiv.Perm (Fin 3)) := {1, Equiv.swap 0 1}

theorem swaps_nonempty : swaps.Nonempty := ⟨1,mem_insert_self _ _⟩

theorem swaps_fix {l : Fin 3 → ℝ} (he : l 0 = l 1) :
    ∀ π ∈ swaps, ∀ i, l (π i) = l i := by
  intro π hπ i
  simp only [swaps,mem_insert,mem_singleton] at hπ
  rcases hπ with rfl | rfl
  · rfl
  by_cases h0 : i = 0
  · rw [h0,Equiv.swap_apply_left,he]
  by_cases h1 : i = 1
  · rw [h1,Equiv.swap_apply_right,he]
  rw [Equiv.swap_apply_of_ne_of_ne h0 h1]

def width (l : Fin 3 → ℕ) : ℝ := (l 0:ℝ) - l 1 + 1

theorem width_ge (l : Fin 3 → ℕ) (hl : Antitone l) : 1 ≤ width l := by
  have h : (l 1:ℝ) ≤ l 0 := by exact_mod_cast hl (show (0:Fin 3) ≤ 1 by decide)
  exact le_add_of_nonneg_left (sub_nonneg.mpr h)

theorem correction_eq (l : Fin 3 → ℕ) (φ : Fin 3 → ℝ) (hφ : φ 0 = 0) :
    correction swaps l φ = (1 - wave (-width l * φ 1))/2 := by
  have hn : (1 : Equiv.Perm (Fin 3)) ≠ Equiv.swap 0 1 := by
    intro he
    have hh := DFunLike.congr_fun he 0
    rw [Equiv.Perm.one_apply,Equiv.swap_apply_left] at hh
    exact (by decide : (0:Fin 3) ≠ 1) hh
  have h1 : shiftMode (shift l 1) φ = 1 := by simp [shiftMode,shift]
  have hs : shiftMode (shift l (Equiv.swap 0 1)) φ = wave (-width l * φ 1) := by
    rw [shiftMode, Fin.prod_univ_three,hφ,Complex.ofReal_zero,mul_zero,Complex.exp_zero,one_mul]
    have h2 : shift l (Equiv.swap 0 1) 2 = 0 := by
      rw [shift,Equiv.swap_apply_of_ne_of_ne (by decide : (2:Fin 3) ≠ 0)
        (by decide : (2:Fin 3) ≠ 1), sub_self]
    rw [h2, Int.cast_zero,neg_zero,zero_mul,zero_mul,Complex.exp_zero,mul_one,wave]
    congr 1
    rw [shift,Equiv.swap_apply_right,width]
    norm_num
    ring
  rw [correction,swaps,card_pair_eq_two_iff.mpr hn,sum_pair hn,h1,hs,
    Equiv.Perm.sign_swap (by decide : (0:Fin 3) ≠ 1),map_one]
  norm_num
  ring

theorem weyl_eq (x φ : Fin 3 → ℝ) (hx : x 0 = 1) (hφ : φ 0 = 0) :
    weylFactor x φ = (1 - (x 1:ℂ)*wave (φ 1)) * (1 - (x 2:ℂ)*wave (φ 2)) *
      (1 - (x 2:ℂ)*wave (φ 2)/((x 1:ℂ)*wave (φ 1))) := by
  have e0 : univ.filter (· < (0:Fin 3)) = ∅ := by decide
  have e1 : univ.filter (· < (1:Fin 3)) = {0} := by decide
  have e2 : univ.filter (· < (2:Fin 3)) = {0,1} := by decide
  rw [weylFactor, Fin.prod_univ_three,e0,e1,e2,prod_empty,prod_singleton,
    prod_pair (by decide : (0:Fin 3) ≠ 1), one_mul]
  simp only [torusPoint, hx,hφ,Complex.ofReal_one,Complex.ofReal_zero,mul_zero,
    Complex.exp_zero,one_mul,div_one,wave,mul_assoc]

end
end FixedRank.EdgeWall
