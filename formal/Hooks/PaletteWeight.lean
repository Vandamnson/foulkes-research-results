import Hooks.Palette
import FixedRank.Weights

/-! Summing over auxiliary exponent vectors forgets exactly the individual
auxiliary totals. Their sum is retained, even for the empty palette. -/

namespace FixedRank.Hooks
noncomputable section

abbrev PaletteConfig (a b : ℕ) (x y : ℤ) (k t : ℕ) :=
  {s : Multiset (Slot (t+2)) // s.card = a ∧ (∀ v ∈ s, mass v = b) ∧
    (s.sum 0 : ℤ) = x ∧ (s.sum 1 : ℤ) = y ∧ mass (tail (tail s.sum)) = k}

abbrev PaletteExact (a b : ℕ) (x y : ℤ) {t : ℕ} (v : Slot t) :=
  {s : Multiset (Slot (t+2)) // s.card = a ∧ (∀ u ∈ s, mass u = b) ∧
    ∀ i, (s.sum i : ℤ) =
      (Fin.cons x (Fin.cons y (fun r => (v r : ℤ))) : Exponent (t+1)) i}

private theorem binary_tail_eq {t : ℕ} (x y : ℤ) (v : Slot t) (z : Slot (t+2)) :
    (∀ i, (z i : ℤ) =
      (Fin.cons x (Fin.cons y (fun r => (v r : ℤ))) : Exponent (t+1)) i) ↔
      (z 0 : ℤ) = x ∧ (z 1 : ℤ) = y ∧ tail (tail z) = v := by
  constructor
  · intro h
    refine ⟨by simpa only [Fin.cons_zero] using h 0, ?_, ?_⟩
    · have e := h ((0 : Fin (t+1)).succ)
      rw [Fin.cons_succ, Fin.cons_zero, Fin.succ_zero_eq_one] at e
      exact e
    · funext i
      have e := h i.succ.succ
      rw [Fin.cons_succ, Fin.cons_succ] at e
      change z i.succ.succ = v i
      exact_mod_cast e
  · rintro ⟨hx, hy, hv⟩ i
    cases i using Fin.cases with
    | zero => simpa only [Fin.cons_zero] using hx
    | succ i =>
      cases i using Fin.cases with
      | zero =>
        rw [Fin.cons_succ, Fin.cons_zero, Fin.succ_zero_eq_one]
        exact hy
      | succ i =>
        rw [Fin.cons_succ, Fin.cons_succ]
        exact congrArg (Nat.cast : ℕ → ℤ) (congrFun hv i)

/-- Group by the actual auxiliary totals. The multiset itself is unchanged. -/
def paletteSigma (a b : ℕ) (x y : ℤ) (k t : ℕ) :
    PaletteConfig a b x y k t ≃
      Σ v : ↥(paletteVectors k t), PaletteExact a b x y v.val where
  toFun s :=
    ⟨⟨tail (tail s.val.sum), mem_paletteVectors.mpr s.property.2.2.2.2⟩,
      s.val, s.property.1, s.property.2.1,
      (binary_tail_eq _ _ _ _).mpr ⟨s.property.2.2.1, s.property.2.2.2.1, rfl⟩⟩
  invFun z :=
    let h := (binary_tail_eq x y z.1.val z.2.val.sum).mp z.2.property.2.2
    ⟨z.2.val, z.2.property.1, z.2.property.2.1, h.1, h.2.1,
      (congrArg mass h.2.2).trans (mem_paletteVectors.mp z.1.property)⟩
  left_inv := by intro s; rfl
  right_inv := by
    rintro ⟨⟨v, hv⟩, ⟨s, hc, hm, he⟩⟩
    have e : tail (tail s.sum) = v := ((binary_tail_eq x y v s.sum).mp he).2.2
    subst v
    rfl

theorem paletteExact_finite (a b : ℕ) (x y : ℤ) {t : ℕ} (v : Slot t) :
    Finite (PaletteExact a b x y v) :=
  weight_finite a b (Fin.cons x (Fin.cons y (fun r => (v r : ℤ))) : Exponent (t+1))

theorem paletteConfig_finite (a b : ℕ) (x y : ℤ) (k t : ℕ) :
    Finite (PaletteConfig a b x y k t) := by
  let _ (v : ↥(paletteVectors k t)) : Finite (PaletteExact a b x y v.val) :=
    paletteExact_finite a b x y v.val
  exact Finite.of_injective _ (paletteSigma a b x y k t).injective

theorem palette_weight (a b : ℕ) (x y : ℤ) (k t : ℕ) :
    palette (binaryFamily a b x y) k t = (Nat.card (PaletteConfig a b x y k t) : ℤ) := by
  let _ (v : ↥(paletteVectors k t)) : Finite (PaletteExact a b x y v.val) :=
    paletteExact_finite a b x y v.val
  unfold palette
  rw [Nat.card_congr (paletteSigma a b x y k t), Nat.card_sigma, Nat.cast_sum,
    ← Finset.sum_attach (paletteVectors k t)]
  rfl

end
end FixedRank.Hooks
