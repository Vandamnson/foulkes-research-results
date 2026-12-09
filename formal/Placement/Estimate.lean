import Placement.Classes
import Placement.PacketTotal
import Placement.Test

/-! The two orientations share a rank-dependent constant. In each of
them it suffices to bound complete products on the nonzero profiles. -/
namespace FixedRank.Placement
open Finset Errors Layers
noncomputable section
variable {d T n g : ℕ} {l : Shape (d+2)}

def tests (p : CoreSet T d) (l : Shape (d+2)) (U : ℤ) : Prop :=
  (∀ L : List ℕ, L.sum ≤ 2*(d+1) → |evaluate p l (strips d L)| ≤ U) ∧
  (∀ L : List ℕ, L.sum ≤ 2*(d+1) →
    |evaluate p l (timesH (mass (tail (tail l)) - L.sum - mass (tail p.val.sum))
      (strips d L))| ≤ U)

def relevant (T n g : ℕ) (l : Shape (d+2)) :=
  (reps T d).filter (fun p => (∑ s ∈ packet p, grouped n g l s.val) ≠ 0)

theorem error_profiles (n : ℕ) (hg : 1 ≤ g) (hl : Antitone l) (hu : l 2 ≤ g) :
    errorSum n g l = ∑ p ∈ relevant (2*mass (tail l)) n g l,
      ∑ s ∈ packet p, grouped n g l s.val := by
  rw [regroup n hg hl hu, sum_packets, relevant, sum_filter]
  refine sum_congr rfl fun p _ => ?_
  split <;> simp_all only [ne_eq,not_not]

theorem uniform_packet_bound (d : ℕ) :
    ∃ K : ℤ, 0 ≤ K ∧ ∀ (T : ℕ) (p : CoreSet T d) (l : Shape (d+2)) (n g : ℕ) (U : ℤ),
      0 ≤ U → tests p l U → |∑ s ∈ packet p, grouped n g l s.val| ≤ K * U := by
  obtain ⟨C,_,hC⟩ := uniform_test d
  let A : ℤ := 2 * ((d+2 : ℕ) : ℤ) + ((d+3 : ℕ) : ℤ) * ((d+2 : ℕ) : ℤ) + 1
  refine ⟨A*C, mul_nonneg ?_ (Nat.cast_nonneg _),?_⟩
  · unfold A
    exact add_nonneg (add_nonneg (mul_nonneg (by decide) (Nat.cast_nonneg _))
      (mul_nonneg (Nat.cast_nonneg _) (Nat.cast_nonneg _))) (by decide)
  · intro T p l n g U hU ht
    obtain ⟨h0,hw,hc⟩ := hC T p l U hU ht.1 ht.2
    rw [mul_assoc]
    exact packet_grouped_bound p l n g _ (mul_nonneg (Nat.cast_nonneg _) hU) hc hw h0

theorem uniform_error_bound (d : ℕ) :
    ∃ K : ℤ, 0 ≤ K ∧ ∀ (n g : ℕ) (l : Shape (d+2)),
      1 ≤ g → Antitone l → l 2 ≤ g →
      ∀ U : CoreSet (2*mass (tail l)) d → ℤ,
        (∀ p ∈ relevant (2*mass (tail l)) n g l, 0 ≤ U p ∧ tests p l (U p)) →
        |errorSum n g l| ≤ K * ∑ p ∈ relevant (2*mass (tail l)) n g l, U p := by
  obtain ⟨K,hK,hb⟩ := uniform_packet_bound d
  refine ⟨K,hK,?_⟩
  intro n g l hg hl hu U ht
  rw [error_profiles n hg hl hu,mul_sum]
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun p hp => ?_)
  exact hb _ p l n g _ (ht p hp).1 (ht p hp).2

end
end FixedRank.Placement
