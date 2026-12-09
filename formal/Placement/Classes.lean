import Placement.Group

/-! Choose one core for each realized multiset of tags. Each core
appears in exactly one of the packets indexed by these representatives. -/
namespace FixedRank.Placement
open Finset
noncomputable section
variable {T d : ℕ} {p q : CoreSet T d}

private def realizedTags (T d : ℕ) : Finset (Multiset (ℕ × ℕ)) :=
  univ.image fun s : CoreSet T d => tags s.val

private theorem realized (u : ↥(realizedTags T d)) :
    ∃ s : CoreSet T d, tags s.val = u.val := by
  obtain ⟨s, _, hs⟩ := mem_image.mp u.property
  exact ⟨s, hs⟩

private def pickRep (u : ↥(realizedTags T d)) : CoreSet T d :=
  Classical.choose (realized u)

private theorem pickRep_tags (u : ↥(realizedTags T d)) : tags (pickRep u).val = u.val :=
  Classical.choose_spec (realized u)

def reps (T d : ℕ) : Finset (CoreSet T d) :=
  (realizedTags T d).attach.image pickRep

theorem reps_inj (hp : p ∈ reps T d) (hq : q ∈ reps T d)
    (h : tags p.val = tags q.val) : p = q := by
  obtain ⟨u, _, rfl⟩ := mem_image.mp hp
  obtain ⟨v, _, rfl⟩ := mem_image.mp hq
  rw [pickRep_tags, pickRep_tags] at h
  exact congrArg pickRep (Subtype.ext h)

theorem reps_exists (s : CoreSet T d) :
    ∃ p ∈ reps T d, tags s.val = tags p.val := by
  let u : ↥(realizedTags T d) := ⟨tags s.val, mem_image.mpr ⟨s, mem_univ _, rfl⟩⟩
  exact ⟨pickRep u, mem_image.mpr ⟨u, mem_attach _ _, rfl⟩, (pickRep_tags u).symm⟩

theorem sum_packets (T d : ℕ) (F : CoreSet T d → ℤ) :
    (∑ s, F s) = ∑ p ∈ reps T d, ∑ s ∈ packet p, F s := by
  unfold packet
  simp_rw [sum_filter]
  conv_rhs => rw [sum_comm]
  refine sum_congr rfl fun s _ => ?_
  obtain ⟨p, hp, he⟩ := reps_exists s
  rw [sum_eq_single_of_mem p hp, ite_eq_left he]
  intro q hq hne
  exact ite_eq_right fun h => hne (reps_inj hq hp (h.symm.trans he))

end
end FixedRank.Placement
