import FixedRank.Coefficients

/-! Section 1 of the comparable and unequal row arguments.
Subtract the common square *before* the signed Weyl sum. In the target,
the remaining configurations have too many nonempty slots for the square.
In the source, some slot has total degree greater than the cap. -/

noncomputable section
namespace FixedRank
variable {d a b : ℕ} {l : Shape d} {σ : Equiv.Perm (Fin (d+1))}

abbrev Extra (outer inner k : ℕ) (l : Shape d) (σ : Equiv.Perm (Fin (d+1))) :=
  {x : Config outer inner l σ // ¬ Fits k k x.val}

def increment (outer inner k : ℕ) (l : Shape d) : ℤ :=
  ∑ σ : Equiv.Perm (Fin (d+1)), (Equiv.Perm.sign σ : ℤ) *
    (Nat.card (Extra outer inner k l σ) : ℤ)

theorem Fits.mono {m n : ℕ} {s : Multiset (Slot d)} (h : Fits a b s)
    (ha : a ≤ m) (hb : b ≤ n) : Fits m n s :=
  ⟨h.1.trans ha, fun v hv => ⟨(h.2 v hv).1, (h.2 v hv).2.trans hb⟩⟩

def commonSquare {k : ℕ} (ha : k ≤ a) (hb : k ≤ b) (l : Shape d)
    (σ : Equiv.Perm (Fin (d+1))) :
    {x : Config a b l σ // Fits k k x.val} ≃ Config k k l σ where
  toFun x := ⟨x.val.val, x.property, x.val.property.2⟩
  invFun x := ⟨⟨x.val, x.property.1.mono ha hb, x.property.2⟩, x.property.1⟩
  left_inv _ := rfl
  right_inv _ := rfl

theorem config_split {k : ℕ} (ha : k ≤ a) (hb : k ≤ b) (l : Shape d)
    (σ : Equiv.Perm (Fin (d+1))) :
    Nat.card (Config a b l σ) =
    Nat.card (Config k k l σ) + Nat.card (Extra a b k l σ) := by
  classical
  rw [Nat.card_congr (Equiv.sumCompl (fun x : Config a b l σ => Fits k k x.val)).symm,
    Nat.card_sum, Nat.card_congr (commonSquare ha hb l σ)]

theorem coeff_split {k : ℕ} (ha : k ≤ a) (hb : k ≤ b) (l : Shape d) :
    coeff a b l = coeff k k l + increment a b k l := by
  unfold coeff increment
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun σ _ => ?_
  rw [config_split ha hb l σ, Nat.cast_add, mul_add]

theorem compare_iff_increment (hab : a ≤ b) (l : Shape d) :
    Compare a b l ↔ increment a b a l ≤ increment b a a l := by
  unfold Compare
  rw [coeff_split le_rfl hab l, coeff_split hab le_rfl l, add_le_add_iff_left]

theorem outer_extra (x : Extra b a a l σ) : a < x.val.val.card :=
  Nat.lt_of_not_ge fun h => x.property ⟨h, x.val.property.1.2⟩

theorem inner_extra (x : Extra a b a l σ) : ∃ v ∈ x.val.val, a < mass v := by
  by_contra hn
  apply x.property
  exact ⟨x.val.property.1.1, fun v hv =>
    ⟨(x.val.property.1.2 v hv).1, Nat.le_of_not_gt fun ht => hn ⟨v,hv,ht⟩⟩⟩

theorem extra_mass (x : Extra b a (min a b) l σ) :
    min a b < mass x.val.val.sum := by
  apply Nat.lt_of_not_ge
  intro h
  exact x.property ⟨(size_le_mass (fun v hv => (x.val.property.1.2 v hv).1)).trans h,
    fun v hv => ⟨(x.val.property.1.2 v hv).1, (member_mass_le hv).trans h⟩⟩

end FixedRank
