import Square.Triangle
import Square.Reflect

/-! Sigma labels give the slack in the reflection bijection. -/

namespace FixedRank.Square

open Finset

/-- Interlacing forces the inner shape to have no more mass than the outer one. -/
theorem slack_mass_le {d : ℕ} {t m : Shape d} (h : Interlaces t m) : mass m ≤ mass t := by
  unfold mass
  exact Finset.sum_le_sum fun i _ => h.1 i

/-- Extensionality for sigma types whose fibres are subtypes of a fixed type. -/
theorem slack_sigma_ext {α γ : Type*} (P : α → γ → Prop) {a b : α}
    {x : {w // P a w}} {y : {w // P b w}} (ha : a = b) (hxy : x.val = y.val) :
    (⟨a, x⟩ : Σ z : α, {w // P z w}) = ⟨b, y⟩ := by
  subst ha
  have hxy' : x = y := Subtype.ext hxy
  subst hxy'
  rfl

/-- Labelling by a point of the triangle records the slack in the reflection bijection. -/
noncomputable def slackEquiv {d : ℕ} (t : Shape d) (k : ℕ) :
    (Σ z : Tri k, {m : Shape d // Antitone m ∧ mass m = 2*z.val.1 ∧ (∀ i, Even (m i)) ∧
        Interlaces t m ∧ mass t = mass m + z.val.2}) ≃
      {z : ℕ × Shape d // Antitone z.2 ∧ AllEven z.2 ∧ Interlaces t z.2 ∧
        2*k + mass z.2 = 2*(mass t + z.1)} where
  toFun p := ⟨(k - p.1.val.1 - p.1.val.2, p.2.val), p.2.property.1, p.2.property.2.2.1,
    p.2.property.2.2.2.1, by
      have hz : p.1.val.1 + p.1.val.2 ≤ k := p.1.property
      have hm : mass p.2.val = 2 * p.1.val.1 := p.2.property.2.1
      have ht : mass t = mass p.2.val + p.1.val.2 := p.2.property.2.2.2.2
      show 2*k + mass p.2.val = 2*(mass t + (k - p.1.val.1 - p.1.val.2))
      omega⟩
  invFun q := ⟨⟨(mass q.1.2 / 2, mass t - mass q.1.2), by
      have hle : mass q.1.2 ≤ mass t := slack_mass_le q.2.2.2.1
      have he : 2*k + mass q.1.2 = 2*(mass t + q.1.1) := q.2.2.2.2
      show mass q.1.2 / 2 + (mass t - mass q.1.2) ≤ k
      omega⟩,
    ⟨q.1.2, q.2.1, by
      have he : 2*k + mass q.1.2 = 2*(mass t + q.1.1) := q.2.2.2.2
      show mass q.1.2 = 2 * (mass q.1.2 / 2)
      omega, q.2.2.1, q.2.2.2.1, by
      have hle : mass q.1.2 ≤ mass t := slack_mass_le q.2.2.2.1
      show mass t = mass q.1.2 + (mass t - mass q.1.2)
      omega⟩⟩
  left_inv := by
    rintro ⟨⟨⟨l, j⟩, hz⟩, m, hm⟩
    have hm1 : mass m = 2 * l := hm.2.1
    have ht : mass t = mass m + j := hm.2.2.2.2
    have h1 : mass m / 2 = l := by omega
    have h2 : mass t - mass m = j := by omega
    refine slack_sigma_ext
      (fun (z : Tri k) (w : Shape d) => Antitone w ∧ mass w = 2*z.val.1 ∧
        (∀ i, Even (w i)) ∧ Interlaces t w ∧ mass t = mass w + z.val.2) ?_ ?_
    · apply Subtype.ext
      show (mass m / 2, mass t - mass m) = (l, j)
      rw [h1, h2]
    · rfl
  right_inv := by
    rintro ⟨⟨n, m⟩, hq⟩
    have hle : mass m ≤ mass t := slack_mass_le hq.2.2.1
    have he : 2*k + mass m = 2*(mass t + n) := hq.2.2.2
    have h1 : k - mass m / 2 - (mass t - mass m) = n := by omega
    apply Subtype.ext
    show (k - mass m / 2 - (mass t - mass m), m) = (n, m)
    rw [h1]

end FixedRank.Square

