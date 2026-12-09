import Capture.Realize
import Capture.Gain

/-! A target prescribes the positive left tags and one right degree.
The remaining scalar charge runs over all partitions without ones.
Distinct targets and scalar partitions produce disjoint profiles. -/
namespace FixedRank.Capture
open Allocation Layers Finset
noncomputable section

variable {d : ℕ}

abbrev Target := Multiset (ℕ × ℕ) × ℕ

def valid (a r : ℕ) (t : Shape d) (y : Target) : Prop :=
  (∀ e ∈ y.1, 1 ≤ e.1 ∧ 1 ≤ e.2) ∧ 2 ≤ y.2 ∧
    degree y.1 + y.2 = mass t ∧ charge y.1 + a ≤ r

def pay (a r : ℕ) (t : Shape d) (y : Target) : ℤ :=
  (noOnesCount (r-a-charge y.1) : ℤ) * value ((1,y.2) ::ₘ tagRects y.1) t

theorem pay_nonneg {a r : ℕ} {t : Shape d} (ht : Antitone t) (y : Target) :
    0 ≤ pay a r t y :=
  mul_nonneg (Nat.cast_nonneg _) (value_nonneg _ ht)

def targetFamily (a r : ℕ) (y : Target) : Finset (Multiset PairTag) :=
  (noOnes (r-a-charge y.1)).image (fun z => targetTags y.1 y.2 z.parts)

theorem target_sum {a b r : ℕ} {t : Shape d} {y : Target}
    (hab : a < b) (hy : valid a r t y) :
    (∑ q ∈ targetFamily a r y, contributionAt (r+mass t) a b r t q) = pay a r t y := by
  have hv : ∀ e ∈ y.1, 1 ≤ e.2 := fun e he => (hy.1 e he).2
  have hi : Function.Injective (fun z : Nat.Partition (r-a-charge y.1) =>
      targetTags y.1 y.2 z.parts) := by
    intro z z' he
    exact Nat.Partition.ext (targetTags_inj hv hv he).2.2
  have hn : r-a-charge y.1 + charge y.1 + a = r := by
    have := hy.2.2.2
    omega
  have hT : r + (degree y.1 + y.2) = r + mass t := congrArg (r + ·) hy.2.2.1
  rw [targetFamily,sum_image hi.injOn]
  calc
    _ = ∑ _z ∈ noOnes (r-a-charge y.1), value ((1,y.2) ::ₘ tagRects y.1) t := by
      refine sum_congr rfl fun z hz => ?_
      obtain ⟨p,he,ha⟩ := realize_target d hy.1 hy.2.1 hT hn hab ⟨z,hz⟩
      have hval := active_pair_value p t ha
      rw [he] at hval
      exact hval.trans (value_targetTags y.1 y.2 z.parts t hv)
    _ = pay a r t y := by rw [sum_const,nsmul_eq_mul,pay,noOnesCount]

theorem targets_le (S : Finset Target) (a b r : ℕ) (t : Shape d)
    (hab : a < b) (ht : Antitone t) (hv : ∀ y ∈ S, valid a r t y) :
    (∑ y ∈ S, pay a r t y) ≤ Boundary.gainSum (r+mass t) a b r t := by
  have hd : Set.PairwiseDisjoint (↑S) (targetFamily a r) := by
    intro y hy z hz hne
    refine disjoint_left.mpr fun q hq hq' => ?_
    obtain ⟨u,_,hu⟩ := mem_image.mp hq
    obtain ⟨v,_,hv'⟩ := mem_image.mp hq'
    have hx : ∀ e ∈ y.1, 1 ≤ e.2 := fun e he => ((hv y hy).1 e he).2
    have hx' : ∀ e ∈ z.1, 1 ≤ e.2 := fun e he => ((hv z hz).1 e he).2
    obtain ⟨h₁,h₂,_⟩ := targetTags_inj hx hx' (hu.trans hv'.symm)
    exact hne (Prod.ext h₁ h₂)
  refine le_of_eq_of_le ?_ (gain_leading (S.biUnion (targetFamily a r)) (r+mass t) a b r t ht)
  rw [sum_biUnion hd]
  exact sum_congr rfl fun y hy => (target_sum hab (hv y hy)).symm

end
end FixedRank.Capture
