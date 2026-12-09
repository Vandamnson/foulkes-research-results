import Series.Branch
import Mathlib.Algebra.Group.Nat.Even
import Mathlib.Order.Fin.Basic

/-! Reflection of the even points in the interlacing intervals. The
unbounded top row contributes one additional nonnegative integer. -/
namespace FixedRank.Square
open Finset Series
noncomputable section
variable {d : ℕ}

def AllEven (m : Shape d) : Prop := ∀ i, Even (m i)

instance allEvenDec (m : Shape d) : Decidable (AllEven m) := by
  unfold AllEven
  infer_instance

def floorEven (a : ℕ) := 2 * (a / 2)
def ceilEven (a : ℕ) := 2 * ((a+1) / 2)

private def following (t : Shape d) : Shape d := Fin.snoc (tail t) 0

private theorem following_cast (t : Shape d) (i : Fin d) :
    following t i.castSucc = t i.succ := by
  simp only [following,Fin.snoc_castSucc,tail]

private theorem following_le {t μ : Shape d} (hi : Interlaces t μ) (r : Fin (d+1)) :
    following t r ≤ μ r := by
  cases r using Fin.lastCases with
  | last => simp [following]
  | cast i => rw [following_cast]; exact hi.2 i

def reflectTail (t μ : Shape d) : Shape d :=
  fun r => floorEven (t r) + ceilEven (following t r) - μ r

private theorem reflect_at {t μ : Shape d} (he : AllEven μ) (hi : Interlaces t μ)
    (r : Fin (d+1)) :
    Even (reflectTail t μ r) ∧ reflectTail t μ r ≤ t r ∧
      following t r ≤ reflectTail t μ r ∧
      reflectTail t μ r + μ r = floorEven (t r) + ceilEven (following t r) := by
  have h₁ := (Nat.even_iff.mp (he r))
  have h₂ := hi.1 r
  have h₃ := following_le hi r
  simp only [reflectTail, floorEven, ceilEven, Nat.even_iff]
  omega

theorem reflectTail_even {t μ : Shape d} (he : AllEven μ) (hi : Interlaces t μ) :
    AllEven (reflectTail t μ) :=
  fun r => (reflect_at he hi r).1

theorem reflectTail_interlaces {t μ : Shape d} (he : AllEven μ) (hi : Interlaces t μ) :
    Interlaces t (reflectTail t μ) := by
  refine ⟨fun r => (reflect_at he hi r).2.1, fun i => ?_⟩
  rw [← following_cast t i]
  exact (reflect_at he hi i.castSucc).2.2.1

theorem reflectTail_invol {t μ : Shape d} (he : AllEven μ) (hi : Interlaces t μ) :
    reflectTail t (reflectTail t μ) = μ := by
  funext r
  have hs := (reflect_at he hi r).2.2.2
  change floorEven (t r) + ceilEven (following t r) - reflectTail t μ r = μ r
  omega

private theorem interlace_anti {t μ : Shape d} (hi : Interlaces t μ) : Antitone μ :=
  Fin.antitone_iff_succ_le.mpr fun i => (hi.1 i.succ).trans (hi.2 i)

private theorem branch_anti {ν : Shape (d+1)} {t : Shape d} (hb : Branches ν t) :
    Antitone ν :=
  Fin.antitone_iff_succ_le.mpr fun i => (hb i).1.trans (hb i).2

private theorem branch_tail {ν : Shape (d+1)} {t : Shape d} (hb : Branches ν t) :
    Interlaces t (tail ν) :=
  ⟨fun i => (hb i).1, fun i => (hb i.succ).2⟩

private theorem following_sum (t : Shape d) :
    ceilEven (t 0) + ∑ r, ceilEven (following t r) = ∑ r, ceilEven (t r) := by
  rw [Fin.sum_univ_castSucc (fun r => ceilEven (following t r)),
    Fin.sum_univ_succ (fun r => ceilEven (t r))]
  simp only [following_cast, show following t (Fin.last d) = 0 by simp [following],
    show ceilEven 0 = 0 by rfl,add_zero]

private theorem round_sum (t : Shape d) :
    (∑ r, floorEven (t r)) + (∑ r, ceilEven (t r)) = 2 * mass t := by
  rw [← sum_add_distrib, mass, Finset.mul_sum]
  refine sum_congr rfl fun r _ => ?_
  unfold floorEven ceilEven
  omega

def reflect (t μ : Shape d) (i : ℕ) : Shape (d+1) :=
  Fin.cons (ceilEven (t 0) + 2*i) (reflectTail t μ)

theorem reflect_zero (t μ : Shape d) (i : ℕ) :
    reflect t μ i 0 = ceilEven (t 0) + 2*i := by simp [reflect]

theorem tail_reflect (t μ : Shape d) (i : ℕ) :
    tail (reflect t μ i) = reflectTail t μ := by
  funext r
  simp [tail,reflect]

theorem reflect_mass (t μ : Shape d) (i : ℕ) (he : AllEven μ) (hi : Interlaces t μ) :
    mass (reflect t μ i) + mass μ = 2 * (mass t + i) := by
  have h := sum_congr (s₁:=univ) rfl (fun r _ => (reflect_at he hi r).2.2.2)
  rw [sum_add_distrib,sum_add_distrib] at h
  change mass (reflectTail t μ) + mass μ = _ at h
  have h₁ := following_sum t
  have h₂ := round_sum t
  rw [mass_tail (reflect t μ i),reflect_zero,tail_reflect]
  omega

theorem reflect_even {t μ : Shape d} (i : ℕ) (he : AllEven μ) (hi : Interlaces t μ) :
    AllEven (reflect t μ i) := by
  intro r
  cases r using Fin.cases with
  | zero => rw [reflect_zero,Nat.even_iff]; unfold ceilEven; omega
  | succ r =>
    change Even (tail (reflect t μ i) r)
    rw [tail_reflect]
    exact reflectTail_even he hi r

theorem reflect_branches {t μ : Shape d} (i : ℕ) (he : AllEven μ) (hi : Interlaces t μ) :
    Branches (reflect t μ i) t := by
  have ht : Interlaces t (tail (reflect t μ i)) := by
    rw [tail_reflect]
    exact reflectTail_interlaces he hi
  intro r
  refine ⟨ht.1 r,?_⟩
  cases r using Fin.cases with
  | zero =>
    change t 0 ≤ reflect t μ i 0
    rw [reflect_zero]
    unfold ceilEven
    omega
  | succ r => exact ht.2 r

def slack (t : Shape d) (ν : Shape (d+1)) : ℕ := (ν 0 - ceilEven (t 0)) / 2

private theorem reflect_back {ν : Shape (d+1)} {t : Shape d} (he : AllEven ν)
    (hb : Branches ν t) :
    reflect t (reflectTail t (tail ν)) (slack t ν) = ν := by
  have ht : AllEven (tail ν) := fun i => he i.succ
  funext r
  cases r using Fin.cases with
  | zero =>
    have hn := Nat.even_iff.mp (he 0)
    have h₀ : t 0 ≤ ν 0 := (hb 0).2
    rw [reflect_zero]
    unfold slack ceilEven
    omega
  | succ r =>
    change tail (reflect t (reflectTail t (tail ν)) (slack t ν)) r = tail ν r
    rw [tail_reflect,reflectTail_invol ht (branch_tail hb)]

/-- Even branching above t and an even interlacing shape below t
with the requisite scalar slack are in bijection. -/
def reflectEquiv (t : Shape d) (k : ℕ) :
    {ν : Shape (d+1) // Antitone ν ∧ mass ν = 2*k ∧ AllEven ν ∧ Branches ν t} ≃
    {z : ℕ × Shape d // Antitone z.2 ∧ AllEven z.2 ∧ Interlaces t z.2 ∧
      2*k + mass z.2 = 2*(mass t + z.1)} where
  toFun v := by
    have hk := v.property.2.1
    have he := v.property.2.2.1
    have hb := v.property.2.2.2
    have het : AllEven (tail v.val) := fun r => he r.succ
    have hit := branch_tail hb
    have hm := reflectTail_even het hit
    have hi := reflectTail_interlaces het hit
    refine ⟨(slack t v.val,reflectTail t (tail v.val)),interlace_anti hi,hm,hi,?_⟩
    have h := reflect_mass t _ (slack t v.val) hm hi
    rw [reflect_back he hb,hk] at h
    exact h
  invFun z := by
    have he := z.property.2.1
    have hi := z.property.2.2.1
    have hk := z.property.2.2.2
    have hb := reflect_branches z.val.1 he hi
    refine ⟨reflect t z.val.2 z.val.1,branch_anti hb,?_,reflect_even z.val.1 he hi,hb⟩
    exact Nat.add_right_cancel ((reflect_mass t _ z.val.1 he hi).trans hk.symm)
  left_inv v := Subtype.ext (reflect_back v.property.2.2.1 v.property.2.2.2)
  right_inv z := by
    apply Subtype.ext
    change (slack t (reflect t z.val.2 z.val.1),reflectTail t (tail (reflect t z.val.2 z.val.1))) =
      z.val
    apply Prod.ext
    · change slack t (reflect t z.val.2 z.val.1) = z.val.1
      rw [slack,reflect_zero]
      omega
    · change reflectTail t (tail (reflect t z.val.2 z.val.1)) = z.val.2
      rw [tail_reflect,reflectTail_invol z.property.2.1 z.property.2.2.1]

end
end FixedRank.Square
