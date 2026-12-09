import Allocation.Assignment
import Allocation.Recover
import Capture.SmallCode

/-! A bounded record keeps the erased tags, the reserved tags and
four scalar statistics. For relocated tags we bound each coordinate
separately, so the sum of the shifted charges need not fit the code. -/
namespace FixedRank.Capture
open Allocation Placement Errors Layers
noncomputable section

abbrev Rec (R : ℕ) :=
  Code R × Code R × Fin (R+1) × Fin (R+1) × Fin (R+1) × Fin (R+1)

variable {R T d a b g C : ℕ} {p q : CoreSet T d} {l : Shape (d+2)}

private theorem card_product (X : Type) [Fintype X] (h : Fintype.card X ≤ (R+2)^6) :
    Fintype.card (X × X × Fin (R+1) × Fin (R+1) × Fin (R+1) × Fin (R+1)) ≤ (R+2)^16 := by
  simp only [Fintype.card_prod, Fintype.card_fin]
  have hf : R+1 ≤ (R+2)^1 := by rw [pow_one]; omega
  calc
    _ ≤ (R+2)^6 * ((R+2)^6 * ((R+2)^1 * ((R+2)^1 * ((R+2)^1 * (R+2)^1)))) :=
      Nat.mul_le_mul h (Nat.mul_le_mul h (Nat.mul_le_mul hf
        (Nat.mul_le_mul hf (Nat.mul_le_mul hf hf))))
    _ = _ := by rw [← Nat.pow_add, ← Nat.pow_add, ← Nat.pow_add, ← Nat.pow_add, ← Nat.pow_add]

theorem card_rec_le (R : ℕ) : Fintype.card (Rec R) ≤ (R+2)^16 :=
  card_product (Code R) (card_code_le R)

private theorem source_tag {u : Multiset (Shape (d+1))} (hu : u ≤ p.val)
    {e : ℕ × ℕ} (he : e ∈ tags u) : e.1 ≤ T ∧ e.2 ≤ T := by
  obtain ⟨w, hw, rfl⟩ := Multiset.mem_map.mp he
  have hm := (p.property.2 w (Multiset.mem_of_le hu hw)).2
  rw [mass_tail] at hm
  change w 0 ≤ T ∧ mass (tail w) ≤ T
  omega

theorem removed_small (A : Assignment a b g C p l) (hT : T ≤ R) :
    small R (tags A.u) := by
  refine ⟨fun e he => ?_, Or.inl ?_⟩
  · obtain ⟨hx, hy⟩ := source_tag (p := p) A.removed.removed_le he
    exact ⟨hx.trans hT, hy.trans hT⟩
  · rw [tags, Multiset.card_map, A.removed.erased_card]
    exact A.small

private theorem extra_entry (p : CoreSet T d) (l : Shape (d+2))
    (hR : T + width d ≤ R) (hV : mass (tail (tail l)) ≤ R)
    {i : ℕ} (hi : i ∈ extras p l (best p l)) : i ≤ R := by
  have hm := best_mem p l
  rw [menu, Finset.mem_product, mem_shortLists] at hm
  have hshort : (best p l).2.sum ≤ R := by
    have := hm.2.1
    unfold width at hR
    omega
  unfold extras at hi
  split at hi
  · rcases List.mem_cons.mp hi with he | he
    · omega
    · exact (List.le_sum_of_mem he).trans hshort
  · exact (List.le_sum_of_mem hi).trans hshort

theorem relocated_entry (A : Assignment a b g C p l)
    (hR : T + width d ≤ R) (hV : mass (tail (tail l)) ≤ R)
    {e : ℕ × ℕ} (he : e ∈ relocated p l A.t A.u) : e.1 ≤ R ∧ e.2 ≤ R := by
  let L := extras p l (best p l)
  have hlen : (extrasList L (tags A.u)).length < width d := by
    simpa [extrasList, L] using low_enough p l (A.removed.erased_card.trans_le A.small)
  unfold relocated move at he
  rcases Multiset.mem_add.mp (Multiset.mem_filter.mp he).1 with hlo | hhi
  · have hm : e ∈ lowTags (extrasList L (tags A.u)) := hlo
    obtain ⟨_, hh, hd⟩ := low_mem hm
    refine ⟨by omega, ?_⟩
    rw [extrasList, List.mem_append] at hd
    rcases hd with hx | hx
    · exact extra_entry p l hR hV hx
    · obtain ⟨z, hz, heq⟩ := Multiset.mem_map.mp (Multiset.mem_toList.mp hx)
      have hb := (source_tag (p := p) A.removed.removed_le hz).2
      exact heq.symm.trans_le (hb.trans ((Nat.le_add_right _ _).trans hR))
  · obtain ⟨z, hz, rfl⟩ := Multiset.mem_map.mp hhi
    obtain ⟨hx, hy⟩ := source_tag (p := p) A.removed.le hz
    change z.1 + width d ≤ R ∧ z.2 ≤ R
    omega

theorem reserved_small (A : Assignment a b g C p l)
    (hR : T + width d ≤ R) (hV : mass (tail (tail l)) ≤ R) : small R A.w := by
  constructor
  · intro e he
    apply relocated_entry A hR hV
    rw [A.split]
    exact Multiset.mem_add.mpr (Or.inr he)
  · rcases A.record with hc | ⟨e, he, _⟩
    · exact Or.inl hc
    · exact Or.inr ⟨e, A.j, (Nat.le_add_left _ _).trans (A.mass_eq.trans_le hV), he⟩

theorem record_limits (A : Assignment a b g C p l) (hR : T + width d ≤ R) :
    A.m ≤ R ∧ (scalars A.t).card ≤ R ∧ (scalars A.t).sum ≤ R ∧
      singles (2-A.m) (scalars A.t) ≤ R := by
  have hT : T ≤ R := (Nat.le_add_right _ _).trans hR
  have hm : A.m ≤ R := by
    have := A.small
    unfold width at hR
    omega
  have hp := p.property.1
  have hc : (scalars A.t).card ≤ R := by
    have hsize := core_size (s := p.val) (fun w hw => (p.property.2 w hw).1)
    have hremoved := A.removed.card_add
    have hcard := decompose_card A.t
    omega
  have hn : (scalars A.t).sum ≤ R := by
    have hremoved := A.removed.mass_add
    have hmass := decompose_mass A.t
    omega
  refine ⟨hm, hc, hn, ?_⟩
  unfold singles
  exact (Multiset.count_le_card _ _).trans ((Multiset.card_map _ _).trans_le hc)

def record (A : Assignment a b g C p l)
    (hR : T + width d ≤ R) (hV : mass (tail (tail l)) ≤ R) : Rec R :=
  let h := record_limits A hR
  (encode (tags A.u) (removed_small A ((Nat.le_add_right _ _).trans hR)),
   encode A.w (reserved_small A hR hV),
   ⟨A.m, Nat.lt_succ_of_le h.1⟩,
   ⟨(scalars A.t).card, Nat.lt_succ_of_le h.2.1⟩,
   ⟨(scalars A.t).sum, Nat.lt_succ_of_le h.2.2.1⟩,
   ⟨singles (2-A.m) (scalars A.t), Nat.lt_succ_of_le h.2.2.2⟩)

theorem record_eq {A : Assignment a b g C p l} {A' : Assignment a b g C q l}
    {hR : T + width d ≤ R} {hV : mass (tail (tail l)) ≤ R}
    (he : record A hR hV = record A' hR hV) :
    tags A.u = tags A'.u ∧ A.w = A'.w ∧ A.m = A'.m ∧
      (scalars A.t).card = (scalars A'.t).card ∧ (scalars A.t).sum = (scalars A'.t).sum ∧
      singles (2-A.m) (scalars A.t) = singles (2-A'.m) (scalars A'.t) := by
  simp only [record, Prod.mk.injEq] at he
  obtain ⟨hu, hw, hm, hc, hn, hs⟩ := he
  exact ⟨encode_inj _ _ hu, encode_inj _ _ hw, congrArg Fin.val hm,
    congrArg Fin.val hc, congrArg Fin.val hn, congrArg Fin.val hs⟩

end
end FixedRank.Capture
