import FixedRank.Coefficients
import Mathlib.Data.Multiset.Filter
import Mathlib.Data.Multiset.Replicate

/-! Removing all copies of the pure first-variable monomial is reversible.
The first coordinate of a full configuration is forced by total degree. -/
namespace FixedRank
noncomputable section
open Multiset
variable {d a b : ℕ} {l : Shape d} {σ : Equiv.Perm (Fin (d+1))}

def Padded (a b : ℕ) (l : Shape d) (σ : Equiv.Perm (Fin (d+1))) :=
  {s : Multiset (Slot d) // s.card = a ∧ (∀ v ∈ s, mass v ≤ b) ∧ Shift l σ s}

def trim (s : Multiset (Slot d)) := s.filter (fun v => v ≠ 0)

def pad (a : ℕ) (s : Multiset (Slot d)) := s + replicate (a - s.card) 0

theorem pad_trim (s : Multiset (Slot d)) : pad s.card (trim s) = s := by
  let z := s.filter (fun v => ¬ v ≠ 0)
  have he : trim s + z = s := filter_add_not (fun v => v ≠ 0) s
  have hz : z = replicate z.card 0 := eq_replicate_card.mpr (by
    intro v hv
    exact not_not.mp (mem_filter.mp hv).2)
  have hc := congrArg Multiset.card he
  rw [card_add] at hc
  unfold pad
  rw [show s.card - (trim s).card = z.card by omega, ← hz, he]

theorem trim_sum (s : Multiset (Slot d)) : (trim s).sum = s.sum := by
  have he := congrArg Multiset.sum (pad_trim s)
  simpa [pad] using he

theorem trim_pad {s : Multiset (Slot d)} (h : Fits a b s) : trim (pad a s) = s := by
  have hs : s.filter (fun v => v ≠ 0) = s := filter_eq_self.mpr (by
    intro v hv hzero
    have := (h.2 v hv).1
    simp [hzero, mass] at this)
  unfold trim pad
  rw [filter_add, hs]
  have hz : (replicate (a-s.card) (0 : Slot d)).filter (fun v => v ≠ 0) = 0 :=
    filter_eq_nil.mpr fun _ hv => not_not.mpr (eq_of_mem_replicate hv)
  rw [hz, add_zero]

def paddedEquiv (a b : ℕ) (l : Shape d) (σ : Equiv.Perm (Fin (d+1))) :
    Config a b l σ ≃ Padded a b l σ where
  toFun x := ⟨pad a x.val, by
    rcases x with ⟨s,hs,h⟩
    change (pad a s).card = a ∧ (∀ v ∈ pad a s, mass v ≤ b) ∧ Shift l σ (pad a s)
    refine ⟨?_, ?_, ?_⟩
    · simp [pad, Nat.add_sub_of_le hs.1]
    · intro v hv
      rcases mem_add.mp hv with hv | hv
      · exact (hs.2 v hv).2
      · rw [eq_of_mem_replicate hv]
        simp [mass]
    · simpa [Shift, pad] using h⟩
  invFun x := ⟨trim x.val, by
    rcases x with ⟨s,hcard,hs,h⟩
    change Fits a b (trim s) ∧ Shift l σ (trim s)
    refine ⟨⟨(card_le_card (filter_le _ _)).trans_eq hcard, ?_⟩, ?_⟩
    · intro v hv
      obtain ⟨hm,hn⟩ := mem_filter.mp hv
      refine ⟨Nat.pos_of_ne_zero (fun hz => hn ?_), hs v hm⟩
      funext i
      exact Nat.eq_zero_of_le_zero ((slot_le_mass v i).trans_eq hz)
    · unfold Shift
      rw [trim_sum]
      exact h⟩
  left_inv x := by
    apply Subtype.ext
    exact trim_pad x.property.1
  right_inv x := by
    rcases x with ⟨s,rfl,hs,h⟩
    apply Subtype.ext
    exact pad_trim s

/-- The total first exponent, written without a subtraction under the sum. -/
theorem first_exponent (hl : IsShape a b l) (x : Padded a b l σ) :
    a*b - mass x.val.sum = l 0 + (σ 0).val := by
  have h := shift_mass x.property.2.2
  have hd := hl.2
  rw [Fin.sum_univ_succ] at hd
  change l 0 + mass (tail l) = a*b at hd
  omega

end
end FixedRank
