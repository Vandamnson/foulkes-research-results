import Layers.Formula

namespace FixedRank.Errors
open Layers Finset

variable {d : ℕ}

def FitsCore (g T : ℕ) (s : Multiset (Slot d)) : Prop :=
  mass s.sum ≤ T ∧ ∀ v ∈ s, mass v ≤ g

instance fitsCoreDec (g T : ℕ) (s : Multiset (Slot d)) :
    Decidable (FitsCore g T s) := by
  unfold FitsCore
  infer_instance

theorem enlarged_coeff {d : ℕ} (n g : ℕ) (hg : 1 ≤ g) (l : Shape d) :
    coeff n g l = ∑ s : Core (2 * mass (tail l)) (2 * mass (tail l)) d,
      if FitsCore g (mass (tail l)) s.val then contribution n l s.val else 0 := by
  rw [coeff_core n g hg l, ← sum_filter]
  have key : ∀ s : Core g (mass (tail l)) d,
      mass s.val.sum ≤ 2 * mass (tail l) ∧
        ∀ v ∈ s.val, 2 ≤ mass v ∧ mass v ≤ 2 * mass (tail l) := by
    intro s
    have h2 := s.property.1
    refine ⟨by omega, fun v hv => ⟨(s.property.2 v hv).1, ?_⟩⟩
    have h1 := member_mass_le hv
    omega
  let inc : Core g (mass (tail l)) d →
      Core (2 * mass (tail l)) (2 * mass (tail l)) d :=
    fun s => ⟨s.val, key s⟩
  refine sum_bij (fun s _ => inc s) ?_ ?_ ?_ (fun _ _ => rfl)
  · intro s _
    rw [mem_filter]
    refine ⟨mem_univ _, ?_⟩
    unfold FitsCore
    exact ⟨s.property.1, fun v hv => (s.property.2 v hv).2⟩
  · intro a _ b _ h
    exact Subtype.ext (congrArg (fun x : Core (2 * mass (tail l)) (2 * mass (tail l)) d => x.val) h)
  · intro t ht
    have h : FitsCore g (mass (tail l)) t.val := (mem_filter.mp ht).2
    unfold FitsCore at h
    exact ⟨⟨t.val, h.1, fun v hv => ⟨(t.property.2 v hv).1, h.2 v hv⟩⟩,
      mem_univ _, rfl⟩

end FixedRank.Errors

