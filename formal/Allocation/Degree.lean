import Allocation.Peak

/-! A nonzero transverse test has no missing degree. In particular the
peak counts only extras whose degrees fill the residual shape exactly. -/
namespace FixedRank.Allocation
open Placement Errors Layers Finset

variable {d T : ℕ}

theorem strips_degree (L : List ℕ) (t v : Shape d)
    (h : strips d L (unfilled t v) ≠ 0) : L.sum + mass v = mass t := by
  induction L generalizing v with
  | nil =>
    change evalWeight t v (numerator (0 : Shape d)) ≠ 0 at h
    rw [evalWeight_empty] at h
    rw [List.sum_nil,zero_add]
    exact weightTerm_mass t v h
  | cons j L ih =>
    change timesH j (strips d L) (unfilled t v) ≠ 0 at h
    unfold timesH at h
    obtain ⟨w,hw,hne⟩ := exists_ne_zero_of_sum_ne_zero h
    rw [← unfilled_add] at hne
    have he := ih (v+w) hne
    have hm : mass (v+w) = mass v + mass w := by
      simp only [mass,Pi.add_apply,sum_add_distrib]
    rw [hm,(mem_monomials _).mp hw] at he
    rw [List.sum_cons]
    omega

theorem extra_degree (p : CoreSet T d) (l : Shape (d+2)) (hl : Antitone l)
    (hp : peak p l ≠ 0) :
    (extras p l (best p l)).sum + mass (tail p.val.sum) = mass (tail (tail l)) := by
  rw [peak_char p l hl,packetChar,← evaluate_strips p (tail (tail l)) (extras p l (best p l)),
    evalFamily_apply] at hp
  obtain ⟨s,hs,hne⟩ := exists_ne_zero_of_sum_ne_zero hp
  have ht : tags s.val = tags p.val := (mem_filter.mp hs).2
  rw [← tags_tail_mass ht]
  exact strips_degree _ _ _ hne

end FixedRank.Allocation
