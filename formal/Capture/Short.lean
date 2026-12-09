import Capture.Bound
import Capture.Polynomial
import Capture.Separation

/-! A finite coefficient comparison in the part of the thin range where
the scalar partition saving absorbs all profile multiplicities. -/
namespace FixedRank.Capture
open Allocation Placement Layers Boundary
noncomputable section

private theorem absorb {K P D G X Y : ℤ} (hk : 0 ≤ K) (hp : 0 < P) (hg : 0 ≤ G)
    (hx : P * X ≤ D * G) (hy : P * Y ≤ D * G) (hd : D * (2*K) ≤ P) :
    K * (X + Y) ≤ G := by
  apply le_of_mul_le_mul_left _ hp
  calc
    _ = K * (P * X + P * Y) := by rw [← mul_add, mul_left_comm]
    _ ≤ K * (D * G + D * G) := mul_le_mul_of_nonneg_left (add_le_add hx hy) hk
    _ = (D * (2*K)) * G := by ring
    _ ≤ P * G := mul_le_mul_of_nonneg_right hd hg

theorem short_comparison (d : ℕ) :
    ∃ N : ℕ, ∀ (a b : ℕ) (l : Shape (d+2)), N ≤ a → a < b → Antitone l →
      2 ≤ l 2 → l 1 ≤ a^2 →
      5*mass (tail (tail l)) + overhead d (mass (tail (tail l))) +
        buffer a (l 1) 52 ≤ a → coeff a b l ≤ coeff b a l := by
  obtain ⟨K,hK,h⟩ := Placement.comparison d
  refine ⟨max (d+3) K.toNat,?_⟩
  intro a b l ha hab hl h₂ hr hsep
  have hd := le_of_max_le_left ha
  have hka : K ≤ (a:ℤ)+2 := by omega
  have hv : mass (tail (tail l)) ≤ a := by omega
  have hu : l 2 ≤ a := (slot_le_mass (tail (tail l)) 0).trans hv
  have ht : Antitone (tail (tail l)) := fun _ _ h' =>
    hl (Fin.succ_le_succ_iff.mpr (Fin.succ_le_succ_iff.mpr h'))
  apply h a b l (by omega) hab.le hl hu
  have hx := bound (le_refl a) hab.le hab hl h₂ hsep
  have hy := bound hab.le (le_refl a) hab hl h₂ hsep
  refine absorb hK ?_ (gain_nonneg _ _ _ _ ht) hx hy ?_
  · exact Nat.cast_pos.mpr (Nat.pow_pos (by omega))
  · have hm : mass (tail l) = l 1 + mass (tail (tail l)) := mass_tail (tail l)
    rw [hm]
    exact poly_le hd hr hv hK hka

end
end FixedRank.Capture
