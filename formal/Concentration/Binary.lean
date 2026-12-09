import Concentration.Character
import Tilt.Real
import Mathlib.Data.Fin.Rev

/-! The character of the geometric alphabet is the Gaussian rectangle.
Reading the powers backwards puts its highest power first, so adjoining
a letter gives precisely the Gaussian recurrence. -/
namespace FixedRank.Concentration
open Finset

theorem mass_scale {ι : Type*} (x : ℝ) (w : ι → ℝ) (s : Multiset ι) :
    mass (fun i => x*w i) s = x^s.card * mass w s := by
  induction s using Multiset.induction_on with
  | empty => simp [mass]
  | cons i s ih =>
    rw [mass_cons, mass_cons, ih, Multiset.card_cons, pow_succ]
    ring

theorem charSum_scale {ι : Type*} [Fintype ι] [DecidableEq ι]
    (x : ℝ) (w : ι → ℝ) (m : ℕ) :
    charSum (fun i => x*w i) m = x^m * charSum w m := by
  unfold charSum
  rw [mul_sum]
  refine sum_congr rfl fun s _ => ?_
  rw [mass_scale, s.property]

private noncomputable def descending (q : ℝ) (t : ℕ) : Fin (t+1) → ℝ :=
  fun i => q^(t-i.val)

private theorem descending_cons (q : ℝ) (t : ℕ) :
    descending q (t+1) = Fin.cons (q^(t+1)) (descending q t) := by
  funext i
  cases i using Fin.cases with
  | zero => simp [descending]
  | succ i =>
    simp only [descending, Fin.cons_succ, Fin.val_succ, Nat.succ_sub_succ_eq_sub]

private theorem descending_char (q : ℝ) (m t : ℕ) :
    charSum (descending q t) m = Tilt.realG q m t := by
  induction t generalizing m with
  | zero =>
    have he : descending q 0 = alphabet [] := by
      funext i
      simp [descending, alphabet]
    rw [he]
    exact (charSum_alphabet [] m).trans (Tilt.realG_zero_right q m).symm
  | succ t iht =>
    induction m with
    | zero => rw [charSum_zero, Tilt.realG_zero_left]
    | succ m ihm =>
      rw [descending_cons, charSum_cons, ← descending_cons, iht, ihm,
        Tilt.realG_step]

theorem binary_char (q : ℝ) (m t : ℕ) :
    charSum (fun j : Fin (t+1) => q^j.val) m = Tilt.realG q m t := by
  have he : (fun j : Fin (t+1) => q^j.val) ∘ Fin.revPerm = descending q t := by
    funext j
    change q^((t+1)-(j.val+1)) = q^(t-j.val)
    rw [Nat.succ_sub_succ_eq_sub]
  rw [← charSum_equiv Fin.revPerm (fun j : Fin (t+1) => q^j.val) m, he, descending_char]

theorem scaled_binary (q x : ℝ) (m t : ℕ) :
    charSum (fun j : Fin (t+1) => x*q^j.val) m = x^m * Tilt.realG q m t := by
  rw [charSum_scale x (fun j : Fin (t+1) => q^j.val) m, binary_char]

end FixedRank.Concentration
