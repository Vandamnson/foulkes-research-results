import Support.Realize
import Mathlib.Data.Fin.Tuple.Basic
import Mathlib.Data.Fintype.EquivFin

/-! Four brackets of the same height with matched slot degrees.
Identifying two labels kills the first bracket while preserving the
crossed brackets and the two permuted original brackets. -/
namespace FixedRank.Radial.Words
open Finset

variable {k m n : ℕ}

def collapse (i j x : Fin k) : Fin k := if x = i then j else x

private theorem collapse_injective {i j : Fin k} {f : Fin m → Fin k}
    (hf : Function.Injective f) (h : (∀ z, f z ≠ i) ∨ (∀ z, f z ≠ j)) :
    Function.Injective (collapse i j ∘ f) := by
  intro x y he
  apply hf
  change (if f x = i then j else f x) = (if f y = i then j else f y) at he
  rcases h with h | h
  · simpa only [ite_eq_right (h x), ite_eq_right (h y)] using he
  · by_cases hx : f x = i
    · by_cases hy : f y = i
      · exact hx.trans hy.symm
      · rw [ite_eq_left hx, ite_eq_right hy] at he
        exact (h y he.symm).elim
    · by_cases hy : f y = i
      · rw [ite_eq_right hx, ite_eq_left hy] at he
        exact (h x he).elim
      · rwa [ite_eq_right hx, ite_eq_right hy] at he

private def labelPair (a b : Fin k) (v : Fin n → Fin k) : Fin (n+2) → Fin k :=
  Fin.cons a (Fin.cons b v : Fin (n+1) → Fin k)

private theorem labelPair_ne {a b c : Fin k} {v : Fin n → Fin k}
    (ha : a ≠ c) (hb : b ≠ c) (hv : ∀ z, v z ≠ c) :
    ∀ z, labelPair a b v z ≠ c := by
  intro z
  cases z using Fin.cases with
  | zero => simpa only [labelPair, Fin.cons_zero] using ha
  | succ z =>
    cases z using Fin.cases with
    | zero => simpa only [labelPair, Fin.cons_succ, Fin.cons_zero] using hb
    | succ z => simpa only [labelPair, Fin.cons_succ] using hv z

private theorem labelPair_inj {a b : Fin k} {v : Fin n → Fin k}
    (hv : Function.Injective v) (hab : a ≠ b)
    (ha : ∀ z, v z ≠ a) (hb : ∀ z, v z ≠ b) :
    Function.Injective (labelPair a b v) := by
  unfold labelPair
  apply Fin.cons_injective_of_injective
  · rintro ⟨z, hz⟩
    cases z using Fin.cases with
    | zero => rw [Fin.cons_zero] at hz; exact hab hz.symm
    | succ z => rw [Fin.cons_succ] at hz; exact ha z hz
  · apply Fin.cons_injective_of_injective _ hv
    rintro ⟨z, hz⟩
    exact hb z hz

theorem separator_labels (hm : 2 ≤ m) (hk : m + 3 ≤ k)
    (σ : Equiv.Perm (Fin k)) (hσ : σ ≠ 1) :
    ∃ (r s t u : Fin m → Fin k) (i j : Fin k),
      i ≠ j ∧ Function.Injective r ∧ Function.Injective s ∧
      Function.Injective t ∧ Function.Injective u ∧
      degreeAt r + degreeAt s = degreeAt t + degreeAt u ∧
      ¬ Function.Injective (collapse i j ∘ r) ∧
      Function.Injective (collapse i j ∘ t) ∧
      Function.Injective (collapse i j ∘ u) ∧
      Function.Injective (collapse i j ∘ σ ∘ r) ∧
      Function.Injective (collapse i j ∘ σ ∘ s) := by
  obtain ⟨n, rfl⟩ : ∃ n, m = n + 2 := ⟨m - 2, by omega⟩
  obtain ⟨z, hz⟩ : ∃ z, σ z ≠ z := by
    by_contra! h
    exact hσ (Equiv.ext h)
  let i := σ z
  let A := ((univ : Finset (Fin k)).erase z).erase i
  have hi : i ∈ (univ : Finset (Fin k)).erase z := mem_erase.mpr ⟨hz, mem_univ _⟩
  have hA : Fintype.card (Fin (n+3)) ≤ Fintype.card ↥A := by
    rw [Fintype.card_fin, Fintype.card_coe]
    unfold A
    rw [card_erase_of_mem hi, card_erase_of_mem (mem_univ z), card_univ, Fintype.card_fin]
    omega
  obtain ⟨f⟩ := Function.Embedding.nonempty_of_card_le hA
  let e : Fin (n+3) → Fin k := fun x => (f x).val
  have he : Function.Injective e := fun _ _ h => f.injective (Subtype.ext h)
  have hei (x) : e x ≠ i := (mem_erase.mp (f x).property).1
  have hez (x) : e x ≠ z := (mem_erase.mp (mem_erase.mp (f x).property).2).1
  let j := e 0
  let p := e (Fin.succ 0)
  let q := e (Fin.succ (Fin.succ 0))
  let v : Fin n → Fin k := fun x => e x.succ.succ.succ
  have hv : Function.Injective v := by
    intro x y h
    exact Fin.succ_injective _ (Fin.succ_injective _ (Fin.succ_injective _ (he h)))
  have hji : j ≠ i := hei _
  have hpi : p ≠ i := hei _
  have hqi : q ≠ i := hei _
  have hpj : p ≠ j := he.ne (Fin.succ_ne_zero (0 : Fin (n+2)))
  have hqj : q ≠ j := he.ne (Fin.succ_ne_zero (Fin.succ (0 : Fin (n+1))))
  have hqp : q ≠ p := he.ne ((Fin.succ_injective _).ne (Fin.succ_ne_zero (0 : Fin (n+1))))
  have hvi (x) : v x ≠ i := hei _
  have hvz (x) : v x ≠ z := hez _
  have hvj (x) : v x ≠ j := he.ne (Fin.succ_ne_zero x.succ.succ)
  have hvp (x) : v x ≠ p := he.ne ((Fin.succ_injective _).ne (Fin.succ_ne_zero x.succ))
  have hvq (x) : v x ≠ q := he.ne
    ((Fin.succ_injective _).ne ((Fin.succ_injective _).ne (Fin.succ_ne_zero x)))
  have hr := labelPair_inj hv hji.symm hvi hvj
  have hs := labelPair_inj hv hqp.symm hvp hvq
  have ht := labelPair_inj hv hpi.symm hvi hvp
  have hu := labelPair_inj hv hqj.symm hvj hvq
  refine ⟨labelPair i j v, labelPair p q v, labelPair i p v, labelPair j q v,
    i, j, hji.symm, hr, hs, ht, hu, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · funext y
    simp only [Pi.add_apply, degreeAt, Fin.sum_univ_succ, labelPair, Fin.cons_zero,
      Fin.cons_succ]
    omega
  · intro hin
    have h : (0 : Fin (n+2)) = Fin.succ 0 := by
      apply hin
      simp only [Function.comp_apply, labelPair, Fin.cons_zero, Fin.cons_succ, collapse,
        ite_true, ite_eq_right hji]
    exact Fin.succ_ne_zero _ h.symm
  · exact collapse_injective ht (.inr (labelPair_ne hji.symm hpj hvj))
  · exact collapse_injective hu (.inl (labelPair_ne hji hqi hvi))
  · apply collapse_injective (σ.injective.comp hr)
    exact .inl (fun x => σ.injective.ne (labelPair_ne hz (hez 0) hvz x))
  · apply collapse_injective (σ.injective.comp hs)
    exact .inl (fun x => σ.injective.ne
      (labelPair_ne (hez (Fin.succ 0)) (hez (Fin.succ (Fin.succ 0))) hvz x))

end FixedRank.Radial.Words
