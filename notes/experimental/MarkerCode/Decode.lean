import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Pi
import Mathlib.Algebra.Ring.Parity
import Mathlib.Tactic.Ring

/-! Marker code for the multidimensional determinant construction.
Each index `i : Fin B` owns two slots `(i,true)` and `(i,false)`. In coordinate `j`
the slot `z` receives the even label built from the cell value `Z z.1 j`, the bit
`h e z j`, and the coordinate index `j`. Only coordinate `1` sees the code `e`,
through `xor`, so every per-coordinate label total is independent of `e`. -/
namespace FixedRank.MarkerCode
open Finset

abbrev Code (B : ℕ) := Fin B → Bool
abbrev Slot (B : ℕ) := Fin B × Bool

variable {d B : ℕ}

def h (e : Code B) (z : Slot B) (j : Fin (d+2)) : Bool :=
  if j = 1 then xor z.2 (e z.1) else z.2

def digit (b : Bool) : ℕ := if b then 1 else 0

def label (Z : Fin B → Fin (d+2) → ℕ) (e : Code B) (z : Slot B) (j : Fin (d+2)) : ℕ :=
  2*((d+2)*(2*Z z.1 j + digit (h e z j)) + (j.val+1))

/-- The label of index `i` in coordinate `j` as a function of the carried bit. -/
def lab (Z : Fin B → Fin (d+2) → ℕ) (i : Fin B) (j : Fin (d+2)) (b : Bool) : ℕ :=
  2*((d+2)*(2*Z i j + digit b) + (j.val+1))

/-! ### Cardinalities -/

theorem code_card (B : ℕ) : Fintype.card (Code B) = 2^B := by
  show Fintype.card (Fin B → Bool) = 2^B
  simp

theorem slot_card (B : ℕ) : Fintype.card (Slot B) = 2*B := by
  show Fintype.card (Fin B × Bool) = 2*B
  rw [Fintype.card_prod, Fintype.card_fin, Fintype.card_bool, mul_comm]

/-! ### Digits and bits -/

theorem digit_le (b : Bool) : digit b ≤ 1 := by
  cases b <;> decide

theorem digit_injective : Function.Injective digit := by
  intro a b hab
  cases a <;> cases b
  · rfl
  · exact absurd hab (by decide)
  · exact absurd hab (by decide)
  · rfl

theorem h_of_eq_one (e : Code B) (i : Fin B) (b : Bool) {j : Fin (d+2)} (hj : j = 1) :
    h e (i,b) j = xor b (e i) := by
  unfold h
  exact ite_eq_left hj

theorem h_of_ne_one (e : Code B) (i : Fin B) (b : Bool) {j : Fin (d+2)} (hj : j ≠ 1) :
    h e (i,b) j = b := by
  unfold h
  exact ite_eq_right hj

private theorem zero_ne_one_fin : (0 : Fin (d+2)) ≠ 1 := by
  intro h01
  have h' := congrArg Fin.val h01
  simp at h'

private theorem xor_pair (g : Bool → ℕ) (c : Bool) :
    g (xor true c) + g (xor false c) = g true + g false := by
  cases c
  · rfl
  · exact Nat.add_comm _ _

/-! ### Basic label properties -/

theorem label_even (Z : Fin B → Fin (d+2) → ℕ) (e : Code B) (z : Slot B) (j : Fin (d+2)) :
    Even (label Z e z j) :=
  even_two_mul _

theorem label_pos (Z : Fin B → Fin (d+2) → ℕ) (e : Code B) (z : Slot B) (j : Fin (d+2)) :
    0 < label Z e z j := by
  unfold label
  omega

theorem label_le (Z : Fin B → Fin (d+2) → ℕ) (e : Code B) (z : Slot B) (j : Fin (d+2))
    {L : ℕ} (hZ : Z z.1 j < L) : label Z e z j ≤ 4*(d+2)*L := by
  unfold label
  have hb := digit_le (h e z j)
  have ha : 2 * Z z.1 j + digit (h e z j) + 1 ≤ 2*L := by omega
  have hm := Nat.mul_le_mul (Nat.le_refl (d+2)) ha
  rw [mul_add, mul_one] at hm
  have hj := j.isLt
  have h4 : 4*(d+2)*L = 2*((d+2)*(2*L)) := by ring
  omega

/-! ### Label totals -/

theorem sum_slots (p : Slot B → ℕ) : ∑ z, p z = ∑ i, (p (i,true) + p (i,false)) := by
  rw [Fintype.sum_prod_type]
  exact Finset.sum_congr rfl (fun i _ => Fintype.sum_bool _)

theorem pair_label (Z : Fin B → Fin (d+2) → ℕ) (e : Code B) (i : Fin B) (j : Fin (d+2)) :
    label Z e (i,true) j + label Z e (i,false) j = lab Z i j true + lab Z i j false := by
  show lab Z i j (h e (i,true) j) + lab Z i j (h e (i,false) j) = _
  by_cases hj : j = 1
  · rw [h_of_eq_one e i true hj, h_of_eq_one e i false hj]
    exact xor_pair (lab Z i j) (e i)
  · rw [h_of_ne_one e i true hj, h_of_ne_one e i false hj]

theorem sum_label_eq (Z : Fin B → Fin (d+2) → ℕ) (e : Code B) (j : Fin (d+2)) :
    ∑ z, label Z e z j = ∑ i, (lab Z i j true + lab Z i j false) := by
  rw [sum_slots]
  exact Finset.sum_congr rfl (fun i _ => pair_label Z e i j)

theorem sum_label (Z : Fin B → Fin (d+2) → ℕ) (e f : Code B) (j : Fin (d+2)) :
    ∑ z, label Z e z j = ∑ z, label Z f z j :=
  (sum_label_eq Z e j).trans (sum_label_eq Z f j).symm

/-! ### Reading labels back -/

private theorem divmod_unique {k m m' r r' : ℕ} (hr : r < k) (hr' : r' < k)
    (he : k*m + r = k*m' + r') : m = m' ∧ r = r' := by
  rcases lt_trichotomy m m' with hlt | hme | hgt
  · exfalso
    have h1 : m + 1 ≤ m' := by omega
    have h2 := Nat.mul_le_mul (Nat.le_refl k) h1
    rw [mul_add, mul_one] at h2
    omega
  · subst hme
    exact ⟨rfl, by omega⟩
  · exfalso
    have h1 : m' + 1 ≤ m := by omega
    have h2 := Nat.mul_le_mul (Nat.le_refl k) h1
    rw [mul_add, mul_one] at h2
    omega

theorem label_inj {Z : Fin B → Fin (d+2) → ℕ} {e e' : Code B} {z z' : Slot B}
    {j j' : Fin (d+2)} (hl : label Z e z j = label Z e' z' j') :
    j = j' ∧ Z z.1 j = Z z'.1 j' ∧ h e z j = h e' z' j' := by
  unfold label at hl
  have hq : (d+2)*(2*Z z.1 j + digit (h e z j)) + j.val =
      (d+2)*(2*Z z'.1 j' + digit (h e' z' j')) + j'.val := by omega
  obtain ⟨hm, hr⟩ := divmod_unique j.isLt j'.isLt hq
  have hb := digit_le (h e z j)
  have hb' := digit_le (h e' z' j')
  have hZ : Z z.1 j = Z z'.1 j' := by omega
  have hd : digit (h e z j) = digit (h e' z' j') := by omega
  exact ⟨Fin.ext hr, hZ, digit_injective hd⟩

theorem decode {Z : Fin B → Fin (d+2) → ℕ} (hZ : Function.Injective Z) {e f : Code B}
    (hm : ∀ z, ∃ z', ∀ j, label Z e z j = label Z f z' j) : e = f := by
  funext i
  obtain ⟨⟨i', b'⟩, hz⟩ := hm (i, false)
  have hi : i' = i := hZ (funext fun j => ((label_inj (hz j)).2.1).symm)
  rw [hi] at hz
  have h01 : (0 : Fin (d+2)) ≠ 1 := zero_ne_one_fin
  have h11 : (1 : Fin (d+2)) = 1 := rfl
  have h0 := (label_inj (hz 0)).2.2
  have h1 := (label_inj (hz 1)).2.2
  rw [h_of_ne_one e i false h01, h_of_ne_one f i b' h01] at h0
  rw [h_of_eq_one e i false h11, h_of_eq_one f i b' h11] at h1
  subst h0
  revert h1
  cases e i <;> cases f i <;> decide

theorem decode_of_map {Z : Fin B → Fin (d+2) → ℕ} (hZ : Function.Injective Z)
    {e f : Code B} (g : Slot B → Slot B) (hg : ∀ z j, label Z e z j = label Z f (g z) j) :
    e = f :=
  decode hZ fun z => ⟨g z, hg z⟩

end FixedRank.MarkerCode
