import Concentration.Events
import Concentration.Gain

/-! Nonnegative target profiles outside the image of padding can be
discarded. A pointwise gain on the retained source profiles therefore
bounds the entire target character from below. -/
namespace FixedRank.Concentration
open Finset

theorem cellWeight_nonneg {ι : Type*} {q : ℝ} {x : ι → ℝ} (hq : 0 ≤ q)
    (hx : ∀ i, 0 ≤ x i) (g : ℕ) (t : ι → ℕ) (z : Cells g t) :
    0 ≤ cellWeight g q x t z := by
  have hA (j : Option ι) : 0 ≤ amp x j := by
    cases j with
    | none => exact zero_le_one
    | some i => exact hx i
  unfold cellWeight
  apply mul_nonneg _ (pow_nonneg hq _)
  split
  · exact hA _
  · exact le_rfl

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

omit [DecidableEq ι] in
theorem profileWeight_nonneg {q : ℝ} {x : ι → ℝ} (hq : 0 ≤ q)
    (hx : ∀ i, 0 ≤ x i) (g : ℕ) (t : ι → ℕ) {a : ℕ} (m : Counts (Option ι) a) :
    0 ≤ profileWeight g q x t m := by
  unfold profileWeight fiberWeight charSum
  refine prod_nonneg fun i _ => sum_nonneg fun s _ => ?_
  exact Multiset.prod_map_nonneg fun j _ => cellWeight_nonneg hq hx g t ⟨i,j⟩

theorem charSum_total_eq (g : ℕ) (q : ℝ) (x : ι → ℝ) (t : ι → ℕ) (a : ℕ) :
    charSum (cellWeight g q x t) a =
      ∑ m : Counts (Option ι) a, profileWeight g q x t m := by
  simpa only [charSum, profileWeight, filter_true] using
    profile_sum (fun i => Fin (g - deg t i + 1)) (cellWeight g q x t) a (fun _ => True)

theorem pad_sum_le {a : ℕ} (D : ℕ) (S : Finset (Counts (Option ι) a))
    (W : Counts (Option ι) (a + D) → ℝ) (hW : ∀ m, 0 ≤ W m) :
    (∑ m ∈ S, W (pad D m)) ≤ ∑ m, W m := by
  let e : Counts (Option ι) a ↪ Counts (Option ι) (a + D) := ⟨pad D, pad_injective D⟩
  calc
    (∑ m ∈ S, W (pad D m)) = ∑ n ∈ S.map e, W n := (sum_map S e W).symm
    _ ≤ ∑ n, W n := sum_le_sum_of_subset_of_nonneg (subset_univ _) fun n _ _ => hW n

theorem compare_profiles {a : ℕ} {q : ℝ} {x : ι → ℝ} (hq : 0 ≤ q)
    (hx : ∀ i, 0 ≤ x i) (t : ι → ℕ) (D : ℕ)
    (P : Counts (Option ι) a → Prop) [DecidablePred P] (K : ℝ)
    (hgain : ∀ m, P m → K * profileWeight (a + D) q x t m ≤ profileWeight a q x t (pad D m)) :
    K * (∑ m : Counts (Option ι) a with P m, profileWeight (a + D) q x t m) ≤
      charSum (cellWeight a q x t) (a + D) := by
  rw [mul_sum, charSum_total_eq]
  refine (sum_le_sum fun m hm => hgain m (mem_filter.mp hm).2).trans ?_
  exact pad_sum_le D _ _ (profileWeight_nonneg hq hx a t)

theorem compare_good {a D h : ℕ} {q δ : ℝ} (hq : 0 < q) (hu : q ≤ 1) (ha : 0 < a)
    (x : ι → ℝ) (hx : ∀ i, 0 ≤ x i) (t : ι → ℕ) (u : ι) (hone : t u = 1)
    (hδ : δ * (a : ℝ)^2 ≤ (h : ℝ) * ((h : ℝ) + 1)) :
    Real.exp (δ * q^(4*a) * (min D a : ℕ) / 6) *
        (∑ m : Counts (Option ι) a with Good t u h m, profileWeight (a + D) q x t m) ≤
      charSum (cellWeight a q x t) (a + D) := by
  apply compare_profiles hq.le hx t D (Good t u h)
  intro m hm
  have hlow : h + 1 ≤ (m.val (some u)).val := hm.1
  have hmax : (m.val (some u)).val ≤ a := Nat.le_of_lt_succ (m.val (some u)).isLt
  apply profile_weight_gain hq hu ha x hx t u m
    (fun i hi => (hm.2 i hi).trans (hlow.trans hmax))
    (fun i hi => (hm.2 i hi).trans (Nat.le_succ_of_le hlow)) hone
  have hl : (h : ℝ) + 1 ≤ ((m.val (some u)).val : ℝ) := by exact_mod_cast hlow
  calc
    δ * (a : ℝ)^2 ≤ (h : ℝ) * ((h : ℝ) + 1) := hδ
    _ = ((h : ℝ) + 1) * (h : ℝ) := mul_comm _ _
    _ ≤ ((m.val (some u)).val : ℝ) * (((m.val (some u)).val : ℝ) - 1) :=
      mul_le_mul hl (by linarith) (Nat.cast_nonneg h) (Nat.cast_nonneg _)

end FixedRank.Concentration
