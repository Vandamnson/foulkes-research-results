import Shells.Common
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds

/-! A single added diagonal varies by at most its value at zero times
the count-phase error and the occupancy-weighted cell errors. -/
namespace FixedRank.Variation
open Finset Shells Extraction Margin

theorem single {z q t : ℝ} {r : ℕ} {w : ℂ} {u : ℕ → ℂ}
    (hz : 0 < z) (hp : ∀ j, 0 ≤ radius z q t r j ∧ radius z q t r j < 1)
    (hw : ‖w‖ ≤ 1) (hu : ∀ j, ‖u j‖ ≤ 1) :
    ‖diagonal z q t r w u - (scalar z q t r : ℂ)‖ ≤
      scalar z q t r * (‖w-1‖ + ∑ j ∈ range (r+1), occ (radius z q t r j) * ‖u j - 1‖) := by
  let S := range (r+1)
  let m (j : ℕ) := occ (radius z q t r j)
  let P := ∏ j ∈ S, rarePhi (m j) (u j)
  have hm (j : ℕ) : 0 ≤ m j :=
    div_nonneg (hp j).1 (sub_nonneg.mpr (hp j).2.le)
  have hpert : ‖P - 1‖ ≤ ∑ j ∈ S, m j * ‖u j - 1‖ := by
    have h₁ (v : ℝ) : rarePhi v 1 = 1 := by simp [rarePhi, rareU]
    simpa [P,h₁] using mixed_phase_error S S (Finset.Subset.refl S) m u (fun _ => 1)
      (fun j _ => hm j) (fun j _ => hu j) (fun _ _ => by simp)
  let d := ∏ j ∈ S, (1 - radius z q t r j)
  have hd : 0 < d := prod_pos fun j _ => sub_pos.mpr (hp j).2
  have hs : 0 < scalar z q t r := div_pos hz hd
  have hP : P = (d:ℂ) * (∏ j ∈ S, (1 - (radius z q t r j:ℂ)*u j))⁻¹ := by
    dsimp only [P,d]
    rw [Complex.ofReal_prod, ← prod_inv_distrib, ← prod_mul_distrib]
    exact prod_congr rfl fun j _ => Conditioned.geometric_factor _ (hp j).2 (u j)
  have he : diagonal z q t r w u = (scalar z q t r : ℂ) * (w * P) := by
    have hd' : (d:ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr hd.ne'
    let D := ∏ j ∈ S, (1 - (radius z q t r j:ℂ)*u j)
    rw [hP, diagonal, scalar, Complex.ofReal_div]
    change (z:ℂ)*w / D = ((z:ℂ) / (d:ℂ)) * (w * ((d:ℂ) * D⁻¹))
    calc
      _ = ((z:ℂ) / (d:ℂ) * (d:ℂ)) * w * D⁻¹ := by
        rw [div_mul_cancel₀ _ hd', div_eq_mul_inv]
      _ = _ := by ac_rfl
  have hdiff : diagonal z q t r w u - (scalar z q t r : ℂ) =
      (scalar z q t r : ℂ) * ((w-1) + w*(P-1)) := by
    rw [he]
    ring
  rw [hdiff, norm_mul, Complex.norm_of_nonneg hs.le]
  apply mul_le_mul_of_nonneg_left _ hs.le
  refine (norm_add_le _ _).trans (add_le_add le_rfl ?_)
  rw [norm_mul]
  exact (mul_le_of_le_one_left (norm_nonneg _) hw).trans hpert

end FixedRank.Variation

/-! Chord bounds for the counting phase and the two free letters
of a ternary shell. -/
namespace FixedRank.Variation
open Shells Conditioned

theorem wave_bound (α : ℝ) : ‖wave α - 1‖ ≤ |α| := by
  simpa only [wave, Real.norm_eq_abs] using Real.norm_exp_I_mul_ofReal_sub_one_le (x := α)

theorem angle_bound (φ : Fin 3 → ℝ) (α : ℝ) {r b : ℕ} (hr : r ≤ b) (j : ℕ) :
    ‖angles φ α r j - 1‖ ≤ |α| + (b:ℝ)*|φ 1| + (j:ℝ)*|φ 2| := by
  have he : angles φ α r j =
      wave (α + ((r-j : ℕ) : ℝ)*φ 1 + (j:ℝ)*φ 2) := by
    simp only [angles, wave, ← Complex.exp_nat_mul, ← Complex.exp_add]
    apply congrArg Complex.exp
    push_cast
    ring
  rw [he]
  refine (wave_bound _).trans ((abs_add_le _ _).trans (add_le_add ?_ ?_))
  · refine (abs_add_le _ _).trans (add_le_add le_rfl ?_)
    rw [abs_mul, Nat.abs_cast]
    exact mul_le_mul_of_nonneg_right (Nat.cast_le.mpr ((Nat.sub_le _ _).trans hr)) (abs_nonneg _)
  · exact le_of_eq (by rw [abs_mul, Nat.abs_cast])

end FixedRank.Variation

/-! Uniform control of the change in a finite product of contractions.
Keeping all the common decay factors absorbs the number of terms. -/
namespace FixedRank.Variation
open Finset

private theorem accumulate_card {ι : Type} (S : Finset ι) (f g : ι → ℂ) {R E : ℝ}
    (hR : 0 ≤ R) (hE : 0 ≤ E) (hf : ∀ i ∈ S, ‖f i‖ ≤ R)
    (hg : ∀ i ∈ S, ‖g i‖ ≤ R) (hd : ∀ i ∈ S, ‖f i-g i‖ ≤ R*E) :
    ‖(∏ i ∈ S, f i) - ∏ i ∈ S, g i‖ ≤ (S.card:ℝ)*R^S.card*E := by
  classical
  induction S using Finset.induction_on with
  | empty => simp
  | @insert i S hi ih =>
    have hG : ‖∏ j ∈ S, g j‖ ≤ R^S.card := by
      rw [norm_prod, ← prod_const]
      exact prod_le_prod₀ (fun _ _ => norm_nonneg _)
        (fun j hj => hg j (mem_insert_of_mem hj))
    have hF := hf i (mem_insert_self i S)
    have hD := hd i (mem_insert_self i S)
    have hIH := ih (fun j hj => hf j (mem_insert_of_mem hj))
      (fun j hj => hg j (mem_insert_of_mem hj))
      (fun j hj => hd j (mem_insert_of_mem hj))
    rw [prod_insert hi, prod_insert hi, card_insert_of_notMem hi, Nat.cast_add_one, pow_succ]
    apply (norm_sub_le_norm_sub_add_norm_sub _ (f i * ∏ j ∈ S, g j) _).trans
    rw [← mul_sub, ← sub_mul, norm_mul, norm_mul]
    refine (add_le_add (mul_le_mul hF hIH (norm_nonneg _) hR)
      (mul_le_mul hD hG (norm_nonneg _) (mul_nonneg hR hE))).trans_eq ?_
    ring

theorem accumulate {ι : Type} (S : Finset ι) (f g : ι → ℂ) {κ E : ℝ}
    (hk : 0 < κ) (hE : 0 ≤ E)
    (hf : ∀ i ∈ S, ‖f i‖ ≤ Real.exp (-κ)) (hg : ∀ i ∈ S, ‖g i‖ ≤ Real.exp (-κ))
    (hd : ∀ i ∈ S, ‖f i-g i‖ ≤ Real.exp (-κ)*E) :
    ‖(∏ i ∈ S, f i) - ∏ i ∈ S, g i‖ ≤ E/κ := by
  refine (accumulate_card S f g (Real.exp_pos _).le hE hf hg hd).trans ?_
  rw [← Real.exp_nat_mul, mul_neg, Real.exp_neg, le_div_iff₀ hk]
  calc
    _ = ((S.card:ℝ)*κ / Real.exp ((S.card:ℝ)*κ))*E := by rw [div_eq_mul_inv]; ring
    _ ≤ E := mul_le_of_le_one_left hE ((div_le_one (Real.exp_pos _)).mpr
      ((le_add_of_nonneg_right zero_le_one).trans (Real.add_one_le_exp _)))

end FixedRank.Variation

namespace FixedRank.Variation

open Finset

theorem majorant {ρ : ℝ} (hρ : 0 ≤ ρ) (hρ1 : ρ < 1) :
    ∃ C : ℝ, 0 < C ∧ ∀ (n : ℕ) (p d : ℕ → ℝ) (X Y : ℝ), 0 ≤ X → 0 ≤ Y →
      (∀ j, 0 ≤ p j ∧ p j ≤ ρ ∧ p j ≤ ρ ^ j) →
      (∀ j, 0 ≤ d j ∧ d j ≤ X + (j : ℝ) * Y) →
      X + (∑ j ∈ range n, p j / (1 - p j) * d j) ≤ C * (X + Y) := by
  have ha : 0 < 1 - ρ := by linarith
  have hnorm : ‖ρ‖ < 1 := by
    rw [Real.norm_eq_abs, abs_of_nonneg hρ]; exact hρ1
  have h0 : Summable (fun j : ℕ => ρ ^ j) := summable_geometric_of_lt_one hρ hρ1
  have h1 : Summable (fun j : ℕ => (j : ℝ) * ρ ^ j) := by
    simpa only [pow_one] using summable_pow_mul_geometric_of_norm_lt_one (r:=ρ) 1 hnorm
  have hS0 : 0 ≤ ∑' j : ℕ, ρ ^ j := tsum_nonneg (fun j => pow_nonneg hρ j)
  have hS1 : 0 ≤ ∑' j : ℕ, (j : ℝ) * ρ ^ j :=
    tsum_nonneg (fun j => mul_nonneg (Nat.cast_nonneg j) (pow_nonneg hρ j))
  have hA : ∀ n : ℕ, ∑ j ∈ range n, ρ ^ j ≤ ∑' j : ℕ, ρ ^ j := fun n =>
    h0.sum_le_tsum (range n) (fun j _ => pow_nonneg hρ j)
  have hB : ∀ n : ℕ, ∑ j ∈ range n, (j : ℝ) * ρ ^ j ≤ ∑' j : ℕ, (j : ℝ) * ρ ^ j :=
    fun n => h1.sum_le_tsum (range n)
      (fun j _ => mul_nonneg (Nat.cast_nonneg j) (pow_nonneg hρ j))
  generalize ∑' j : ℕ, ρ ^ j = S0 at hS0 hA
  generalize ∑' j : ℕ, (j : ℝ) * ρ ^ j = S1 at hS1 hB
  refine ⟨1 + (S0 + S1) / (1 - ρ), ?_, ?_⟩
  · have := div_nonneg (add_nonneg hS0 hS1) ha.le
    linarith
  intro n p d X Y hX hY hp hd
  have hterm : ∀ j ∈ range n, p j / (1 - p j) * d j ≤
      ρ ^ j * (X / (1 - ρ)) + ((j : ℝ) * ρ ^ j) * (Y / (1 - ρ)) := by
    intro j _
    obtain ⟨_, hpρ, hpj⟩ := hp j
    obtain ⟨hd0, hdj⟩ := hd j
    have hq : p j / (1 - p j) ≤ ρ ^ j / (1 - ρ) :=
      div_le_div₀ (pow_nonneg hρ _) hpj ha (sub_le_sub_left hpρ _)
    calc p j / (1 - p j) * d j ≤ ρ ^ j / (1 - ρ) * (X + (j : ℝ) * Y) :=
          mul_le_mul hq hdj hd0 (div_nonneg (pow_nonneg hρ j) ha.le)
      _ = ρ ^ j * (X / (1 - ρ)) + ((j : ℝ) * ρ ^ j) * (Y / (1 - ρ)) := by ring
  have hsum : ∑ j ∈ range n, p j / (1 - p j) * d j ≤
      S0 * (X / (1 - ρ)) + S1 * (Y / (1 - ρ)) := by
    calc ∑ j ∈ range n, p j / (1 - p j) * d j
        ≤ ∑ j ∈ range n, (ρ ^ j * (X / (1 - ρ)) + ((j : ℝ) * ρ ^ j) * (Y / (1 - ρ))) :=
          sum_le_sum hterm
      _ = (∑ j ∈ range n, ρ ^ j) * (X / (1 - ρ))
            + (∑ j ∈ range n, (j : ℝ) * ρ ^ j) * (Y / (1 - ρ)) := by
          rw [sum_add_distrib, sum_mul, sum_mul]
      _ ≤ S0 * (X / (1 - ρ)) + S1 * (Y / (1 - ρ)) :=
          add_le_add (mul_le_mul_of_nonneg_right (hA n) (div_nonneg hX ha.le))
            (mul_le_mul_of_nonneg_right (hB n) (div_nonneg hY ha.le))
  have e1 : 0 ≤ S0 * (Y / (1 - ρ)) := mul_nonneg hS0 (div_nonneg hY ha.le)
  have e2 : 0 ≤ S1 * (X / (1 - ρ)) := mul_nonneg hS1 (div_nonneg hX ha.le)
  have hC : (1 + (S0 + S1) / (1 - ρ)) * (X + Y)
      = X + Y + S0 * (X / (1 - ρ)) + S1 * (Y / (1 - ρ))
        + S0 * (Y / (1 - ρ)) + S1 * (X / (1 - ρ)) := by ring
  rw [hC]
  linarith

end FixedRank.Variation

namespace FixedRank.Variation

/-- Core criterion for an arbitrary map `A`, assuming only the decomposition identity
`A (F * G) = c * A F + A (F * (G - c))` for these specific functions. -/
theorem re_lt_of_decomp {ι : Type} (A : (ι → ℂ) → ℂ) (F G : ι → ℂ) (p : ι → ℝ)
    (C M B δ c : ℝ) (hB : 0 ≤ B) (hδ : 0 ≤ δ) (hc : c ≤ 1 - δ)
    (hAF : B ≤ (A F).re)
    (hG : ∀ i, ‖G i - (c : ℂ)‖ ≤ C * p i)
    (hbound : ∀ H : ι → ℂ, (∀ i, ‖H i‖ ≤ C * p i) → ‖A (fun i => F i * H i)‖ ≤ C * M)
    (hdec : A (fun i => F i * G i) = (c : ℂ) * A F + A (fun i => F i * (G i - c)))
    (hCM : C * M < δ * B) :
    (A (fun i => F i * G i)).re < (A F).re := by
  have h1 := hbound (fun i => G i - c) hG
  have h2 := (Complex.re_le_norm (A fun i => F i * (G i - c))).trans h1
  rw [hdec, Complex.add_re, Complex.re_ofReal_mul]
  nlinarith [mul_le_mul_of_nonneg_left hAF hδ,
    mul_le_mul_of_nonneg_right hc (hB.trans hAF)]

end FixedRank.Variation
