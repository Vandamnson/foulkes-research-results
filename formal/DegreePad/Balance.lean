import DegreePad.Match
import AnchorClasses.Slots

namespace FixedRank.DegreePad
open AnchorClasses Finset
variable {n B : ℕ}

scoped instance lawfulSum {α β : Type*} [BEq α] [BEq β] [LawfulBEq α] [LawfulBEq β] :
    LawfulBEq (α ⊕ β) where
  rfl := by
    intro a
    cases a with
    | inl x => exact (show (x == x) = true from BEq.rfl)
    | inr x => exact (show (x == x) = true from BEq.rfl)
  eq_of_beq := by
    intro a b he
    cases a with
    | inl x =>
      cases b with
      | inl y => exact congrArg Sum.inl (eq_of_beq (show (x == y) = true from he))
      | inr y => contradiction
    | inr x =>
      cases b with
      | inl y => contradiction
      | inr y => exact congrArg Sum.inr (eq_of_beq (show (x == y) = true from he))

def base (B : ℕ) (i : Slot n) : ℕ := if color i < 3 then B else 8*(n+12)

theorem base_sum (n B : ℕ) : ∑ i : Slot n, base B i = 2*(6*B + 4*n*(n+12)) := by
  simp [base,Fintype.sum_sum_type,color,show ∀ j : Fin n, ¬ j.val+3 < 3 by intro j; omega]
  ring

theorem total_large (D : Slot n → ℕ) (hD : ∀ i, D i ≤ 6*(n+12)) (hB : 36*(n+12) ≤ B) :
    2*(5*B) ≤ ∑ i, (base B i - D i) := by
  have hh : 2*(5*B) ≤ ∑ i : Slot n, (if color i < 3 then B-6*(n+12) else 0) := by
    simp [Fintype.sum_sum_type,color,show ∀ j : Fin n, ¬ j.val+3 < 3 by intro j; omega]
    omega
  refine hh.trans (sum_le_sum fun i _ => ?_)
  unfold base
  have := hD i
  split <;> omega

theorem color_small (D : Slot n → ℕ) (hB : 36*(n+12) ≤ B) (c : ℕ) :
    (∑ i : Slot n, if c = color i then base B i - D i else 0) ≤ 5*B := by
  by_cases hc : ∃ i : Slot n, c = color i
  · obtain ⟨i,rfl⟩ := hc
    have hi : size i ≤ 5 := by rw [size_eq]; split <;> omega
    apply le_trans _ (Nat.mul_le_mul_right B hi)
    unfold size
    rw [sum_mul]
    refine sum_le_sum fun j _ => ?_
    have hj : base B j ≤ B := by unfold base; split <;> omega
    split <;> simp_all only [one_mul,zero_mul] <;> omega
  · push Not at hc
    simp [hc]

theorem pad_exists (D : Slot n → ℕ) {T : ℕ} (hT : ∑ i, D i = 2*T)
    (hD : ∀ i, D i ≤ 6*(n+12)) (hB : 36*(n+12) ≤ B) :
    ∃ E : List (Slot n × Slot n), E.length + T = 6*B + 4*n*(n+12) ∧
      (∀ e ∈ E, color e.1 ≠ color e.2) ∧
      ∀ i, (E.map Prod.fst).count i + (E.map Prod.snd).count i + D i = base B i := by
  have hle (i : Slot n) : D i ≤ base B i := by
    unfold base
    have := hD i
    split <;> omega
  let d := fun i => base B i - D i
  have ht : (∑ i, d i) + 2*T = 2*(6*B + 4*n*(n+12)) := by
    rw [← hT,← sum_add_distrib,← base_sum]
    exact sum_congr rfl fun i _ => Nat.sub_add_cancel (hle i)
  let t := 6*B + 4*n*(n+12) - T
  have he : ∑ i, d i = 2*t := by unfold t; omega
  have h5 : 5*B ≤ t := by
    have h : 2*(5*B) ≤ ∑ i, d i := total_large D hD hB
    omega
  obtain ⟨E,hE,hc,hp⟩ := pairing color d he (fun c => (color_small D hB c).trans h5)
  refine ⟨E,by omega,hc,fun i => ?_⟩
  rw [hp]
  exact Nat.sub_add_cancel (hle i)

end FixedRank.DegreePad
