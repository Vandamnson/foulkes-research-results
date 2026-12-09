import Extraction.Integral

/-! Homogeneity makes the first angle redundant for fixed outer count.
At equal total degree, the omitted frequency is determined by the others. -/
namespace FixedRank.Extraction
open Finset Concentration
noncomputable section

private theorem tail_iff {r : ℕ} {m k : Fin (r+1) → ℤ}
    (hs : (∑ i, m i) = ∑ i, k i) :
    (fun i : Fin r => m i.succ) = (fun i : Fin r => k i.succ) ↔ m = k := by
  refine ⟨fun he => ?_, fun h => by rw [h]⟩
  have htail : (∑ i : Fin r, m i.succ) = ∑ i : Fin r, k i.succ :=
    sum_congr rfl (fun i _ => congrFun he i)
  rw [Fin.sum_univ_succ m, Fin.sum_univ_succ k, htail] at hs
  exact funext (Fin.cases (by omega) (fun i => congrFun he i))

theorem anchored_average {r : ℕ} {ι : Type*} (S : Finset ι) (A : ι → ℂ)
    (m : ι → Fin (r+1) → ℤ) (k : Fin (r+1) → ℤ)
    (hs : ∀ j ∈ S, (∑ i, m j i) = ∑ i, k i) :
    average r (fun θ => ∑ j ∈ S, A j * mode (m j) k (Fin.cons 0 θ)) =
      average (r+1) (fun θ => ∑ j ∈ S, A j * mode (m j) k θ) := by
  simp only [mode_cons, Complex.ofReal_zero, mul_zero, Complex.exp_zero, one_mul]
  rw [average_extract, average_extract]
  apply sum_congr _ (fun _ _ => rfl)
  ext j
  simp only [mem_filter]
  exact and_congr_right fun hj => tail_iff (hs j hj)

theorem fullSum_total {d a g : ℕ} (s : Sym (Letters d g) a) :
    (∑ i, fullSum s i) = a*g := by
  have h : ∀ v ∈ s.val.map expandLetter, FixedRank.mass v = g := by
    intro v hv
    obtain ⟨u, _, rfl⟩ := Multiset.mem_map.mp hv
    exact expandLetter_mass u
  exact (total_mass h).trans (congrArg (· * g) ((Multiset.card_map _ _).trans s.property))

theorem index_total {d a g : ℕ} {l : Shape (d+1)} (hl : IsShape a g l)
    (σ : Equiv.Perm (Fin (d+2))) (s : Sym (Letters d g) a) :
    (∑ i, modeIndex σ s i) = ∑ i, targetIndex l i := by
  have hp := Equiv.sum_comp σ (fun i : Fin (d+2) => (i.val : ℤ))
  simp only [modeIndex, targetIndex, sum_sub_distrib, sum_add_distrib, hp, add_sub_cancel_right]
  exact_mod_cast (fullSum_total s).trans hl.2.symm

theorem average_anchored {d a g : ℕ} {l : Shape (d+1)} (hl : IsShape a g l)
    (x : Fin (d+2) → ℝ) (hx : ∀ i, 0 < x i) :
    average (d+1) (fun θ => expandedIntegrand a g l x (Fin.cons 0 θ)) =
      (mon x l : ℂ) * (coeff a g l : ℂ) := by
  apply Eq.trans _ (average_expanded hl x hx)
  exact anchored_average _ _ _ _ (fun j _ => index_total hl j.1 j.2)

end
end FixedRank.Extraction
