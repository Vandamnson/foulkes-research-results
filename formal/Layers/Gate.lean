import Layers.Core

/-! A configuration is recovered from its slots of mass at least two
by complementary unit vectors. The outer bound becomes one inequality
on the first Weyl permutation value. -/
namespace FixedRank.Layers
open Multiset
variable {a b d : ℕ} {l : Shape d} {σ : Equiv.Perm (Fin (d+1))}

def Accepts (a : ℕ) (l : Shape d) (σ : Equiv.Perm (Fin (d+1)))
    (s : Multiset (Slot d)) : Prop :=
  mass (tail l) + s.card ≤ a + mass s.sum + (σ 0).val ∧
    ∀ i, s.sum i + i.succ.val ≤ l i.succ + (σ i.succ).val

instance acceptsDec (a : ℕ) (l : Shape d) (σ : Equiv.Perm (Fin (d+1)))
    (s : Multiset (Slot d)) : Decidable (Accepts a l σ s) := by
  unfold Accepts
  infer_instance

def complement (l : Shape d) (σ : Equiv.Perm (Fin (d+1)))
    (s : Multiset (Slot d)) : Slot d :=
  fun i => l i.succ + (σ i.succ).val - (s.sum i + i.succ.val)

theorem split_coord (s : Multiset (Slot d)) (i : Fin d) :
    (big s).sum i + (small s).sum i = s.sum i := by
  exact congrFun ((Multiset.sum_add (big s) (small s)).symm.trans
    (congrArg Multiset.sum (split_slots s))) i

theorem strip_accepts (x : Config a b l σ) : Accepts a l σ (strip x).val := by
  change Accepts a l σ (big x.val)
  constructor
  · have h := size_eq x.property.1
    have ht := shift_mass x.property.2
    have hc := x.property.1.1
    omega
  · intro i
    have h := split_coord x.val i
    have hi := x.property.2 i
    omega

theorem complement_strip (x : Config a b l σ) :
    complement l σ (strip x).val = (small x.val).sum := by
  funext i
  have hi := x.property.2 i
  have h := split_coord x.val i
  change l i.succ + (σ i.succ).val - ((big x.val).sum i + i.succ.val) = _
  omega

theorem joined_shift {s : Multiset (Slot d)} (h : Accepts a l σ s) :
    Shift l σ (s + units (complement l σ s)) := by
  intro i
  rw [Multiset.sum_add,units_sum,Pi.add_apply]
  have hi := h.2 i
  unfold complement
  omega

def join (hb : 1 ≤ b) (s : Core b (mass (tail l)) d) (h : Accepts a l σ s.val) :
    Config a b l σ := by
  refine ⟨s.val + units (complement l σ s.val),⟨?_,?_⟩,joined_shift h⟩
  · have hs := shift_mass (joined_shift h)
    rw [Multiset.sum_add,units_sum] at hs
    have hm (x y : Slot d) : mass (x+y) = mass x + mass y := by
      simp only [mass,Pi.add_apply,Finset.sum_add_distrib]
    rw [hm] at hs
    rw [card_add,card_units]
    have ht := h.1
    omega
  · intro v hv
    rcases mem_add.mp hv with hv | hv
    · obtain ⟨h1,h2⟩ := s.property.2 v hv
      exact ⟨by omega,h2⟩
    · rw [units_mem_one _ _ hv]
      exact ⟨by decide,hb⟩

def coreEquiv (a b : ℕ) (hb : 1 ≤ b) (l : Shape d) (σ : Equiv.Perm (Fin (d+1))) :
    Config a b l σ ≃ {s : Core b (mass (tail l)) d // Accepts a l σ s.val} where
  toFun x := ⟨strip x,strip_accepts x⟩
  invFun y := join hb y.val y.property
  left_inv x := by
    apply Subtype.ext
    change (strip x).val + units (complement l σ (strip x).val) = x.val
    rw [complement_strip]
    exact restore_slots x.property.1
  right_inv y := Subtype.ext (Subtype.ext (big_core y.val _))

end FixedRank.Layers
