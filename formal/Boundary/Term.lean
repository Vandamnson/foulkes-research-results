import Boundary.Correction
import Boundary.Equations
import Layers.ChargeSum

/-! The extra term in the source is precisely one coefficient
of the symmetric square plethysm. -/
namespace FixedRank.Boundary
open Layers Finset
noncomputable section
variable {a b d : ℕ} {l : Shape (d+2)}

abbrev EdgeFiber (a b : ℕ) (l : Shape (d+2)) (ρ : Equiv.Perm (Fin (d+1))) :=
  {s : Core b (mass (tail l)) (d+2) // Hit a l s.val (edgePerm ρ)}

def edgeFiberEquiv (hb : 2 ≤ b) (hl : Antitone l)
    (ht : mass (tail l) + l 2 = 2*a+3) (hu : 2 ≤ l 2) (ρ : Equiv.Perm (Fin (d+1))) :
    EdgeFiber a b l ρ ≃ Full (edgeDegree a l) 2 (edgeShape l) ρ where
  toFun s := ⟨s.val.val.map cut, by
    obtain ⟨hz,hc,hm,hw⟩ := (hit_edge_iff
      (fun v hv => (s.val.property.2 v hv).1) hl ht hu).mp s.property
    refine ⟨by rw [Multiset.card_map,hc],mass_cut_mem hz hm,?_⟩
    rw [cut_sum]
    exact hw⟩
  invFun y := by
    have hm := mass_put_mem y.property.2.1
    have hs (v) (hv : v ∈ y.val.map put) : 2 ≤ mass v ∧ mass v ≤ b := by
      rw [hm v hv]
      exact ⟨le_rfl,hb⟩
    have hT : mass (y.val.map put).sum ≤ mass (tail l) := by
      rw [total_mass hm,Multiset.card_map,y.property.1]
      have := edgeDegree_add ht
      omega
    refine ⟨⟨y.val.map put,hT,hs⟩,?_⟩
    apply (hit_edge_iff (s:=y.val.map put) (fun v hv => (hs v hv).1) hl ht hu).mpr
    refine ⟨by rw [put_sum,put_one],by rw [Multiset.card_map,y.property.1],hm,?_⟩
    rw [put_sum,cut_put]
    exact y.property.2.2
  left_inv s := by
    have hz := ((hit_edge_iff (fun v hv => (s.val.property.2 v hv).1) hl ht hu).mp s.property).1
    exact Subtype.ext (Subtype.ext (map_put_cut hz))
  right_inv y := Subtype.ext (map_cut_put y.val)

theorem edge_total (hb : 2 ≤ b) (hl : Antitone l)
    (ht : mass (tail l) + l 2 = 2*a+3) (hu : 2 ≤ l 2) :
    (∑ s : Core b (mass (tail l)) (d+2), edgeSum a l s.val) =
      coeff (edgeDegree a l) 2 (edgeShape l) := by
  rw [coeff_eq_alternant (edge_isShape hl ht)]
  unfold alternant edgeSum
  rw [sum_comm]
  refine sum_congr rfl fun ρ _ => ?_
  rw [signed_count,Nat.card_congr (edgeFiberEquiv hb hl ht hu ρ)]

end
end FixedRank.Boundary
