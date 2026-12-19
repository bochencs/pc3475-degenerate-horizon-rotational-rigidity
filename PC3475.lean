import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-!
Algebra of the degenerate horizon equations. The operator theorem treats
smooth functions as a real vector space. Its hypotheses isolate the analytic
inputs (a kernel bound and solvability modulo constants) from the cohomology
argument. No invertibility or lower spectral bound for the flow is assumed.
-/
namespace Horizon

/-- One frame entry of the conjugated Ricci equation.
Here a,b are components of the logarithmic gradient of P,
d is a symmetrized derivative of that gradient, h the Hessian of P,
e a symmetrized derivative of W, and k half the intrinsic Ricci entry.
t and t' are a transverse metric entry and its flow derivative. -/
theorem weighted_entry {K : Type*} [CommRing K]
    (P t t' alpha a b d h e k w z : K)
    (ric : t' - alpha * t = e + d + (w + a) * (z + b) - k)
    (hess : P * d = h - P * a * b) :
    (-alpha * P) * t + P * t' =
      h + w * (P * b) + z * (P * a) + P * (e + w * z - k) := by
  linear_combination P * ric + hess

section
variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

/-- A is averaging, S the flow derivative, B the drift Laplacian.
C is multiplication by the invariant zeroth order coefficient.
Q is the weighted trace. The conclusion contains both the disappearance
of that coefficient on constants and the normalized section correction. -/
theorem section_correction
    (A S B C : V →ₗ[K] V) (one P Q : V)
    (norm : A P = one) (st : S Q = B P + C P)
    (project : ∀ x, A (A x) = A x) (fixed : ∀ x, S x = 0 → A x = x)
    (aS : ∀ x, A (S x) = 0) (sA : ∀ x, S (A x) = 0)
    (aB : ∀ x, A (B x) = B (A x)) (aC : ∀ x, A (C x) = C (A x))
    (sB : ∀ x, S (B x) = B (S x))
    (bOne : B one = 0)
    (scalar : C one = 0 → ∀ x, C x = 0)
    (kernel : ∀ x, B x = 0 → A x = x)
    (fredholm : ∀ y, ∃ x, ∃ c : K, B x = y + c • one) :
    C one = 0 ∧ ∃! U, A U = 0 ∧ S U = one - P := by
  have c0 : C one = 0 := by
    have h := congrArg A st
    rw [aS, map_add, aB, aC, norm, bOne, zero_add] at h
    exact h.symm
  have sQ : S Q = B P := by rw [st, scalar c0, add_zero]
  obtain ⟨x, c, hx⟩ := fredholm Q
  have sx : S x = P - one := by
    have hk : B (S x - P) = 0 := by
      rw [map_sub, ← sB, hx, map_add, map_smul, ← norm, sA, smul_zero,
          add_zero, sQ, sub_self]
    have h := kernel _ hk
    rw [map_sub, aS, norm, zero_sub] at h
    exact (sub_eq_iff_eq_add.mp h.symm).trans (neg_add_eq_sub _ _)
  refine ⟨c0, A x - x, ⟨?_, ?_⟩, ?_⟩
  · rw [map_sub, project, sub_self]
  · rw [map_sub, sA, sx, zero_sub, neg_sub]
  · rintro U ⟨au, su⟩
    have h := fixed (U - (A x - x)) (by rw [map_sub, su, map_sub, sA, sx, zero_sub, neg_sub, sub_self])
    rw [map_sub, au, map_sub, project, sub_self, sub_self] at h
    exact sub_eq_zero.mp h.symm
end
end Horizon

#print axioms Horizon.weighted_entry
#print axioms Horizon.section_correction
