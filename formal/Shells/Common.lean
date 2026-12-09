import Conditioned.Symmetry
import Conditioned.Joint
import Shells.Gain
import Mathlib.Algebra.BigOperators.Intervals

/-! Reindex the ternary alphabet by diagonal and position on it.
The phase is expressed in coordinates anchored at the first letter. -/
namespace FixedRank.Shells
open Finset Concentration
noncomputable section

abbrev DiagIx (g : ℕ) := Σ r : Fin (g+1), Fin (r.val+1)

private def toCell {g : ℕ} (p : DiagIx g) : Letters 1 g := by
  have hr := p.1.isLt
  have hj := p.2.isLt
  let i : Fin (g+1) := ⟨p.1.val-p.2.val, by omega⟩
  let j : Fin (g+1) := ⟨p.2.val, by omega⟩
  refine ⟨fun k => if k = 0 then i else j, ?_⟩
  rw [Fin.sum_univ_two]
  change p.1.val - p.2.val + p.2.val ≤ g
  omega

private def fromCell {g : ℕ} (v : Letters 1 g) : DiagIx g := by
  have hv := v.property
  rw [Fin.sum_univ_two] at hv
  let r : Fin (g+1) := ⟨(v.val 0).val + (v.val 1).val, Nat.lt_succ_of_le hv⟩
  refine ⟨r, ⟨(v.val 1).val, ?_⟩⟩
  change (v.val 1).val < (v.val 0).val + (v.val 1).val + 1
  omega

private theorem diag_ext {g : ℕ} {p q : DiagIx g}
    (hr : p.1.val = q.1.val) (hj : p.2.val = q.2.val) : p = q := by
  obtain ⟨r,i⟩ := p
  obtain ⟨s,j⟩ := q
  have he : r = s := Fin.ext hr
  subst s
  exact congrArg (Sigma.mk r) (Fin.ext hj)

def letterEquiv (g : ℕ) : DiagIx g ≃ Letters 1 g where
  toFun := toCell
  invFun := fromCell
  left_inv p := by
    apply diag_ext
    · change p.1.val - p.2.val + p.2.val = p.1.val
      exact Nat.sub_add_cancel (Nat.le_of_lt_succ p.2.isLt)
    · rfl
  right_inv v := by
    apply Subtype.ext
    funext i
    apply Fin.ext
    rcases (by decide : ∀ k : Fin 2, k = 0 ∨ k = 1) i with rfl | rfl
    · change (v.val 0).val + (v.val 1).val - (v.val 1).val = (v.val 0).val
      exact Nat.add_sub_cancel _ _
    · rfl

theorem letterEquiv_zero {g : ℕ} (p : DiagIx g) :
    ((letterEquiv g p).val 0).val = p.1.val-p.2.val := rfl

theorem letterEquiv_one {g : ℕ} (p : DiagIx g) :
    ((letterEquiv g p).val 1).val = p.2.val := rfl

theorem prod_letters (g : ℕ) (F : ℕ → ℕ → ℂ) :
    (∏ v : Letters 1 g, F (v.val 0).val (v.val 1).val) =
      ∏ r ∈ range (g+1), ∏ j ∈ range (r+1), F (r-j) j := by
  calc
    _ = ∏ p : DiagIx g, F (p.1.val-p.2.val) p.2.val :=
      ((letterEquiv g).prod_comp (fun v : Letters 1 g => F (v.val 0).val (v.val 1).val)).symm
    _ = ∏ r : Fin (g+1), ∏ j : Fin (r.val+1), F (r.val-j.val) j.val :=
      Fintype.prod_sigma (fun p : DiagIx g => F (p.1.val-p.2.val) p.2.val)
    _ = ∏ r : Fin (g+1), ∏ j ∈ range (r.val+1), F (r.val-j) j :=
      prod_congr rfl fun r _ =>
        Fin.prod_univ_eq_prod_range (fun j => F (r.val-j) j) (r.val+1)
    _ = _ := Fin.prod_univ_eq_prod_range (fun r => ∏ j ∈ range (r+1), F (r-j) j) (g+1)

def angles (φ : Fin 3 → ℝ) (α : ℝ) (r j : ℕ) : ℂ :=
  Conditioned.wave α * Complex.exp (Complex.I * (φ 1 : ℂ))^(r-j) *
    Complex.exp (Complex.I * (φ 2 : ℂ))^j

theorem angles_norm (φ : Fin 3 → ℝ) (α : ℝ) (r j : ℕ) : ‖angles φ α r j‖ = 1 := by
  simp only [angles, norm_mul, norm_pow, Conditioned.wave_norm, Complex.norm_exp_I_mul_ofReal,
    one_pow, one_mul]

end
end FixedRank.Shells

/-! Group the unnormalized geometric product by total degree in the
two free coordinates. The count angle occurs once in every cell. -/
namespace FixedRank.Shells
open Finset Extraction
noncomputable section

def block (z q t : ℝ) (r : ℕ) (u : ℕ → ℂ) : ℂ :=
  ∏ j ∈ range (r+1), (1 - (radius z q t r j : ℂ)*u j)⁻¹

theorem raw (g : ℕ) (z : ℝ) (x φ : Fin 3 → ℝ) (α : ℝ)
    (hx0 : x 0 = 1) (hφ0 : φ 0 = 0) :
    (∏ v : Concentration.Letters 1 g,
      (1 - Conditioned.tiltedWeight z x φ v * Conditioned.wave α)⁻¹) =
      ∏ r ∈ range (g+1), block z (x 1) (x 2) r (angles φ α r) := by
  let F : ℕ → ℕ → ℂ := fun i j =>
    (1 - ((x 1^i * (z*x 2^j) : ℝ) : ℂ) *
      (Conditioned.wave α * Complex.exp (Complex.I * (φ 1 : ℂ))^i *
        Complex.exp (Complex.I * (φ 2 : ℂ))^j))⁻¹
  refine Eq.trans ?_ (prod_letters g F)
  refine prod_congr rfl fun v _ => ?_
  have h1 : expandLetter v 1 = (v.val 0).val := expandLetter_succ v 0
  have h2 : expandLetter v 2 = (v.val 1).val := expandLetter_succ v 1
  unfold F
  apply congrArg (fun y : ℂ => (1-y)⁻¹)
  rw [Conditioned.tiltedWeight, basisWeight, mon, phase, Fin.prod_univ_three, Fin.prod_univ_three,
    h1, h2, hx0, hφ0, Complex.ofReal_zero, mul_zero, Complex.exp_zero, one_pow, one_pow,
    one_mul, one_mul]
  push_cast
  ring

end
end FixedRank.Shells

/-! Appending the missing diagonals changes the exponent in the
count Fourier mode by exactly the number of appended diagonals. -/
namespace FixedRank.Shells
open Finset Conditioned

private theorem count_shift {a b : ℕ} (hab : a ≤ b) (α : ℝ) :
    countWave b α * (wave α)^(b-a) = countWave a α := by
  unfold countWave wave
  rw [← Complex.exp_nat_mul, ← Complex.exp_add]
  apply congrArg Complex.exp
  rw [Nat.cast_sub hab]
  ring

theorem extend {a b : ℕ} (hab : a ≤ b) (z q t : ℝ) (α : ℝ) (u : ℕ → ℕ → ℂ) :
    (∏ r ∈ range (a+1), block z q t r (u r)) * countWave b α *
        extra a b z q t (wave α) u =
      (z:ℂ)^(b-a) * (∏ r ∈ range (b+1), block z q t r (u r)) * countWave a α := by
  have hd (r : ℕ) : diagonal z q t r (wave α) (u r) =
      (z:ℂ) * wave α * block z q t r (u r) := by
    rw [diagonal, block, div_eq_mul_inv, prod_inv_distrib]
  have he : extra a b z q t (wave α) u =
      ((z:ℂ)^(b-a) * (wave α)^(b-a)) * ∏ r ∈ Ioc a b, block z q t r (u r) := by
    unfold extra
    simp_rw [hd]
    rw [prod_mul_distrib, prod_const, Nat.card_Ioc, mul_pow]
  have hp : (∏ r ∈ range (a+1), block z q t r (u r)) *
      (∏ r ∈ Ioc a b, block z q t r (u r)) =
      ∏ r ∈ range (b+1), block z q t r (u r) := by
    have hI : Ioc a b = Ico (a+1) (b+1) := by
      ext i
      simp only [mem_Ioc, mem_Ico]
      omega
    rw [hI]
    exact prod_range_mul_prod_Ico _ (Nat.succ_le_succ hab)
  rw [he, ← hp, ← count_shift hab α]
  ac_rfl

end FixedRank.Shells

/-! Both ordinary Schur coefficients use the same positive scale and
the same signed integrand. The source inserts only the extra product.
The correction for tied radii is applied to both complete integrands. -/
namespace FixedRank.Shells
open Finset Conditioned Extraction Coupling
noncomputable section
variable {a b : ℕ} {z : ℝ} {x : Fin 3 → ℝ}

def multiplier (a b : ℕ) (z : ℝ) (x ψ : Fin 3 → ℝ) : ℂ :=
  extra a b z (x 1) (x 2) (wave (ψ 0)) (angles (Fin.cons 0 (Fin.tail ψ)) (ψ 0))

def corrected (a b : ℕ) (l : Shape 2) (z : ℝ) (x : Fin 3 → ℝ)
    (S : Finset (Equiv.Perm (Fin 3))) (ψ : Fin 3 → ℝ) : ℂ :=
  integrand b a l z x ψ * correction S l (Fin.cons 0 (Fin.tail ψ))

theorem pointwise (hab : a ≤ b) (hz : 0 < z) (hz1 : z < 1)
    (hx : ∀ i, 0 < x i ∧ x i ≤ 1) (hx0 : x 0 = 1) (l : Shape 2) (ψ : Fin 3 → ℝ) :
    (prefactor b z x:ℂ) * (integrand b a l z x ψ * multiplier a b z x ψ) =
      ((prefactor a z x:ℂ) * (z:ℂ)^(b-a)) * integrand a b l z x ψ := by
  let φ : Fin 3 → ℝ := Fin.cons 0 (Fin.tail ψ)
  have hφ : φ 0 = 0 := by simp [φ]
  have he := extend hab z (x 1) (x 2) (ψ 0) (angles φ (ψ 0))
  dsimp only [integrand, multiplier]
  rw [joint_factor a φ _ hz hz1 hx, joint_factor b φ _ hz hz1 hx,
    raw a z x φ _ hx0 hφ, raw b z x φ _ hx0 hφ]
  have h := congrArg (fun w : ℂ => (prefactor b z x:ℂ)*(prefactor a z x:ℂ) * w *
    weylFactor x φ * (phase φ l)⁻¹) he
  convert h using 1 <;> ac_rfl

theorem common_source {l : Shape 2} (hl : IsShape a b l) (hab : a ≤ b)
    (hz : 0 < z) (hz1 : z < 1) (hx : ∀ i, 0 < x i ∧ x i ≤ 1) (hx0 : x 0 = 1)
    (S : Finset (Equiv.Perm (Fin 3))) (hne : S.Nonempty) (hs : ∀ π ∈ S, ∀ i, x (π i) = x i) :
    average 3 (fun ψ => corrected a b l z x S ψ * multiplier a b z x ψ) =
      ((prefactor a z x * z^b : ℝ) : ℂ) * ((mon x l : ℂ) * (coeff a b l : ℂ)) := by
  have hn : (prefactor b z x : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr (prefactor_pos b hz hz1 hx).ne'
  apply mul_left_cancel₀ hn
  rw [← average_const_mul]
  have he (ψ : Fin 3 → ℝ) : (prefactor b z x:ℂ) *
      (corrected a b l z x S ψ * multiplier a b z x ψ) =
      ((prefactor a z x:ℂ) * (z:ℂ)^(b-a)) *
        (integrand a b l z x ψ * correction S l (Fin.cons 0 (Fin.tail ψ))) := by
    rw [corrected,mul_right_comm (integrand b a l z x ψ),← mul_assoc,
      pointwise hab hz hz1 hx hx0, mul_assoc]
  simp_rw [he]
  rw [average_const_mul,joint_correction hl hz hz1 hx S hne hs,joint_integral hl hz hz1 hx]
  push_cast
  have hez : (z:ℂ)^(b-a) * (z:ℂ)^a = (z:ℂ)^b := by rw [← pow_add,Nat.sub_add_cancel hab]
  rw [← hez]
  ring

theorem common_compare {l : Shape 2} (hl : IsShape a b l) (hab : a ≤ b)
    (hz : 0 < z) (hz1 : z < 1) (hx : ∀ i, 0 < x i ∧ x i ≤ 1) (hx0 : x 0 = 1)
    (S : Finset (Equiv.Perm (Fin 3))) (hne : S.Nonempty) (hs : ∀ π ∈ S, ∀ i, x (π i) = x i) :
    Compare a b l ↔
      (average 3 (fun ψ => corrected a b l z x S ψ * multiplier a b z x ψ)).re ≤
        (average 3 (corrected a b l z x S)).re := by
  have hl' : IsShape b a l := ⟨hl.1,hl.2.trans (Nat.mul_comm _ _)⟩
  have ht : average 3 (corrected a b l z x S) = integral b a l z x :=
    joint_correction hl' hz hz1 hx S hne hs
  rw [common_source hl hab hz hz1 hx hx0 S hne hs, ht, joint_integral hl' hz hz1 hx]
  have hp := mul_pos (prefactor_pos a hz hz1 hx) (pow_pos hz b)
  have hm := mon_pos x l (fun i => (hx i).1)
  simp only [← Complex.ofReal_intCast, ← Complex.ofReal_mul, Complex.ofReal_re,
    mul_le_mul_iff_right₀ hp, mul_le_mul_iff_right₀ hm, Int.cast_le, Compare]

end
end FixedRank.Shells
