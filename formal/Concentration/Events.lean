import Concentration.ProfileWeight
import Concentration.Retain

/-! The retained event depends only on the profile. Its first condition
counts occurrences of one label and its second excludes every occupied
label whose degree exceeds the cutoff. -/
namespace FixedRank.Concentration
open Finset
variable {ι : Type*} [Fintype ι] [DecidableEq ι] {a : ℕ}

def unitSet (g : ℕ) (t : ι → ℕ) (u : ι) : Finset (Cells g t) :=
  univ.filter fun z => z.1 = some u

def highSet (g : ℕ) (t : ι → ℕ) (h : ℕ) : Finset (Cells g t) :=
  univ.filter fun z => h < deg t z.1

@[simp] theorem mem_unitSet {g : ℕ} {t : ι → ℕ} {u : ι} {z : Cells g t} :
    z ∈ unitSet g t u ↔ z.1 = some u := by simp [unitSet]

omit [DecidableEq ι] in
@[simp] theorem mem_highSet {g : ℕ} {t : ι → ℕ} {h : ℕ} {z : Cells g t} :
    z ∈ highSet g t h ↔ h < deg t z.1 := by simp [highSet]

def Good (t : ι → ℕ) (u : ι) (h : ℕ) (m : Counts (Option ι) a) : Prop :=
  h < (m.val (some u)).val ∧ ∀ i, 0 < (m.val (some i)).val → t i ≤ h+1

instance (t : ι → ℕ) (u : ι) (h : ℕ) (m : Counts (Option ι) a) :
    Decidable (Good t u h m) :=
  inferInstanceAs (Decidable (_ ∧ ∀ i : ι, 0 < (m.val (some i)).val → t i ≤ h+1))

theorem markedCount_unitSet (g : ℕ) (t : ι → ℕ) (u : ι) (s : Sym (Cells g t) a) :
    markedCount (unitSet g t u) s.val =
      ((splitSym (fun i => Fin (g - deg t i + 1)) a s).1.val (some u)).val := by
  rw [markedCount, splitSym_counts, Multiset.countP_eq_card_filter]
  exact congrArg Multiset.card (Multiset.filter_congr (fun _ _ => mem_unitSet))

theorem retained_iff_good (g : ℕ) (t : ι → ℕ) (u : ι) (h : ℕ) (s : Sym (Cells g t) a) :
    Retained (unitSet g t u) (highSet g t (h+1)) h s ↔
      Good t u h ((splitSym (fun i => Fin (g - deg t i + 1)) a s).1) := by
  unfold Retained Good
  rw [markedCount_unitSet]
  refine and_congr_right fun _ => ⟨?_,?_⟩
  · intro hn i hi
    rw [splitSym_counts] at hi
    obtain ⟨z,hz,he⟩ := Multiset.countP_pos.mp hi
    by_contra! hhi
    refine hn z (mem_highSet.mpr ?_) hz
    rw [he]
    exact hhi
  · intro hok z hz hin
    have hh := mem_highSet.mp hz
    cases he : z.1 with
    | none =>
      rw [he] at hh
      exact (Nat.not_lt_zero _ hh)
    | some i =>
      have hi : 0 < ((splitSym (fun j => Fin (g - deg t j + 1)) a s).1.val (some i)).val := by
        rw [splitSym_counts]
        exact Multiset.countP_pos.mpr ⟨z,hin,he⟩
      rw [he] at hh
      exact (Nat.not_lt.mpr (hok i hi)) hh

theorem retained_profile_sum (g : ℕ) (q : ℝ) (x : ι → ℝ) (t : ι → ℕ)
    (u : ι) (a h : ℕ) :
    (∑ s : Sym (Cells g t) a with Retained (unitSet g t u) (highSet g t (h+1)) h s,
      mass (cellWeight g q x t) s.val) =
      ∑ m : Counts (Option ι) a with Good t u h m, profileWeight g q x t m := by
  refine Eq.trans ?_ (profile_sum (fun i => Fin (g - deg t i + 1))
    (cellWeight g q x t) a (Good t u h))
  refine sum_congr ?_ (fun _ _ => rfl)
  ext s
  simp only [mem_filter, mem_univ, true_and]
  exact retained_iff_good g t u h s

end FixedRank.Concentration
