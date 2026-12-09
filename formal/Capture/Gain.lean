import Capture.Pairs

/-! Any finite set of pair profiles gives a lower bound for the total
gain. Profiles without active representatives contribute zero. -/
namespace FixedRank.Capture
open Layers Finset
noncomputable section

variable {d : ℕ}

def contributionAt (T a b r : ℕ) (t : Shape d) (q : Multiset PairTag) : ℤ :=
  ∑ p ∈ (univ.filter fun p : CorePair T d => active a b r (p.1.val.sum 0) p.2.val.card)
    with profile p = q, weightTerm t (pairWeight p)

theorem contributionAt_nonneg {T a b r : ℕ} {t : Shape d} {q : Multiset PairTag}
    (ht : Antitone t) : 0 ≤ contributionAt T a b r t q := by
  unfold contributionAt
  refine closed_nonneg _ ?_ _ ht
  intro p hp z he
  obtain ⟨ha,hq⟩ := mem_filter.mp hp
  exact mem_filter.mpr ⟨mem_filter.mpr ⟨mem_univ _,profile_active (mem_filter.mp ha).2 he⟩,
    he.trans hq⟩

theorem gain_leading (S : Finset (Multiset PairTag)) (T a b r : ℕ) (t : Shape d)
    (ht : Antitone t) :
    ∑ q ∈ S, contributionAt T a b r t q ≤ Boundary.gainSum T a b r t := by
  let A := univ.filter fun p : CorePair T d => active a b r (p.1.val.sum 0) p.2.val.card
  have hi : ∀ p ∈ A, profile p ∈ S ∪ A.image profile :=
    fun p hp => mem_union.mpr (Or.inr (mem_image_of_mem _ hp))
  calc
    _ ≤ ∑ q ∈ S ∪ A.image profile, contributionAt T a b r t q :=
      sum_le_sum_of_subset_of_nonneg (fun _ hq => mem_union.mpr (Or.inl hq))
        (fun _ _ _ => contributionAt_nonneg ht)
    _ = ∑ p ∈ A, weightTerm t (pairWeight p) :=
      sum_fiberwise_of_maps_to hi (fun p => weightTerm t (pairWeight p))
    _ = Boundary.gainSum T a b r t := by rw [Boundary.gainSum,← sum_filter]

end
end FixedRank.Capture
