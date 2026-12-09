import TagProduct.Chop
import TagProduct.Tags

namespace FixedRank.TagProduct
open Finset Radial Radial.Words
noncomputable section
variable {a b : ℕ} {p : Exponent 2}

theorem fiber_bound {X I : Type*} [Fintype I] (S : Submodule ℂ (X → ℂ))
    (active : X → Prop) (key : X → I)
    (hs : ∀ f ∈ S, ∀ x, ¬active x → f x = 0)
    (he : ∀ f ∈ S, ∀ x y, active x → active y → key x = key y → f x = f y) :
    Module.finrank ℂ S ≤ Nat.card I := by
  classical
  let ok (i : I) := ∃ x, active x ∧ key x = i
  let ev : S →ₗ[ℂ] (I → ℂ) :=
    { toFun := fun f i => if h : ok i then f.val h.choose else 0
      map_add' := by
        intro f g
        funext i
        by_cases h : ok i <;> simp [h]
      map_smul' := by
        intro z f
        funext i
        by_cases h : ok i <;> simp [h] }
  have hin : Function.Injective ev := by
    intro f g hfg
    apply Subtype.ext
    funext x
    by_cases h : active x
    · have hk : ok (key x) := ⟨x,h,rfl⟩
      have hy := hk.choose_spec
      have hh := congrFun hfg (key x)
      change (if h : ok (key x) then f.val h.choose else 0) =
        (if h : ok (key x) then g.val h.choose else 0) at hh
      rw [dite_eq_left hk,dite_eq_left hk] at hh
      exact (he _ f.property _ _ h hy.1 hy.2.symm).trans
        (hh.trans (he _ g.property _ _ hy.1 h hy.2))
    · rw [hs _ f.property x h,hs _ g.property x h]
  have h := LinearMap.finrank_le_finrank_of_injective hin
  simpa only [Module.finrank_pi,Nat.card_eq_fintype_card] using h

theorem observation_bound (a b : ℕ) (p : Exponent 2) (i : Multiset (Shape 2)) :
    Module.finrank ℂ (LinearMap.range (part tag a b p i)) ≤ (b+a).choose b := by
  rw [← code_card]
  refine fiber_bound _ (fun w => tag (pack w) = i) (fun w => code b a (pack w)) ?_ ?_
  · rintro _ ⟨v,rfl⟩ w hw
    exact ite_eq_right hw
  · rintro _ ⟨v,rfl⟩ w z hw hz he
    have h := tag_code_injective (pack_spec w).1 (pack_spec z).1
      (pack_spec w).2 (pack_spec z).2 (hw.trans hz.symm) he
    exact invariant_iff.mp (chop_invariant tag i v.val.val.property) w z h

end
end FixedRank.TagProduct
