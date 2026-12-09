import SitePad.Fibers
import SitePad.PurePad
import RankLayer.Slots

/-! It is enough to specify the unpadded sites. Only the counts
of nonzero letters enter the matching test. -/
namespace FixedRank.SitePad
open Finset Radial Radial.Words ColumnGrid RankLayer
noncomputable section
variable {d b : ℕ} {R α : Type} [Fintype R] [DecidableEq R] [Fintype α]

theorem weight_eq {l : Shape d} {s : α → R} (hs : ∀ r, load s r ≤ b)
    (hm : Fintype.card α = mass l) :
    wt (Fintype.card R) b (tail l) =
      fun i => ((l + pureRow (Fintype.card (Pads s b)) d) i : ℤ) := by
  have h := card_pads hs
  rw [hm,mass_tail] at h
  funext i
  cases i using Fin.cases with
  | zero =>
    simp only [wt,Fin.cons_zero,Pi.add_apply,pureRow_apply,ite_true,← Nat.cast_mul]
    omega
  | succ i =>
    simp only [wt,Fin.cons_succ,tail,Pi.add_apply,pureRow_apply,Fin.succ_ne_zero,ite_false,add_zero]

def paddedWord (s : α → R) (b : ℕ) (w : Word α d) : Word (α ⊕ Pads s b) d :=
  Sum.elim w (fun _ => 0)

theorem padded_counts (s : α → R) (b : ℕ) (w : Word α d) (r : R) :
    tail (counts (extend s b) (paddedWord s b w) r) = tail (counts s w r) :=
  counts_extend s b _ (fun _ => rfl) r


def paddedFun (s : α → R) (b : ℕ) (f : Space α d) : Space (α ⊕ Pads s b) d :=
  joinSites f (SitePad.spike (fun _ : Pads s b => (0 : Ix d)))

theorem own (s : α → R) (b : ℕ) (f : Space α d) (w : Word α d) :
    paddedFun s b f (paddedWord s b w) = f w := by
  change f w * SitePad.spike (fun _ : Pads s b => (0 : Ix d)) (fun _ => 0) = f w
  simp [SitePad.spike]

theorem supported {s : α → R} {f : Space α d} {x : Word (α ⊕ Pads s b) d}
    (h : paddedFun s b f x ≠ 0) :
    (∀ z, x (.inr z) = 0) ∧ paddedFun s b f x = f (x ∘ Sum.inl) := by
  have hz : x ∘ Sum.inr = (fun _ : Pads s b => (0 : Ix d)) := by
    by_contra hn
    apply h
    simp [paddedFun,joinSites,SitePad.spike,hn]
  exact ⟨fun z => congrFun hz z,by simp [paddedFun,joinSites,SitePad.spike,hz]⟩

theorem result {ι : Type} [Fintype ι] {A : ι → Type}
    [∀ i, Fintype (A i)] [∀ i, DecidableEq (A i)] {l : Shape d}
    (s : ∀ i, A i → R) (f : ∀ i, Space (A i) d) (w : ∀ i, Word (A i) d)
    (hs : ∀ i r, load (s i) r ≤ b)
    (hm : ∀ i, Fintype.card (A i) = mass l)
    (hf : ∀ i, RawHighest l (f i))
    (hw : ∀ j r, tail (counts (s j) (w j) r) ≠ 0)
    (hp : ∀ i, f i (w i) ≠ 0)
    (ht : ∀ i j (π : Equiv.Perm R) x, f i x ≠ 0 →
      (∀ r, tail (counts (s i) x r) = tail (counts (s j) (w j) (π r))) →
      i = j ∧ f i x = 1) :
    Fintype.card ι ≤ block (Fintype.card R) b (tail l) := by
  let L := l + pureRow (Fintype.card R*b-mass l) d
  have hL (i : ι) : L = l + pureRow (Fintype.card (Pads (s i) b)) d := by
    have h := card_pads (hs i)
    rw [hm i] at h
    unfold L
    rw [show Fintype.card R*b-mass l = Fintype.card (Pads (s i) b) by omega]
  cases isEmpty_or_nonempty ι with
  | inl he => simp
  | inr he =>
    obtain ⟨i₀⟩ := he
    unfold block
    rw [weight_eq (hs i₀) (hm i₀),← hL]
    refine direct (Fintype.equivFin R) (l:=L) (fun i => extend (s i) b)
      (fun i => paddedFun (s i) b (f i)) (fun i => paddedWord (s i) b (w i))
      (fun i => uniform (hs i)) ?_ ?_ ?_ ?_
    · intro i
      rw [hL i]
      exact padded_high _ (hf i)
    · intro j r h
      apply hw j r
      rw [← padded_counts (s j) b, h]
      funext i
      simp [tail,pureRow_apply]
    · intro i
      rw [own]; exact hp i
    · intro i j π x hx heq
      obtain ⟨hz,hf'⟩ := supported hx
      rw [hf'] at hx ⊢
      apply ht i j π _ hx
      intro r
      rw [← counts_extend (s i) b x hz,heq,padded_counts]

end
end FixedRank.SitePad
