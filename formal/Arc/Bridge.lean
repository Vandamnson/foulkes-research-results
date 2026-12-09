import Arc.Truncate
import Cross.Reflection
import Cross.Equal
import FixedRank.Reduction

/-! An exact integral for the ordinary Schur gap at every positive
radius. The finite polynomial includes both vertical-strip factors.
The exponent d+1 accounts for shifting negative powers to zero. -/
namespace FixedRank.Arc
open Cross
noncomputable section
variable {d a b : ℕ} {l : Shape (d+2)}

def spanDeg (a b : ℕ) (t : Shape d) : ℕ := a*b + 2*(d+1) - mass t

def orient (a b : ℕ) (t : Shape d) (q : ℂ) : ℂ :=
  poly (spanDeg a b t) (corrected a b t) q

def delta (a b : ℕ) (t : Shape d) (q : ℂ) : ℂ :=
  (1-q) * (orient b a t q - orient a b t q)

theorem delta_eq (a b : ℕ) (t : Shape d) (q : ℂ) :
    delta a b t q = poly (spanDeg a b t + 1) (gapSeries a b t) q := by
  have he : spanDeg b a t = spanDeg a b t := by rw [spanDeg,spanDeg,Nat.mul_comm b a]
  have hv : PowerSeries.coeff (spanDeg a b t+1) (corrected b a t - corrected a b t) = 0 := by
    rw [map_sub,corrected_zero t (by unfold spanDeg; rw [Nat.mul_comm b a]; omega),
      corrected_zero t (by unfold spanDeg; omega),sub_zero]
  rw [delta,orient,orient,he,gapSeries,poly_diff _ q hv,poly_sub]

def frequency (l : Shape (d+2)) := l 1 + (d+1)

def circle (ρ : ℝ) (t : ℝ) := (ρ:ℂ) * Complex.exp ((t:ℂ) * Complex.I)

def integrand (a b : ℕ) (l : Shape (d+2)) (ρ t : ℝ) : ℂ :=
  delta a b (tail (tail l)) (circle ρ t) *
    Complex.exp (-((frequency l:ℂ) * t * Complex.I))

def total (a b : ℕ) (l : Shape (d+2)) (ρ : ℝ) : ℂ :=
  ∫ t : ℝ in -Real.pi..Real.pi, integrand a b l ρ t

theorem integral_gap (hl : IsShape a b l) (hr : 1 ≤ l 1) (ρ : ℝ) :
    total a b l ρ = (2 * (Real.pi:ℂ)) * (((coeff b a l - coeff a b l : ℤ):ℂ) *
      (ρ:ℂ)^frequency l) := by
  have hm : mass l = a*b := hl.2
  have ht : mass (tail l) = l 1 + mass (tail (tail l)) := mass_tail (tail l)
  rw [mass_tail,ht] at hm
  have hk : frequency l ≤ spanDeg a b (tail (tail l)) + 1 := by
    unfold frequency spanDeg
    omega
  unfold total integrand circle
  simp_rw [delta_eq,poly]
  rw [extract hk]
  simp only [gap_pos_row hl hr, frequency]

theorem sign_iff (hl : IsShape a b l) (hr : 1 ≤ l 1) {ρ : ℝ} (hρ : 0 < ρ) :
    Compare a b l ↔ 0 ≤ (total a b l ρ).re := by
  rw [integral_gap hl hr]
  have he : (2 * (Real.pi:ℂ)) * (((coeff b a l - coeff a b l : ℤ):ℂ) *
        (ρ:ℂ)^frequency l) =
      ((2 * Real.pi * ρ^frequency l * ((coeff b a l - coeff a b l : ℤ):ℝ) : ℝ):ℂ) := by
    push_cast
    ring
  rw [he,Complex.ofReal_re,mul_nonneg_iff_of_pos_left (by positivity)]
  unfold Compare
  exact_mod_cast (sub_nonneg.symm : coeff a b l ≤ coeff b a l ↔ 0 ≤ coeff b a l - coeff a b l)

theorem gain_iff (x : Sample d) (hx : x.Admissible) {ρ : ℝ} (hρ : 0 < ρ) :
    x.Gain ↔ 0 ≤ (total x.a x.b x.l ρ).re := by
  have hl := hx.2.2.1
  have hr : 1 ≤ x.l 1 := hx.2.2.2.2.trans_le (hl.1 (by
    change (1 : Fin (d+3)).val ≤ (2 : Fin (d+3)).val
    simp [Nat.mod_eq_of_lt (show 2 < d+3 by omega)]))
  exact (compare_iff_increment hx.2.1.le x.l).symm.trans (sign_iff hl hr hρ)

end
end FixedRank.Arc
