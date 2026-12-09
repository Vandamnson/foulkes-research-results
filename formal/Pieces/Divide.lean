import Mathlib.Algebra.BigOperators.Pi
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Order.Interval.Finset.Fin
import Mathlib.Tactic.Ring
import FixedRank.Coefficients
import Mathlib.Tactic.Linarith

/-! Split a total into nearly equal parts, keeping all the remainder
modulo the prescribed divisor in the first part. -/
namespace FixedRank.Pieces
open Finset

theorem distribute {a q : ℕ} (ha : 0 < a) (hq : 0 < q) (u : ℕ) :
    ∃ v : Fin q → ℕ, (∑ k, v k) = u ∧
      (∀ k, q * v k ≤ u + 2*q*a ∧ u ≤ q * v k + 2*q*a) ∧
      (∀ k, k.val ≠ 0 → a ∣ v k) := by
  let z : Fin q := ⟨0,hq⟩
  let r : Fin q := ⟨u / a % q, Nat.mod_lt _ hq⟩
  let s := u / a / q
  let p (k : Fin q) := s + if k < r then 1 else 0
  have hd : q * s + r.val = u / a := Nat.div_add_mod (u / a) q
  have hp : ∑ k, p k = u / a := by
    unfold p
    rw [sum_add_distrib, sum_const, card_univ, Fintype.card_fin, smul_eq_mul,
      sum_boole, filter_gt_eq_Iio, Fin.card_Iio]
    exact hd
  have hb (k) : q * p k ≤ u / a + q ∧ u / a ≤ q * p k + q := by
    have hr := r.isLt
    by_cases h : k < r
    · unfold p
      rw [ite_eq_left h, Nat.mul_add, Nat.mul_one]
      omega
    · unfold p
      rw [ite_eq_right h, Nat.add_zero]
      omega
  let v (k : Fin q) := a * p k + if k = z then u % a else 0
  refine ⟨v, ?_, ?_, ?_⟩
  · have hz : (∑ k : Fin q, if k = z then u % a else 0) = u % a := by simp
    unfold v
    rw [sum_add_distrib, ← mul_sum, hp, hz]
    exact Nat.div_add_mod u a
  · intro k
    have hm : u % a ≤ a := (Nat.mod_lt u ha).le
    have hu : v k ≤ a * p k + a := by
      unfold v
      split <;> omega
    have hl : a * p k ≤ v k := Nat.le_add_right _ _
    constructor
    · calc
        _ ≤ q * (a * p k + a) := Nat.mul_le_mul_left q hu
        _ = a * (q * p k) + q*a := by ring
        _ ≤ a * (u / a + q) + q*a :=
          Nat.add_le_add_right (Nat.mul_le_mul_left a (hb k).1) _
        _ = a * (u / a) + 2*q*a := by ring
        _ ≤ _ := Nat.add_le_add_right (Nat.mul_div_le u a) _
    · calc
        u = a * (u / a) + u % a := (Nat.div_add_mod u a).symm
        _ ≤ a * (q * p k + q) + q*a :=
          Nat.add_le_add (Nat.mul_le_mul_left a (hb k).2) (hm.trans (Nat.le_mul_of_pos_left a hq))
        _ = q * (a * p k) + 2*q*a := by ring
        _ ≤ _ := Nat.add_le_add_right (Nat.mul_le_mul_left q hl) _
  · intro k hk
    have hn : k ≠ z := fun h => hk (congrArg Fin.val h)
    unfold v
    rw [ite_eq_right hn, Nat.add_zero]
    exact dvd_mul_right a (p k)

end FixedRank.Pieces

/-! Distribute the successive differences of a partition among the
pieces. Summing back from the last row preserves the ordering. -/
namespace FixedRank.Pieces
open Finset

theorem rows {a q n : ℕ} (ha : 0 < a) (hq : 0 < q) {l : Fin n → ℕ} (hl : Antitone l) :
    ∃ v : Fin q → Fin n → ℕ, (∀ i, (∑ k, v k i) = l i) ∧
      (∀ k, Antitone (v k)) ∧
      (∀ k i, q * v k i ≤ l i + 2*n*q*a ∧ l i ≤ q * v k i + 2*n*q*a) ∧
      ∀ k, k.val ≠ 0 → ∀ i, a ∣ v k i := by
  cases n with
  | zero =>
    exact ⟨fun _ _ => 0, fun i => Fin.elim0 i, fun _ => antitone_const,
      fun _ i => Fin.elim0 i, fun _ _ i => Fin.elim0 i⟩
  | succ n =>
    induction n with
    | zero =>
      obtain ⟨u,hu,hb,hd⟩ := distribute ha hq (l 0)
      refine ⟨fun k _ => u k, ?_, fun _ => antitone_const, ?_, fun k hk _ => hd k hk⟩
      · intro i
        rw [show i = 0 from Fin.ext (by omega)]
        exact hu
      · intro k i
        rw [show i = 0 from Fin.ext (by omega)]
        exact hb k
    | succ n ih =>
      let p : Fin (n+1) → ℕ := fun i => l i.succ
      have hp : Antitone p := fun _ _ h => hl (Fin.succ_le_succ_iff.mpr h)
      have hrow : p 0 ≤ l 0 := hl (Fin.zero_le (0 : Fin (n+1)).succ)
      obtain ⟨v,hv,hva,hvb,hvd⟩ := ih (l := p) hp
      obtain ⟨u,hu,hub,hud⟩ := distribute ha hq (l 0 - p 0)
      let w (k : Fin q) : Fin (n+1+1) → ℕ := Fin.cons (u k + v k 0) (v k)
      have err : 2*(n+1+1)*q*a = 2*(n+1)*q*a + 2*q*a := by ring
      refine ⟨w, ?_, ?_, ?_, ?_⟩
      · intro i
        rcases Fin.eq_zero_or_eq_succ i with rfl | ⟨j,rfl⟩
        · simp only [w, Fin.cons_zero, sum_add_distrib, hu, hv, Nat.sub_add_cancel hrow]
        · simp only [w, Fin.cons_succ]
          exact hv j
      · intro k i j hij
        cases i using Fin.cases with
        | zero =>
          cases j using Fin.cases with
          | zero => exact le_rfl
          | succ j =>
            simp only [w, Fin.cons_zero, Fin.cons_succ]
            exact (hva k (Fin.zero_le j)).trans (Nat.le_add_left _ _)
        | succ i =>
          cases j using Fin.cases with
          | zero => simp at hij
          | succ j =>
            simp only [w, Fin.cons_succ]
            exact hva k (Fin.succ_le_succ_iff.mp hij)
      · intro k i
        rw [err]
        rcases Fin.eq_zero_or_eq_succ i with rfl | ⟨j,rfl⟩
        · simp only [w, Fin.cons_zero, Nat.mul_add q (u k) (v k 0)]
          have h₁ := hub k
          have h₂ := hvb k 0
          omega
        · simp only [w, Fin.cons_succ]
          have h := hvb k j
          dsimp only [p] at h
          omega
      · intro k hk i
        rcases Fin.eq_zero_or_eq_succ i with rfl | ⟨j,rfl⟩
        · simp only [w, Fin.cons_zero]
          exact dvd_add (hud k hk) (hvd k hk 0)
        · simp only [w, Fin.cons_succ]
          exact hvd k hk j

end FixedRank.Pieces

/-! Bounds for one of the pieces after rounding the average degree
and the lowest row. The error in the lowest row can absorb at most
half of the lower bound coming from the original row. -/
namespace FixedRank.Pieces

theorem piece_bounds {a b n q c L p K P T : ℕ}
    (ha : 1 ≤ a) (hbig : 4 * n * K ≤ a) (hq : 0 < q)
    (hT : T = (2*P+4) + 2*n^2)
    (hlo : q*T*a ≤ b) (hhi : b ≤ 2*q*T*a)
    (hrow : a*b ≤ K*L) (hp : L ≤ q*p + 2*n*q*a)
    (hc : q*c ≤ b + 2*n^2*q) (hc' : b ≤ q*c + 2*n^2*q) :
    (2*P+4)*a ≤ c ∧ c ≤ 3*T*a ∧ a*c ≤ 4*K*p := by
  have hsplit : q*T*a = q*((2*P+4)*a) + q*(2*n^2)*a := by rw [hT]; ring
  have hround : 2*n^2*q ≤ q*(2*n^2)*a := by
    calc
      _ = q*(2*n^2)*1 := by ring
      _ ≤ _ := Nat.mul_le_mul_left _ ha
  have hsmall : 2*n^2*q ≤ q*T*a := by
    rw [hsplit]
    exact hround.trans (Nat.le_add_left _ _)
  have htwice : q*c ≤ 2*b := by linarith only [hc, hsmall, hlo]
  have hqa : q*a ≤ b := by
    have ht : 1 ≤ T := by omega
    calc
      _ = q*1*a := by rw [Nat.mul_one]
      _ ≤ q*T*a := Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ ht)
      _ ≤ _ := hlo
  have herr : 2*(K*(2*n*q*a)) ≤ a*b := by
    calc
      _ = (4*n*K)*(q*a) := by ring
      _ ≤ _ := Nat.mul_le_mul hbig hqa
  have hparts : a*b ≤ K*(q*p) + K*(2*n*q*a) := by
    rw [← Nat.mul_add]
    exact hrow.trans (Nat.mul_le_mul_left _ hp)
  have hgain : a*b ≤ 2*(K*(q*p)) := by linarith only [herr, hparts]
  refine ⟨?_, ?_, ?_⟩
  · apply Nat.le_of_mul_le_mul_left _ hq
    linarith only [hsplit, hlo, hc', hround]
  · apply Nat.le_of_mul_le_mul_left _ hq
    calc
      _ ≤ b + 2*n^2*q := hc
      _ ≤ 2*q*T*a + q*T*a := Nat.add_le_add hhi hsmall
      _ = _ := by ring
  · apply Nat.le_of_mul_le_mul_left _ hq
    calc
      q*(a*c) = a*(q*c) := by ring
      _ ≤ a*(2*b) := Nat.mul_le_mul_left _ htwice
      _ = 2*(a*b) := by ring
      _ ≤ 2*(2*(K*(q*p))) := Nat.mul_le_mul_left _ hgain
      _ = _ := by ring

end FixedRank.Pieces

/-! Decompose a large degree into comparable pieces. The total mass
makes the first piece divisible by the same degree as the others. -/
namespace FixedRank.Pieces
open Finset

theorem split {a b d P K T : ℕ} {l : Shape d} (ha : 1 ≤ a)
    (hbig : 4*(d+1)*K ≤ a) (hT : T = (2*P+4)+2*(d+1)^2)
    (hb : T*a ≤ b) (hl : IsShape a b l) (hint : ∀ i, a*b ≤ K*l i) :
    ∃ q : ℕ, 0 < q ∧ ∃ (c : Fin q → ℕ) (v : Fin q → Shape d),
      (∑ k, c k) = b ∧ (∑ k, v k) = l ∧
      ∀ k, IsShape (c k) a (v k) ∧ (2*P+4)*a ≤ c k ∧ c k ≤ 3*T*a ∧
        ∀ i, a*c k ≤ 4*K*v k i := by
  let q := b / (T*a)
  have ht : 0 < T*a := Nat.mul_pos (by omega) ha
  have hq : 0 < q := Nat.div_pos hb ht
  have hlo : q*T*a ≤ b := by
    rw [Nat.mul_assoc]
    exact Nat.div_mul_le_self _ _
  have hhi : b ≤ 2*q*T*a := by
    calc
      b = T*a*q + b % (T*a) := (Nat.div_add_mod b (T*a)).symm
      _ ≤ T*a*q + T*a*q := Nat.add_le_add le_rfl
        ((Nat.mod_lt b ht).le.trans (Nat.le_mul_of_pos_right _ hq))
      _ = _ := by ring
  obtain ⟨v,hv,hanti,hbd,hdiv⟩ := rows ha hq hl.1
  let M (k : Fin q) := ∑ i, v k i
  have htot : (∑ k, M k) = a*b := by
    unfold M
    rw [sum_comm]
    simp_rw [hv]
    exact hl.2
  have hd (k : Fin q) : a ∣ M k := by
    by_cases hk : k.val = 0
    · have hr : a ∣ ∑ j ∈ univ.erase k, M j := by
        refine dvd_sum fun j hj => ?_
        have hj' : j.val ≠ 0 := fun h => (mem_erase.mp hj).1 (Fin.ext (h.trans hk.symm))
        exact dvd_sum fun i _ => hdiv j hj' i
      apply (Nat.dvd_add_right hr).mp
      rw [sum_erase_add _ _ (mem_univ k), htot]
      exact Nat.dvd_mul_right _ _
    · exact dvd_sum fun i _ => hdiv k hk i
  obtain ⟨c,hc⟩ := Classical.axiomOfChoice (show ∀ k, ∃ u, M k = a*u from hd)
  have hsum : (∑ k, c k) = b := by
    apply Nat.mul_left_cancel ha
    rw [mul_sum]
    simpa only [hc] using htot
  have hvsum : (∑ k, v k) = l := by
    funext i
    rw [sum_apply, hv]
  refine ⟨q,hq,c,v,hsum,hvsum,?_⟩
  intro k
  have hmass : (∑ i, v k i) = a*c k := hc k
  have hm : (∑ i, q * v k i) = a*(q*c k) := by
    rw [← mul_sum, hmass, Nat.mul_left_comm]
  have he : (∑ _i : Fin (d+1), 2*(d+1)*q*a) = a*(2*(d+1)^2*q) := by
    rw [sum_const, card_univ, Fintype.card_fin, smul_eq_mul]
    ring
  have h₁ := sum_le_sum (s := univ) fun i _ => (hbd k i).1
  have h₂ := sum_le_sum (s := univ) fun i _ => (hbd k i).2
  rw [hm, sum_add_distrib, hl.2, he, ← Nat.mul_add] at h₁
  rw [hl.2, sum_add_distrib, hm, he, ← Nat.mul_add] at h₂
  have bounds (i : Fin (d+1)) := piece_bounds ha hbig hq hT hlo hhi (hint i) (hbd k i).2
    (Nat.le_of_mul_le_mul_left h₁ ha) (Nat.le_of_mul_le_mul_left h₂ ha)
  exact ⟨⟨hanti k, hmass.trans (Nat.mul_comm _ _)⟩, (bounds 0).1, (bounds 0).2.1,
    fun i => (bounds i).2.2⟩

end FixedRank.Pieces
