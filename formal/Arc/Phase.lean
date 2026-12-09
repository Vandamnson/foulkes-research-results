import Arc.Center
import Arc.Bridge

/-! Both orientations have the same symmetry axis. On the unit circle
their difference is real after removing that common phase. -/
namespace FixedRank.Arc
open Cross
noncomputable section
variable {d : ℕ}

theorem orient_reverse (a b : ℕ) (t : Shape d) (ht : Antitone t)
    (hv : mass t ≤ a*b + 2*(d+1)) (q : ℂ) (hq : q ≠ 0) :
    orient a b t q = q^(spanDeg a b t) * orient a b t q⁻¹ := by
  apply poly_reverse _ _ _ q hq
  intro i j h
  apply corrected_reverse t ht
  unfold spanDeg at h
  omega

def centered (a b : ℕ) (t : Shape d) (x : ℝ) : ℂ :=
  Complex.exp (-((spanDeg a b t:ℂ) * x * Complex.I / 2)) *
    (orient b a t (Complex.exp ((x:ℂ)*Complex.I)) -
      orient a b t (Complex.exp ((x:ℂ)*Complex.I)))

theorem centered_real (a b : ℕ) (t : Shape d) (ht : Antitone t)
    (hv : mass t ≤ a*b + 2*(d+1)) (x : ℝ) :
    star (centered a b t x) = centered a b t x := by
  have he : spanDeg b a t = spanDeg a b t := by rw [spanDeg,spanDeg,Nat.mul_comm b a]
  unfold centered orient
  rw [he, mul_sub, star_sub]
  apply congrArg₂ (· - ·)
  · apply poly_center
    intro i j h
    apply corrected_reverse t ht
    unfold spanDeg at h
    rw [Nat.mul_comm b a]
    omega
  · apply poly_center
    intro i j h
    apply corrected_reverse t ht
    unfold spanDeg at h
    omega

end
end FixedRank.Arc
