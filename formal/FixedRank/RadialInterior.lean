import FixedRank.RadialBase
import Mathlib.Algebra.Group.Units.Equiv

/-! The two interior terms of the trace identity cancel by different
transpositions. Each transposition fixes the index tested by F. -/
namespace FixedRank.Radial
variable {d : ℕ}

private def displaced (a b : Ix d) (k : ℕ) (u : Ix d) : ℤ :=
  (u.val : ℤ) + (if u = a then (k : ℤ) else 0) - (if u = b then (k : ℤ) else 0)

private theorem move_point (x : Exponent d) (a b : Ix d) (k : ℕ) (σ : Perm d) (i : Ix d) :
    move (point x σ) (σ.symm a) (σ.symm b) k i = x i + displaced a b k (σ i) := by
  simp only [move,point,displaced,Equiv.eq_symm_apply]
  omega

private theorem cancel_at (x : Exponent d) (a b : Ix d) (k : ℕ)
    (F : Exponent d → Ix d → ℂ) (t u v : Ix d)
    (htu : t ≠ u) (htv : t ≠ v) (huv : u ≠ v)
    (he : displaced a b k u = displaced a b k v) :
    (∑ σ : Perm d, sign σ * F (move (point x σ) (σ.symm a) (σ.symm b) k) (σ.symm t)) = 0 := by
  let ρ : Perm d := Equiv.swap u v
  have hfix (σ : Perm d) : (ρ * σ).symm t = σ.symm t := by
    change σ.symm ((Equiv.swap u v).symm t) = σ.symm t
    rw [Equiv.symm_swap,Equiv.swap_apply_of_ne_of_ne htu htv]
  have hdisp (r : Ix d) : displaced a b k (ρ r) = displaced a b k r := by
    by_cases h₁ : r = u
    · subst r
      rw [show ρ u = v from Equiv.swap_apply_left u v,he]
    by_cases h₂ : r = v
    · subst r
      rw [show ρ v = u from Equiv.swap_apply_right u v,he]
    rw [show ρ r = r from Equiv.swap_apply_of_ne_of_ne h₁ h₂]
  have hmove (σ : Perm d) :
      move (point x (ρ * σ)) ((ρ * σ).symm a) ((ρ * σ).symm b) k =
      move (point x σ) (σ.symm a) (σ.symm b) k := by
    funext i
    rw [move_point,move_point]
    exact congrArg (x i + ·) (hdisp (σ i))
  have hsign (σ : Perm d) : sign (ρ * σ) = -sign σ := by
    unfold sign ρ
    rw [Equiv.Perm.sign_mul,Equiv.Perm.sign_swap huv,Units.val_mul]
    simp
  let G := fun σ : Perm d => sign σ * F (move (point x σ) (σ.symm a) (σ.symm b) k) (σ.symm t)
  have h : ∀ σ : Perm d, G (ρ * σ) = -G σ := by
    intro σ
    unfold G
    rw [hmove,hfix,hsign,neg_mul]
  have hh := Equiv.sum_comp (Equiv.mulLeft ρ) G
  change (∑ σ : Perm d, G (ρ * σ)) = ∑ σ : Perm d, G σ at hh
  simp only [h, Finset.sum_neg_distrib] at hh
  exact CharZero.neg_eq_self_iff.mp hh

theorem interior_cancel (x : Exponent d) (a b : Ix d) (k : ℕ) (hk : 0 < k)
    (hk' : k < b.val - a.val) (F : Exponent d → Ix d → ℂ) :
    (∑ σ : Perm d, sign σ * F (move (point x σ) (σ.symm a) (σ.symm b) k) (σ.symm a)) = 0 ∧
    (∑ σ : Perm d, sign σ * F (move (point x σ) (σ.symm a) (σ.symm b) k) (σ.symm b)) = 0 := by
  let c : Ix d := ⟨b.val-k,by omega⟩
  let e : Ix d := ⟨a.val+k,by omega⟩
  have hc : c.val = b.val-k := rfl
  have he : e.val = a.val+k := rfl
  have hab : a ≠ b := by
    intro h
    have hval : a.val = b.val := congrArg Fin.val h
    omega
  have hca : c ≠ a := by
    intro h
    have hval : c.val = a.val := congrArg Fin.val h
    omega
  have hcb : c ≠ b := by
    intro h
    have hval : c.val = b.val := congrArg Fin.val h
    omega
  have hea : e ≠ a := by
    intro h
    have hval : e.val = a.val := congrArg Fin.val h
    omega
  have heb : e ≠ b := by
    intro h
    have hval : e.val = b.val := congrArg Fin.val h
    omega
  constructor
  · apply cancel_at x a b k F a b c hab hca.symm hcb.symm
    simp [displaced,hab.symm,hca,hcb]
    omega
  · apply cancel_at x a b k F b a e hab.symm heb.symm hea.symm
    simp [displaced,hab,hea,heb]
    omega

end FixedRank.Radial
