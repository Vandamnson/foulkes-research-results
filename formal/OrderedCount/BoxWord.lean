import OrderedCount.Box
import BinaryBridge.Path
import Mathlib.Algebra.BigOperators.Fin

/-! Identify the ordered convolution with the list-based word type. -/
namespace FixedRank.OrderedCount
open Finset BinaryBridge

abbrev IntWord (d n : ℕ) (k : ℤ) :=
  {w : List ℕ // w.length = n ∧ (∀ x ∈ w, x ≤ d) ∧ (w.sum : ℤ) = k}

instance intWordFinite (d n : ℕ) (k : ℤ) : Finite (IntWord d n k) := by
  let f : IntWord d n k → Word d n k.toNat := fun w =>
    ⟨w.val,w.property.1,w.property.2.1,by simpa only [Int.toNat_natCast] using congrArg Int.toNat w.property.2.2⟩
  exact Finite.of_injective f fun _ _ he =>
    Subtype.ext (congrArg (fun w : Word d n k.toNat => w.val) he)

theorem empty_count (d : ℕ) (k : ℤ) : Nat.card (IntWord d 0 k) = W [] k := by
  rw [W]
  by_cases hk : k = 0
  · subst k
    rw [ite_eq_left rfl,Nat.card_eq_one_iff_exists]
    exact ⟨⟨[],by simp⟩,fun w => Subtype.ext (List.eq_nil_of_length_eq_zero w.property.1)⟩
  · rw [ite_eq_right hk]
    have h : IsEmpty (IntWord d 0 k) := by
      refine ⟨fun w => hk ?_⟩
      rw [← w.property.2.2,List.eq_nil_of_length_eq_zero w.property.1]
      simp
    exact Nat.card_of_isEmpty

def push (d n : ℕ) (k : ℤ) :
    (Σ i : Fin (d+1), IntWord d n (k - i.val)) → IntWord d (n+1) k
  | ⟨i,w⟩ =>
    ⟨i.val :: w.val, by rw [List.length_cons,w.property.1],
      List.forall_mem_cons.mpr ⟨Nat.le_of_lt_succ i.isLt,w.property.2.1⟩,
      by rw [List.sum_cons,Nat.cast_add,w.property.2.2]; omega⟩

theorem push_bijective (d n : ℕ) (k : ℤ) : Function.Bijective (push d n k) := by
  constructor
  · rintro ⟨i,w⟩ ⟨j,v⟩ he
    have hp : i.val :: w.val = j.val :: v.val := congrArg Subtype.val he
    obtain ⟨hi,hw⟩ := List.cons.inj hp
    have hij := Fin.ext hi
    subst j
    rw [Subtype.ext hw]
  · rintro ⟨w,hl,hc,hs⟩
    cases w with
    | nil => simp at hl
    | cons i w =>
      obtain ⟨hi,hw⟩ := List.forall_mem_cons.mp hc
      simp only [List.sum_cons,Nat.cast_add] at hs
      refine ⟨⟨⟨i,Nat.lt_succ_of_le hi⟩,⟨w,?_,hw,?_⟩⟩,rfl⟩
      · simpa using hl
      · change (w.sum:ℤ) = k - i
        omega

theorem count_int (d n : ℕ) (k : ℤ) :
    Nat.card (IntWord d n k) = W (List.replicate n d) k := by
  induction n generalizing k with
  | zero => exact empty_count d k
  | succ n ih =>
    have e := Equiv.ofBijective (push d n k) (push_bijective d n k)
    rw [← Nat.card_congr e,Nat.card_sigma,List.replicate_succ,W,
      ← Fin.sum_univ_eq_sum_range]
    exact sum_congr rfl fun j _ => ih _

theorem count_word (d n k : ℕ) :
    Nat.card (Word d n k) = W (List.replicate n d) k := by
  rw [← count_int]
  apply Nat.card_congr
  exact Equiv.subtypeEquivRight (fun w => by simp only [Nat.cast_inj])

theorem word_unimodal {d n x y : ℕ} (hxy : x ≤ y) (hs : x+y ≤ n*d) :
    Nat.card (Word d n x) ≤ Nat.card (Word d n y) := by
  rw [count_word,count_word]
  refine unimodal _ (by omega) ?_
  rw [List.sum_replicate,nsmul_eq_mul,Nat.cast_id]
  omega

theorem word_enlarge {d D n k : ℕ} (hd : d ≤ D) (hk : 2*k ≤ n*d) :
    (d+1)^n * Nat.card (Word D n k) ≤ (D+1)^n * Nat.card (Word d n k) := by
  rw [count_word,count_word]
  exact enlarge_uniform hd n k (by omega)

theorem word_step {d n k C M : ℕ} (h : ∀ j ≤ k, C * Nat.card (Word d n j) ≤ M) :
    C * Nat.card (Word d (n+1) k) ≤ (d+1) * M := by
  rw [count_word,List.replicate_succ,W,mul_sum]
  calc
    _ ≤ ∑ _i ∈ range (d+1), M := by
      refine sum_le_sum fun i _ => ?_
      by_cases hi : i ≤ k
      · rw [← Nat.cast_sub hi,← count_word]
        exact h _ (Nat.sub_le k i)
      · have he : IsEmpty (IntWord d n ((k:ℤ)-i)) := by
          refine ⟨fun w => ?_⟩
          have hw := w.property.2.2
          omega
        rw [← count_int,Nat.card_of_isEmpty,Nat.mul_zero]
        exact Nat.zero_le _
    _ = _ := by simp

theorem word_delete {d n k C M : ℕ} (r : ℕ)
    (h : ∀ j ≤ k, C * Nat.card (Word d n j) ≤ M) :
    C * Nat.card (Word d (r+n) k) ≤ (d+1)^r * M := by
  induction r generalizing k with
  | zero => simpa using h k le_rfl
  | succ r ih =>
    rw [Nat.succ_add,pow_succ',Nat.mul_assoc]
    exact word_step fun j hj => ih fun i hi => h i (hi.trans hj)

end FixedRank.OrderedCount
