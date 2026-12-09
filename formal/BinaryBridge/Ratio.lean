import BinaryBridge.Tower
import Mathlib.Tactic.LinearCombination
import Mathlib.Algebra.Field.Basic

namespace FixedRank.BinaryBridge
open Finset Equiv
noncomputable section
variable {n : ℕ} {K : Type*} [Field K]

def index (ρ : Perm (Fin n)) (k : ℕ) : ℕ :=
  if k < 3 then k else if h : k-3 < n then 3 + (ρ ⟨k-3,h⟩).val else k

theorem index_inj (ρ : Perm (Fin n)) : Function.Injective (index ρ) := by
  intro i j he
  unfold index at he
  split_ifs at he <;> try omega
  have hx := ρ.injective (Fin.ext (Nat.add_left_cancel he))
  have := congrArg Fin.val hx
  simp only at this
  omega

theorem index_last (ρ : Perm (Fin n)) (i : Fin n) : index ρ (i.val+3) = 3 + (ρ i).val := by
  simp [index,i.isLt,show ¬ i.val+3 < 3 by omega]

theorem index_early {v w : Perm (Fin n)} {i : Fin n}
    (h : ∀ j, j < i → v j = w j) {k : ℕ} (hk : k < i.val+3) : index v k = index w k := by
  unfold index
  split_ifs with ht hj
  · rfl
  · rw [h ⟨k-3,hj⟩ (by change k-3 < i.val; omega)]
  · rfl

def upper (z : ℕ → K) (ρ : Perm (Fin n)) (i : Fin n) : K :=
  (z (index ρ i.val)-z (index ρ (i.val+2))) *
    (z (index ρ (i.val+1))-z (index ρ (i.val+3)))

def lower (z : ℕ → K) (ρ : Perm (Fin n)) (i : Fin n) : K :=
  (z (index ρ i.val)-z (index ρ (i.val+3))) *
    (z (index ρ (i.val+1))-z (index ρ (i.val+2)))

theorem lower_ne {z : ℕ → K} (hz : Function.Injective z) (ρ : Perm (Fin n)) (i : Fin n) :
    lower z ρ i ≠ 0 := mul_ne_zero
  (sub_ne_zero.mpr (hz.ne ((index_inj ρ).ne (by omega))))
  (sub_ne_zero.mpr (hz.ne ((index_inj ρ).ne (by omega))))

theorem cross {a b c u v : K} (hac : a ≠ c) (hbc : b ≠ c) (hab : a ≠ b)
    (hu : (a-u)*(b-c) ≠ 0) (hv : (a-v)*(b-c) ≠ 0) :
    (a-c)*(b-u)/((a-u)*(b-c)) = (a-c)*(b-v)/((a-v)*(b-c)) ↔ u=v := by
  constructor
  · intro he
    have h := (div_eq_div_iff hu hv).mp he
    have h' : (a-c)*(b-c)*(a-b)*(v-u) = 0 := by linear_combination h
    exact (sub_eq_zero.mp ((mul_eq_zero.mp h').resolve_left
      (mul_ne_zero (mul_ne_zero (sub_ne_zero.mpr hac) (sub_ne_zero.mpr hbc))
        (sub_ne_zero.mpr hab)))).symm
  · rintro rfl
    rfl

theorem chain {z : ℕ → K} (hz : Function.Injective z)
    (i : Fin n) (v w : Perm (Fin n)) (h : ∀ j, j < i → v j = w j) :
    upper z v i / lower z v i = upper z w i / lower z w i ↔ v i = w i := by
  have hv := lower_ne hz v i
  have hw := lower_ne hz w i
  have h0 := index_early h (show i.val < i.val+3 by omega)
  have h1 := index_early h (show i.val+1 < i.val+3 by omega)
  have h2 := index_early h (show i.val+2 < i.val+3 by omega)
  unfold lower at hv hw
  unfold upper lower
  rw [h0,h1,h2] at hv ⊢
  rw [cross (hz.ne ((index_inj w).ne (by omega))) (hz.ne ((index_inj w).ne (by omega)))
    (hz.ne ((index_inj w).ne (by omega))) hv hw,hz.eq_iff,index_last,index_last]
  simp [Fin.ext_iff]

theorem cleared {z : ℕ → K} (hz : Function.Injective z) {f : Perm (Fin n) → K}
    (h : ∀ e : Fin n → ℕ, (∀ i, e i ≤ n-1-i.val) →
      ∑ w, f w * ∏ i, upper z w i ^ e i * lower z w i ^ (n-1-i.val-e i) = 0) :
    ∀ w, f w = 0 := by
  let D := fun w : Perm (Fin n) => ∏ i, lower z w i ^ (n-1-i.val)
  have hd (w : Perm (Fin n)) : D w ≠ 0 :=
    prod_ne_zero_iff.mpr fun i _ => pow_ne_zero _ (lower_ne hz w i)
  have hm : ∀ e : Fin n → ℕ, (∀ i, e i ≤ n-1-i.val) →
      ∑ w, f w * D w * test (fun i => upper z w i / lower z w i) e = 0 := by
    intro e he
    rw [← h e he]
    refine sum_congr rfl fun w _ => ?_
    unfold D test
    rw [mul_assoc,← prod_mul_distrib]
    congr 1
    refine prod_congr rfl fun i _ => ?_
    have hh := lower_ne hz w i
    rw [div_pow,← mul_div_assoc,div_eq_iff (pow_ne_zero _ hh),mul_assoc,
      ← pow_add,Nat.sub_add_cancel (he i),mul_comm]
  have hh := tower (x:=fun w i => upper z w i / lower z w i) (chain hz) hm
  exact fun w => (mul_eq_zero.mp (hh w)).resolve_right (hd w)

end
end FixedRank.BinaryBridge
