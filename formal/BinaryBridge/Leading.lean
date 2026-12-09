import BinaryBridge.Edges
import Mathlib.Algebra.Polynomial.Degree.Domain

namespace FixedRank.BinaryBridge
open Polynomial Finset
noncomputable section

variable {K : Type*} [Field K]

def edgePoly (K : Type*) [Field K] (B : ℕ) (E : List (ℕ × ℕ)) : K[X] :=
  (E.map (fun e => (X:K[X])^(B^e.2) - X^(B^e.1))).prod

theorem edge_degree {B : ℕ} (hB : 1 < B) {E : List (ℕ × ℕ)}
    (h : ∀ e ∈ E, e.1 < e.2) :
    edgePoly K B E ≠ 0 ∧ (edgePoly K B E).natDegree = cost B E := by
  induction E with
  | nil => simp [edgePoly,cost]
  | cons e E ih =>
    obtain ⟨hne,hd⟩ := ih (fun u hu => h u (List.mem_cons_of_mem e hu))
    have hlt : B^e.1 < B^e.2 := Nat.pow_lt_pow_right hB (h e List.mem_cons_self)
    let p : K[X] := X^(B^e.2)-X^(B^e.1)
    have hp : p.natDegree = B^e.2 := by
      unfold p
      rw [natDegree_sub_eq_left_of_natDegree_lt (by simpa using hlt),natDegree_X_pow]
    have hp0 : p ≠ 0 := by
      intro hz
      rw [hz,natDegree_zero] at hp
      omega
    change p*edgePoly K B E ≠ 0 ∧ (p*edgePoly K B E).natDegree = B^e.2 + cost B E
    exact ⟨mul_ne_zero hp0 hne,by rw [natDegree_mul hp0 hne,hp,hd]⟩

theorem separated {ι : Type*} [Fintype ι] (p : ι → K[X]) (hp : ∀ i, p i ≠ 0)
    (hinj : Function.Injective (fun i => (p i).natDegree)) (c : ι → K)
    (he : ∑ i, c i • p i = 0) : ∀ i, c i = 0 := by
  classical
  intro i
  by_contra hi
  let S := univ.filter (fun j => c j ≠ 0)
  have hS : S.Nonempty := ⟨i,mem_filter.mpr ⟨mem_univ _,hi⟩⟩
  obtain ⟨j,hj,hmax⟩ := exists_max_image S (fun k => (p k).natDegree) hS
  have hc := (mem_filter.mp hj).2
  have h := congrArg (fun f : K[X] => f.coeff (p j).natDegree) he
  change (∑ k, c k • p k).coeff (p j).natDegree = (0:K[X]).coeff (p j).natDegree at h
  rw [finsetSum_coeff,coeff_zero,sum_eq_single_of_mem j (mem_univ _)] at h
  · rw [coeff_smul,smul_eq_mul] at h
    exact (mul_ne_zero hc (mt leadingCoeff_eq_zero.mp (hp j))) h
  · intro k _ hkj
    rw [coeff_smul,smul_eq_mul]
    by_cases hck : c k = 0
    · rw [hck,zero_mul]
    have hle := hmax k (mem_filter.mpr ⟨mem_univ _,hck⟩)
    rw [coeff_eq_zero_of_natDegree_lt (lt_of_le_of_ne hle (hinj.ne hkj)),mul_zero]

theorem path_polynomials {d n j : ℕ} (hd : 0 < d) [Fintype (Path d n j)] :
    ∃ (E : Path d n j → List (ℕ × ℕ)) (U : Path d n j → List ℕ),
      (∀ p, Edges d 0 p.val.val [] (E p) (U p)) ∧
      ∀ c : Path d n j → K, (∑ p, c p • edgePoly K (d+1) (E p)) = 0 → ∀ p, c p = 0 := by
  have h (p : Path d n j) : ∃ E U, Edges d 0 p.val.val [] E U :=
    pair_path (by simp) (by simpa using p.property)
  choose E U hE using h
  refine ⟨E,U,hE,?_⟩
  have hg (p : Path d n j) := edge_degree (K:=K) (B:=d+1) (by omega)
    (E:=E p) (fun e he => ((hE p).valid e he).1)
  apply separated _ (fun p => (hg p).1)
  intro p q he
  change (edgePoly K (d+1) (E p)).natDegree = (edgePoly K (d+1) (E q)).natDegree at he
  rw [(hg p).2,(hg q).2,(hE p).encode,(hE q).encode,pow_zero,one_mul,one_mul] at he
  exact Subtype.ext (Subtype.ext (digits_inj
    (fun x hx => Nat.lt_succ_of_le (p.val.property.2.1 x hx))
    (fun x hx => Nat.lt_succ_of_le (q.val.property.2.1 x hx))
    (p.val.property.1.trans q.val.property.1.symm) he))

end
end FixedRank.BinaryBridge
