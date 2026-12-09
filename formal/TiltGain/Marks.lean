import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Multiset
import Concentration.Character
import Mathlib.Tactic.Ring

/-! Mark one occurrence in a weighted multiset. Summing over marks counts
each multiset once per slot. Erasing a specified letter gives the recurrence
for the contribution of all occurrences of that letter. -/
namespace FixedRank.TiltGain
open Finset Concentration
noncomputable section
variable {ι : Type*} [Fintype ι] [DecidableEq ι]

def marked (w : ι → ℝ) (k : ℕ) (v : ι) : ℝ :=
  ∑ s : Sym ι k, (s.val.count v : ℝ) * Concentration.mass w s.val

theorem marked_zero (w : ι → ℝ) (v : ι) : marked w 0 v = 0 := by
  unfold marked
  rw [Fintype.sum_subsingleton _ Sym.nil]
  simp [Sym.nil]

theorem marked_sum (w : ι → ℝ) (k : ℕ) :
    (∑ v, marked w k v) = (k : ℝ) * charSum w k := by
  unfold marked charSum
  rw [sum_comm, mul_sum]
  refine sum_congr rfl fun s _ => ?_
  have hc : (∑ v, s.val.count v) = k :=
    (Multiset.sum_count_eq_card (fun v _ => mem_univ v)).trans s.property
  rw [← sum_mul, ← Nat.cast_sum, hc]

theorem marked_succ (w : ι → ℝ) (k : ℕ) (v : ι) :
    marked w (k+1) v = w v * (charSum w k + marked w k v) := by
  classical
  have he : (univ.filter (fun s : Sym ι (k+1) => v ∈ s.val)) =
      (univ : Finset (Sym ι k)).image (Sym.cons v) := by
    ext s
    constructor
    · intro hs
      have hv := (mem_filter.mp hs).2
      exact mem_image.mpr ⟨s.erase v hv, mem_univ _, Sym.cons_erase hv⟩
    · intro hs
      obtain ⟨t, _, rfl⟩ := mem_image.mp hs
      exact mem_filter.mpr ⟨mem_univ _, Sym.mem_cons_self v t⟩
  calc
    _ = ∑ s : Sym ι (k+1) with v ∈ s.val, (s.val.count v : ℝ) * Concentration.mass w s.val := by
      symm
      unfold marked
      apply sum_subset (filter_subset _ _)
      intro s hs hnot
      have hv : v ∉ s.val := fun h => hnot (mem_filter.mpr ⟨hs, h⟩)
      rw [Multiset.count_eq_zero_of_notMem hv, Nat.cast_zero, zero_mul]
    _ = _ := by
      rw [he, sum_image (fun x _ y _ h => (Sym.cons_inj_right v x y).mp h),
        charSum, marked, ← sum_add_distrib, mul_sum]
      refine sum_congr rfl fun s _ => ?_
      change ((v ::ₘ s.val).count v : ℝ) * Concentration.mass w (v ::ₘ s.val) =
        w v * (Concentration.mass w s.val + (s.val.count v : ℝ) * Concentration.mass w s.val)
      rw [Multiset.count_cons_self, mass_cons]
      push_cast
      ring

theorem char_nonneg {w : ι → ℝ} (hw : ∀ i, 0 ≤ w i) (k : ℕ) : 0 ≤ charSum w k := by
  exact sum_nonneg fun _ _ => Multiset.prod_map_nonneg fun i _ => hw i

theorem marked_nonneg {w : ι → ℝ} (hw : ∀ i, 0 ≤ w i) (k : ℕ) (v : ι) :
    0 ≤ marked w k v := by
  exact sum_nonneg fun _ _ => mul_nonneg (Nat.cast_nonneg _)
    (Multiset.prod_map_nonneg fun i _ => hw i)

theorem char_lower {w : ι → ℝ} (hw : ∀ i, 0 ≤ w i) (k : ℕ) :
    (∑ i, w i) * charSum w k ≤ ((k:ℝ)+1) * charSum w (k+1) := by
  rw [← Nat.cast_succ, ← marked_sum, sum_mul]
  refine sum_le_sum fun i _ => ?_
  rw [marked_succ]
  exact mul_le_mul_of_nonneg_left (le_add_of_nonneg_right (marked_nonneg hw _ _)) (hw i)

end
end FixedRank.TiltGain


namespace FixedRank.TiltGain
open Finset Concentration

theorem compare_power {ι κ : Type*} [Fintype ι] [Fintype κ] [DecidableEq ι] [DecidableEq κ]
    {w : ι → ℝ} {v : κ → ℝ} {c : ℝ} (hw : ∀ i, 0 ≤ w i) (hv : ∀ i, 0 ≤ v i) (hc : 1 ≤ c)
    (hpow : ∀ j : ℕ, 0 < j → (∑ i, w i ^ j) ≤ c * (∑ i, v i ^ j)) (k : ℕ) :
    charSum w k ≤ c ^ k * charSum v k := by
  have hc0 : (0 : ℝ) ≤ c := le_trans zero_le_one hc
  have key : ∀ k : ℕ, charSum w k ≤ c ^ k * charSum v k ∧
      ∀ j : ℕ, (∑ i, w i ^ j * marked w k i) ≤ c ^ k * ∑ i, v i ^ j * marked v k i := by
    intro k
    induction k with
    | zero =>
      refine ⟨?_, ?_⟩
      · simp [charSum_zero]
      · intro j
        simp [marked_zero]
    | succ k ih =>
      obtain ⟨ihc, ihm⟩ := ih
      have hm : ∀ j : ℕ, (∑ i, w i ^ j * marked w (k + 1) i)
          ≤ c ^ (k + 1) * ∑ i, v i ^ j * marked v (k + 1) i := by
        intro j
        have ew : (∑ i, w i ^ j * marked w (k + 1) i)
            = (∑ i, w i ^ (j + 1)) * charSum w k + ∑ i, w i ^ (j + 1) * marked w k i := by
          rw [Finset.sum_mul, ← Finset.sum_add_distrib]
          refine Finset.sum_congr rfl ?_
          intro i _
          rw [marked_succ]
          ring
        have ev : (∑ i, v i ^ j * marked v (k + 1) i)
            = (∑ i, v i ^ (j + 1)) * charSum v k + ∑ i, v i ^ (j + 1) * marked v k i := by
          rw [Finset.sum_mul, ← Finset.sum_add_distrib]
          refine Finset.sum_congr rfl ?_
          intro i _
          rw [marked_succ]
          ring
        rw [ew, ev]
        have h1 := hpow (j + 1) (Nat.succ_pos j)
        have h2 := ihm (j + 1)
        have hpv : 0 ≤ ∑ i, v i ^ (j + 1) :=
          Finset.sum_nonneg (fun i _ => pow_nonneg (hv i) _)
        have hcw : 0 ≤ charSum w k := char_nonneg hw k
        have hBv : 0 ≤ ∑ i, v i ^ (j + 1) * marked v k i :=
          Finset.sum_nonneg (fun i _ => mul_nonneg (pow_nonneg (hv i) _) (marked_nonneg hv k i))
        have hck : 0 ≤ c ^ k := pow_nonneg hc0 k
        have hck1 : c ^ k ≤ c ^ (k + 1) := by
          rw [pow_succ]
          exact le_mul_of_one_le_right hck hc
        have t1 : (∑ i, w i ^ (j + 1)) * charSum w k
            ≤ c ^ (k + 1) * ((∑ i, v i ^ (j + 1)) * charSum v k) := by
          calc (∑ i, w i ^ (j + 1)) * charSum w k
              ≤ (c * ∑ i, v i ^ (j + 1)) * (c ^ k * charSum v k) :=
                mul_le_mul h1 ihc hcw (mul_nonneg hc0 hpv)
            _ = c ^ (k + 1) * ((∑ i, v i ^ (j + 1)) * charSum v k) := by ring
        have t2 : (∑ i, w i ^ (j + 1) * marked w k i)
            ≤ c ^ (k + 1) * ∑ i, v i ^ (j + 1) * marked v k i :=
          le_trans h2 (mul_le_mul_of_nonneg_right hck1 hBv)
        rw [mul_add]
        exact add_le_add t1 t2
      refine ⟨?_, hm⟩
      have h0 := hm 0
      simp only [pow_zero, one_mul] at h0
      rw [marked_sum, marked_sum] at h0
      have hk : (0 : ℝ) < ((k + 1 : ℕ) : ℝ) := Nat.cast_pos.mpr (Nat.succ_pos k)
      have h1 : ((k + 1 : ℕ) : ℝ) * charSum w (k + 1)
          ≤ ((k + 1 : ℕ) : ℝ) * (c ^ (k + 1) * charSum v (k + 1)) := by
        calc ((k + 1 : ℕ) : ℝ) * charSum w (k + 1)
            ≤ c ^ (k + 1) * (((k + 1 : ℕ) : ℝ) * charSum v (k + 1)) := h0
          _ = ((k + 1 : ℕ) : ℝ) * (c ^ (k + 1) * charSum v (k + 1)) := by ring
      exact le_of_mul_le_mul_left h1 hk
  exact (key k).1

end FixedRank.TiltGain

