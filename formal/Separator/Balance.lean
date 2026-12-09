import Support.Realize
import Mathlib.Data.Nat.ModEq
import Mathlib.Data.Fintype.BigOperators

/-! Concatenate the columns and label consecutive sites cyclically.
No column wraps more than once, and the total length is a whole
number of cycles. -/
namespace FixedRank.Separator
open Finset Radial.Words

variable {k a d : ℕ}

private def cyclic (hk : 0 < k) (u h : ℕ) (j : Fin h) : Fin k :=
  ⟨(u + j.val) % k, Nat.mod_lt _ hk⟩

private theorem cyclic_inj (hk : 0 < k) (u h : ℕ) (hh : h ≤ k) :
    Function.Injective (cyclic hk u h) := by
  intro i j e
  have hmod : Nat.ModEq k (u + i.val) (u + j.val) := congrArg Fin.val e
  exact Fin.ext ((Nat.ModEq.add_left_cancel' u hmod).eq_of_lt_of_lt
    (i.isLt.trans_le hh) (j.isLt.trans_le hh))

private def hit (r : Fin k) (t : ℕ) : ℕ := if t % k = r.val then 1 else 0

private theorem cyclic_degree (hk : 0 < k) (u h : ℕ) (r : Fin k) :
    degreeAt (cyclic hk u h) r = ∑ j ∈ range h, hit r (u + j) := by
  rw [degreeAt, ← Fin.sum_univ_eq_sum_range (fun j => hit r (u + j)) h]
  refine sum_congr rfl fun j _ => ?_
  simp only [hit, Fin.ext_iff, cyclic]

private theorem cycles (r : Fin k) (a : ℕ) :
    (∑ t ∈ range (k*a), hit r t) = a := by
  induction a with
  | zero => simp
  | succ a ih =>
    rw [Nat.mul_succ, sum_range_add, ih]
    have hlast : (∑ j ∈ range k, hit r (k*a + j)) = 1 := by
      rw [sum_eq_single_of_mem r.val (mem_range.mpr r.isLt)]
      · simp [hit, Nat.mod_eq_of_lt r.isLt]
      · intro j hj hne
        simp [hit, Nat.mod_eq_of_lt (mem_range.mp hj), hne]
    rw [hlast]

private theorem starts {ι : Type} (h : ι → ℕ) (hk : 0 < k) (S : Finset ι) :
    ∃ u : ι → ℕ, ∀ r : Fin k,
      (∑ i ∈ S, degreeAt (cyclic hk (u i) (h i)) r) =
        ∑ t ∈ range (∑ i ∈ S, h i), hit r t := by
  classical
  induction S using Finset.induction_on with
  | empty => exact ⟨fun _ => 0, fun _ => by simp⟩
  | @insert i S hi ih =>
    obtain ⟨u,hu⟩ := ih
    let v := Function.update u i (∑ j ∈ S, h j)
    refine ⟨v, fun r => ?_⟩
    have hold : (∑ j ∈ S, degreeAt (cyclic hk (v j) (h j)) r) =
        ∑ t ∈ range (∑ j ∈ S, h j), hit r t := by
      rw [← hu r]
      refine sum_congr rfl fun j hj => ?_
      have hji : j ≠ i := by rintro rfl; exact hi hj
      rw [show v j = u j from Function.update_of_ne hji _ _]
    have hnew : v i = ∑ j ∈ S, h j := Function.update_self _ _ _
    rw [sum_insert hi, sum_insert hi, hnew, hold, cyclic_degree,
      Nat.add_comm (h i), sum_range_add, Nat.add_comm]

/-- Assign distinct labels within each group of sites, prescribing a
common degree at every label across the whole family. -/
theorem balance_family {ι : Type} [Fintype ι] (h : ι → ℕ) (hk : 0 < k)
    (hh : ∀ i, h i ≤ k) (hm : (∑ i, h i) = k*a) :
    ∃ s : (i : ι) → Fin (h i) → Fin k, (∀ i, Function.Injective (s i)) ∧
      (∑ i, degreeAt (s i)) = fun _ => a := by
  obtain ⟨u,hu⟩ := starts h hk univ
  refine ⟨fun i => cyclic hk (u i) (h i), fun i => cyclic_inj hk (u i) _ (hh i), ?_⟩
  funext r
  rw [Finset.sum_apply, hu, hm, cycles]

/-- A column of height `h.val+1` is repeated `D h` times. -/
theorem balance (D : Fin (d+1) → ℕ) (hk : d+1 ≤ k)
    (hm : (∑ h : Fin (d+1), (h.val+1)*D h) = k*a) :
    ∃ s : (c : Σ h : Fin (d+1), Fin (D h)) → Fin (c.1.val+1) → Fin k,
      (∀ c, Function.Injective (s c)) ∧ (∑ c, degreeAt (s c)) = fun _ => a := by
  refine balance_family (fun c : Σ h : Fin (d+1), Fin (D h) => c.1.val + 1)
    ((Nat.succ_pos d).trans_le hk) (fun c => c.1.isLt.trans_le hk) ?_
  rw [Fintype.sum_sigma]
  simp only [sum_const, card_univ, Fintype.card_fin, smul_eq_mul]
  simpa only [Nat.mul_comm] using hm

end FixedRank.Separator
