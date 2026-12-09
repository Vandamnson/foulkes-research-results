import TripleChart.Frame
import BinaryLift.Orbit

/-! Evaluate the grid symmetrization of a uniform three-letter lift
after transporting row labels through an arbitrary equivalence. -/
namespace FixedRank.TripleChart
open Finset Radial.Words
noncomputable section
variable {a b : ℕ}

theorem orbit_lift {ι : Type} [Fintype ι] [DecidableEq ι] {u : Pos ι ≃ Fin a} {l : Shape 2}
    {F : (Pos ι → Vector3) → ℂ} (hf : Lift u l (fun _ => b) F) :
    ∃ H : HighGrid a b (d:=2) (fun i => l i), ∀ v : Pos ι → Vector3,
      rowEval H.val.val.val (v ∘ u.symm) =
        (Fintype.card (Fin a → Equiv.Perm (Fin b)) : ℂ) *
         ∑ σ : Equiv.Perm (Pos ι), F (v ∘ σ) := by
  obtain ⟨G,hG,hF⟩ := hf
  obtain ⟨H,hH⟩ := BinaryLift.uniform_grid (a:=a) (b:=b) (l:=l) (F:=G) hG
  refine ⟨H,fun v => ?_⟩
  rw [hH]
  apply congrArg ((Fintype.card (Fin a → Equiv.Perm (Fin b)) : ℂ) * ·)
  symm
  refine Fintype.sum_equiv u.permCongr _ _ fun σ => ?_
  have hc : (v ∘ u.symm) ∘ u.permCongr σ = (v ∘ σ) ∘ u.symm := by
    funext i
    simp
  rw [hc,hF]

theorem row_linear {p : Exponent 2} {κ : Type*} [Fintype κ]
    (H : κ → HighGrid a b p) (c : κ → ℂ) (v : Fin a → Vector3) :
    rowEval (∑ i, c i • H i : HighGrid a b p).val.val.val v =
      ∑ i, c i * rowEval (H i).val.val.val v := by
  let L : HighGrid a b p →ₗ[ℂ] ℂ := {
    toFun := fun x => rowEval x.val.val.val v
    map_add' := by
      intro x y
      change rowEval (x.val.val.val + y.val.val.val) v = _
      simp only [rowEval,contract,Pi.add_apply,add_mul,sum_add_distrib]
    map_smul' := by
      intro c x
      change rowEval (c • x.val.val.val) v = c * rowEval x.val.val.val v
      simp only [rowEval,contract,Pi.smul_apply,smul_eq_mul,mul_assoc,mul_sum] }
  change L (∑ i, c i • H i) = ∑ i, c i * L (H i)
  rw [map_sum]
  exact sum_congr rfl fun i _ => L.map_smul (c i) (H i)

end
end FixedRank.TripleChart
