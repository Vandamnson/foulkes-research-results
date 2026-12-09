import FixedRank.Words

/-! Matrix units acting on different sites commute. At the same site
their multiplication is ordinary matrix-unit multiplication. -/

namespace FixedRank.Radial.Words
open Finset
variable {d : ℕ} {α : Type*} [DecidableEq α]

private theorem eval_site (s : α) (i j : Ix d) (f : Space α d) (w : Word α d) :
    atSite s i j f w = if w s = i then f (Function.update w s j) else 0 := rfl

theorem atSite_mul (s : α) (i j k l : Ix d) :
    atSite s i j * atSite s k l = if j = k then atSite s i l else 0 := by
  apply LinearMap.ext
  intro f
  funext w
  by_cases h : j = k <;> simp [Module.End.mul_apply,eval_site,h]

theorem atSite_comm {s t : α} (hst : s ≠ t) (i j k l : Ix d) :
    atSite s i j * atSite t k l = atSite t k l * atSite s i j := by
  apply LinearMap.ext
  intro f
  funext w
  simp only [Module.End.mul_apply,eval_site,Function.update_of_ne hst,
    Function.update_of_ne hst.symm,Function.update_comm hst]
  by_cases hs : w s = i <;> by_cases ht : w t = k <;> simp [hs,ht]

section
variable [Fintype α]

private theorem site_products (i j k l : Ix d) :
    (∑ s : α, atSite s i j * atSite s k l) =
      if j = k then (E i l : Module.End ℂ (Space α d)) else 0 := by
  by_cases h : j = k <;> simp [atSite_mul,h,E]

theorem E_bracket (i j k l : Ix d) :
    (E i j : Module.End ℂ (Space α d)) * E k l - E k l * E i j =
      (if j = k then E i l else 0) - (if i = l then E k j else 0) := by
  have hswap : (∑ t : α, ∑ s : α, atSite t k l * atSite s i j) =
      ∑ s : α, ∑ t : α, atSite t k l * atSite s i j := sum_comm
  calc
    _ = ∑ s : α, (atSite s i j * atSite s k l - atSite s k l * atSite s i j) := by
      unfold E
      rw [sum_mul,sum_mul]
      simp_rw [mul_sum]
      rw [hswap, ← sum_sub_distrib]
      refine sum_congr rfl fun s _ => ?_
      rw [← sum_sub_distrib]
      apply sum_eq_single_of_mem s (mem_univ s)
      intro t _ hts
      exact sub_eq_zero.mpr (atSite_comm hts.symm i j k l)
    _ = _ := by
      rw [sum_sub_distrib,site_products,site_products]
      by_cases h : i = l
      · subst l
        simp
      · simp [h,Ne.symm h]

end

/-- The standard Lie algebra action on the tensor power indexed by α. -/
noncomputable def action (α : Type*) [DecidableEq α] [Fintype α] (d : ℕ) :
    Action d (Space α d) where
  E := E
  bracket := E_bracket

end FixedRank.Radial.Words
