import Concentration.Character
import SourceMode.Prefix
import Mathlib.Algebra.BigOperators.Fin

/-! Enumerating the weights other than the final unit letter identifies
the multiset character with the complete homogeneous coefficients. -/
namespace FixedRank.Concentration
open SourceMode Finset

def entries {n : ℕ} (w : Fin (n + 1) → ℝ) : List ℝ :=
  List.ofFn (fun i : Fin n => w i.castSucc)

private theorem alphabet_last (xs : List ℝ) : alphabet xs (Fin.last xs.length) = 1 := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    change (Fin.cons x (alphabet xs) : Fin (xs.length+2) → ℝ) (Fin.last xs.length).succ = 1
    rw [Fin.cons_succ, ih]

private theorem alphabet_castSucc (xs : List ℝ) (i : Fin xs.length) :
    alphabet xs i.castSucc = xs[i.val] := by
  induction xs with
  | nil => exact Fin.elim0 i
  | cons x xs ih =>
    refine Fin.cases ?_ (fun j => ?_) i
    · rfl
    · change (Fin.cons x (alphabet xs) : Fin (xs.length+2) → ℝ) j.castSucc.succ = xs[j.val]
      rw [Fin.cons_succ]
      exact ih j

theorem charSum_entries {n : ℕ} (w : Fin (n + 1) → ℝ) (h1 : w (Fin.last n) = 1)
    (a : ℕ) : charSum w a = coeffs (entries w) a := by
  have hlen : (entries w).length = n := List.length_ofFn
  let e : Fin ((entries w).length + 1) ≃ Fin (n + 1) := finCongr (congrArg (· + 1) hlen)
  have he : w ∘ e = alphabet (entries w) := by
    funext i
    refine Fin.lastCases ?_ (fun j => ?_) i
    · have hl : e (Fin.last (entries w).length) = Fin.last n := Fin.ext hlen
      rw [Function.comp_apply, hl, h1, alphabet_last]
    · change w (e j.castSucc) = alphabet (entries w) j.castSucc
      rw [alphabet_castSucc]
      unfold entries
      rw [List.getElem_ofFn]
      rfl
  calc
    charSum w a = charSum (w ∘ e) a := (charSum_equiv e w a).symm
    _ = charSum (alphabet (entries w)) a := by rw [he]
    _ = coeffs (entries w) a := charSum_alphabet _ _

theorem entries_good {n : ℕ} (w : Fin (n + 1) → ℝ) (hw : ∀ i, 0 ≤ w i ∧ w i ≤ 1) :
    Good (entries w) :=
  List.forall_mem_ofFn_iff.mpr fun i => hw i.castSucc

theorem partition_entries {n : ℕ} (w : Fin (n + 1) → ℝ) (h1 : w (Fin.last n) = 1)
    (a : ℕ) (z : ℝ) : partition a z (entries w) = ∏ i, geom a (z * w i) := by
  unfold partition entries
  rw [List.map_ofFn, Fin.prod_ofFn, Fin.prod_univ_castSucc (fun i => geom a (z * w i)), h1, mul_one]
  exact mul_comm _ _

end FixedRank.Concentration
