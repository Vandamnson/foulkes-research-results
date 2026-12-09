import FixedRank.MatrixUnits
import Mathlib.Tactic.Abel

/-! Matrix units transport between weight spaces. The endomorphisms
below are actual restrictions and do not require a weight decomposition. -/
namespace FixedRank.Radial.Action
noncomputable section
variable {d : ℕ} {V : Type*} [AddCommGroup V] [Module ℂ V]
variable (A : Action d V)

theorem bracket_apply (i j k l : Ix d) (v : V) :
    A.E i j (A.E k l v) - A.E k l (A.E i j v) =
     (if j = k then A.E i l v else 0) - (if i = l then A.E k j v else 0) := by
  have h := LinearMap.congr_fun (A.bracket i j k l) v
  split_ifs at h ⊢ <;> simpa only [LinearMap.sub_apply,Module.End.mul_apply,
    LinearMap.zero_apply] using h

theorem root_mem (p : Exponent d) (i j : Ix d) (v : V) (hv : v ∈ A.weight p) :
    A.E i j v ∈ A.weight (move p i j 1) := by
  intro r
  have h := A.bracket_apply r r i j v
  rw [(A.mem_weight.mp hv) r,map_smul] at h
  have eq := sub_eq_iff_eq_add.mp h
  rw [eq]
  unfold move
  split_ifs with hi hj
  · subst r
    subst j
    simp
  · subst r
    simp only [sub_zero,Int.cast_add,Nat.cast_one,Int.cast_one,add_smul,one_smul]
    abel
  · subst r
    simp only [zero_sub,add_zero,Int.cast_sub,Nat.cast_one,Int.cast_one,sub_smul,one_smul]
    abel
  · simp

theorem move_back (p : Exponent d) (i j : Ix d) :
    move (move p i j 1) j i 1 = p := by
  funext r
  simp only [move]
  omega

def up (p : Exponent d) (i j : Ix d) : A.weight p →ₗ[ℂ] A.weight (move p i j 1) :=
  (A.E i j).restrict (A.root_mem p i j)

def down (p : Exponent d) (i j : Ix d) : A.weight (move p i j 1) →ₗ[ℂ] A.weight p :=
  (A.E j i).restrict (fun v hv => by
    have h := A.root_mem (move p i j 1) j i v hv
    rw [move_back] at h
    exact h)

def pair (p : Exponent d) (i j : Ix d) : Module.End ℂ (A.weight p) :=
  (A.down p j i).comp (A.up p j i)

theorem pair_apply (p : Exponent d) (i j : Ix d) (v : A.weight p) :
    (A.pair p i j v : V) = A.E i j (A.E j i v) := rfl

theorem pair_comm (p : Exponent d) (i j : Ix d) :
    A.pair p i j - A.pair p j i =
      ((p i : ℂ) - p j) • (1 : Module.End ℂ (A.weight p)) := by
  apply LinearMap.ext
  intro v
  apply Subtype.ext
  change A.E i j (A.E j i v) - A.E j i (A.E i j v) = ((p i : ℂ) - p j) • (v : V)
  rw [A.bracket_apply]
  simp only [ite_true, (A.mem_weight.mp v.property) i, (A.mem_weight.mp v.property) j,sub_smul]

theorem pair_diag (p : Exponent d) (i : Ix d) :
    A.pair p i i = (p i : ℂ)^2 • (1 : Module.End ℂ (A.weight p)) := by
  apply LinearMap.ext
  intro v
  apply Subtype.ext
  change A.E i i (A.E i i v) = (p i : ℂ)^2 • (v : V)
  rw [(A.mem_weight.mp v.property) i,map_smul,(A.mem_weight.mp v.property) i,smul_smul,sq]

theorem preserve (D : Module.End ℂ V) (hd : ∀ i j, Commute D (A.E i j))
    (p : Exponent d) (v : V) (hv : v ∈ A.weight p) : D v ∈ A.weight p := by
  intro i
  have hh : A.E i i (D v) = D (A.E i i v) := LinearMap.congr_fun (hd i i).eq.symm v
  rw [hh,(A.mem_weight.mp hv) i,map_smul]

def onWeight (D : Module.End ℂ V) (hd : ∀ i j, Commute D (A.E i j))
    (p : Exponent d) : Module.End ℂ (A.weight p) := D.restrict (A.preserve D hd p)

end
end FixedRank.Radial.Action
