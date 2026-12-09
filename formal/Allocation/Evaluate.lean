import Placement.Fiber
import Placement.Group
import Series.Adjoin
import Allocation.Positive

/-! Transferring horizontal strips from the alternating test function
to the character of the packet. The convolution works at every integer
exponent, so each further strip can be applied to the same identity. -/
namespace FixedRank.Allocation
open Placement Series Errors Layers Radial.Words Finset
noncomputable section
variable {T d : ℕ}

theorem strips_counts {β : Type} [Fintype β] (wt : β → Shape d) (L : List ℕ)
    (q : Exponent d) :
    (∑ y : β, strips d L (fun i => q i - (wt y i : ℤ))) =
      clear (applyStrips L (counts wt)) q := by
  induction L generalizing q with
  | nil =>
    change (∑ y : β, numerator (0 : Shape d) (fun i => q i - (wt y i : ℤ))) =
      clear (counts wt) q
    unfold numerator clear counts
    rw [sum_comm]
    refine sum_congr rfl fun σ _ => ?_
    have he (y : β) : (fun i => q i - (wt y i : ℤ)) = shifted (0 : Shape d) ∘ σ ↔
        ∀ i, (wt y i : ℤ) = q i + (σ i).val := by
      rw [funext_iff]
      apply forall_congr'
      intro i
      simp only [Function.comp_apply, shifted, Pi.zero_apply, Nat.cast_zero]
      omega
    simp only [he]
    exact signed_count (fun y => ∀ i, (wt y i : ℤ) = q i + (σ i).val)
      (Equiv.Perm.sign σ : ℤ)
  | cons j L ih =>
    rw [applyStrips_cons, clear_timesH]
    change (∑ y : β, timesH j (strips d L) (fun i => q i - (wt y i : ℤ))) = _
    unfold timesH
    rw [sum_comm]
    refine sum_congr rfl fun w _ => ?_
    rw [← ih (fun i => q i - (w i : ℤ))]
    refine sum_congr rfl fun y _ => congrArg (strips d L) ?_
    funext i
    exact sub_right_comm _ _ _

theorem packet_strips (p : CoreSet T d) (L : List ℕ) (q : Exponent d) :
    (∑ s ∈ packet p, strips d L (fun i => q i - (tail s.val.sum i : ℤ))) =
      clear (applyStrips L (counts (prodWt (d := d)
        (tagMult (tags p.val)) (tagDegree (tags p.val))))) q := by
  let u := tags p.val
  let _ := prodLabel_finite (tagMult u) (tagDegree u) d
  let _ := Fintype.ofFinite (ProdLabel (tagMult u) (tagDegree u) d)
  exact (fiber_sum p (u := u) rfl (fun v => strips d L (fun i => q i - (v i : ℤ)))).trans
    (strips_counts (prodWt (d := d) (tagMult u) (tagDegree u)) L q)

theorem evaluate_strips (p : CoreSet T d) (t : Shape d) (L : List ℕ) :
    evalFamily t (packet p) (fun s => tail s.val.sum) (strips d L) =
      clear (applyStrips L (counts (prodWt (d := d)
        (tagMult (tags p.val)) (tagDegree (tags p.val))))) (shifted t) := by
  rw [evalFamily_apply]
  exact packet_strips p L (shifted t)

end
end FixedRank.Allocation
