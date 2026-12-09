import Separator.Isolate
import Separator.Balance
import Packets.Transfer

/-! Use the isolating tensor on a rectangle of reserved columns.
The remaining columns are distributed cyclically, so their bracket
product is nonzero at the chosen point. Only the identity contributes
to the orbit sum. -/
namespace FixedRank.Radial.Words
open Finset Packets
noncomputable section
variable {k d a b : ℕ}

theorem shape_as_columns (D : Fin (d+1) → ℕ) :
    (∑ c : Σ h : Fin (d+1), Fin (D h), colShape d (c.1.val+1)) = ofColumns D := by
  funext i
  rw [Finset.sum_apply,Fintype.sum_sigma,ofColumns,← filter_le_eq_Ici, sum_filter]
  apply sum_congr rfl
  intro j _
  change (∑ _y : Fin (D j), if i.val < j.val+1 then (1:ℕ) else 0) = _
  rw [sum_const,card_univ,Fintype.card_fin,smul_eq_mul]
  by_cases hij : i ≤ j
  · have hh : i.val < j.val+1 := Nat.lt_succ_of_le hij
    rw [ite_eq_left hh, ite_eq_left hij, mul_one]
  · have hh : ¬ i.val < j.val+1 := fun h => hij (Nat.le_of_lt_succ h)
    rw [ite_eq_right hh, ite_eq_right hij, mul_zero]

theorem fill_columns {x : Fin k → Ix d → ℂ} (hx : GoodPoint x) (hk : d+1 ≤ k)
    (D : Fin (d+1) → ℕ) (ht : (∑ i, (i.val+1)*D i) = k*a) :
    ∃ F, Realized (ofColumns D) (fun _ => a) F ∧ F x ≠ 0 := by
  obtain ⟨s,hs,he⟩ := Separator.balance D hk ht
  let C := Σ h : Fin (d+1), Fin (D h)
  let G (c : C) := bracket (d:=d) (show c.1.val+1 ≤ d+1 from c.1.isLt) (s c)
  have hG := realized_product univ (fun c : C => colShape d (c.1.val+1))
    (fun c => degreeAt (s c)) G (fun c _ => realized_bracket c.1.isLt (s c))
  rw [shape_as_columns D,he] at hG
  exact ⟨_,hG,prod_ne_zero_iff.mpr (fun c _ => hx _ _ _ (hs c))⟩

theorem remove_buffer (hk : 0 < k) (m : Fin (d+1)) (D : Fin (d+1) → ℕ)
    (ht : (∑ i, (i.val+1)*D i) = k*a) (hb : buffers k ≤ D m) :
    ∃ E : Fin (d+1) → ℕ, ∃ c : ℕ, (∑ i, (i.val+1)*E i) = k*c ∧
      used k (m.val+1) + c = a ∧ buffers k • colShape d (m.val+1) + ofColumns E = ofColumns D := by
  let U (i : Fin (d+1)) := if i = m then buffers k else 0
  let E (i : Fin (d+1)) := D i - U i
  have he (i) : U i + E i = D i := by
    apply Nat.add_sub_of_le
    by_cases hi : i = m
    · subst i; exact (show U m = buffers k by simp [U]).le.trans hb
    · simp [U,hi]
  have hm : (∑ i, (i.val+1)*U i) = k * used k (m.val+1) := by
    rw [sum_eq_single_of_mem m (mem_univ m)]
    · simp only [U,ite_true,buffers,used]
      ring
    · intro i _ hi
      simp [U,hi]
  have hu : k * used k (m.val+1) + (∑ i, (i.val+1)*E i) = k*a := by
    rw [← hm, ← sum_add_distrib, ← ht]
    exact sum_congr rfl fun i _ => by rw [← Nat.mul_add,he]
  have hle : used k (m.val+1) ≤ a := Nat.le_of_mul_le_mul_left
    ((Nat.le_add_right _ _).trans_eq hu) hk
  refine ⟨E,a-used k (m.val+1),?_,Nat.add_sub_of_le hle,?_⟩
  · rw [Nat.mul_sub,← hu,Nat.add_sub_cancel_left]
  funext i
  have hsum : ofColumns D i = ofColumns U i + ofColumns E i := by
    unfold ofColumns
    rw [← sum_add_distrib]
    exact sum_congr rfl fun j _ => (he j).symm
  rw [hsum,Pi.add_apply,Pi.smul_apply,smul_eq_mul]
  apply congrArg (· + ofColumns E i)
  unfold ofColumns U colShape
  rw [sum_ite_eq']
  simp only [mem_Ici]
  by_cases hi : i ≤ m
  · rw [ite_eq_left hi,ite_eq_left (show i.val < m.val+1 from Nat.lt_succ_of_le hi),mul_one]
  · rw [ite_eq_right hi,ite_eq_right (show ¬i.val < m.val+1 from fun h => hi (Nat.le_of_lt_succ h)),mul_zero]

theorem fixed_support (m : Fin (d+1)) (hm : 1 ≤ m.val) (hk : d+4 ≤ k)
    (D : Fin (d+1) → ℕ) (ht : (∑ i, (i.val+1)*D i) = k*a) (hb : buffers k ≤ D m) :
    0 < coeff k a (ofColumns D) := by
  obtain ⟨x,G,hx,hG,hne,hz⟩ := isolate (d:=d) (m:=m.val+1) (k:=k) (by omega)
    m.isLt (by omega)
  obtain ⟨E,c,he,hc,hw⟩ := remove_buffer (by omega) m D ht hb
  obtain ⟨F,hF,hFn⟩ := fill_columns hx (by omega) E he
  have h := hG.mul hF
  rw [hw,show (fun _ : Fin k => used k (m.val+1)) + (fun _ => c) = fun _ => a by
    funext i; exact hc] at h
  have hl : IsShape k a (ofColumns D) := ⟨ofColumns_anti D,(ofColumns_mass D).trans ht⟩
  apply h.positive hl x
  rw [sum_eq_single_of_mem 1 (mem_univ _)]
  · exact mul_ne_zero hne hFn
  · intro σ _ hσ
    rw [hz σ hσ,zero_mul]

theorem outer_support (d : ℕ) : ∃ K B : ℕ, ∀ (a b : ℕ) (l : Shape d) (m : Fin (d+1)),
    1 ≤ m.val → K ≤ b → IsShape b a l → b*B ≤ columns l m → 0 < coeff b a l := by
  let K := (d+4).factorial
  let B := (range ((d+2)*K)).sup buffers
  have hk : d+4 ≤ K := Nat.self_le_factorial _
  have hdiv (i : Fin (d+1)) : i.val+1 ∣ K := Nat.dvd_factorial (by omega) (by omega)
  refine ⟨K,B,?_⟩
  intro a b l m hm hb hl hgap
  refine transfer_columns m (by omega) hdiv hb hl hgap ?_
  intro k hlo hhi D ht hD
  exact fixed_support m hm (hk.trans hlo) D ht
    ((le_sup (f:=buffers) (mem_range.mpr hhi)).trans hD)

end
end FixedRank.Radial.Words
