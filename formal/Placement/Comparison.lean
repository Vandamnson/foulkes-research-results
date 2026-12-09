import Placement.Best
import Placement.PacketSaving
import Errors.Gap

/-! A sufficient comparison involving only complete products and
an explicit finite collection of contributing profiles. -/
namespace FixedRank.Placement
open Finset Layers Errors Boundary
noncomputable section
variable {d T a b n g C H : ℕ} {l : Shape (d+2)}

def peakSum (n g : ℕ) (l : Shape (d+2)) : ℤ :=
  ∑ p ∈ relevant (2*mass (tail l)) n g l, peak p l

theorem relevant_saving {p : CoreSet T d} (hp : p ∈ relevant T n g l)
    (ha : a ≤ n) (hg : a ≤ g) (hab : a < b) (hl : Antitone l)
    (hsep : 5*mass (tail (tail l)) + H + buffer a (l 1) C ≤ a) :
    ∃ (m : ℕ) (t u : Multiset (Shape (d+1))),
      m ≤ 2 ∧ Erasure g m p.val t u ∧
      ∀ z : ℕ, z ≤ (positives t).sum 0 + H →
        ∃ N : ℕ, N + z + a = l 1 ∧ active a b (l 1) (N+z) 1 ∧
          (a+2)^C * Nat.card (ScalarFiber (2-m) (scalars t).card
            (scalars t).sum (singles (2-m) (scalars t))) ≤ noOnesCount N :=
  packet_saving p ha hg hab hl (mem_filter.mp hp).2 hsep

theorem comparison (d : ℕ) :
    ∃ K : ℤ, 0 ≤ K ∧ ∀ (a b : ℕ) (l : Shape (d+2)), 1 ≤ a → a ≤ b → Antitone l →
      l 2 ≤ a → K * (peakSum a b l + peakSum b a l) ≤
        gainSum (mass (tail l)) a b (l 1) (tail (tail l)) → coeff a b l ≤ coeff b a l := by
  obtain ⟨K,hK,h⟩ := peak_bound d
  refine ⟨K,hK,?_⟩
  intro a b l ha hab hl hu he
  rw [comparison_iff ha hab hl hu]
  unfold peakSum at he
  rw [mul_add] at he
  have h₁ := (le_abs_self _).trans (h a b l (ha.trans hab) hl (hu.trans hab))
  have h₂ := (neg_le_abs _).trans (h b a l ha hl hu)
  omega

end
end FixedRank.Placement
