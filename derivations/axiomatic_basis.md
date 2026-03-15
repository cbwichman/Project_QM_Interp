# Axiomatic Basis for Quantum Interpretations

% ASSERT_CONVENTION: natural_units=natural, metric_signature=mostly-minus, fourier_convention=2pi_in_dk, state_normalization=normalized_to_unity, commutation_convention=canonical, coordinate_system=Cartesian, index_positioning=Greek: 0..3, Latin: 1..3, levi_civita_sign=epsilon_0123 = +1

This document formalizes the axioms of major quantum mechanical interpretations and maps them to the unified framework established in `derivations/framework.md`.

## 1. Collapse Theories (Deny Maudlin's Statement B: Linearity)

Collapse theories postulate that the linear Schrödinger evolution is not universally valid and is supplemented or replaced by a process that reduces superpositions to definite outcomes.

### 1.1 Copenhagen Interpretation (Phenomenological Collapse)

The Copenhagen interpretation maintains the linear Schrödinger equation for closed systems but introduces a non-unitary "collapse" upon measurement.

**Axioms:**
- **Axiom C1 (Heisenberg Cut):** There exists a macroscopic domain (the "classical" world) where the laws of classical physics apply, distinct from the microscopic "quantum" world. The boundary is called the Heisenberg Cut.
- **Axiom C2 (Projection Postulate):** Upon measurement by a classical apparatus, the wavefunction $|\psi\rangle$ instantaneously and non-unitarily transitions to an eigenstate of the measured observable (Axiom 5 in `framework.md`).
- **Axiom C3 (Complementarity):** Objects have complementary properties (e.g., wave and particle) which cannot all be observed or measured simultaneously.

**Mapping to Maudlin's Trilemma:**
- **Denies Statement B (Linearity):** Evolution is non-linear during measurement.
- **Accepts Statement A (Completeness):** $|\psi\rangle$ is the complete description (until collapse).
- **Accepts Statement C (Definiteness):** Measurements have definite outcomes.

---

### 1.2 Ghirardi-Rimini-Weber (GRW) Theory (Spontaneous Collapse)

GRW is a dynamical collapse theory that replaces the Schrödinger equation with a stochastic, non-linear law that induces collapse spontaneously without requiring "measurement" or "observers."

**Axioms:**
- **Axiom G1 (Modified Evolution):** The state vector $|\psi(t)\rangle$ evolves according to a stochastic process. Between "jumps," it evolves unitarily via the Schrödinger equation. At random times, it undergoes a spontaneous "jump" (localization).
- **Axiom G2 (Jump Probability):** For a single particle, the probability of a jump occurring in the time interval $dt$ is $\lambda dt$, where $\lambda$ is the collapse frequency.
- **Axiom G3 (Localization Operator):** When a jump occurs at time $T$ at position $\mathbf{x}_n$, the state vector transforms as:
  $$ |\psi(T^+)\rangle = \frac{L_n(\mathbf{x}) |\psi(T^-)\rangle}{\| L_n(\mathbf{x}) |\psi(T^-)\rangle \|} $$
  where $L_n(\mathbf{x})$ is a Gaussian localization operator:
  $$ L_n(\mathbf{x}) = \left( \frac{1}{\pi a^2} \right)^{3/4} \exp\left( -\frac{(\hat{\mathbf{q}} - \mathbf{x}_n)^2}{2a^2} \right) $$
  where $\hat{\mathbf{q}}$ is the position operator and $a$ is the localization width.

**Parameters:**
- **$\lambda$ (Collapse frequency):** Standard GRW value $\approx 10^{-16} \text{ s}^{-1}$.
- **$a$ (Localization width):** Standard GRW value $\approx 10^{-7} \text{ m}$.

**Mapping to Maudlin's Trilemma:**
- **Denies Statement B (Linearity):** The evolution is fundamentally non-linear and stochastic.
- **Accepts Statement A (Completeness):** The wavefunction is the complete description.
- **Accepts Statement C (Definiteness):** Macroscopic superpositions are suppressed, leading to definite outcomes for macroscopic objects.

**Verification (Dimensional Analysis):**
- $[\lambda] = [T]^{-1}$ (Frequency).
- $[a] = [L]$ (Width/Length).
- The exponent in $L_n(\mathbf{x})$ is $(\hat{\mathbf{q}} - \mathbf{x}_n)^2 / (2a^2)$, which is $[L]^2 / [L]^2 = [1]$ (Dimensionless) ✓.
- The prefactor $(1/\pi a^2)^{3/4}$ has dimensions $[L]^{-3/2}$, which matches the normalization of a position-space wavefunction in 3D (Eq. 01.1 in `framework.md`) ✓.

**Recovery of Schrödinger Equation:**
In the limit $\lambda \rightarrow 0$ (no jumps), the evolution becomes purely unitary:
$$ i \frac{\partial}{\partial t} |\psi(t)\rangle = H |\psi(t)\rangle $$
consistent with standard QM.
