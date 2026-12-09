import Layers.ChargeSum

/-! Removing the bounds on a charged core. Its mass is automatically
at most twice the tail mass. Each of the two resulting cores separately
fits the original tail mass bound. -/
namespace FixedRank.Errors
open Layers Finset
variable {d n T : ℕ} {l : Shape (d+2)} {ρ : Equiv.Perm (Fin (d+2))}
  {s : Multiset (Slot (d+2))} {A : Multiset (Slot (d+2))} {B : Multiset (Slot (d+1))}

theorem charged_mass_bound (h : Charged n l s ρ) (hs : ∀ v ∈ s, 2 ≤ mass v) :
    mass s.sum ≤ 2 * mass (tail l) := by
  have h₁ := h.total
  have h₂ := core_size hs
  omega

theorem accepted_tail_bound (h : PairAccepts n l ρ A B) :
    mass (tail A.sum) + mass B.sum + (ρ 0).val ≤ mass (tail (tail l)) := by
  have he := sum_le_sum (s := univ) (fun i _ => h.2 i)
  rw [sum_add_distrib,sum_add_distrib,sum_add_distrib] at he
  have hp := Equiv.sum_comp ρ (fun i : Fin (d+2) => i.val)
  rw [Fin.sum_univ_succ,Fin.sum_univ_succ (fun i : Fin (d+2) => i.val)] at hp
  simp only [Fin.val_zero] at hp
  unfold mass tail
  omega

theorem accepted_mass_bound (h : PairAccepts n l ρ A B) (hB : ∀ v ∈ B, 2 ≤ mass v) :
    mass A.sum ≤ mass (tail l) ∧ mass B.sum ≤ mass (tail l) := by
  have hx := accepted_tail_bound h
  have hz := h.1
  have hb := core_size hB
  have ht : mass (tail l) = l 1 + mass (tail (tail l)) := by
    rw [mass_tail (tail l)]
    simp only [tail,Fin.succ_zero_eq_one]
  have ha := mass_tail A.sum
  omega

private theorem lower {r : ℕ} (x : Core T T r) : ∀ v ∈ x.val, 2 ≤ mass v :=
  fun v hv => (x.property.2 v hv).1

private def bounded {r : ℕ} (u : Multiset (Slot r)) (hu : ∀ v ∈ u, 2 ≤ mass v)
    (hm : mass u.sum ≤ T) : Core T T r :=
  ⟨u, hm, fun v hv => ⟨hu v hv,(member_mass_le hv).trans hm⟩⟩

private def project (x : Core (2*mass (tail l)) (2*mass (tail l)) (d+2))
    (hx : Charged n l x.val ρ) : CorePair (mass (tail l)) d := by
  have hu := (uncharge_accepts hx (lower x)).1
  have hB := unchargeB_bound (lower x)
  have hm := accepted_mass_bound hu hB
  exact (bounded _ (unchargeA_bound x.val) hm.1, bounded _ hB hm.2)

private def restore (p : CorePair (mass (tail l)) d)
    (hp : PairAccepts n l ρ p.1.val p.2.val) :
    {x : Core (2*mass (tail l)) (2*mass (tail l)) (d+2) // Charged n l x.val ρ} := by
  let z := pairComplement n l ρ p.1.val p.2.val
  have hs := recharge_bound (lower p.1) (lower p.2) z
  have hc : Charged n l (recharge p.1.val p.2.val z) ρ :=
    charged_recharge_iff.mpr ⟨hp,rfl⟩
  exact ⟨bounded _ hs (charged_mass_bound hc hs),hc⟩

def uncappedEquiv (n : ℕ) (l : Shape (d+2)) (ρ : Equiv.Perm (Fin (d+2))) :
    {x : Core (2*mass (tail l)) (2*mass (tail l)) (d+2) // Charged n l x.val ρ} ≃
      {p : CorePair (mass (tail l)) d // PairAccepts n l ρ p.1.val p.2.val} where
  toFun x := ⟨project x.val x.property,(uncharge_accepts x.property (lower x.val)).1⟩
  invFun p := restore p.val p.property
  left_inv x := by
    apply Subtype.ext
    apply Subtype.ext
    let u := x.val.val
    change recharge (unchargeA u) (unchargeB u)
      (pairComplement n l ρ (unchargeA u) (unchargeB u)) = u
    rw [← (uncharge_accepts x.property (lower x.val)).2]
    exact recharge_uncharge (lower x.val)
  right_inv p := by
    obtain ⟨ha,hb,_⟩ := uncharge_recharge (lower p.val.1) p.val.2.val
      (pairComplement n l ρ p.val.1.val p.val.2.val)
    exact Subtype.ext (Prod.ext (Subtype.ext ha) (Subtype.ext hb))

theorem uncapped_charge (n : ℕ) (l : Shape (d+2)) :
    (∑ s : Core (2*mass (tail l)) (2*mass (tail l)) (d+2), chargeSum n l s.val) =
      ∑ p : CorePair (mass (tail l)) d, pairTerm n l p := by
  unfold chargeSum
  simp_rw [pairTerm_eq]
  rw [sum_comm]
  conv_rhs => rw [sum_comm]
  refine sum_congr rfl fun ρ _ => ?_
  rw [signed_count,signed_count,Nat.card_congr (uncappedEquiv n l ρ)]

end FixedRank.Errors
