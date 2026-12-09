import FixedRank.Words
import FixedRank.PackEquiv
import FixedRank.Units

/-! A grid of letters represents a multiset of row monomials. The
packing map forgets precisely the order of the rows and the order of
letters within each row. -/
namespace FixedRank.Radial.Words
open Finset
variable {a b d : ℕ}

abbrev Grid (a b d : ℕ) := Word (Fin a × Fin b) d
abbrev GridFun (a b d : ℕ) := Space (Fin a × Fin b) d

def hist (f : Fin b → Ix d) : Shape d := fun i => (univ.val.map f).count i

def row (w : Grid a b d) (r : Fin a) : Shape d := hist fun s => w (r,s)

def pack (w : Grid a b d) : Multiset (Shape d) := univ.val.map (row w)

theorem mass_hist (f : Fin b → Ix d) : mass (hist f) = b := by
  unfold hist mass
  rw [Multiset.sum_count_eq_card (fun i _ => mem_univ i)]
  simp

theorem pack_spec (w : Grid a b d) :
    (pack w).card = a ∧ ∀ v ∈ pack w, mass v = b := by
  refine ⟨by simp [pack],?_⟩
  intro v hv
  obtain ⟨r,_,rfl⟩ := Multiset.mem_map.mp hv
  exact mass_hist _

theorem hist_onto (v : Shape d) (hv : mass v = b) :
    ∃ f : Fin b → Ix d, hist f = v := by
  let s : Multiset (Ix d) := ∑ i, Multiset.replicate (v i) i
  have hc : s.card = b := by
    unfold s
    rw [card_finset_sum]
    simpa [mass] using hv
  obtain ⟨f,hf⟩ := multiset_enumerate s hc
  refine ⟨f,funext fun i => ?_⟩
  simp only [hist,hf,s,Multiset.count_sum',Multiset.count_replicate]
  simp

theorem pack_onto (s : Multiset (Shape d)) (hc : s.card = a)
    (hm : ∀ v ∈ s, mass v = b) : ∃ w : Grid a b d, pack w = s := by
  obtain ⟨g,hg⟩ := multiset_enumerate s hc
  have h (r : Fin a) : ∃ f : Fin b → Ix d, hist f = g r := by
    refine hist_onto _ (hm _ ?_)
    rw [← hg]
    exact Multiset.mem_map.mpr ⟨r,mem_univ_val _,rfl⟩
  choose F hF using h
  let w : Grid a b d := fun z => F z.1 z.2
  have hr : row w = g := funext hF
  exact ⟨w,by rw [pack,hr,hg]⟩

theorem pack_reindex {w v : Grid a b d} (h : pack w = pack v) :
    ∃ (ρ : Equiv.Perm (Fin a)) (τ : Fin a → Equiv.Perm (Fin b)),
      ∀ i j, w (ρ i,τ i j) = v (i,j) := by
  obtain ⟨ρ,hρ⟩ := multiset_reindex (row w) (row v) h
  have he (i : Fin a) : ∃ τ : Equiv.Perm (Fin b), ∀ j, w (ρ i,τ j) = v (i,j) := by
    apply multiset_reindex (fun j => w (ρ i,j)) (fun j => v (i,j))
    exact Multiset.ext.mpr (congrFun (hρ i))
  choose τ hτ using he
  exact ⟨ρ,τ,hτ⟩

end FixedRank.Radial.Words
