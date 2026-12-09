import TagProduct.Filtration
import TagProduct.Observe

/-! A product of two highest spaces, one binary, loses at most the
dimension of the degree-c polynomials in the b+1 binary generators. -/
namespace FixedRank.TagProduct
open Finset Radial Radial.Words
noncomputable section
variable {a b c : ℕ}

set_option maxHeartbeats 1200000 in
theorem grid_product {p : Exponent 2} (hp : p 2 = 0) (q : Exponent 2) :
    Module.finrank ℂ (HighGrid c b q) * Module.finrank ℂ (HighGrid a b p) ≤
      (b+c).choose b * Module.finrank ℂ (HighGrid (a+c) b (p+q)) := by
  let _ : AddCommGroup ↥(HighGrid c b q) := Module.addCommMonoidToAddCommGroup ℂ
  let _ : AddCommGroup ↥(HighGrid a b p) := Module.addCommMonoidToAddCommGroup ℂ
  let _ : AddCommGroup ↥(HighGrid (a+c) b (p+q)) := Module.addCommMonoidToAddCommGroup ℂ
  refine filtration (K:=ℂ) (C:=(b+c).choose b)
    (X:=↥(HighGrid c b q)) (Y:=↥(HighGrid a b p)) (Z:=↥(HighGrid (a+c) b (p+q)))
    (A:=GridFun c b 2) (B:=GridFun (a+c) b 2)
    (univ.image (fun w : Grid c b 2 => tag (pack w)))
    (part tag c b q) (part tag (a+c) b (p+q)) (multiplyHigh a p)
    (separates tag) (fun i _ => observation_bound _ _ _ i) ?_
  intro g v i _
  exact part_zero tag (fun s t hs => by rw [tag_add,tag_zero_of_sum hs,zero_add]) hp g v i

theorem coefficient_product {l m : Shape 2} (hl : IsShape a b l) (hm : IsShape c b m)
    (hz : l 2 = 0) :
    coeff c b m * coeff a b l ≤ ((b+c).choose b : ℤ) * coeff (a+c) b (l+m) := by
  have hlm : IsShape (a+c) b (l+m) := by
    refine ⟨fun i j hij => Nat.add_le_add (hl.1 hij) (hm.1 hij), ?_⟩
    simp only [Pi.add_apply,sum_add_distrib,hl.2,hm.2,Nat.add_mul]
  rw [grid_highest_coeff _ _ _ hm,grid_highest_coeff _ _ _ hl,grid_highest_coeff _ _ _ hlm]
  let p : Exponent 2 := fun i => l i
  let q : Exponent 2 := fun i => m i
  have he : (fun i => ((l+m) i : ℤ)) = p+q := by funext i; simp [p,q]
  rw [he]
  have hp : p 2 = 0 := by simp [p,hz]
  exact_mod_cast grid_product (a:=a) (b:=b) (c:=c) hp q

end
end FixedRank.TagProduct
