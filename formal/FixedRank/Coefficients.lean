import Mathlib.GroupTheory.Perm.Sign
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Pi
import Mathlib.SetTheory.Cardinal.Finite

/-!
The character of h_outer[h_inner] in d+1 variables counts unordered collections
of outer monomials of degree inner. Omit the first exponent of each monomial.
Omit slots containing only the first variable, recovering them by padding.
Extract a Schur coefficient by alternating the d+1 Weyl shifts. The signed
index is written as a natural-number equality to avoid truncated subtraction.
-/
namespace FixedRank
noncomputable section

abbrev Shape (d : ℕ) := Fin (d+1) → ℕ
abbrev Slot (d : ℕ) := Fin d → ℕ

variable {d : ℕ}

def mass (v : Slot d) : ℕ := ∑ i, v i

def tail (l : Shape d) : Slot d := fun i => l i.succ

def IsShape (a b : ℕ) (l : Shape d) : Prop :=
  Antitone l ∧ ∑ i, l i = a*b

def Fits (outer inner : ℕ) (s : Multiset (Slot d)) : Prop :=
  s.card ≤ outer ∧ ∀ v ∈ s, 0 < mass v ∧ mass v ≤ inner

def Shift (l : Shape d) (σ : Equiv.Perm (Fin (d+1))) (s : Multiset (Slot d)) : Prop :=
  ∀ i : Fin d, s.sum i + i.succ.val = l i.succ + (σ i.succ).val

def Config (outer inner : ℕ) (l : Shape d) (σ : Equiv.Perm (Fin (d+1))) :=
  {s : Multiset (Slot d) // Fits outer inner s ∧ Shift l σ s}

theorem slot_le_mass (v : Slot d) (i : Fin d) : v i ≤ mass v :=
  Finset.single_le_sum (f := v) (fun _ _ => Nat.zero_le _) (Finset.mem_univ i)

/-- Finite by recording the multiplicity of every possible bounded slot. -/
instance configFinite (a b : ℕ) (l : Shape d) (σ : Equiv.Perm (Fin (d+1))) :
    Finite (Config a b l σ) := by
  classical
  let f : Config a b l σ → (Fin d → Fin (b+1)) → Fin (a+1) := fun s v =>
    ⟨s.val.count (fun i => (v i).val),
      Nat.lt_succ_of_le ((Multiset.count_le_card _ _).trans s.property.1.1)⟩
  apply Finite.of_injective f
  intro s t h
  apply Subtype.ext
  apply Multiset.ext.mpr
  intro v
  by_cases hv : mass v ≤ b
  · let w : Fin d → Fin (b+1) := fun i =>
      ⟨v i, Nat.lt_succ_of_le ((slot_le_mass v i).trans hv)⟩
    exact congrArg Fin.val (congrFun h w)
  · have hs : v ∉ s.val := fun hm => hv (s.property.1.2 v hm).2
    have ht : v ∉ t.val := fun hm => hv (t.property.1.2 v hm).2
    rw [Multiset.count_eq_zero_of_notMem hs, Multiset.count_eq_zero_of_notMem ht]

def coeff (outer inner : ℕ) (l : Shape d) : ℤ :=
  ∑ σ : Equiv.Perm (Fin (d+1)), (Equiv.Perm.sign σ : ℤ) *
    (Nat.card (Config outer inner l σ) : ℤ)

def Compare (a b : ℕ) (l : Shape d) : Prop := coeff a b l ≤ coeff b a l

def Asymptotic (rank : ℕ) : Prop :=
  ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b →
    ∀ l : Shape (rank-1), IsShape a b l → Compare a b l

def FixedRankFoulkes : Prop := ∀ rank : ℕ, 0 < rank → Asymptotic rank

theorem shift_mass {l : Shape d} {σ : Equiv.Perm (Fin (d+1))}
    {s : Multiset (Slot d)} (h : Shift l σ s) :
    mass s.sum + (σ 0).val = mass (tail l) := by
  have he := Finset.sum_congr (s₁ := Finset.univ) rfl (fun i _ => h i)
  rw [Finset.sum_add_distrib, Finset.sum_add_distrib] at he
  have hp := Equiv.sum_comp σ (fun i : Fin (d+1) => i.val)
  rw [Fin.sum_univ_succ, Fin.sum_univ_succ (fun i : Fin (d+1) => i.val)] at hp
  unfold mass tail
  simp only [Fin.val_zero] at hp
  omega

theorem mass_cons (v : Slot d) (s : Multiset (Slot d)) :
    mass (v ::ₘ s).sum = mass v + mass s.sum := by
  simp [mass, Finset.sum_add_distrib]

theorem member_mass_le {v : Slot d} {s : Multiset (Slot d)} (hv : v ∈ s) :
    mass v ≤ mass s.sum := by
  obtain ⟨t,rfl⟩ := Multiset.exists_cons_of_mem hv
  rw [mass_cons]
  exact Nat.le_add_right _ _

theorem size_le_mass {s : Multiset (Slot d)} (h : ∀ v ∈ s, 0 < mass v) :
    s.card ≤ mass s.sum := by
  induction s using Multiset.induction_on with
  | empty => simp
  | @cons v s ih =>
    have h' := ih (fun w hw => h w (Multiset.mem_cons_of_mem hw))
    have hv := h v (Multiset.mem_cons_self _ _)
    rw [Multiset.card_cons, mass_cons]
    omega

theorem stable_iff {a b : ℕ} {l : Shape d} {σ : Equiv.Perm (Fin (d+1))}
    {s : Multiset (Slot d)} (ha : mass (tail l) ≤ a) (hb : mass (tail l) ≤ b)
    (h : Shift l σ s) :
    Fits a b s ↔ ∀ v ∈ s, 0 < mass v := by
  have ht := shift_mass h
  constructor
  · exact fun hf v hv => (hf.2 v hv).1
  · intro hp
    have hs := size_le_mass hp
    refine ⟨by omega, fun v hv => ⟨hp v hv, ?_⟩⟩
    have := member_mass_le hv
    omega

/-- Equality on the entire stable first-row range, at every rank. -/
theorem stable_coeff {a b : ℕ} {l : Shape d}
    (ha : mass (tail l) ≤ a) (hb : mass (tail l) ≤ b) :
    coeff a b l = coeff b a l := by
  unfold coeff
  refine Finset.sum_congr rfl fun σ _ => ?_
  have he : Config a b l σ = Config b a l σ := by
    unfold Config
    congr 1
    funext s
    apply propext
    exact ⟨fun h => ⟨(stable_iff hb ha h.2).mpr ((stable_iff ha hb h.2).mp h.1), h.2⟩,
           fun h => ⟨(stable_iff ha hb h.2).mpr ((stable_iff hb ha h.2).mp h.1), h.2⟩⟩
  rw [he]

theorem rank_one : Asymptotic 1 := by
  refine ⟨0, fun a b _ _ l _ => le_of_eq (stable_coeff ?_ ?_)⟩ <;>
    simp [mass, tail]

end
end FixedRank
