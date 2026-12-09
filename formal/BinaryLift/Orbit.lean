import BinaryLift.Basic

/-! A uniform multidegree produces an element of the highest space.
Normalizing the inner symmetrization gives precisely the desired orbit
sum at every input, including when that sum vanishes. -/
namespace FixedRank.BinaryLift
open Finset Radial Radial.Words
noncomputable section
variable {a b d n : ℕ}

theorem sym_high {l : Shape d} {f : GridFun a b d} (hf : RawHighest l f) :
    ∃ H : HighGrid a b (d:=d) (fun i => l i), H.val.val.val = symGrid f := by
  let p : Exponent d := fun i => l i
  let g : invariant a b d := ⟨symGrid f,symGrid_mem f⟩
  have hg : g ∈ (gridAction a b d).weight p := by
    intro i
    apply Subtype.ext
    change E i i (symGrid f) = (p i : ℂ) • symGrid f
    rw [E_symGrid, hf.1 i]
    funext w
    simp only [p, Int.cast_natCast, symGrid, Pi.smul_apply, smul_eq_mul, mul_sum]
  have hu : (⟨g,hg⟩ : (gridAction a b d).weight p) ∈ (gridAction a b d).highest p := by
    intro i j hij
    apply Subtype.ext
    change E i j (symGrid f) = 0
    rw [E_symGrid, hf.2 i j hij, symGrid_zero]
  let H : HighGrid a b p := ⟨⟨g,hg⟩,hu⟩
  exact ⟨H,rfl⟩

theorem uniform_grid {l : Shape d} {F : (Fin a → Ix d → ℂ) → ℂ}
    (hF : Realized l (fun _ => b) F) :
    ∃ H : HighGrid a b (d:=d) (fun i => l i), ∀ y,
      rowEval H.val.val.val y = (Fintype.card (Fin a → Equiv.Perm (Fin b)) : ℂ) *
        ∑ ρ : Equiv.Perm (Fin a), F (y ∘ ρ) := by
  obtain ⟨α,inst,dec,s,f,hs,hf,hval⟩ := hF
  let t : Fin a × Fin b → Fin a := Prod.fst
  have ht : degreeAt s = degreeAt t := by
    rw [hs]
    funext r
    unfold degreeAt
    rw [Fintype.sum_prod_type,sum_eq_single_of_mem r (mem_univ r)]
    · simp [t]
    · intro i _ hi
      simp [t,hi]
  obtain ⟨e,he⟩ := match_sites ht
  have heval (y : Fin a → Ix d → ℂ) : rowEval (relabel e f) y = F y := by
    change contract (relabel e f) (y ∘ t) = F y
    rw [contract_relabel, show (y ∘ t) ∘ e = y ∘ s by funext i; simp [he]]
    exact hval y
  obtain ⟨H,hH⟩ := sym_high (hf.relabel_sites e)
  refine ⟨H,fun y => ?_⟩
  rw [hH,rowEval_sym]
  simp only [heval]

abbrev SpaceAt (a b : ℕ) (l : Shape 1) := HighGrid a b (d:=1) (fun i => l i)

def evaluate (u : Position n ≃ Fin a) (b : ℕ) (l : Shape 1) (x : Position n → ℂ) :
    SpaceAt a b l →ₗ[ℂ] ℂ where
  toFun v := (Fintype.card (Fin a → Equiv.Perm (Fin b)) : ℂ)⁻¹ *
    rowEval v.val.val.val (chart u x)
  map_add' v w := by
    change _ * rowEval (v.val.val.val + w.val.val.val) _ = _
    simp only [rowEval,contract,Pi.add_apply,add_mul,sum_add_distrib,mul_add]
  map_smul' c v := by
    change _ * rowEval (c • v.val.val.val) _ = c * (_ * rowEval v.val.val.val _)
    simp only [rowEval,contract,Pi.smul_apply,smul_eq_mul,mul_assoc,← mul_sum]
    ring

theorem orbit {u : Position n ≃ Fin a} {l : Shape 1} {F : (Position n → ℂ) → ℂ}
    (hf : Lift u l (fun _ => b) F) :
    ∃ v : SpaceAt a b l, ∀ x, evaluate u b l x v = ∑ σ : Equiv.Perm (Position n), F (x ∘ σ) := by
  obtain ⟨G,hG,hF⟩ := hf
  obtain ⟨H,hH⟩ := uniform_grid (a:=a) (b:=b) (l:=l) (F:=G) hG
  refine ⟨H,fun x => ?_⟩
  change (Fintype.card (Fin a → Equiv.Perm (Fin b)) : ℂ)⁻¹ *
    rowEval H.val.val.val (chart u x) = _
  rw [hH,inv_mul_cancel_left₀ (Nat.cast_ne_zero.mpr Fintype.card_pos.ne')]
  symm
  refine Fintype.sum_equiv u.permCongr _ _ fun σ => ?_
  have hc : chart u x ∘ u.permCongr σ = chart u (x ∘ σ) := by
    funext i
    simp [chart]
  rw [hc,hF]

end
end FixedRank.BinaryLift
