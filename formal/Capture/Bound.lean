import Capture.Inject
import Capture.Payment
import Capture.Targets

/-! Compare grouped source weights with the actual leading sum. A fixed
target and record can only be charged once per scalar partition. -/
namespace FixedRank.Capture
open Allocation Placement Errors Layers Boundary Finset
noncomputable section
variable {T d a b n g C R : ℕ} {l : Shape (d+2)}

def dest {p : CoreSet T d} (A : Assignment a b g C p l) : Target := (A.v,A.j)

theorem assigned_sum {S : Finset (CoreSet T d)} (hrep : ∀ p ∈ S, p ∈ reps T d)
    (A : ∀ x : ↥S, Assignment a b g C x.val l)
    (hR : T + width d ≤ R) (hV : mass (tail (tail l)) ≤ R)
    (hab : a < b) (hl : Antitone l) :
    (((a+2)^C : ℕ) : ℤ) * (∑ x : ↥S, peak x.val l) ≤
      (Fintype.card (Rec R) : ℤ) * ((mass (tail (tail l))+1 : ℕ) : ℤ)^2 *
        gainSum (l 1 + mass (tail (tail l))) a b (l 1) (tail (tail l)) := by
  classical
  let f := fun x : ↥S => dest (A x)
  let c := fun x : ↥S => record (A x) hR hV
  let t := tail (tail l)
  have ht : Antitone t := fun _ _ h =>
    hl (Fin.succ_le_succ_iff.mpr (Fin.succ_le_succ_iff.mpr h))
  refine payment univ f c (fun x => peak x.val l) (pay a (l 1) t) _ _ _ (sq_nonneg _) ?_ ?_
  · apply targets_le _ _ _ _ _ hab ht
    intro y hy
    obtain ⟨x,_,rfl⟩ := mem_image.mp hy
    refine ⟨(A x).pos,(A x).large,(A x).mass_eq,?_⟩
    change charge (A x).v + a ≤ l 1
    have := (A x).balance
    omega
  intro y _ z
  let Q := univ.filter fun x : ↥S => f x = y ∧ c x = z
  by_cases h : Q.Nonempty
  · obtain ⟨x,hx⟩ := h
    have hx' := (mem_filter.mp hx).2
    have hcard := bucket_card hrep A x Q (hR:=hR) (hV:=hV) (by
      intro u hu
      have hu' := (mem_filter.mp hu).2
      exact ⟨congrArg Prod.fst (hu'.1.trans hx'.1.symm),hu'.2.trans hx'.2.symm⟩)
    refine bucket_bound Q _ _ _ _ _ (Nat.cast_nonneg _) (sq_nonneg _)
      (value_nonneg _ ht) ?_ ?_
    · intro u hu
      have he : f u = y := (mem_filter.mp hu).2.1
      rw [← he]
      exact (A u).loss
    · have hn : (A x).N = l 1 - a - charge y.1 := by
        rw [← hx'.1]
        change (A x).N = l 1 - a - charge (A x).v
        have := (A x).balance
        omega
      have hb := (Nat.mul_le_mul_left ((a+2)^C) hcard).trans (A x).saving
      rw [hn] at hb
      exact_mod_cast hb
  · have he := not_nonempty_iff_eq_empty.mp h
    change _ * (∑ x ∈ Q, peak x.val l) ≤ _
    rw [he,sum_empty,mul_zero]
    exact mul_nonneg (sq_nonneg _) (pay_nonneg ht y)

theorem bound (ha : a ≤ n) (hg : a ≤ g) (hab : a < b) (hl : Antitone l) (h₂ : 2 ≤ l 2)
    (hsep : 5*mass (tail (tail l)) + overhead d (mass (tail (tail l))) +
      buffer a (l 1) C ≤ a) :
    (((a+2)^C : ℕ) : ℤ) * peakSum n g l ≤
      (((2*mass (tail l)+width d+2)^16 : ℕ) : ℤ) * ((mass (tail (tail l))+1 : ℕ) : ℤ)^2 *
        gainSum (mass (tail l)) a b (l 1) (tail (tail l)) := by
  classical
  let T := 2*mass (tail l)
  let S := (relevant T n g l).filter fun p => peak p l ≠ 0
  have hrep : ∀ p ∈ S, p ∈ reps T d :=
    fun _ h => (mem_filter.mp (mem_filter.mp h).1).1
  let A : ∀ x : ↥S, Assignment a b g C x.val l := fun x =>
    Classical.choice (assign (mem_filter.mp x.property).1 (mem_filter.mp x.property).2
      ha hg hab hl h₂ hsep)
  have he : peakSum n g l = ∑ x : ↥S, peak x.val l := by
    change peakSum n g l = ∑ x ∈ S.attach, peak x.val l
    rw [sum_attach S (fun p => peak p l)]
    unfold S peakSum
    rw [sum_filter]
    refine sum_congr rfl fun p _ => ?_
    split <;> simp_all only [ne_eq,not_not]
  have hm : mass (tail l) = l 1 + mass (tail (tail l)) := mass_tail (tail l)
  have hV : mass (tail (tail l)) ≤ T + width d := by unfold T; omega
  have hs := assigned_sum hrep A le_rfl hV hab hl
  rw [← hm] at hs
  rw [he]
  have ht : Antitone (tail (tail l)) := fun _ _ h =>
    hl (Fin.succ_le_succ_iff.mpr (Fin.succ_le_succ_iff.mpr h))
  refine hs.trans (mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_right ?_ (sq_nonneg _)) (gain_nonneg _ _ _ _ ht))
  exact_mod_cast card_rec_le (T + width d)

end
end FixedRank.Capture
