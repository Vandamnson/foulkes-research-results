import Placement.Budget
import Placement.Transverse
import Placement.Absorb
import Layers.Gap

/-! The error budget leaves enough degree to pay any specified polynomial
factor, under a finite separation inequality. Only the scalar multiplicities
are compared here. The transverse factors still have to be placed. -/
namespace FixedRank.Placement
open Layers Errors
noncomputable section
variable {d a b n g C H : ℕ} {l : Shape (d+2)} {s : Multiset (Shape (d+1))}

def buffer (a r C : ℕ) := (C+1)*(Nat.log 2 (a+2)+1)*(4*r.sqrt+5)

theorem saving_of_eligible (ha : a ≤ n) (hg : a ≤ g) (hab : a < b)
    (hs : ∀ w ∈ s, 2 ≤ mass w) (hv : mass (tail s.sum) ≤ mass (tail (tail l)))
    (he : eligible n g l s)
    (hsep : 5*mass (tail (tail l)) + H + buffer a (l 1) C ≤ a) :
    ∃ (m : ℕ) (t u : Multiset (Shape (d+1))),
      m ≤ 2 ∧ Erasure g m s t u ∧
      ∀ z : ℕ, z ≤ (positives t).sum 0 + H →
        ∃ N : ℕ, N + z + a = l 1 ∧ active a b (l 1) (N+z) 1 ∧
          (a+2)^C * Nat.card (ScalarFiber (2-m) (scalars t).card
            (scalars t).sum (singles (2-m) (scalars t))) ≤ noOnesCount N := by
  obtain ⟨m,t,u,hm,her,hc⟩ := budget_of_eligible ha hg hs hv he
  refine ⟨m,t,u,hm,her,?_⟩
  intro z hz
  have ht : ∀ i ∈ scalars t, 2-m ≤ i := fun i hi =>
    (Nat.sub_le 2 m).trans (scalars_lower (her.lower hs) i hi)
  have hsum := residual_sum ht
  unfold cost at hc
  let N := l 1 - a - z
  have hN : N + z + a = l 1 := by unfold N; omega
  refine ⟨N,hN,⟨by decide,?_⟩,?_⟩
  · unfold inBand
    omega
  · apply fiber_absorb (r:=l 1) (by omega)
    unfold buffer at hsep
    omega

theorem saving (ha : a ≤ n) (hg : a ≤ g) (hab : a < b) (hl : Antitone l)
    (hs : ∀ w ∈ s, 2 ≤ mass w) (he : remainder n g l s ≠ 0)
    (hsep : 5*mass (tail (tail l)) + H + buffer a (l 1) C ≤ a) :
    ∃ (m : ℕ) (t u : Multiset (Shape (d+1))),
      m ≤ 2 ∧ Erasure g m s t u ∧
      ∀ z : ℕ, z ≤ (positives t).sum 0 + H →
        ∃ N : ℕ, N + z + a = l 1 ∧ active a b (l 1) (N+z) 1 ∧
          (a+2)^C * Nat.card (ScalarFiber (2-m) (scalars t).card
            (scalars t).sum (singles (2-m) (scalars t))) ≤ noOnesCount N := by
  exact saving_of_eligible ha hg hab hs (remainder_tail he) (support hl he) hsep

end
end FixedRank.Placement
