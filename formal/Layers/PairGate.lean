import Layers.Uncharge
import Layers.Exceptional

/-! A charged core is equivalent to two bounded multisets of nonunit
letters satisfying inequalities. The scalar and all missing unit
multiplicities are determined by the two multisets and the permutation. -/
namespace FixedRank.Layers
variable {a b d T : ℕ} {l : Shape (d+2)} {ρ : Equiv.Perm (Fin (d+2))}
  {A : Multiset (Slot (d+2))} {B : Multiset (Slot (d+1))} {z : Slot (d+2)}

def PairAccepts (a : ℕ) (l : Shape (d+2)) (ρ : Equiv.Perm (Fin (d+2)))
    (A : Multiset (Slot (d+2))) (B : Multiset (Slot (d+1))) : Prop :=
  A.sum 0 + a + 1 ≤ l 1 + B.card ∧
    ∀ i : Fin (d+1), A.sum i.succ + B.sum i + i.succ.val ≤ l i.succ.succ + (ρ i.succ).val

instance pairAcceptsDec (a : ℕ) (l : Shape (d+2)) (ρ : Equiv.Perm (Fin (d+2)))
    (A : Multiset (Slot (d+2))) (B : Multiset (Slot (d+1))) :
    Decidable (PairAccepts a l ρ A B) := by
  unfold PairAccepts
  infer_instance

def pairComplement (a : ℕ) (l : Shape (d+2)) (ρ : Equiv.Perm (Fin (d+2)))
    (A : Multiset (Slot (d+2))) (B : Multiset (Slot (d+1))) : Slot (d+2) :=
  Fin.cons (l 1 + B.card - (A.sum 0 + a + 1)) (fun i : Fin (d+1) =>
    l i.succ.succ + (ρ i.succ).val - (A.sum i.succ + B.sum i + i.succ.val))

theorem charged_recharge_iff :
    Charged a l (recharge A B z) ρ ↔
      PairAccepts a l ρ A B ∧ z = pairComplement a l ρ A B := by
  have hc := recharge_charge A B z
  constructor
  · intro h
    have h₀ := h.1
    refine ⟨⟨by omega, ?_⟩, ?_⟩
    · intro i
      have hi := h.2 i
      rw [recharge_X] at hi
      omega
    · funext j
      cases j using Fin.cases with
      | zero =>
        rw [pairComplement, Fin.cons_zero]
        omega
      | succ i =>
        have hi := h.2 i
        rw [recharge_X] at hi
        rw [pairComplement, Fin.cons_succ]
        omega
  · rintro ⟨h, he⟩
    constructor
    · have h₀ := h.1
      have hz := congrFun he 0
      rw [pairComplement, Fin.cons_zero] at hz
      omega
    · intro i
      have hi := h.2 i
      have hz := congrFun he i.succ
      rw [pairComplement, Fin.cons_succ] at hz
      rw [recharge_X]
      omega

theorem uncharge_accepts {s : Multiset (Slot (d+2))} (h : Charged a l s ρ)
    (hs : ∀ v ∈ s, 2 ≤ mass v) :
    PairAccepts a l ρ (unchargeA s) (unchargeB s) ∧
      unchargeZ s = pairComplement a l ρ (unchargeA s) (unchargeB s) := by
  apply charged_recharge_iff.mp
  rw [recharge_uncharge hs]
  exact h

theorem recharge_mass_le (A : Multiset (Slot (d+2))) (B : Multiset (Slot (d+1)))
    (z : Slot (d+2)) :
    mass A.sum + mass B.sum ≤ mass (recharge A B z).sum := by
  have hb : B.card ≤ (recharge A B z).card := by
    rw [recharge, Multiset.card_add, Multiset.card_map, Multiset.card_map]
    exact Nat.le_add_left _ _
  have hc := recharge_charge A B z
  have hx : mass (tail A.sum) + mass B.sum ≤ mass (tail (recharge A B z).sum) := by
    unfold mass tail
    rw [← Finset.sum_add_distrib]
    apply Finset.sum_le_sum
    intro i _
    rw [recharge_X]
    exact Nat.le_add_right _ _
  rw [mass_tail A.sum, mass_tail (recharge A B z).sum]
  omega

private theorem core_lower {r : ℕ} (s : Core b T r) : ∀ v ∈ s.val, 2 ≤ mass v :=
  fun v hv => (s.property.2 v hv).1

private def underCore {r : ℕ} (s : Multiset (Slot r)) (hs : ∀ v ∈ s, 2 ≤ mass v)
    (ht : mass s.sum ≤ T) : Core T T r :=
  ⟨s, ht, fun v hv => ⟨hs v hv, (member_mass_le hv).trans ht⟩⟩

private def pairProject (s : Core b T (d+2)) : Core T T (d+2) × Core T T (d+1) := by
  have hm := recharge_mass_le (unchargeA s.val) (unchargeB s.val) (unchargeZ s.val)
  rw [recharge_uncharge (core_lower s)] at hm
  have ht := hm.trans s.property.1
  exact (underCore _ (unchargeA_bound s.val) (by omega),
    underCore _ (unchargeB_bound (core_lower s)) (by omega))

private def pairRestore (ht : mass (tail l) ≤ 2*a+1) (hb : mass (tail l) ≤ a+b)
    (p : Core (mass (tail l)) (mass (tail l)) (d+2) ×
      Core (mass (tail l)) (mass (tail l)) (d+1))
    (hp : PairAccepts a l ρ p.1.val p.2.val) :
    {s : Core b (mass (tail l)) (d+2) // Charged a l s.val ρ} := by
  let z := pairComplement a l ρ p.1.val p.2.val
  have hs := recharge_bound (core_lower p.1) (core_lower p.2) z
  have hc : Charged a l (recharge p.1.val p.2.val z) ρ :=
    charged_recharge_iff.mpr ⟨hp, rfl⟩
  exact ⟨⟨_, (hc.lt hs ht).2.le, fun v hv => ⟨hs v hv, hc.bounded hs hb v hv⟩⟩, hc⟩

def pairEquiv (a b : ℕ) (l : Shape (d+2)) (ρ : Equiv.Perm (Fin (d+2)))
    (ht : mass (tail l) ≤ 2*a+1) (hb : mass (tail l) ≤ a+b) :
    {s : Core b (mass (tail l)) (d+2) // Charged a l s.val ρ} ≃
      {p : Core (mass (tail l)) (mass (tail l)) (d+2) ×
        Core (mass (tail l)) (mass (tail l)) (d+1) // PairAccepts a l ρ p.1.val p.2.val} where
  toFun x := ⟨pairProject x.val, (uncharge_accepts x.property (core_lower x.val)).1⟩
  invFun p := pairRestore ht hb p.val p.property
  left_inv x := by
    apply Subtype.ext
    apply Subtype.ext
    let s := x.val.val
    change recharge (unchargeA s) (unchargeB s)
      (pairComplement a l ρ (unchargeA s) (unchargeB s)) = s
    rw [← (uncharge_accepts x.property (core_lower x.val)).2]
    exact recharge_uncharge (core_lower x.val)
  right_inv p := by
    obtain ⟨ha, hb', _⟩ := uncharge_recharge (core_lower p.val.1) p.val.2.val
      (pairComplement a l ρ p.val.1.val p.val.2.val)
    exact Subtype.ext (Prod.ext (Subtype.ext ha) (Subtype.ext hb'))

end FixedRank.Layers
