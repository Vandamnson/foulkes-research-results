import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Algebra.Ring.Parity
import Mathlib.Data.Fin.Tuple.Basic
import Mathlib.Order.Fin.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! Integer central rounding for fixed-comparable.tex §8.
Round the tail first, then add an even gap at the head.
The loss is bounded in terms of the rank alone. -/

namespace FixedRank

/-- One rounding step: round `min a ⌊y⌋₊` down to an even natural `g`.
Then `g ≤ a`, `g ≤ y`, and any `z` with `z ≤ a + 1`, `z ≤ y` satisfies
`z ≤ g + 2`. -/
theorem even_step (a : ℕ) (y z : ℝ) (hy : 0 ≤ y) (hza : z ≤ (a : ℝ) + 1) (hzy : z ≤ y) :
    ∃ g : ℕ, Even g ∧ g ≤ a ∧ (g : ℝ) ≤ y ∧ z ≤ (g : ℝ) + 2 := by
  obtain ⟨m, hma, hmy, hzm⟩ : ∃ m : ℕ, m ≤ a ∧ (m : ℝ) ≤ y ∧ z ≤ (m : ℝ) + 1 := by
    rcases le_total a ⌊y⌋₊ with h | h
    · refine ⟨a, le_rfl, ?_, hza⟩
      have h' : (a : ℝ) ≤ (⌊y⌋₊ : ℝ) := Nat.cast_le.mpr h
      exact h'.trans (Nat.floor_le hy)
    · refine ⟨⌊y⌋₊, h, Nat.floor_le hy, ?_⟩
      have := Nat.lt_floor_add_one y
      linarith
  refine ⟨2 * (m / 2), even_two_mul _, ?_, ?_, ?_⟩
  · omega
  · have h1 : 2 * (m / 2) ≤ m := by omega
    have h1' : ((2 * (m / 2) : ℕ) : ℝ) ≤ (m : ℝ) := Nat.cast_le.mpr h1
    linarith
  · have h2 : m ≤ 2 * (m / 2) + 1 := by omega
    have h2' : (m : ℝ) ≤ ((2 * (m / 2) + 1 : ℕ) : ℝ) := Nat.cast_le.mpr h2
    have h3 : ((2 * (m / 2) + 1 : ℕ) : ℝ) = ((2 * (m / 2) : ℕ) : ℝ) + 1 :=
      Nat.cast_succ _
    linarith

/-- Antitonicity on `Fin (n+2)` from antitonicity of the tail plus the first step. -/
theorem antitone_of_succ {α : Type*} [Preorder α] {n : ℕ} (g : Fin (n + 1 + 1) → α)
    (h1 : Antitone (fun i : Fin (n + 1) => g i.succ))
    (h0 : g (0 : Fin (n + 1)).succ ≤ g 0) : Antitone g := by
  intro i j hij
  rcases Fin.eq_zero_or_eq_succ i with rfl | ⟨i', rfl⟩
  · rcases Fin.eq_zero_or_eq_succ j with rfl | ⟨j', rfl⟩
    · exact le_rfl
    · have hj : (0 : Fin (n + 1)) ≤ j' := by
        simp
      exact (h1 hj).trans h0
  · rcases Fin.eq_zero_or_eq_succ j with rfl | ⟨j', rfl⟩
    · exfalso
      simp at hij
    · exact h1 (Fin.succ_le_succ_iff.mp hij)

/-- Core induction, with the error bound in the form `3 * n + 3`. -/
theorem exists_even_round_aux (n : ℕ) :
    ∀ (A : Fin (n + 1) → ℕ) (t : Fin (n + 1) → ℝ), Antitone A → Antitone t →
      (∀ i, 0 ≤ t i) → (∀ i, t i ≤ (A i : ℝ) + 1) →
      (∀ i : Fin n, t i.castSucc - t i.succ ≤ (A i.castSucc : ℝ) - A i.succ + 1) →
      ∃ B : Fin (n + 1) → ℕ, Antitone B ∧ (∀ i, Even (B i)) ∧ (∀ i, B i ≤ A i) ∧
        Antitone (fun i => A i - B i) ∧
        (∀ i, 0 ≤ t i - (B i : ℝ) ∧ t i - (B i : ℝ) ≤ 3 * (n : ℝ) + 3) := by
  induction n with
  | zero =>
    intro A t _ _ ht0 htA _
    obtain ⟨g, hgeven, hgA, hgy, hgz⟩ :=
      even_step (A 0) (t 0) (t 0) (ht0 0) (htA 0) le_rfl
    have hc0 : ((0 : ℕ) : ℝ) = 0 := Nat.cast_zero
    refine ⟨fun _ => g, fun _ _ _ => le_rfl, fun _ => hgeven, ?_, ?_, ?_⟩
    · intro i
      rcases Fin.eq_zero_or_eq_succ i with rfl | ⟨j, rfl⟩
      · exact hgA
      · exact j.elim0
    · intro i j _
      rcases Fin.eq_zero_or_eq_succ i with rfl | ⟨i', rfl⟩
      · rcases Fin.eq_zero_or_eq_succ j with rfl | ⟨j', rfl⟩
        · exact le_rfl
        · exact j'.elim0
      · exact i'.elim0
    · intro i
      rcases Fin.eq_zero_or_eq_succ i with rfl | ⟨j, rfl⟩
      · show 0 ≤ t 0 - (g : ℝ) ∧ t 0 - (g : ℝ) ≤ 3 * ((0 : ℕ) : ℝ) + 3
        constructor <;> linarith
      · exact j.elim0
  | succ n ih =>
    intro A t hA ht ht0 htA hgap
    -- tail data
    have hA' : Antitone (fun i : Fin (n + 1) => A i.succ) :=
      fun i j hij => hA (Fin.succ_le_succ_iff.mpr hij)
    have ht' : Antitone (fun i : Fin (n + 1) => t i.succ) :=
      fun i j hij => ht (Fin.succ_le_succ_iff.mpr hij)
    have hgap' : ∀ i : Fin n, t i.castSucc.succ - t i.succ.succ ≤
        (A i.castSucc.succ : ℝ) - A i.succ.succ + 1 := by
      intro i
      exact hgap i.succ
    obtain ⟨B', hB'anti, hB'even, hB'A, hB'diff, hB'err⟩ :=
      ih (Fin.tail A) (Fin.tail t) hA' ht' (fun i => ht0 i.succ) (fun i => htA i.succ) hgap'
    have hBA : ∀ i : Fin (n + 1), B' i ≤ A i.succ := hB'A
    have hBdiff : Antitone (fun i : Fin (n + 1) => A i.succ - B' i) := hB'diff
    have hE : ∀ i : Fin (n + 1), 0 ≤ t i.succ - (B' i : ℝ) ∧
        t i.succ - (B' i : ℝ) ≤ 3 * (n : ℝ) + 3 := hB'err
    -- head step
    have h01 : (0 : Fin (n + 1 + 1)) ≤ (0 : Fin (n + 1)).succ := by
      simp
    have hA01 : A (0 : Fin (n + 1)).succ ≤ A 0 := hA h01
    have ht01 : t (0 : Fin (n + 1)).succ ≤ t 0 := ht h01
    have hE0 := hE 0
    have hz : t 0 - t (0 : Fin (n + 1)).succ ≤
        ((A 0 - A (0 : Fin (n + 1)).succ : ℕ) : ℝ) + 1 := by
      rw [Nat.cast_sub hA01]
      simpa using hgap 0
    obtain ⟨g, hgeven, hgA, hgy, hgz⟩ :=
      even_step (A 0 - A (0 : Fin (n + 1)).succ) (t 0 - B' 0)
        (t 0 - t (0 : Fin (n + 1)).succ) (by linarith [hE0.1]) hz (by linarith [hE0.1])
    have hB0A : B' 0 + g ≤ A 0 := by
      have := hBA 0
      omega
    have hdiff0 : A (0 : Fin (n + 1)).succ - B' 0 ≤ A 0 - (B' 0 + g) := by
      have := hBA 0
      omega
    have hn : ((n + 1 : ℕ) : ℝ) = (n : ℝ) + 1 := by norm_num
    refine ⟨Fin.cons (B' 0 + g) B', ?_, ?_, ?_, ?_, ?_⟩
    · -- B antitone
      apply antitone_of_succ
      · simp only [Fin.cons_succ]
        exact hB'anti
      · simp only [Fin.cons_succ, Fin.cons_zero]
        exact Nat.le_add_right _ _
    · -- all entries even
      intro i
      rcases Fin.eq_zero_or_eq_succ i with rfl | ⟨j, rfl⟩
      · simp only [Fin.cons_zero]
        exact (hB'even 0).add hgeven
      · simp only [Fin.cons_succ]
        exact hB'even j
    · -- B ≤ A
      intro i
      rcases Fin.eq_zero_or_eq_succ i with rfl | ⟨j, rfl⟩
      · simp only [Fin.cons_zero]
        exact hB0A
      · simp only [Fin.cons_succ]
        exact hBA j
    · -- A - B antitone
      apply antitone_of_succ
      · simp only [Fin.cons_succ]
        exact hBdiff
      · simp only [Fin.cons_succ, Fin.cons_zero]
        exact hdiff0
    · -- error bounds
      intro i
      rcases Fin.eq_zero_or_eq_succ i with rfl | ⟨j, rfl⟩
      · simp only [Fin.cons_zero]
        have hc : ((B' 0 + g : ℕ) : ℝ) = (B' 0 : ℝ) + g := Nat.cast_add _ _
        constructor <;> linarith [hE0.1, hE0.2]
      · simp only [Fin.cons_succ]
        have hj := hE j
        constructor <;> linarith [hj.1, hj.2]

/-- **Integer central rounding.** -/
theorem exists_even_central_round (n : ℕ) (A : Fin (n + 1) → ℕ) (t : Fin (n + 1) → ℝ)
    (hA : Antitone A) (ht : Antitone t) (ht0 : ∀ i, 0 ≤ t i)
    (htA : ∀ i, t i ≤ (A i : ℝ) + 1)
    (hgap : ∀ i : Fin n, t i.castSucc - t i.succ ≤ (A i.castSucc : ℝ) - A i.succ + 1) :
    ∃ B : Fin (n + 1) → ℕ, Antitone B ∧ (∀ i, Even (B i)) ∧ (∀ i, B i ≤ A i) ∧
      Antitone (fun i => A i - B i) ∧
      (∀ i, 0 ≤ t i - (B i : ℝ) ∧ t i - (B i : ℝ) ≤ 3 * ((n + 1 : ℕ) : ℝ)) ∧
      (∀ i, t i = 0 → B i = 0) := by
  obtain ⟨B, h1, h2, h3, h4, h5⟩ := exists_even_round_aux n A t hA ht ht0 htA hgap
  have hn : ((n + 1 : ℕ) : ℝ) = (n : ℝ) + 1 := by norm_num
  refine ⟨B, h1, h2, h3, h4, fun i => ?_, fun i hi => ?_⟩
  · obtain ⟨hl, hu⟩ := h5 i
    constructor <;> linarith
  · have hl := (h5 i).1
    have h' : (B i : ℝ) ≤ 0 := by linarith
    have h'' : B i ≤ 0 := by exact_mod_cast h'
    omega

/-- Variant with the gap hypothesis for all `i ≤ j`. -/
theorem exists_even_central_round_of_le (n : ℕ) (A : Fin (n + 1) → ℕ)
    (t : Fin (n + 1) → ℝ) (hA : Antitone A) (ht : Antitone t) (ht0 : ∀ i, 0 ≤ t i)
    (htA : ∀ i, t i ≤ (A i : ℝ) + 1)
    (hgap : ∀ i j, i ≤ j → t i - t j ≤ (A i : ℝ) - A j + 1) :
    ∃ B : Fin (n + 1) → ℕ, Antitone B ∧ (∀ i, Even (B i)) ∧ (∀ i, B i ≤ A i) ∧
      Antitone (fun i => A i - B i) ∧
      (∀ i, 0 ≤ t i - (B i : ℝ) ∧ t i - (B i : ℝ) ≤ 3 * ((n + 1 : ℕ) : ℝ)) ∧
      (∀ i, t i = 0 → B i = 0) :=
  exists_even_central_round n A t hA ht ht0 htA
    (fun i => hgap i.castSucc i.succ (by simp [Fin.le_def]))

end FixedRank

namespace FixedRank
open Finset

/-- The real positive parts prescribed by the saddle actually meet the
rounding hypotheses. The remaining partition stays uniformly close
to the clipped exponent means, and no zero-price support is enlarged. -/
theorem central_quadratic (n : ℕ) (A : Fin (n+1) → ℕ) (η : Fin (n+1) → ℝ)
    (B : ℝ) (hB : 0 ≤ B) (hA : Antitone A) (hη : Antitone η)
    (hr : ∀ i, η i ≤ A i ∧ (A i : ℝ) ≤ η i + 1) :
    ∃ t' : Fin (n+1) → ℕ, Antitone t' ∧ (∀ i, Even (t' i)) ∧ (∀ i, t' i ≤ A i) ∧
      Antitone (fun i => A i - t' i) ∧
      (∀ i, 0 ≤ max (η i - B) 0 - t' i ∧
             max (η i - B) 0 - t' i ≤ 3 * ((n+1 : ℕ) : ℝ)) ∧
      (∀ i, η i ≤ B → t' i = 0) ∧
      ∀ i, 0 ≤ ((A i - t' i : ℕ) : ℝ) - min (η i) B ∧
        ((A i - t' i : ℕ) : ℝ) - min (η i) B ≤ 1 + 3 * ((n+1 : ℕ) : ℝ) := by
  let t := fun i => max (η i - B) 0
  have ht : Antitone t := fun _ _ h => max_le_max (sub_le_sub (hη h) le_rfl) le_rfl
  have htA : ∀ i, t i ≤ (A i : ℝ) + 1 := by
    intro i
    exact max_le (by linarith [(hr i).1]) (by linarith [Nat.cast_nonneg (α:=ℝ) (A i)])
  have hgap : ∀ i j, i ≤ j → t i - t j ≤ (A i : ℝ) - A j + 1 := by
    intro i j hij
    have hn : (A j : ℝ) ≤ A i := Nat.cast_le.mpr (hA hij)
    apply sub_le_iff_le_add.mpr
    apply max_le
    · have h : η j - B ≤ t j := le_max_left _ _
      linarith only [h,(hr i).1,(hr j).2]
    · have h : 0 ≤ t j := le_max_right _ _
      linarith
  obtain ⟨t',ht',he,hle,ha,hd,hz⟩ := exists_even_central_round_of_le n A t hA ht
    (fun _ => le_max_right _ _) htA hgap
  refine ⟨t',ht',he,hle,ha,hd,fun i hi => hz i (max_eq_right (sub_nonpos.mpr hi)),?_⟩
  intro i
  rw [Nat.cast_sub (hle i)]
  have hv : min (η i) B + t i = η i := by
    rcases le_total (η i) B with h|h
    · rw [min_eq_left h,show t i = 0 from max_eq_right (sub_nonpos.mpr h),add_zero]
    · rw [min_eq_right h,show t i = η i - B from max_eq_left (sub_nonneg.mpr h)]
      ring
  constructor <;> linarith only [hv,(hr i).1,(hr i).2,(hd i).1,(hd i).2]

end FixedRank

namespace FixedRank
open Finset

/-- Recover all three integer counts. Nonnegative rounding losses do not
threaten feasibility and the total count moves by a rank-dependent amount. -/
theorem central_counts {n ℓ : ℕ} (g t : Fin (n+1) → ℝ) (t' : Fin (n+1) → ℕ)
    (hg : ∀ i, 0 ≤ g i) (he : ∀ i, Even (t' i))
    (hd : ∀ i, 0 ≤ t i - t' i ∧ t i - t' i ≤ 3 * ((n+1 : ℕ) : ℝ))
    (μ : ℝ) (hμ : μ = ℓ - (∑ i, g i) - (∑ i, t i) / 2) (hp : 0 < μ) :
    ∃ m j k : ℕ, m = ∑ i, ⌊g i⌋₊ ∧ 2*j = ∑ i, t' i ∧ m+j+k = ℓ ∧ 0 < k ∧
      μ ≤ (k : ℝ) ∧ (k : ℝ) - μ ≤ ((n+1 : ℕ) : ℝ) + 3*((n+1 : ℕ) : ℝ)^2 / 2 := by
  choose u hu using fun i => (he i : ∃ u, t' i = u + u)
  let j := ∑ i, u i
  let m := ∑ i, ⌊g i⌋₊
  have hj : 2*j = ∑ i, t' i := by
    rw [two_mul, ← sum_add_distrib]
    exact sum_congr rfl fun i _ => (hu i).symm
  have hj' : (2:ℝ)*j = ∑ i, (t' i : ℝ) := by exact_mod_cast hj
  have hm' : (m:ℝ) = ∑ i, (⌊g i⌋₊ : ℝ) := by simp [m]
  have h₁ : (m:ℝ) ≤ ∑ i, g i := hm'.trans_le
    (sum_le_sum fun i _ => Nat.floor_le (hg i))
  have h₂ : (∑ i, g i) - (m:ℝ) ≤ ((n+1 : ℕ) : ℝ) := by
    rw [hm',← sum_sub_distrib]
    calc
      _ ≤ ∑ _i : Fin (n+1), (1:ℝ) :=
        sum_le_sum fun i _ => by linarith only [Nat.lt_floor_add_one (g i)]
      _ = _ := by simp
  have h₃ : (2:ℝ)*j ≤ ∑ i, t i :=
    hj'.trans_le (sum_le_sum fun i _ => sub_nonneg.mp (hd i).1)
  have h₄ : (∑ i, t i) - (2:ℝ)*j ≤ 3*((n+1 : ℕ) : ℝ)^2 := by
    rw [hj',← sum_sub_distrib]
    calc
      _ ≤ ∑ _i : Fin (n+1), 3*((n+1 : ℕ) : ℝ) := sum_le_sum fun i _ => (hd i).2
      _ = _ := by rw [sum_const,card_univ,Fintype.card_fin,nsmul_eq_mul]; ring
  have hlt : m+j < ℓ := by
    have h : (m:ℝ) + j < ℓ := by linarith
    exact_mod_cast h
  refine ⟨m,j,ℓ-(m+j),rfl,hj,by omega,by omega,?_⟩
  rw [Nat.cast_sub hlt.le,Nat.cast_add]
  constructor <;> linarith

end FixedRank
