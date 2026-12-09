import Thin.Ideal
import FixedRank.Expansion

/-! Lowering any subset of the shifted exponents gives a weakly decreasing
sequence. The surviving terms of an alternating function are exactly indexed
by the allowable vertical strips, with zero terms permitted on either side. -/
namespace FixedRank.Cross
open Thin Finset
variable {d : ℕ}

def lower (l : Shape d) (s : Finset (Fin (d+1))) : Exponent d :=
  fun i => shifted l i - (if i ∈ s then 1 else 0)

private def cut (l t : Shape d) : Finset (Fin (d+1)) :=
  univ.filter fun i => t i < l i

private theorem cut_lower {l t : Shape d} (h : Vertical l t) :
    lower l (cut l t) = shifted t := by
  funext i
  have := h i
  simp only [lower, cut, mem_filter, mem_univ, true_and, shifted]
  split <;> omega

private theorem cut_card {l t : Shape d} (h : Vertical l t) :
    (cut l t).card = mass l - mass t := by
  have he (i : Fin (d+1)) : l i = t i + (if i ∈ cut l t then 1 else 0) := by
    have := h i
    simp only [cut, mem_filter, mem_univ, true_and]
    split <;> omega
  have hs : mass l = mass t + (cut l t).card := by
    unfold mass
    rw [card_eq_sum_ite (subset_univ (cut l t)), ← sum_add_distrib]
    exact sum_congr rfl fun i _ => he i
  omega

private theorem cut_of_lower {l t : Shape d} {s : Finset (Fin (d+1))}
    (he : shifted t = lower l s) : Vertical l t ∧ cut l t = s := by
  constructor
  · intro i
    have hi := congrFun he i
    simp only [lower, shifted] at hi
    split at hi <;> omega
  · ext i
    have hi := congrFun he i
    simp only [lower, shifted] at hi
    simp only [cut, mem_filter, mem_univ, true_and]
    by_cases hm : i ∈ s
    · rw [ite_eq_left hm] at hi
      exact iff_of_true (by omega) hm
    · rw [ite_eq_right hm] at hi
      exact iff_of_false (by omega) hm

private theorem lower_antitone {l : Shape d} (hl : Antitone l)
    (s : Finset (Fin (d+1))) : Antitone (lower l s) := by
  intro i j hij
  rcases hij.eq_or_lt with h | h
  · exact (congrArg (lower l s) h.symm).le
  · have := shifted_strict hl h
    unfold lower
    split_ifs <;> omega

theorem vertical_sum (l : Shape d) (hl : Antitone l) (F : ℕ → Exponent d → ℤ)
    (ha : ∀ k, Alternating (F k)) (hb : ∀ k p, F k p ≠ 0 → ∀ i, -(d:ℤ) ≤ p i) :
    (∑ s : Finset (Fin (d+1)), (-1:ℤ)^s.card * F s.card (lower l s)) =
      ∑ t ∈ below l, if Vertical l t then
        (-1:ℤ)^(mass l - mass t) * F (mass l - mass t) (shifted t) else 0 := by
  classical
  let S := (below l).filter (Vertical l)
  have hinj : Set.InjOn (cut l) ↑S := by
    intro x hx y hy he
    have hxv : Vertical l x := (mem_filter.mp (show x ∈ S from hx)).2
    have hyv : Vertical l y := (mem_filter.mp (show y ∈ S from hy)).2
    have h : shifted x = shifted y :=
      (cut_lower hxv).symm.trans ((congrArg (lower l) he).trans (cut_lower hyv))
    funext i
    have hi := congrFun h i
    unfold shifted at hi
    omega
  rw [← sum_filter]
  calc
    _ = ∑ s ∈ S.image (cut l), (-1:ℤ)^s.card * F s.card (lower l s) := by
      symm
      refine sum_subset (subset_univ _) ?_
      intro s _ hs
      have hz : F s.card (lower l s) = 0 := by
        by_contra hn
        have hi : Function.Injective (lower l s) := by
          by_contra hni
          exact hn ((ha s.card).off_regular hni)
        obtain ⟨t, ht, he⟩ := shifted_of_strictAnti
          ((lower_antitone hl s).strictAnti_of_injective hi) (hb _ _ hn (Fin.last d))
        obtain ⟨hv, hc⟩ := cut_of_lower he
        have ht' : t ∈ below l := (mem_below l t).mpr ⟨ht,fun i => (hv i).1⟩
        exact hs (mem_image.mpr ⟨t, mem_filter.mpr ⟨ht', hv⟩, hc⟩)
      rw [hz, mul_zero]
    _ = _ := by
      rw [sum_image hinj]
      refine sum_congr rfl fun t ht => ?_
      have hv : Vertical l t := (mem_filter.mp (show t ∈ S from ht)).2
      rw [cut_card hv, cut_lower hv]

end FixedRank.Cross
