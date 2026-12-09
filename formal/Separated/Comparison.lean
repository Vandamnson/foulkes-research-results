import Separated.Preparation
import Separated.Bounds

/-! Strict comparison in the interior with all adjacent row differences
above a fixed multiple of the standard deviation. All constants are
uniform in the degrees and the shape. -/
namespace FixedRank.Separated
open Decay Weighted TiltIntegral
open Extraction (H H_pos)

theorem separated (d A : ℕ) (hd : 1 ≤ d) {δ : ℝ} (hδ : 0 < δ) :
    ∃ L : ℝ, 0 < L ∧ ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a < b → b ≤ A*a →
      ∀ l : Shape (d+1), IsShape a b l → (∀ i, δ * a * b ≤ (l i:ℝ)) →
        (∀ i j, i < j → L * a * Real.sqrt b ≤ (l i:ℝ) - l j) →
        coeff a b l < coeff b a l := by
  let c := Real.exp (-(1/δ))
  have hc : 0 < c := Real.exp_pos _
  obtain ⟨K,_,N,hN⟩ := uniform_regular d A hd hc
  obtain ⟨K',_,P,hP⟩ := uniform_regular d A hd (pow_pos hc A)
  obtain ⟨D,hD,hsrc⟩ := source_upper d A (pow_pos (pow_pos hc A) (d+2)) K'
  obtain ⟨η,hη,_,T,htgt⟩ := target_lower d A (pow_pos hc (d+2)) K
  obtain ⟨k,hk,hgain⟩ := TiltGain.interior_gain d A hd hc
  have hm := half_pos (min_pos d)
  obtain ⟨R,hR⟩ := eventual_gain D (minimumMass d / 2) k ((A:ℝ)+1) (d+1) hm hk
  let ε := min η (1/((A:ℝ)+1))
  have he : 0 < ε := by unfold ε; positivity
  have he1 : ((A:ℝ)+1)*ε ≤ 1 := by
    rw [mul_comm, ← le_div_iff₀ (by positivity)]
    exact min_le_right _ _
  have hf : 0 < (factor d:ℝ) := Nat.cast_pos.mpr (by unfold factor; omega)
  refine ⟨2 * (factor d:ℝ) / ε,by positivity,N+P+T+R+d+2,?_⟩
  intro a b ha hab hb l hl hint hgap
  have hda : d+2 ≤ a := by omega
  have ha1 : 1 ≤ a := by omega
  have hb1 := ha1.trans hab.le
  have hab' : a ≤ A*b := hab.le.trans (hb.trans (Nat.mul_le_mul_left A hab.le))
  obtain ⟨x,w,hx,ho,hpow,hw,hwl,hg⟩ := prepare hl hda hab hδ he hint hgap
  have hx0 := fun i => (hx i).1
  have hx1 := fun i => And.intro (hx i).1.le (hx i).2
  have hreg := hN b a (by omega) hda hb x hx1 hpow
  have hreg' := hP a b (by omega) (hda.trans hab.le) hab' x hx1 (power_transfer hc.le hx1 hpow hb)
  have hs := hsrc a b ha1 hb l x hx0 ho hreg' _ (by positivity) he1
    (gap_transfer ha1 hab.le hda hb he hg)
  have ht := htgt b a (by omega) hab' l x w hx0 ho hreg hw hwl ε he.le (min_le_left _ _) hg
  have hj := hgain a b hda hab.le hb x hx1 hpow
  apply compare_values hx0 ho hl
  exact strict_transfer (scale_pos ha1 (hda.trans hab.le)) (scale_pos hb1 hda)
    (by positivity) hD hm (H_pos a b x hx0) (scale_transfer ha1 hab.le hda hb).1
    hs ht hj (hR a b (by omega) hab)

end FixedRank.Separated
