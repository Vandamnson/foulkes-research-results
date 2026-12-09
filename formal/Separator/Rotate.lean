import Support.Bracket
import Support.Operations
import Mathlib.Algebra.Group.Fin.Basic

/-! A cyclic orbit of a pair of minors has uniform slot degrees.
We can replace its zeroth factor by any other polynomial of the same
weight and multidegree. This lets us force a zero at a chosen translate. -/
namespace FixedRank.Radial.Words
open Finset
noncomputable section
variable {k m d : ℕ} [NeZero k]

def rotateSlots (t : Fin k) (r : Fin m → Fin k) : Fin m → Fin k := fun i => t + r i

omit [NeZero k] in
theorem rotate_injective (t : Fin k) {r : Fin m → Fin k} (hr : Function.Injective r) :
    Function.Injective (rotateSlots t r) := fun _ _ he => hr (add_left_cancel he)

theorem rotate_sum (r : Fin m → Fin k) :
    (∑ t : Fin k, degreeAt (rotateSlots t r)) = fun _ => m := by
  funext z
  rw [Finset.sum_apply]
  unfold degreeAt rotateSlots
  rw [sum_comm]
  have hh (i : Fin m) : (∑ t : Fin k, if t + r i = z then 1 else 0 : ℕ) = 1 := by
    simp_rw [← eq_sub_iff_add_eq]
    simp
  simp only [hh,sum_const,card_univ,Fintype.card_fin,smul_eq_mul,mul_one]

def GoodPoint (x : Fin k → Ix d → ℂ) : Prop :=
  ∀ h : ℕ, ∀ hh : h ≤ d+1, ∀ s : Fin h → Fin k, Function.Injective s → bracket hh s x ≠ 0

theorem rotate_fill (hm : m ≤ d+1) {x : Fin k → Ix d → ℂ} (hx : GoodPoint x)
    {r s : Fin m → Fin k} (hr : Function.Injective r) (hs : Function.Injective s)
    {F : (Fin k → Ix d → ℂ) → ℂ}
    (hF : Realized (colShape d m + colShape d m) (degreeAt r + degreeAt s) F)
    (hne : F x ≠ 0) {y : Fin k → Ix d → ℂ} (hz : F y = 0) :
    ∃ G : (Fin k → Ix d → ℂ) → ℂ,
      Realized ((2*k) • colShape d m) (fun _ => 2*m) G ∧ G x ≠ 0 ∧ G y = 0 := by
  let H (t : Fin k) (w : Fin k → Ix d → ℂ) :=
    if t = 0 then F w else bracket hm (rotateSlots t r) w * bracket hm (rotateSlots t s) w
  let M (t : Fin k) := degreeAt (rotateSlots t r) + degreeAt (rotateSlots t s)
  have hH (t : Fin k) : Realized (colShape d m + colShape d m) (M t) (H t) := by
    by_cases ht : t = 0
    · subst t
      have h0 (p : Fin m → Fin k) : rotateSlots 0 p = p := by funext i; simp [rotateSlots]
      simpa only [M,H,h0,ite_true] using hF
    · simpa only [H,M,ite_eq_right ht] using
        (realized_bracket hm (rotateSlots t r)).mul (realized_bracket hm (rotateSlots t s))
  refine ⟨fun w => ∏ t, H t w, ?_, ?_, ?_⟩
  · have hu := realized_product univ (fun _ => colShape d m + colShape d m) M H
      (fun t _ => hH t)
    have he : (∑ t : Fin k, M t) = fun _ => 2*m := by
      unfold M
      rw [sum_add_distrib,rotate_sum,rotate_sum]
      funext i
      exact (two_mul m).symm
    rw [he,sum_const,card_univ,Fintype.card_fin,smul_add,← add_smul,← two_mul] at hu
    exact hu
  · refine prod_ne_zero_iff.mpr fun t _ => ?_
    by_cases ht : t = 0
    · simpa only [H,ite_eq_left ht] using hne
    · simp only [H,ite_eq_right ht]
      exact mul_ne_zero (hx _ hm _ (rotate_injective t hr)) (hx _ hm _ (rotate_injective t hs))
  · exact prod_eq_zero (mem_univ (0 : Fin k)) (by simp [H,hz])

end
end FixedRank.Radial.Words
