import Thin.Split
import FixedRank.Alternant

/-! The transverse equations leave at most as many positive slots as
there are tail boxes. The two omitted permutation values account for
the exact change in total mass. -/

namespace FixedRank.Thin
open Finset

variable {d g : ℕ} {s : Multiset (Pos d g)} {l : Shape (d+2)}
  {σ : Equiv.Perm (Fin (d+3))}

theorem pos_shift_mass
    (h : ∀ i : Fin (d+1), posSum s i.succ + i.succ.succ.val =
      l i.succ.succ + (σ i.succ.succ).val) :
    mass (tail (posSum s)) + (σ 0).val + (σ 1).val = mass (tail (tail l)) + 1 := by
  have hs := Finset.sum_congr (s₁ := univ) rfl (fun i _ => h i)
  rw [sum_add_distrib, sum_add_distrib] at hs
  have split (f : Fin (d+3) → ℕ) :
      (∑ i, f i) = f 0 + (f 1 + ∑ i : Fin (d+1), f i.succ.succ) := by
    rw [Fin.sum_univ_succ, Fin.sum_univ_succ (fun i : Fin (d+2) => f i.succ),
      Fin.succ_zero_eq_one]
  have hp := Equiv.sum_comp σ (fun i : Fin (d+3) => i.val)
  rw [split, split (fun i => i.val)] at hp
  simp only [Fin.val_zero, Fin.val_one] at hp
  unfold mass tail
  omega

theorem pos_card_mass (s : Multiset (Pos d g)) : s.card ≤ mass (tail (posSum s)) := by
  have hv : ∀ v ∈ (s.map Subtype.val).map tail, 0 < mass v := by
    intro v h
    obtain ⟨w, hw, rfl⟩ := Multiset.mem_map.mp h
    obtain ⟨z, _, rfl⟩ := Multiset.mem_map.mp hw
    exact z.property.1
  have hc := size_le_mass hv
  rw [Multiset.card_map, Multiset.card_map, tail_sum] at hc
  exact hc

theorem pos_card_le
    (h : ∀ i : Fin (d+1), posSum s i.succ + i.succ.succ.val =
      l i.succ.succ + (σ i.succ.succ).val) :
    s.card ≤ mass (tail (tail l)) := by
  have he := pos_shift_mass h
  have hc := pos_card_mass s
  have hn : (σ 0).val ≠ (σ 1).val := by
    intro e
    exact (show (0 : Fin (d+3)) ≠ 1 by simp) (σ.injective (Fin.ext e))
  omega

instance finitePos (d g : ℕ) : Finite (Pos d g) := by
  let f : Pos d g → Fin (d+2) → Fin (g+1) := fun z i =>
    ⟨z.val i, Nat.lt_succ_of_le ((slot_le_mass z.val i).trans z.property.2)⟩
  apply Finite.of_injective f
  intro z w h
  exact Subtype.ext (funext fun i => congrArg Fin.val (congrFun h i))

instance finitePosBound (d g v : ℕ) : Finite {s : Multiset (Pos d g) // s.card ≤ v} := by
  classical
  let f : {s : Multiset (Pos d g) // s.card ≤ v} → Pos d g → Fin (v+1) :=
    fun s z => ⟨s.val.count z, Nat.lt_succ_of_le
      ((Multiset.count_le_card z s.val).trans s.property)⟩
  apply Finite.of_injective f
  intro s t h
  apply Subtype.ext
  exact Multiset.ext.mpr fun z => congrArg Fin.val (congrFun h z)

end FixedRank.Thin
