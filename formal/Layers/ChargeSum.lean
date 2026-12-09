import Layers.TwoTerms
import Layers.PairGate

/-! Remove the unit vectors a second time. For a fixed pair of multisets
only one inequality involves the outer degree. -/
namespace FixedRank.Layers
open Finset
noncomputable section
variable {a b d : ℕ} {l : Shape (d+2)}

abbrev CorePair (T d : ℕ) := Core T T (d+2) × Core T T (d+1)

def pairWeight {T : ℕ} (p : CorePair T d) : Shape d :=
  tail p.1.val.sum + p.2.val.sum

def pairTerm (a : ℕ) (l : Shape (d+2)) {T : ℕ} (p : CorePair T d) : ℤ :=
  if p.1.val.sum 0 + a + 1 ≤ l 1 + p.2.val.card then
    weightTerm (tail (tail l)) (pairWeight p) else 0

theorem signed_count {α : Type} [Fintype α] (P : α → Prop) [DecidablePred P] (z : ℤ) :
    (∑ x : α, if P x then z else 0) = z * (Nat.card {x // P x} : ℤ) := by
  rw [Nat.card_eq_fintype_card,Fintype.card_subtype,← sum_boole,mul_sum]
  exact sum_congr rfl fun x _ => by split <;> simp

theorem pairTerm_eq (a : ℕ) (l : Shape (d+2)) {T : ℕ} (p : CorePair T d) :
    pairTerm a l p = ∑ ρ : Equiv.Perm (Fin (d+2)),
      if PairAccepts a l ρ p.1.val p.2.val then (Equiv.Perm.sign ρ : ℤ) else 0 := by
  have he (ρ : Equiv.Perm (Fin (d+2))) : PairAccepts a l ρ p.1.val p.2.val ↔
      p.1.val.sum 0 + a + 1 ≤ l 1 + p.2.val.card ∧
      ∀ i, (pairWeight p i : ℤ) ≤ tailArg (shifted (tail (tail l))) ρ i := by
    unfold PairAccepts
    refine and_congr_right fun _ => forall_congr' fun i => ?_
    simp only [pairWeight,Pi.add_apply,tailArg,shifted,tail,Fin.val_succ]
    omega
  rw [pairTerm,weightTerm,← Series.tail_kernel]
  simp_rw [he]
  split
  next h => simp only [h,true_and]
  next h => simp [h]

theorem charge_pair_sum (l : Shape (d+2)) (ht : mass (tail l) ≤ 2*a+1)
    (hb : mass (tail l) ≤ a+b) :
    (∑ s : Core b (mass (tail l)) (d+2), chargeSum a l s.val) =
      ∑ p : CorePair (mass (tail l)) d, pairTerm a l p := by
  unfold chargeSum
  simp_rw [pairTerm_eq]
  rw [sum_comm]
  conv_rhs => rw [sum_comm]
  refine sum_congr rfl fun ρ _ => ?_
  rw [signed_count,signed_count,Nat.card_congr (pairEquiv a b l ρ ht hb)]

theorem coeff_pair (hb : 1 ≤ b) (hl : Antitone l) (ht : mass (tail l) ≤ 2*a+1)
    (hu : mass (tail l) + l 2 ≤ 2*a+2) (hab : mass (tail l) ≤ a+b) :
    coeff a b l = fullSum b (tail l) -
      ∑ p : CorePair (mass (tail l)) d, pairTerm a l p := by
  rw [coeff_two hb hl ht hu, charge_pair_sum l ht hab]

end
end FixedRank.Layers
