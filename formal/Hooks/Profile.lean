import Hooks.PaletteWeight
import Layers.Tagged

/-! Compress each row to its two binary coordinates and the total
auxiliary degree. Once the compressed rows are fixed, the independent
choices of auxiliary colors are precisely a product of complete
plethysm labels, one factor for each distinct compressed row. -/

namespace FixedRank.Hooks
open Radial.Words
noncomputable section
variable {a b k d : ℕ} {x y : ℤ}

/-- The third coordinate is the sum over all auxiliary colors. -/
def profileTag (d : ℕ) : Slot (d+3) →+ Slot 3 where
  toFun v := Fin.cons (v 0) (Fin.cons (v 1) (fun _ : Fin 1 => mass (tail (tail v))))
  map_zero' := by
    funext i
    cases i using Fin.cases with
    | zero => rfl
    | succ i =>
      cases i using Fin.cases with
      | zero => rfl
      | succ i => simp [tail, mass]
  map_add' := by
    intro v w
    funext i
    cases i using Fin.cases with
    | zero => rfl
    | succ i =>
      cases i using Fin.cases with
      | zero => rfl
      | succ i =>
        change mass (tail (tail (v+w))) = mass (tail (tail v)) + mass (tail (tail w))
        simp only [mass, tail, Pi.add_apply, Finset.sum_add_distrib]

theorem profileTag_zero (v : Slot (d+3)) : profileTag d v 0 = v 0 := rfl
theorem profileTag_one (v : Slot (d+3)) : profileTag d v 1 = v 1 := rfl
theorem profileTag_two (v : Slot (d+3)) :
    profileTag d v 2 = mass (tail (tail v)) := rfl

theorem profileTag_tail (v : Slot (d+3)) :
    mass (tail (tail (profileTag d v))) = mass (tail (tail v)) := by
  change (∑ _ : Fin 1, mass (tail (tail v))) = _
  simp

private theorem mass_binary {t : ℕ} (v : Slot (t+2)) :
    mass v = v 0 + (v 1 + mass (tail (tail v))) := by
  calc
    mass v = v 0 + mass (tail v) := mass_tail _
    _ = v 0 + (tail v 0 + mass (tail (tail v))) := congrArg (v 0 + ·) (mass_tail _)
    _ = _ := by simp only [tail, Fin.succ_zero_eq_one]

theorem profileTag_mass (v : Slot (d+3)) : mass (profileTag d v) = mass v := by
  rw [mass_binary (profileTag d v), mass_binary v, profileTag_zero, profileTag_one,
    profileTag_tail]

theorem profileTag_sum (s : Multiset (Slot (d+3))) :
    (s.map (profileTag d)).sum = profileTag d s.sum :=
  (map_multiset_sum (profileTag d) s).symm

theorem profileTag_injective (d : ℕ) :
    Function.Injective (fun v : Slot (d+3) => (profileTag d v, tail (tail v))) := by
  intro v w he
  have ht : profileTag d v = profileTag d w := congrArg Prod.fst he
  have hw : tail (tail v) = tail (tail w) := congrArg Prod.snd he
  funext i
  cases i using Fin.cases with
  | zero => exact congrFun ht 0
  | succ i =>
    cases i using Fin.cases with
    | zero =>
      rw [Fin.succ_zero_eq_one]
      exact congrFun ht 1
    | succ i => exact congrFun hw i

theorem profileTag_lift (t : Slot 3) (z : Shape d) (hz : mass z = t 2) :
    ∃ v : Slot (d+3), profileTag d v = t ∧ tail (tail v) = z := by
  let v : Slot (d+3) := Fin.cons (t 0) (Fin.cons (t 1) z)
  have hv : tail (tail v) = z := by
    funext i
    simp only [v, tail, Fin.cons_succ]
  refine ⟨v, ?_, hv⟩
  funext i
  cases i using Fin.cases with
  | zero => rfl
  | succ i =>
    cases i using Fin.cases with
    | zero => rfl
    | succ i =>
      have hi : i = 0 := Subsingleton.elim _ _
      subst i
      exact (congrArg mass hv).trans hz

/-- The defining constraints are precisely those of the compressed multiset. -/
theorem profile_config_iff (a b : ℕ) (x y : ℤ) (k : ℕ) (s : Multiset (Slot (d+3))) :
    ((s.map (profileTag d)).card = a ∧
      (∀ v ∈ s.map (profileTag d), mass v = b) ∧
      ((s.map (profileTag d)).sum 0 : ℤ) = x ∧
      ((s.map (profileTag d)).sum 1 : ℤ) = y ∧
      mass (tail (tail (s.map (profileTag d)).sum)) = k) ↔
    (s.card = a ∧ (∀ v ∈ s, mass v = b) ∧ (s.sum 0 : ℤ) = x ∧
      (s.sum 1 : ℤ) = y ∧ mass (tail (tail s.sum)) = k) := by
  have hm : (∀ v ∈ s.map (profileTag d), mass v = b) ↔ ∀ v ∈ s, mass v = b := by
    constructor
    · intro h v hv
      exact (profileTag_mass v).symm.trans (h _ (Multiset.mem_map_of_mem (profileTag d) hv))
    · intro h v hv
      obtain ⟨z, hz, rfl⟩ := Multiset.mem_map.mp hv
      exact (profileTag_mass z).trans (h z hz)
  rw [Multiset.card_map, hm, profileTag_sum, profileTag_zero, profileTag_one, profileTag_tail]

/-- First group by the multiset of compressed rows. -/
def rawProfileEquiv (a b : ℕ) (x y : ℤ) (k d : ℕ) :
    PaletteConfig a b x y k (d+1) ≃
      Σ u : PaletteConfig a b x y k 1, {s : Multiset (Slot (d+3)) //
        s.map (profileTag d) = u.val} where
  toFun s := ⟨⟨s.val.map (profileTag d), (profile_config_iff a b x y k s.val).mpr s.property⟩,
    s.val, rfl⟩
  invFun z := ⟨z.2.val, (profile_config_iff a b x y k z.2.val).mp (by
    rw [z.2.property]
    exact z.1.property)⟩
  left_inv := by intro s; rfl
  right_inv := by
    rintro ⟨⟨u, hu⟩, ⟨s, he⟩⟩
    change s.map (profileTag d) = u at he
    subst u
    rfl

abbrev ProfileLabel (d : ℕ) (u : PaletteConfig a b x y k 1) :=
  ProdLabel (fun t : ↥u.val.toFinset => u.val.count t.val) (fun t => t.val 2) d

/-- At a fixed profile the color choices of different row types are independent. -/
def profileEquiv (a b : ℕ) (x y : ℤ) (k d : ℕ) :
    PaletteConfig a b x y k (d+1) ≃
      Σ u : PaletteConfig a b x y k 1, ProfileLabel d u :=
  (rawProfileEquiv a b x y k d).trans (Equiv.sigmaCongrRight fun u =>
    Layers.taggedEquiv (profileTag d) (fun v => tail (tail v)) (fun t => t 2)
      (fun _ => rfl) u.val (profileTag_injective d) (fun t _ => profileTag_lift t))

theorem profileLabel_finite (d : ℕ) (u : PaletteConfig a b x y k 1) :
    Finite (ProfileLabel d u) :=
  prodLabel_finite (fun t : ↥u.val.toFinset => u.val.count t.val) (fun t => t.val 2) d

theorem profile_card (a b : ℕ) (x y : ℤ) (k d : ℕ)
    [Fintype (PaletteConfig a b x y k 1)] :
    Nat.card (PaletteConfig a b x y k (d+1)) =
      ∑ u : PaletteConfig a b x y k 1, Nat.card (ProfileLabel d u) := by
  let _ (u : PaletteConfig a b x y k 1) : Finite (ProfileLabel d u) := profileLabel_finite d u
  rw [Nat.card_congr (profileEquiv a b x y k d), Nat.card_sigma]

end
end FixedRank.Hooks
