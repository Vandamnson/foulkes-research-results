import Series.Branch

namespace FixedRank.Square
noncomputable section
open Finset

variable {d : ℕ}

private theorem mass_head_tail (v : Shape (d+1)) : mass v = v 0 + mass (tail v) :=
  Fin.sum_univ_succ v

private theorem tail_antitone {m : Shape (d+1)} (hm : Antitone m) :
    Antitone (tail m : Shape d) := by
  intro i j hij
  show m j.succ ≤ m i.succ
  exact hm (Fin.succ_le_succ_iff.mpr hij)

private theorem branches_tail {m : Shape (d+1)} (hm : Antitone m) :
    Series.Branches m (tail m) := by
  intro i
  refine ⟨le_rfl, ?_⟩
  show m i.succ ≤ m i.castSucc
  exact hm (Fin.le_def.mpr (by simp))

theorem branch_unique (S : Finset (Shape (d+1))) (n : ℕ)
    (hS : ∀ m ∈ S, Antitone m ∧ mass m = n) (f g : Shape (d+1) → ℤ)
    (h : ∀ t : Shape d, Antitone t →
      (∑ m ∈ S, if Series.Branches m t then f m else 0) =
        ∑ m ∈ S, if Series.Branches m t then g m else 0) :
    ∀ m ∈ S, f m = g m := by
  intro m0 hm0
  by_contra hne
  obtain ⟨m, hmC, hmin⟩ := (S.filter (fun v => f v ≠ g v)).exists_min_image
    (fun v => mass (tail v)) ⟨m0, mem_filter.mpr ⟨hm0, hne⟩⟩
  obtain ⟨hmS, hfg⟩ := mem_filter.mp hmC
  have ht := tail_antitone (hS m hmS).1
  have key := h (tail m) ht
  have hsub : (∑ v ∈ S, if Series.Branches v (tail m) then f v - g v else 0) = 0 := by
    have hsplit : (∑ v ∈ S, if Series.Branches v (tail m) then f v - g v else 0) =
        (∑ v ∈ S, if Series.Branches v (tail m) then f v else 0) -
          ∑ v ∈ S, if Series.Branches v (tail m) then g v else 0 := by
      rw [← sum_sub_distrib]
      refine sum_congr rfl fun v _ => ?_
      split_ifs <;> simp
    rw [hsplit, key, sub_self]
  have hone : (∑ v ∈ S, if Series.Branches v (tail m) then f v - g v else 0) =
      if Series.Branches m (tail m) then f m - g m else 0 := by
    refine sum_eq_single_of_mem m hmS fun v hvS hvm => ?_
    refine ite_eq_right_iff.mpr fun hb => ?_
    rw [sub_eq_zero]
    by_contra hfv
    have hle : ∀ i ∈ (univ : Finset (Fin (d+1))), tail v i ≤ tail m i :=
      fun i _ => (hb i).1
    have heq : ∑ i, tail v i = ∑ i, tail m i :=
      le_antisymm (sum_le_sum hle) (hmin v (mem_filter.mpr ⟨hvS, hfv⟩))
    have hpt := (sum_eq_sum_iff_of_le hle).mp heq
    have h0 : v 0 = m 0 := by
      have h1 := mass_head_tail v
      have h2 := mass_head_tail m
      have h3 := (hS v hvS).2
      have h4 := (hS m hmS).2
      have h5 : mass (tail v) = mass (tail m) := heq
      omega
    apply hvm
    funext i
    cases i using Fin.cases with
    | zero => exact h0
    | succ j => exact hpt j (mem_univ j)
  rw [hone] at hsub
  exact hfg (sub_eq_zero.mp ((ite_eq_right_iff.mp hsub) (branches_tail (hS m hmS).1)))

end

end FixedRank.Square

