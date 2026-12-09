import FixedRank.Reduction
import FixedRank.Bulk
import FixedRank.Thin
import FixedRank.Unequal
import FixedRank.Cap

/-! Applications of the quantitative estimates to the actual signed counts.
All still-needed estimates are explicit arguments. -/
namespace FixedRank.Sample
noncomputable section
open Filter Finset
open scoped Topology
variable {d : ℕ}

def innerGain (x : Sample d) : ℝ := (increment x.a x.b x.a x.l : ℝ)
def outerGain (x : Sample d) : ℝ := (increment x.b x.a x.a x.l : ℝ)

theorem gain_iff_real (x : Sample d) : x.Gain ↔ x.innerGain ≤ x.outerGain := by
  unfold Gain innerGain outerGain
  exact Int.cast_le.symm

theorem sample_size {x : ℕ → Sample d} (hx : ∀ n, n ≤ (x n).a) :
    Tendsto (fun n => ((x n).a : ℝ)) atTop atTop := by
  exact tendsto_atTop_mono (fun n => Nat.cast_le.mpr (hx n)) tendsto_natCast_atTop_atTop

theorem unequal_of_ratios {x : ℕ → Sample d} {U : ℕ → ℝ} {K c : ℝ}
    (hK : 1 ≤ K) (hc : 0 < c) (hU : Tendsto U atTop atTop)
    (h : ∀ᶠ n in atTop, 0 < (x n).outerGain ∧
      Unequal.RatioInputs K c (U n) (|(x n).innerGain| / (x n).outerGain)) :
    ∀ᶠ n in atTop, (x n).Gain := by
  filter_upwards [Unequal.eventually_strict (source:=fun n => (x n).innerGain)
    (target:=fun n => (x n).outerGain) hK hc hU h] with n hn
  exact (gain_iff_real _).mpr hn.le

theorem short_of_layers {x : ℕ → Sample d} (hx : ∀ n, n ≤ (x n).a)
    (hr : ∀ᶠ n in atTop, 0 < (x n).r) {c : ℝ} (hc : 0 < c) (C : ℕ)
    (hs : Tendsto (fun n => Real.sqrt ((x n).r : ℝ) * Real.log ((x n).a + 2 : ℝ) /
      ((x n).a : ℝ)) atTop (𝓝 0))
    (hl : ∀ᶠ n in atTop, ∃ (S : Finset ℕ) (L : ℝ) (E : ℕ → ℝ),
      (x n).outerGain - (x n).innerGain = L + ∑ m ∈ S, E m ∧
      (∀ m ∈ S, 2 ≤ m) ∧ 0 ≤ L ∧
      ∀ m ∈ S, |E m| ≤ L * thinLayer (x n).a (x n).r c C m) :
    ∀ᶠ n in atTop, (x n).Gain := by
  have hr' : ∀ᶠ n in atTop, (0 : ℝ) < (x n).r := hr.mono fun _ hn => Nat.cast_pos.mpr hn
  filter_upwards [hl,thin_layers_sign (r:=fun n => ((x n).r : ℝ)) C (sample_size hx) hr' hc hs]
    with n hn ht
  obtain ⟨S,L,E,he,hS,hL,hE⟩ := hn
  apply (gain_iff_real _).mpr
  linarith only [he, hL, (ht S L E hS hL hE).1]

theorem comparable_of_caps {x : ℕ → Sample d} (hx : ∀ n, n ≤ (x n).a)
    {K A : ℝ} (hK : 0 < K) (hA : 0 < A) (k : ℕ)
    (h : ∀ᶠ n in atTop, ∃ z F L : ℝ, 0 ≤ z ∧ ((x n).a : ℝ) ≤ K*z^3 ∧
      Real.exp F ≤ A*((x n).a : ℝ)^k*L ∧
      L - (x n).outerGain ≤ A*((x n).a : ℝ)^k*Real.exp (F-z) ∧
      (x n).innerGain ≤ A*((x n).a : ℝ)^k*Real.exp (F-z)) :
    ∀ᶠ n in atTop, (x n).Gain := by
  obtain ⟨B,hB⟩ := Cap.two_errors k hK hA
  filter_upwards [h,(sample_size hx).eventually (eventually_gt_atTop (max B 0))]
    with n hn ha
  obtain ⟨z,F,L,hz,hc,hL,h₁,h₂⟩ := hn
  have he := hB _ z F L _ _ (lt_of_le_of_lt (le_max_left _ _) ha)
    (lt_of_le_of_lt (le_max_right _ _) ha) hz hc hL h₁ h₂
  exact (gain_iff_real _).mpr (by linarith only [he])

end
end FixedRank.Sample

namespace FixedRank.Sample
open Filter Real
variable {d : ℕ}

/-- In the unbounded bulk case both character counts are compared on a
logarithmic scale. A constant multiple of a absorbs bounded log(L/K)
and fixed polynomial losses. -/
theorem bulk_of_entropy {x : ℕ → Sample d} (hx : ∀ n, n ≤ (x n).a)
    {y L : ℕ → ℝ} {c : ℝ} (hc : 0 < c) (C : ℝ)
    (hy : Tendsto y atTop atTop) (hL : Tendsto L atTop atTop)
    (h : ∀ᶠ n in atTop,
      let g := bulkTrialScale (d+3) (y n) (L n)
      let src := (coeff (x n).a (x n).b (x n).l : ℝ)
      let tgt := (coeff (x n).b (x n).a (x n).l : ℝ)
      0 < tgt ∧ 0 < 1 + src ∧
      log (1+src) ≤ (x n).a * (log (L n) + (d+1 : ℝ) * log (1+y n) + C) ∧
      (x n).a * (log (L n) + g * log (1 + c * y n / g^2) - C) ≤ log tgt) :
    ∀ᶠ n in atTop, Compare (x n).a (x n).b (x n).l := by
  have hd : (2:ℝ) < (d:ℝ)+3 := by linarith [Nat.cast_nonneg (α:=ℝ) d]
  have ht := bulk_trial_entropy hc hd hy hL
  filter_upwards [h, ht.eventually (eventually_gt_atTop (2*C)),
    (sample_size hx).eventually (eventually_gt_atTop 0)] with n hn hgap ha
  dsimp only at hn hgap ha
  obtain ⟨hp,hp',hsrc,htgt⟩ := hn
  have hscaled := mul_lt_mul_of_pos_left hgap ha
  have hlt := lt_of_le_of_lt hsrc (lt_of_lt_of_le (by linarith only [hscaled]) htgt)
  have hreal := (Real.log_lt_log_iff hp' hp).mp hlt
  have hle : (coeff (x n).a (x n).b (x n).l : ℝ) ≤ (coeff (x n).b (x n).a (x n).l : ℝ) :=
    by linarith only [hreal]
  exact Int.cast_le.mp hle

end FixedRank.Sample
