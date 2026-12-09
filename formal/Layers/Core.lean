import FixedRank.FirstBoundary
import FixedRank.TailAlt

/-! Strip out all unit slots. The remaining multiset and the queried
weight determine the missing units, including their multiplicities. -/
namespace FixedRank.Layers
open Multiset
variable {d a b T : ℕ}

abbrev Core (b T d : ℕ) := {s : Multiset (Slot d) //
  mass s.sum ≤ T ∧ ∀ v ∈ s, 2 ≤ mass v ∧ mass v ≤ b}

theorem core_size {s : Multiset (Slot d)} (h : ∀ v ∈ s, 2 ≤ mass v) :
    2 * s.card ≤ mass s.sum := by
  induction s using Multiset.induction_on with
  | empty => simp
  | @cons v s ih =>
    have hv := h v (mem_cons_self _ _)
    have hs := ih (fun w hw => h _ (mem_cons_of_mem hw))
    rw [card_cons,mass_cons]
    omega

instance coreFinite (b T d : ℕ) : Finite (Core b T d) := by
  classical
  let f : Core b T d → (Fin d → Fin (b+1)) → Fin (T+1) := fun s v =>
    ⟨s.val.count (fun i => (v i).val), by
      have hc := Multiset.count_le_card (fun i => (v i).val) s.val
      have hs := core_size (s:=s.val) (fun w hw => (s.property.2 w hw).1)
      have hm := s.property.1
      omega⟩
  apply Finite.of_injective f
  intro s t h
  apply Subtype.ext
  apply Multiset.ext.mpr
  intro v
  by_cases hv : mass v ≤ b
  · let w : Fin d → Fin (b+1) := fun i =>
      ⟨v i,Nat.lt_succ_of_le ((slot_le_mass v i).trans hv)⟩
    exact congrArg Fin.val (congrFun h w)
  · have hs : v ∉ s.val := fun hm => hv (s.property.2 v hm).2
    have ht : v ∉ t.val := fun hm => hv (t.property.2 v hm).2
    rw [Multiset.count_eq_zero_of_notMem hs, Multiset.count_eq_zero_of_notMem ht]

def big (s : Multiset (Slot d)) := s.filter fun v => 2 ≤ mass v

def small (s : Multiset (Slot d)) := s.filter fun v => ¬ 2 ≤ mass v

theorem split_slots (s : Multiset (Slot d)) : big s + small s = s :=
  Multiset.filter_add_not _ _

theorem split_mass (s : Multiset (Slot d)) :
    mass (big s).sum + mass (small s).sum = mass s.sum := by
  conv_rhs => rw [← split_slots s, Multiset.sum_add]
  simp only [mass,Pi.add_apply,Finset.sum_add_distrib]

theorem small_units {s : Multiset (Slot d)} (hs : Fits a b s) :
    units (small s).sum = small s := by
  apply units_multiset_sum
  intro v hv
  obtain ⟨hm,hn⟩ := mem_filter.mp hv
  have := (hs.2 v hm).1
  omega

theorem big_core (s : Core b T d) (z : Slot d) :
    big (s.val + units z) = s.val := by
  unfold big
  rw [filter_add]
  have he : s.val.filter (fun v => 2 ≤ mass v) = s.val :=
    filter_eq_self.mpr fun v hv => (s.property.2 v hv).1
  have hz : (units z).filter (fun v => 2 ≤ mass v) = 0 := by
    apply filter_eq_nil.mpr
    intro v hv
    rw [units_mem_one z v hv]
    decide
  rw [he,hz,add_zero]

def strip {l : Shape d} {σ : Equiv.Perm (Fin (d+1))} (x : Config a b l σ) :
    Core b (mass (tail l)) d := by
  refine ⟨big x.val,?_,?_⟩
  · have := split_mass x.val
    have := shift_mass x.property.2
    omega
  · intro v hv
    obtain ⟨hm,hn⟩ := mem_filter.mp hv
    exact ⟨hn,(x.property.1.2 v hm).2⟩

theorem restore_slots {s : Multiset (Slot d)} (hs : Fits a b s) :
    big s + units (small s).sum = s := by rw [small_units hs,split_slots]

theorem size_eq {s : Multiset (Slot d)} (hs : Fits a b s) :
    s.card + mass (big s).sum = (big s).card + mass s.sum := by
  have h1 := congrArg Multiset.card (restore_slots hs)
  rw [card_add,card_units] at h1
  have h2 := split_mass s
  omega

end FixedRank.Layers
