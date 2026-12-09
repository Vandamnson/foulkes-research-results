import FixedRank.Expansion
import Mathlib.GroupTheory.Perm.Fin
import Mathlib.Data.Fintype.BigOperators

namespace FixedRank
open Multiset
variable {d : ℕ}

private def addZero (v : Shape d) : Shape (d+1) := Fin.cons 0 v

private theorem tail_addZero (v : Shape d) : tail (addZero v) = v := by
  funext i
  simp [tail,addZero]

private theorem addZero_tail {v : Shape (d+1)} (hv : v 0 = 0) : addZero (tail v) = v := by
  funext i
  cases i using Fin.cases with
  | zero => exact hv.symm
  | succ i => simp [addZero,tail]

private theorem addZero_sum (s : Multiset (Shape d)) : (s.map addZero).sum = addZero s.sum := by
  induction s using Multiset.induction_on with
  | empty =>
    funext i
    cases i using Fin.cases <;> simp [addZero]
  | cons v s ih =>
    rw [map_cons,sum_cons,sum_cons,ih]
    funext i
    cases i using Fin.cases <;> simp [addZero]

private theorem slot_zero {s : Multiset (Shape (d+1))} (h : s.sum 0 = 0)
    {v : Shape (d+1)} (hv : v ∈ s) : v 0 = 0 := by
  obtain ⟨t,rfl⟩ := exists_cons_of_mem hv
  rw [sum_cons,Pi.add_apply] at h
  omega

theorem weightCount_cons_zero (a b : ℕ) (p : Exponent d) :
    weightCount a b (Fin.cons (0:ℤ) p : Exponent (d+1)) = weightCount a b p := by
  unfold weightCount
  apply Nat.card_congr
  refine {
    toFun := fun x => ⟨x.val.map tail,?_⟩
    invFun := fun y => ⟨y.val.map addZero,?_⟩
    left_inv := ?_
    right_inv := ?_ }
  · refine ⟨(card_map _ _).trans x.property.1,?_,?_⟩
    · intro v hv
      obtain ⟨w,hw,rfl⟩ := mem_map.mp hv
      have hm := x.property.2.1 w hw
      have hz : x.val.sum 0 = 0 := by simpa using x.property.2.2 0
      rwa [mass_tail,slot_zero hz hw,zero_add] at hm
    · intro i
      rw [tail_sum]
      simpa [tail] using x.property.2.2 i.succ
  · refine ⟨(card_map _ _).trans y.property.1,?_,?_⟩
    · intro v hv
      obtain ⟨w,hw,rfl⟩ := mem_map.mp hv
      rw [mass_tail,tail_addZero,y.property.2.1 w hw]
      simp [addZero]
    · intro i
      rw [addZero_sum]
      cases i using Fin.cases with
      | zero => simp [addZero]
      | succ i => simpa [addZero] using y.property.2.2 i
  · intro x
    apply Subtype.ext
    change (x.val.map tail).map addZero = x.val
    have hz : x.val.sum 0 = 0 := by simpa using x.property.2.2 0
    rw [map_map]
    exact (map_congr rfl fun _ hw => addZero_tail (slot_zero hz hw)).trans (map_id' _)
  · intro y
    apply Subtype.ext
    change (y.val.map addZero).map tail = y.val
    rw [map_map]
    exact (map_congr rfl fun v _ => tail_addZero v).trans (map_id' _)

end FixedRank

namespace FixedRank
open Equiv.Perm Finset
variable {d a b : ℕ}

/-- Delete a trailing zero part. Rotating the last coordinate to the
front puts it in position for the decomposition of a permutation.
Only one value of its image survives the nonnegative weight constraint. -/
theorem drop_last_cleared (a b : ℕ) (p : Exponent (d+1))
    (hp : p (Fin.last (d+1)) = -((d+1 : ℕ) : ℤ)) :
    cleared a b p = cleared a b (d:=d) (fun i => p i.castSucc) := by
  let j := Fin.last (d+1)
  let ρ := decomposeFin'Symm j 1
  have hr := cleared_alternating a b p ρ
  have hx : cleared a b (p ∘ ρ) =
      cleared a b (d:=d) (fun i => p i.castSucc) * (sign ρ : ℤ) := by
    unfold cleared
    rw [← Equiv.sum_comp (decomposeFin' (n:=d)).symm, Fintype.sum_prod_type,
      Finset.sum_eq_single j]
    · rw [Finset.sum_mul]
      apply Finset.sum_congr rfl
      intro σ _
      have hw : (fun i => (p ∘ ρ) i +
          (((decomposeFin' (n:=d)).symm (j,σ) i).val : ℤ)) =
          (Fin.cons (0:ℤ) (fun i => p i.castSucc + ((σ i).val : ℤ)) : Exponent (d+1)) := by
        funext i
        cases i using Fin.cases with
        | zero => simp [ρ,j,hp]
        | succ i => simp [ρ,j]
      rw [hw,weightCount_cons_zero,decomposeFin'_symm,sign_decomposeFin'Symm,
        Units.val_mul]
      have hρ : (sign ρ : ℤ) = ((-1 : ℤˣ)^j.val : ℤˣ).val := by
        simp only [ρ,sign_decomposeFin'Symm,map_one,mul_one]
      rw [hρ,mul_assoc]
      exact mul_comm _ _
    · intro k _ hkj
      apply Finset.sum_eq_zero
      intro σ _
      apply mul_eq_zero_of_right
      apply Nat.cast_eq_zero.mpr
      by_contra hn
      obtain ⟨s,_,_,hs⟩ := (weight_positive_iff _ _ _).mp (Nat.pos_of_ne_zero hn)
      have h := hs 0
      have hk : k.val < d+1 := by
        have hn' : k.val ≠ j.val := fun he => hkj (Fin.ext he)
        rw [show j.val = d+1 by rfl] at hn'
        omega
      simp only [ρ,j,Function.comp_apply,decomposeFin'_symm,decomposeFin'Symm_zero,hp] at h
      omega
    · simp
  exact mul_right_cancel₀ (Units.ne_zero (sign ρ)) (hr.symm.trans hx)

theorem drop_last_coeff {l : Shape (d+1)} (hl : IsShape a b l)
    (hz : l (Fin.last (d+1)) = 0) :
    coeff a b l = coeff a b (d:=d) (fun i => l i.castSucc) := by
  have ht : IsShape a b (d:=d) (fun i => l i.castSucc) := by
    refine ⟨fun i j h => hl.1 (Fin.castSucc_le_castSucc_iff.mpr h),?_⟩
    have hs := hl.2
    rw [Fin.sum_univ_castSucc, hz, Nat.add_zero] at hs
    exact hs
  rw [coeff_eq_alternant hl, coeff_eq_alternant ht, ← cleared_dominant, ← cleared_dominant]
  exact drop_last_cleared a b (shifted l) (by simp [shifted,hz])

end FixedRank

namespace FixedRank

/-- A theorem on partitions with exactly d+1 positive parts. -/
def ExactLength (d : ℕ) : Prop :=
  ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b → ∀ l : Shape d,
    IsShape a b l → 0 < l (Fin.last d) → Compare a b l

theorem lengths_suffice (h : ∀ d, ExactLength d) : FixedRankFoulkes := by
  have hall : ∀ d : ℕ, Asymptotic (d+1) := by
    intro d
    induction d with
    | zero => exact rank_one
    | succ d ih =>
      obtain ⟨L,hL⟩ := ih
      obtain ⟨M,hM⟩ := h (d+1)
      refine ⟨max L M,?_⟩
      intro a b ha hab l hl
      change Shape (d+1) at l
      change IsShape a b (d:=d+1) l at hl
      change Compare (d:=d+1) a b l
      by_cases hz : l (Fin.last (d+1)) = 0
      · have hs : IsShape b a l := ⟨hl.1, hl.2.trans (Nat.mul_comm a b)⟩
        unfold Compare
        rw [drop_last_coeff hl hz,drop_last_coeff hs hz]
        exact hL a b ((le_max_left _ _).trans ha) hab (fun i => l i.castSucc)
          ⟨fun i j hij => hl.1 (Fin.castSucc_le_castSucc_iff.mpr hij),by
            have he := hl.2
            rw [Fin.sum_univ_castSucc,hz,Nat.add_zero] at he
            exact he⟩
      · exact hM a b ((le_max_right _ _).trans ha) hab l hl (Nat.pos_of_ne_zero hz)
  intro rank hr
  cases rank with
  | zero => omega
  | succ d => exact hall d

end FixedRank
