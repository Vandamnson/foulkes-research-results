import MarkerRig.Axes
import MarkerRig.Swap
import MarkerRig.Ordinary

/-! Mixed letters in a marker slot determine the permitted axes,
the sign of each column, and the exact number of letters on every
axis. No coefficient extraction or division by an orbit size is needed. -/
namespace FixedRank.MarkerRig
open Radial.Words ColumnGrid Finset
variable {q d M : ℕ} {h : q+1 ≤ d+1} {a : Fin q → Fin q}
  {W : Fin M → Word (Fin (q+1)) d}

theorem mixed (he : Even M) (y : Fin M → Fin q)
    (hy : ∀ k, ∃ c, y c ≠ k)
    (hw : ∀ c, wedge (Fin.castLE h) (W c) ≠ 0)
    (h₀ : ∀ c, W c 0 = Fin.castLE h (y c).succ)
    (ha : ∀ c (i : Fin q), W c i.succ = 0 ∨ W c i.succ = Fin.castLE h (a i).succ) :
    Function.Bijective a ∧ (∏ c, wedge (Fin.castLE h) (W c)) = 1 ∧
      ∀ c (i : Fin q), W c i.succ =
        if a i = y c then 0 else Fin.castLE h (a i).succ := by
  have hm (k : Fin q) : ∃ c, W c 0 ≠ Fin.castLE h k.succ := by
    obtain ⟨c,hc⟩ := hy k
    exact ⟨c,fun h' => hc (Fin.succ_injective _ (Fin.castLE_injective h
      ((h₀ c).symm.trans h')))⟩
  obtain ⟨p,hp,hp'⟩ := axes_perm hw ha hm
  have hr (c : Fin M) (i : Fin (q+1)) (hi : i ≠ 0) :
      W c i = 0 ∨ W c i = Fin.castLE h (p i) := by
    cases i using Fin.cases with
    | zero => exact (hi rfl).elim
    | succ i => rw [hp']; exact ha c i
  have hj (c : Fin M) := (Fin.succ_ne_zero (y c)).symm
  refine ⟨axes_bijective hw ha hm,swap_product he hp (fun c => (y c).succ) W hj hw h₀ hr,?_⟩
  intro c i
  rw [swap_word hp (hj c) (hw c) (h₀ c) (hr c)]
  change Fin.castLE h (Equiv.swap 0 (y c).succ (p i.succ)) = _
  rw [hp']
  by_cases hi : a i = y c
  · rw [ite_eq_left hi,hi,Equiv.swap_apply_right]; rfl
  · rw [ite_eq_right hi,Equiv.swap_apply_of_ne_of_ne (Fin.succ_ne_zero _)
      (fun h' => hi (Fin.succ_injective _ h'))]

end FixedRank.MarkerRig
