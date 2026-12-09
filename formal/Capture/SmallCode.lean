import Mathlib.Data.Fintype.Option
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Multiset.Replicate

/-! Two optional tags and a multiplicity encode every bounded pair of
tags and every bounded repetition of a single tag. -/
namespace FixedRank.Capture

def small (R : ℕ) (u : Multiset (ℕ × ℕ)) : Prop :=
  (∀ e ∈ u, e.1 ≤ R ∧ e.2 ≤ R) ∧
    (u.card ≤ 2 ∨ ∃ e m, m ≤ R ∧ u = Multiset.replicate m e)

abbrev Code (R : ℕ) :=
  Option (Fin (R+1) × Fin (R+1)) × Option (Fin (R+1) × Fin (R+1)) × Fin (R+1)

variable {R : ℕ}

/-- An absent first tag allows a singleton even when R is zero. -/
def decode : Code R → Multiset (ℕ × ℕ)
  | (none, none, _) => 0
  | (none, some y, _) => {(y.1.val, y.2.val)}
  | (some x, some y, _) => {(x.1.val, x.2.val), (y.1.val, y.2.val)}
  | (some x, none, m) => Multiset.replicate m.val (x.1.val, x.2.val)

private def bounded (e : ℕ × ℕ) (h : e.1 ≤ R ∧ e.2 ≤ R) :
    Fin (R+1) × Fin (R+1) :=
  (⟨e.1, Nat.lt_succ_of_le h.1⟩, ⟨e.2, Nat.lt_succ_of_le h.2⟩)

theorem exists_code (u : Multiset (ℕ × ℕ)) (hu : small R u) :
    ∃ c : Code R, decode c = u := by
  obtain ⟨hb, hc | ⟨e, m, hm, rfl⟩⟩ := hu
  · rcases (show u.card = 0 ∨ u.card = 1 ∨ u.card = 2 by omega) with hz | ho | ht
    · rw [Multiset.card_eq_zero.mp hz]
      exact ⟨(none, none, 0), rfl⟩
    · obtain ⟨e, rfl⟩ := Multiset.card_eq_one.mp ho
      exact ⟨(none, some (bounded e (hb e (Multiset.mem_singleton_self _))), 0), rfl⟩
    · obtain ⟨e, f, rfl⟩ := Multiset.card_eq_two.mp ht
      have he := hb e (Multiset.mem_cons_self _ _)
      have hf := hb f (Multiset.mem_cons_of_mem (Multiset.mem_singleton_self _))
      exact ⟨(some (bounded e he), some (bounded f hf), 0), rfl⟩
  · by_cases hz : m = 0
    · subst m
      exact ⟨(none, none, 0), rfl⟩
    · have he := hb e (Multiset.mem_replicate.mpr ⟨hz, rfl⟩)
      exact ⟨(some (bounded e he), none, ⟨m, Nat.lt_succ_of_le hm⟩), rfl⟩

noncomputable def encode (u : Multiset (ℕ × ℕ)) (hu : small R u) : Code R :=
  Classical.choose (exists_code u hu)

theorem decode_encode (u : Multiset (ℕ × ℕ)) (hu : small R u) :
    decode (encode u hu) = u :=
  Classical.choose_spec (exists_code u hu)

theorem encode_inj {u v : Multiset (ℕ × ℕ)} (hu : small R u) (hv : small R v)
    (he : encode u hu = encode v hv) : u = v :=
  (decode_encode u hu).symm.trans ((congrArg decode he).trans (decode_encode v hv))

theorem card_code_le (R : ℕ) : Fintype.card (Code R) ≤ (R+2)^6 := by
  simp only [Code, Fintype.card_prod, Fintype.card_option, Fintype.card_fin]
  have hsq : (R+2)^2 = (R+1)*(R+1) + (R+1) + (R+1) + 1 :=
    (Nat.pow_two _).trans (Nat.succ_mul_succ (R+1) (R+1))
  have h : (R+1)*(R+1)+1 ≤ (R+2)^2 := by omega
  have hh : R+1 ≤ (R+2)^2 := by omega
  calc
    _ ≤ (R+2)^2 * ((R+2)^2 * (R+2)^2) := Nat.mul_le_mul h (Nat.mul_le_mul h hh)
    _ = _ := by rw [← Nat.pow_add, ← Nat.pow_add]

end FixedRank.Capture
