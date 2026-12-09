import FixedRank.GridWeight
import Mathlib.RingTheory.MvPolynomial.Basic
import Mathlib.Data.Finsupp.Multiset

/-! Encode a grid function by a polynomial in the possible row shapes.
The coefficient at a packing is the sum over its fibre. On invariant
functions this is a positive integer multiple of the common value. -/
namespace FixedRank.Radial.Words
open Finset
noncomputable section
variable {a b d : ℕ}

def encode (f : GridFun a b d) : MvPolynomial (Shape d) ℂ :=
  ∑ w : Grid a b d, MvPolynomial.monomial (pack w).toFinsupp (f w)

@[simp] theorem encode_zero (a b d : ℕ) : encode (0 : GridFun a b d) = 0 := by
  simp [encode]

theorem encode_sum {ι : Type*} (S : Finset ι) (F : ι → GridFun a b d) :
    encode (∑ i ∈ S, F i) = ∑ i ∈ S, encode (F i) := by
  unfold encode
  simp only [Finset.sum_apply, map_sum]
  rw [sum_comm]

theorem encode_coeff (f : GridFun a b d) (s : Multiset (Shape d)) :
    (encode f).coeff s.toFinsupp = ∑ w : Grid a b d with pack w = s, f w := by
  rw [encode, MvPolynomial.coeff_sum, sum_filter]
  refine sum_congr rfl fun w _ => ?_
  rw [MvPolynomial.coeff_monomial]
  by_cases h : pack w = s
  · rw [ite_eq_left (congrArg Multiset.toFinsupp h), ite_eq_left h]
  · rw [ite_eq_right (Multiset.toFinsupp.injective.ne h), ite_eq_right h]

theorem encode_ne_zero {f : GridFun a b d} (hi : f ∈ invariant a b d) (hf : f ≠ 0) :
    encode f ≠ 0 := by
  have hn : ¬ ∀ w, f w = 0 := fun h => hf (funext h)
  obtain ⟨w, hw⟩ := not_forall.mp hn
  let S := univ.filter (fun v : Grid a b d => pack v = pack w)
  have hs : 0 < S.card := card_pos.mpr ⟨w, mem_filter.mpr ⟨mem_univ _, rfl⟩⟩
  have he : (encode f).coeff (pack w).toFinsupp = (S.card : ℂ) * f w := by
    rw [encode_coeff]
    change ∑ v ∈ S, f v = _
    calc
      _ = ∑ _v ∈ S, f w := sum_congr rfl fun v hv =>
        invariant_iff.mp hi v w (mem_filter.mp hv).2
      _ = _ := by rw [sum_const, nsmul_eq_mul]
  intro h
  apply mul_ne_zero (Nat.cast_ne_zero.mpr hs.ne' : (S.card : ℂ) ≠ 0) hw
  simpa [h] using he.symm

end
end FixedRank.Radial.Words

/-! Splitting a grid into consecutive rows separates the multiset of
row histograms. A single matrix unit acts in exactly one of the two
pieces, giving the product rule for the tensor of grid functions. -/
namespace FixedRank.Radial.Words
open Finset
noncomputable section
variable {a c b d : ℕ}

def cut : Grid (a+c) b d ≃ Grid a b d × Grid c b d where
  toFun w := (fun p => w (Fin.castAdd c p.1, p.2), fun p => w (Fin.natAdd a p.1, p.2))
  invFun p z := Fin.addCases (motive := fun _ : Fin (a+c) => Ix d)
    (fun r => p.1 (r,z.2)) (fun r => p.2 (r,z.2)) z.1
  left_inv w := by
    funext z
    obtain ⟨r,s⟩ := z
    cases r using Fin.addCases <;> simp
  right_inv p := by
    apply Prod.ext <;> funext z <;> simp

@[simp] theorem cut_left (w : Grid (a+c) b d) (r : Fin a) (s : Fin b) :
    (cut (a := a) (c := c) w).1 (r,s) = w (Fin.castAdd c r,s) := rfl

@[simp] theorem cut_right (w : Grid (a+c) b d) (r : Fin c) (s : Fin b) :
    (cut (a := a) (c := c) w).2 (r,s) = w (Fin.natAdd a r,s) := rfl

private theorem pack_singletons (w : Grid a b d) :
    pack w = ∑ r, ({row w r} : Multiset (Shape d)) := by
  have h := Multiset.sum_map_singleton (pack w)
  rw [pack, Multiset.map_map] at h
  exact h.symm

theorem pack_cut (w : Grid (a+c) b d) :
    pack w = pack (cut (a := a) (c := c) w).1 + pack (cut (a := a) (c := c) w).2 := by
  simp only [pack_singletons]
  exact Fin.sum_univ_add (fun r => ({row w r} : Multiset (Shape d)))

private theorem castAdd_ne_natAdd (r : Fin a) (t : Fin c) :
    Fin.castAdd c r ≠ Fin.natAdd a t := by
  intro h
  have he : r.val = a + t.val := congrArg Fin.val h
  omega

theorem cut_update_left (w : Grid (a+c) b d) (r : Fin a) (s : Fin b) (j : Ix d) :
    cut (a := a) (c := c) (Function.update w (Fin.castAdd c r,s) j) =
      (Function.update (cut (a := a) (c := c) w).1 (r,s) j, (cut (a := a) (c := c) w).2) := by
  apply Prod.ext
  · funext p
    obtain ⟨k,t⟩ := p
    simp [Function.update_apply, Fin.ext_iff]
  · funext p
    obtain ⟨k,t⟩ := p
    simp [(castAdd_ne_natAdd r k).symm]

theorem cut_update_right (w : Grid (a+c) b d) (r : Fin c) (s : Fin b) (j : Ix d) :
    cut (a := a) (c := c) (Function.update w (Fin.natAdd a r,s) j) =
      ((cut (a := a) (c := c) w).1, Function.update (cut (a := a) (c := c) w).2 (r,s) j) := by
  apply Prod.ext
  · funext p
    obtain ⟨k,t⟩ := p
    simp [castAdd_ne_natAdd k r]
  · funext p
    obtain ⟨k,t⟩ := p
    simp [Function.update_apply, Fin.ext_iff]

def tensorGrid (f : GridFun a b d) (g : GridFun c b d) (w : Grid (a+c) b d) : ℂ :=
  f (cut (a := a) (c := c) w).1 * g (cut (a := a) (c := c) w).2

theorem E_tensorGrid (i j : Ix d) (f : GridFun a b d) (g : GridFun c b d) :
    E i j (tensorGrid f g) = tensorGrid (E i j f) g + tensorGrid f (E i j g) := by
  funext w
  simp only [Pi.add_apply, E_apply, tensorGrid, Fintype.sum_prod_type]
  rw [Fin.sum_univ_add]
  apply congrArg₂ (· + ·)
  · rw [sum_mul]
    refine sum_congr rfl fun r _ => ?_
    rw [sum_mul]
    refine sum_congr rfl fun s _ => ?_
    simp only [cut_update_left, cut_left]
    by_cases h : w (Fin.castAdd c r, s) = i <;> simp [h]
  · rw [mul_sum]
    refine sum_congr rfl fun r _ => ?_
    rw [mul_sum]
    refine sum_congr rfl fun s _ => ?_
    simp only [cut_update_right, cut_right]
    by_cases h : w (Fin.natAdd a r, s) = i <;> simp [h]

end
end FixedRank.Radial.Words

/-! Sum over all row permutations and all independent permutations of
the sites in each row. The resulting function depends only on the
packed multiset, and the sum commutes with every matrix unit. -/
namespace FixedRank.Radial.Words
open Finset
noncomputable section
variable {a b d : ℕ}

def symGrid (f : GridFun a b d) (w : Grid a b d) : ℂ :=
  ∑ ρ : Equiv.Perm (Fin a), ∑ τ : Fin a → Equiv.Perm (Fin b), f (w ∘ permGrid ρ τ)

theorem symGrid_mem (f : GridFun a b d) : symGrid f ∈ invariant a b d := by
  intro w v hw
  obtain ⟨ρ,τ,h⟩ := pack_reindex hw
  symm
  unfold symGrid
  apply Fintype.sum_equiv (Equiv.mulLeft ρ)
  intro σ
  apply Fintype.sum_equiv (Equiv.mulLeft (fun i => τ (σ i)))
  intro π
  apply congrArg f
  funext z
  exact (h (σ z.1) (π z.1 z.2)).symm

private theorem E_permGrid (ρ : Equiv.Perm (Fin a)) (τ : Fin a → Equiv.Perm (Fin b))
    (i j : Ix d) (f : GridFun a b d) :
    E i j (fun w : Grid a b d => f (w ∘ permGrid ρ τ)) =
      fun w => E i j f (w ∘ permGrid ρ τ) := by
  funext w
  rw [E_apply, E_apply]
  symm
  apply Fintype.sum_equiv (permGrid ρ τ)
  intro z
  simp only [Function.update_comp_eq_of_injective w (permGrid ρ τ).injective,
    Function.comp_apply]

theorem E_symGrid (i j : Ix d) (f : GridFun a b d) :
    E i j (symGrid f) = symGrid (E i j f) := by
  have hs (g : GridFun a b d) : symGrid g =
      ∑ ρ : Equiv.Perm (Fin a), ∑ τ : Fin a → Equiv.Perm (Fin b),
        fun w : Grid a b d => g (w ∘ permGrid ρ τ) := by
    funext w
    simp only [symGrid, Finset.sum_apply]
  rw [hs, hs, map_sum]
  refine sum_congr rfl fun ρ _ => ?_
  rw [map_sum]
  exact sum_congr rfl fun τ _ => E_permGrid ρ τ i j f

@[simp] theorem symGrid_zero : symGrid (0 : GridFun a b d) = 0 := by
  funext w
  simp [symGrid]

end
end FixedRank.Radial.Words

/-! Polynomial encoding detects the product even after averaging over
all permutations of the rows and their sites. -/
namespace FixedRank.Radial.Words
open Finset
noncomputable section
variable {a b c d : ℕ}

theorem encode_tensorGrid (f : GridFun a b d) (g : GridFun c b d) :
    encode (tensorGrid f g) = encode f * encode g := by
  rw [encode,encode,encode,sum_mul]
  simp_rw [mul_sum]
  rw [← Fintype.sum_prod_type']
  apply Fintype.sum_equiv (cut (a := a) (c := c))
  intro w
  rw [MvPolynomial.monomial_mul_monomial,pack_cut (a := a) (c := c),Multiset.toFinsupp_add]
  rfl

def permWords (ρ : Equiv.Perm (Fin a)) (τ : Fin a → Equiv.Perm (Fin b)) :
    Equiv.Perm (Grid a b d) where
  toFun w := w ∘ permGrid ρ τ
  invFun w := w ∘ (permGrid ρ τ).symm
  left_inv w := by funext z; simp
  right_inv w := by funext z; simp

theorem encode_perm (f : GridFun a b d) (ρ : Equiv.Perm (Fin a))
    (τ : Fin a → Equiv.Perm (Fin b)) :
    encode (fun w : Grid a b d => f (w ∘ permGrid ρ τ)) = encode f := by
  unfold encode
  apply Fintype.sum_equiv (permWords ρ τ)
  intro w
  change _ = MvPolynomial.monomial (pack (w ∘ permGrid ρ τ)).toFinsupp (f (w ∘ permGrid ρ τ))
  rw [pack_perm]

theorem encode_symGrid (f : GridFun a b d) :
    encode (symGrid f) = Fintype.card (Equiv.Perm (Fin a)) •
      (Fintype.card (Fin a → Equiv.Perm (Fin b)) • encode f) := by
  have hs : symGrid f =
      ∑ ρ : Equiv.Perm (Fin a), ∑ τ : Fin a → Equiv.Perm (Fin b),
        fun w : Grid a b d => f (w ∘ permGrid ρ τ) := by
    funext w
    simp only [symGrid, Finset.sum_apply]
  rw [hs]
  simp_rw [encode_sum,encode_perm,sum_const,card_univ]

theorem sym_tensor_ne_zero {f : GridFun a b d} {g : GridFun c b d}
    (hi : f ∈ invariant a b d) (hj : g ∈ invariant c b d) (hf : f ≠ 0) (hg : g ≠ 0) :
    symGrid (tensorGrid f g) ≠ 0 := by
  intro hz
  have he := encode_symGrid (tensorGrid f g)
  rw [hz,encode_zero,encode_tensorGrid,nsmul_eq_mul,nsmul_eq_mul] at he
  exact (mul_ne_zero (Nat.cast_ne_zero.mpr Fintype.card_pos.ne')
    (mul_ne_zero (Nat.cast_ne_zero.mpr Fintype.card_pos.ne')
      (mul_ne_zero (encode_ne_zero hi hf) (encode_ne_zero hj hg)))) he.symm

end
end FixedRank.Radial.Words
