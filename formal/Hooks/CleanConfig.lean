import Hooks.PaletteWeight
import Hooks.Trinary
import Hooks.ProfileSign

/-! With a single auxiliary color, the clean configurations have two
kinds of rows. Ordinary rows allow repeated lengths from zero to b.
Marked rows allow distinct lengths from zero to b-1. -/
namespace FixedRank.Hooks
noncomputable section
open Multiset
variable {a b k : ℕ} {x y : ℤ}

private def plainRow (b : ℕ) (i : Fin (b+1)) : Slot 3 :=
  fun j => if j = 0 then b - i.val else if j = 1 then i.val else 0

private def markRow (b : ℕ) (i : Fin b) : Slot 3 :=
  fun j => if j = 0 then b - (i.val + 1) else if j = 1 then i.val else 1

private theorem plain_inj (b : ℕ) : Function.Injective (plainRow b) :=
  fun _ _ h => Fin.ext (congrArg (fun v : Slot 3 => v 1) h)

private theorem mark_inj (b : ℕ) : Function.Injective (markRow b) :=
  fun _ _ h => Fin.ext (congrArg (fun v : Slot 3 => v 1) h)

private theorem mass_three (v : Slot 3) : mass v = v 0 + v 1 + v 2 :=
  Fin.sum_univ_three v

private theorem mass_aux (v : Slot 3) : mass (tail (tail v)) = v 2 :=
  Fin.sum_univ_one (tail (tail v))

private theorem triple_ext {u v : Slot 3} (h₀ : u 0 = v 0) (h₁ : u 1 = v 1)
    (h₂ : u 2 = v 2) : u = v := by
  funext i
  have hi : i = 0 ∨ i = 1 ∨ i = 2 := by omega
  rcases hi with rfl | rfl | rfl <;> assumption

private def rows (p : Multiset (Fin (b+1))) (m : Multiset (Fin b)) : Multiset (Slot 3) :=
  p.map (plainRow b) + m.map (markRow b)

private theorem rows_card (p : Multiset (Fin (b+1))) (m : Multiset (Fin b)) :
    (rows p m).card = p.card + m.card := by
  rw [rows, card_add, card_map, card_map]

private theorem rows_mass (p : Multiset (Fin (b+1))) (m : Multiset (Fin b)) :
    ∀ v ∈ rows p m, mass v = b := by
  intro v hv
  rw [mass_three]
  rcases mem_add.mp hv with h | h
  · obtain ⟨i, _, rfl⟩ := mem_map.mp h
    change b - i.val + i.val + 0 = b
    omega
  · obtain ⟨i, _, rfl⟩ := mem_map.mp h
    change b - (i.val + 1) + i.val + 1 = b
    omega

private theorem coord_sum (s : Multiset (Slot 3)) (i : Fin 3) :
    s.sum i = (s.map (fun v => v i)).sum := by
  induction s using Multiset.induction_on with
  | empty => rfl
  | cons v s ih => rw [sum_cons, Pi.add_apply, map_cons, sum_cons, ih]

private theorem rows_second (p : Multiset (Fin (b+1))) (m : Multiset (Fin b)) :
    (rows p m).sum 1 = (p.map Fin.val).sum + (m.map Fin.val).sum := by
  rw [coord_sum, rows, Multiset.map_add, Multiset.sum_add, map_map, map_map]
  rfl

private theorem rows_third (p : Multiset (Fin (b+1))) (m : Multiset (Fin b)) :
    (rows p m).sum 2 = m.card := by
  rw [coord_sum, rows, Multiset.map_add, Multiset.sum_add, map_map, map_map]
  change (p.map (fun _ => (0 : ℕ))).sum + (m.map (fun _ => (1 : ℕ))).sum = m.card
  simp

private theorem rows_clean_iff (p : Multiset (Fin (b+1))) (m : Multiset (Fin b)) :
    Clean (rows p m) ↔ m.Nodup := by
  have hc (i : Fin b) : (rows p m).count (markRow b i) = m.count i := by
    have hn : markRow b i ∉ p.map (plainRow b) := by
      intro h
      obtain ⟨j, _, he⟩ := mem_map.mp h
      have hz : (0 : ℕ) = 1 := congrArg (fun v : Slot 3 => v 2) he
      contradiction
    rw [rows, count_add, count_eq_zero_of_notMem hn, zero_add,
      count_map_eq_count' _ _ (mark_inj b)]
  rw [nodup_iff_count_eq_one]
  constructor
  · intro h i hi
    have hv : markRow b i ∈ rows p m := mem_add.mpr (.inr (mem_map_of_mem _ hi))
    have he := h _ hv
    have hn : markRow b i 2 ≠ 0 := Nat.one_ne_zero
    rw [← hc]
    exact (he.resolve_left hn).2
  · intro h v hv
    rcases mem_add.mp hv with hv | hv
    · obtain ⟨i, _, rfl⟩ := mem_map.mp hv
      exact Or.inl rfl
    · obtain ⟨i, hi, rfl⟩ := mem_map.mp hv
      exact Or.inr ⟨rfl, (hc i).trans (h i hi)⟩

private theorem rows_plain (p : Multiset (Fin (b+1))) (m : Multiset (Fin b)) :
    (rows p m).filter (fun v => v 2 = 0) = p.map (plainRow b) := by
  have hp : ∀ v ∈ p.map (plainRow b), v 2 = 0 := by
    intro v hv
    obtain ⟨_, _, rfl⟩ := mem_map.mp hv
    rfl
  have hm : (m.map (markRow b)).filter (fun v => v 2 = 0) = 0 := by
    apply filter_eq_nil.mpr
    intro v hv
    obtain ⟨_, _, rfl⟩ := mem_map.mp hv
    exact Nat.one_ne_zero
  rw [rows, filter_add, filter_eq_self.mpr hp, hm, add_zero]

private theorem rows_exist {s : Multiset (Slot 3)} (hm : ∀ v ∈ s, mass v = b)
    (hc : ∀ v ∈ s, v 2 = 0 ∨ v 2 = 1) :
    ∃ (p : Multiset (Fin (b+1))) (m : Multiset (Fin b)), rows p m = s := by
  induction s using Multiset.induction_on with
  | empty => exact ⟨0, 0, by simp [rows]⟩
  | cons v s ih =>
    obtain ⟨p, m, he⟩ := ih (fun u hu => hm u (mem_cons_of_mem hu))
      (fun u hu => hc u (mem_cons_of_mem hu))
    rw [rows] at he
    have hv := hm v (mem_cons_self _ _)
    rw [mass_three] at hv
    rcases hc v (mem_cons_self _ _) with hz | hz
    · let i : Fin (b+1) := ⟨v 1, by omega⟩
      have hi : plainRow b i = v := by
        refine triple_ext ?_ rfl hz.symm
        change b - v 1 = v 0
        omega
      exact ⟨i ::ₘ p, m, by rw [rows, map_cons, cons_add, hi, he]⟩
    · let i : Fin b := ⟨v 1, by omega⟩
      have hi : markRow b i = v := by
        refine triple_ext ?_ rfl hz.symm
        change b - (v 1 + 1) = v 0
        omega
      exact ⟨p, i ::ₘ m, by rw [rows, map_cons, add_cons, hi, he]⟩

/-- Read the two sorts of lengths as rows of a one-color configuration. -/
def cleanRows (q : Trinary b a k) : Multiset (Slot 3) := rows q.1.1 q.2.val.val

theorem cleanRows_injective (a b k : ℕ) :
    Function.Injective (cleanRows (a := a) (b := b) (k := k)) := by
  intro q r h
  have hp := congrArg (Multiset.filter (fun v : Slot 3 => v 2 = 0)) h
  rw [cleanRows, cleanRows, rows_plain, rows_plain] at hp
  rw [cleanRows, cleanRows, rows, rows, hp] at h
  have hm := Multiset.map_injective (mark_inj b) (add_left_cancel h)
  exact Prod.ext (Sym.ext (Multiset.map_injective (plain_inj b) hp))
    (Subtype.ext (Finset.val_injective hm))

theorem cleanRows_weight (q : Trinary b a k) : (cleanRows q).sum 1 = markedWeight q :=
  rows_second q.1.1 q.2.val.val

private theorem three_total {s : Multiset (Slot 3)} (hm : ∀ v ∈ s, mass v = b) :
    (s.sum 0 : ℤ) + s.sum 1 + s.sum 2 = (s.card : ℤ) * b := by
  have ht := total_mass (d := 2) hm
  rw [mass_three] at ht
  exact_mod_cast ht

private theorem cleanRows_exists (u : PaletteConfig a b x y k 1) (h : Clean u.val) :
    ∃ q : Trinary b a k, cleanRows q = u.val := by
  obtain ⟨p, m, he⟩ := rows_exist u.property.2.1
    (fun v hv => (h v hv).imp_right And.left)
  have hn := (rows_clean_iff p m).mp (he.symm ▸ h)
  have hk : m.card = k := by
    rw [← rows_third p m, he, ← mass_aux u.val.sum]
    exact u.property.2.2.2.2
  have hp : p.card = a - k := by
    have hc := u.property.1
    rw [← he, rows_card] at hc
    omega
  exact ⟨(⟨p, hp⟩, ⟨⟨m, hn⟩, hk⟩), he⟩

def cleanEncode (u : PaletteConfig a b x y k 1) (h : Clean u.val) : Trinary b a k :=
  Classical.choose (cleanRows_exists u h)

theorem cleanRows_encode (u : PaletteConfig a b x y k 1) (h : Clean u.val) :
    cleanRows (cleanEncode u h) = u.val :=
  Classical.choose_spec (cleanRows_exists u h)

theorem cleanEncode_inj {u v : PaletteConfig a b x y k 1}
    (hu : Clean u.val) (hv : Clean v.val) (he : cleanEncode u hu = cleanEncode v hv) :
    u = v := by
  apply Subtype.ext
  rw [← cleanRows_encode u hu, ← cleanRows_encode v hv, he]

theorem cleanEncode_weight (u : PaletteConfig a b x y k 1) (h : Clean u.val) :
    (markedWeight (cleanEncode u h) : ℤ) = y := by
  rw [← cleanRows_weight, cleanRows_encode]
  exact u.property.2.2.2.1

theorem clean_bounds (u : PaletteConfig a b x y k 1) (h : Clean u.val) :
    k ≤ a ∧ k ≤ b ∧ x + y + k = (a : ℤ) * b := by
  obtain ⟨q, he⟩ := cleanRows_exists u h
  have hc := u.property.1
  rw [← he, cleanRows, rows_card, q.1.2, Finset.card_val, q.2.property] at hc
  have hb := q.2.val.card_le_univ
  rw [q.2.property, Fintype.card_fin] at hb
  refine ⟨by omega, hb, ?_⟩
  have ht := three_total u.property.2.1
  rw [u.property.2.2.1, u.property.2.2.2.1, ← mass_aux u.val.sum,
    u.property.2.2.2.2, u.property.1] at ht
  exact ht

private def cleanDecode (ha : k ≤ a) (q : Trinary b a k)
    (hy : (markedWeight q : ℤ) = y) (ht : x + y + k = (a : ℤ) * b) :
    {u : PaletteConfig a b x y k 1 // Clean u.val} := by
  have hc : (cleanRows q).card = a := by
    rw [cleanRows, rows_card, q.1.2, Finset.card_val, q.2.property, Nat.sub_add_cancel ha]
  have hm : ∀ v ∈ cleanRows q, mass v = b := rows_mass _ _
  have hk : (cleanRows q).sum 2 = k := by
    rw [cleanRows, rows_third, Finset.card_val, q.2.property]
  have hv : ((cleanRows q).sum 1 : ℤ) = y := by rw [cleanRows_weight, hy]
  have hx := three_total hm
  rw [hc, hk, hv] at hx
  have hx' := add_right_cancel (add_right_cancel (hx.trans ht.symm))
  exact ⟨⟨cleanRows q, hc, hm, hx', hv, (mass_aux _).trans hk⟩,
    (rows_clean_iff _ _).mpr q.2.val.nodup⟩

/-- The binary marked-rectangle model retains both weight constraints.
The set of marked lengths automatically enforces k ≤ b. -/
def cleanEquiv (a b : ℕ) (x y : ℤ) (k : ℕ) (ha : k ≤ a) :
    {u : PaletteConfig a b x y k 1 // Clean u.val} ≃
      {q : Trinary b a k // (markedWeight q : ℤ) = y ∧ x + y + k = (a : ℤ) * b} where
  toFun u := ⟨cleanEncode u.val u.property, cleanEncode_weight u.val u.property,
    (clean_bounds u.val u.property).2.2⟩
  invFun q := cleanDecode ha q.val q.property.1 q.property.2
  left_inv u := Subtype.ext (Subtype.ext (cleanRows_encode u.val u.property))
  right_inv q := by
    apply Subtype.ext
    apply cleanRows_injective a b k
    let u := cleanDecode ha q.val q.property.1 q.property.2
    exact cleanRows_encode u.val u.property

end
end FixedRank.Hooks
