import FixedRank.Narrow

/-! Restrict the four sequential obligations to shapes with second
part strictly larger than a. The general restriction lemma also lets
further proved ranges be removed without repeating the exhaustion. -/
namespace FixedRank
open Sample

def Sample.Wide {d : ℕ} (x : Sample d) : Prop := x.Admissible ∧ x.a < x.r

def Failing {d : ℕ} (P : Sample d → Prop) (x : Sample d) : Prop := P x ∧ ¬ x.Gain

theorem restrict_escape {d : ℕ} {P Q : Sample d → Prop}
    (h : ∃ N : ℕ, ∀ x : Sample d, N ≤ x.a → (P x ↔ Q x)) :
    (¬ Escape P Sample.a r s) ↔ ¬ Escape Q Sample.a r s := by
  obtain ⟨N,hN⟩ := h
  rw [← bounded_iff_no_escape, ← bounded_iff_no_escape]
  constructor
  · rintro ⟨M,hM⟩
    exact ⟨max N M, fun x hx hq => hM x (le_of_max_le_right hx)
      ((hN x (le_of_max_le_left hx)).mpr hq)⟩
  · rintro ⟨M,hM⟩
    exact ⟨max N M, fun x hx hp => hM x (le_of_max_le_right hx)
      ((hN x (le_of_max_le_left hx)).mp hp)⟩

theorem fixedRank_iff_no_wide_escape :
    FixedRankFoulkes ↔ ∀ d : ℕ, ¬ Escape (Failing (@Wide d)) Sample.a r s := by
  rw [fixedRank_iff_no_escape]
  apply forall_congr'
  intro d
  apply restrict_escape
  refine ⟨d+3, fun x h => ?_⟩
  exact ⟨fun hx => ⟨⟨hx.1,x.bad_width hx h⟩,hx.2⟩,fun hx => ⟨hx.1.1,hx.2⟩⟩

structure RestrictedEstimates {d : ℕ} (P : Sample d → Prop) : Prop where
  thin : ∀ x : ℕ → Sample d, (∀ n, P (x n) ∧ n ≤ (x n).a) →
    (∀ k n : ℕ, k * (d+1) ≤ n → k * (x n).belowTwo < (x n).a) →
    ∃ n, (x n).Gain
  bulk : ∀ k l : ℕ, 0 < k → 0 < l → ∀ x : ℕ → Sample d,
    (∀ n, P (x n) ∧ n ≤ (x n).a ∧ (x n).a ≤ k * (x n).s ∧
      (x n).a ^ 2 ≤ l * (x n).r) → ∃ n, (x n).Gain
  unequal : ∀ k : ℕ, 0 < k → ∀ x : ℕ → Sample d,
    (∀ n, P (x n) ∧ n ≤ (x n).a ∧ (x n).a ≤ k * (x n).s ∧
      n * (x n).r < (x n).a ^ 2 ∧ n * (x n).s < (x n).r) → ∃ n, (x n).Gain
  comparable : ∀ k l : ℕ, 0 < k → 0 < l → ∀ x : ℕ → Sample d,
    (∀ n, P (x n) ∧ n ≤ (x n).a ∧ (x n).a ≤ k * (x n).s ∧
      n * (x n).r < (x n).a ^ 2 ∧ (x n).r ≤ l * (x n).s) → ∃ n, (x n).Gain

theorem no_escape_of_restricted {d : ℕ} {P : Sample d → Prop}
    (hp : ∀ x, P x → x.Admissible) (H : RestrictedEstimates P) :
    ¬ Escape (Failing P) Sample.a r s := by
  intro he
  cases he with
  | thin x h =>
    obtain ⟨n,hn⟩ := H.thin x (fun n => ⟨(h n).1.1, (h n).2.1⟩)
      (thin_belowTwo x fun n => ⟨hp _ (h n).1.1, (h n).2.2⟩)
    exact (h n).1.2 hn
  | bulk k l hk hl x h =>
    obtain ⟨n,hn⟩ := H.bulk k l hk hl x (fun n => ⟨(h n).1.1, (h n).2⟩)
    exact (h n).1.2 hn
  | unequal k hk x h =>
    obtain ⟨n,hn⟩ := H.unequal k hk x (fun n => ⟨(h n).1.1, (h n).2⟩)
    exact (h n).1.2 hn
  | comparable k l hk hl x h =>
    obtain ⟨n,hn⟩ := H.comparable k l hk hl x (fun n => ⟨(h n).1.1, (h n).2⟩)
    exact (h n).1.2 hn

theorem fixedRank_of_wide_estimates (H : ∀ d, RestrictedEstimates (@Wide d)) :
    FixedRankFoulkes :=
  fixedRank_iff_no_wide_escape.mpr fun d => no_escape_of_restricted (fun _ h => h.1) (H d)

end FixedRank
