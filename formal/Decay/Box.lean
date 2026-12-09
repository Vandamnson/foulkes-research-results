import Cycles.Oscillation
import Conditioned.Recurrence

/-! A translated coordinate box fits inside the simplex when its total
degree budget does. At an anchored angle all its phases differ from the
untranslated phases by the same unit complex factor. -/
namespace FixedRank.Decay
open Finset Cycles Conditioned Extraction
open Concentration (Letters)
noncomputable section
variable {d g L : ℕ}

private theorem box_total (j : Fin (d+1)) (h : ℕ) (hb : (d+1)*L + h ≤ g)
    (v : Fin (d+1) → Fin L) :
    (∑ i, ((v i).val + if i = j then h else 0)) ≤ g := by
  have hsum : (∑ i, (v i).val) ≤ (d+1)*L := by
    calc
      _ ≤ ∑ _i : Fin (d+1), L := sum_le_sum fun i _ => (v i).isLt.le
      _ = _ := by rw [sum_const, card_univ, Fintype.card_fin, smul_eq_mul]
  rw [sum_add_distrib, show (∑ i : Fin (d+1), if i = j then h else 0) = h by simp]
  exact (Nat.add_le_add_right hsum h).trans hb

def box (j : Fin (d+1)) (h : ℕ) (hb : (d+1)*L + h ≤ g) :
    (Fin (d+1) → Fin L) ↪ Letters d g where
  toFun v := by
    let w (i : Fin (d+1)) := (v i).val + if i = j then h else 0
    have hw : (∑ i, w i) ≤ g := box_total j h hb v
    exact ⟨fun i => ⟨w i, Nat.lt_succ_of_le
      ((single_le_sum (fun k _ => Nat.zero_le (w k)) (mem_univ i)).trans hw)⟩, hw⟩
  inj' := by
    intro u v he
    funext i
    have hi : (u i).val + (if i = j then h else 0) = (v i).val + (if i = j then h else 0) :=
      congrArg (fun x : Letters d g => (x.val i).val) he
    exact Fin.ext (Nat.add_right_cancel hi)

theorem box_apply (j : Fin (d+1)) (h : ℕ) (hb : (d+1)*L + h ≤ g)
    (v : Fin (d+1) → Fin L) (i : Fin (d+1)) :
    ((box j h hb v).val i).val = (v i).val + (if i = j then h else 0) := rfl

theorem anchored_wave (g : ℕ) (θ : Fin (d+1) → ℝ) (v : Letters d g) :
    letterWave g (Fin.cons 0 θ) v = ∏ i, wave (θ i) ^ (v.val i).val := by
  rw [letterWave, phase, Fin.prod_univ_succ]
  simp only [Fin.cons_zero, Complex.ofReal_zero, mul_zero, Complex.exp_zero, one_pow, one_mul,
    Fin.cons_succ, expandLetter_succ, wave]

theorem wave_pow_nat (t : ℝ) (h : ℕ) : wave t ^ h = wave ((h : ℝ)*t) := by
  rw [wave, wave, ← Complex.exp_nat_mul, Complex.ofReal_mul, Complex.ofReal_natCast]
  apply congrArg Complex.exp
  ring

theorem box_wave (j : Fin (d+1)) (h : ℕ) (hb : (d+1)*L + h ≤ g)
    (θ : Fin (d+1) → ℝ) (v : Fin (d+1) → Fin L) :
    letterWave g (Fin.cons 0 θ) (box j h hb v) =
      wave ((h : ℝ) * θ j) * letterWave g (Fin.cons 0 θ) (box j 0 (by omega) v) := by
  have hs : (∏ i, wave (θ i) ^ (if i = j then h else 0)) = wave ((h : ℝ) * θ j) := by
    calc
      _ = ∏ i, if i = j then wave (θ j) ^ h else 1 := by
        refine prod_congr rfl fun i _ => ?_
        by_cases hi : i = j <;> simp [hi]
      _ = _ := by simp [wave_pow_nat]
  rw [anchored_wave, anchored_wave]
  calc
    _ = (∏ i, wave (θ i) ^ (v i).val) * ∏ i, wave (θ i) ^ (if i = j then h else 0) := by
      simp only [box_apply, pow_add, prod_mul_distrib]
    _ = _ := by rw [hs, mul_comm]; simp [box_apply]

theorem box_card (d L : ℕ) : Fintype.card (Fin (d+1) → Fin L) = L^(d+1) := by
  rw [Fintype.card_fun, Fintype.card_fin, Fintype.card_fin]

theorem letters_card_le (d g : ℕ) : Fintype.card (Letters d g) ≤ (g+1)^(d+1) := by
  rw [← box_card d (g+1)]
  exact Fintype.card_le_of_injective (fun v : Letters d g => v.val) Subtype.val_injective

end
end FixedRank.Decay
