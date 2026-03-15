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

---

## 2. No-Collapse Theories

No-collapse theories maintain the universal validity of the linear Schrödinger equation (Statement B) and resolve the measurement problem by either denying completeness (A) or the necessity of a single definite outcome (C).

### 2.1 Many-Worlds (Everettian) Interpretation (Deny Statement C: Definiteness)

Many-Worlds, originally formulated by Everett (1957) as the "Relative State" formulation, postulates that only unitary Schrödinger evolution exists.

**Axioms:**
- **Axiom E1 (Universal Wavefunction):** The universe as a whole is described by a single wavefunction $|\Psi\rangle$ evolving unitarily according to Axiom 3 in `framework.md`.
- **Axiom E2 (Branching via Entanglement):** When a quantum system $S$ interacts with an observer/apparatus $A$, the linearity of evolution leads to an entangled state:
  $$ |\Psi\rangle = \sum_n c_n |\phi_n\rangle_S \otimes |A_n\rangle_A $$
  Each term in the summation represents a "branch" of the universal wavefunction. In each branch, the observer $A$ perceives a definite outcome $n$, but all outcomes physically coexist in different branches.
- **Axiom E3 (No Collapse):** There is no non-unitary collapse. The appearance of collapse is an indexical effect for observers localized within a single branch.

**Mapping to Maudlin's Trilemma:**
- **Accepts Statement A (Completeness):** $|\psi\rangle$ is the complete description.
- **Accepts Statement B (Linearity):** Unitary evolution is universal.
- **Denies Statement C (Definiteness):** All outcomes occur; there is no single definite outcome at the level of the universal wavefunction.

---

### 2.2 Bohmian Mechanics (Hidden Variables) (Deny Statement A: Completeness)

Bohmian mechanics (or Pilot Wave Theory) adds particle positions as "hidden variables" to the wavefunction, providing a dual ontology.

**Axioms:**
- **Axiom B1 (Dual Ontology):** A quantum system is described by a pair $(|\psi\rangle, \mathbf{X})$, where $|\psi\rangle$ is the pilot wave and $\mathbf{X}(t) = (\mathbf{X}_1, \dots, \mathbf{X}_N)$ are the definite positions of the $N$ particles in 3D space.
- **Axiom B2 (Pilot Wave Evolution):** $|\psi\rangle$ evolves according to the linear Schrödinger equation (Axiom 3).
- **Axiom B3 (Guidance Equation):** The particle positions $\mathbf{X}_i(t)$ evolve deterministically according to the velocity field (in natural units $\hbar = 1$):
  $$ \dot{\mathbf{X}}_i(t) = \frac{1}{m_i} \text{Im} \left. \frac{\nabla_i \psi(\mathbf{q}_1, \dots, \mathbf{q}_N, t)}{\psi(\mathbf{q}_1, \dots, \mathbf{q}_N, t)} \right|_{\mathbf{q}=\mathbf{X}} $$
  where $\nabla_i$ is the gradient with respect to the $i$-th particle's coordinates.
- **Axiom B4 (Quantum Equilibrium):** The probability distribution of particle positions at any time $t$ is $P(\mathbf{X}, t) = |\psi(\mathbf{X}, t)|^2$. This condition is preserved by the guidance equation (Equivariance).

**Mapping to Maudlin's Trilemma:**
- **Denies Statement A (Completeness):** $|\psi\rangle$ alone is not a complete description; particle positions $\mathbf{X}$ are required.
- **Accepts Statement B (Linearity):** The wavefunction always evolves linearly.
- **Accepts Statement C (Definiteness):** Particles have definite positions at all times.

**Verification (Dimensional Analysis of Guidance Equation):**
In natural units ($\hbar = 1, c = 1$):
- $\dot{\mathbf{X}}_i$: Velocity, dimensionless ($[L]/[T] = [1]$).
- $\nabla_i$: Inverse length ($[L]^{-1}$).
- $m_i$: Mass, inverse length in natural units ($[M] = [L]^{-1}$).
- $\psi$: Wavefunction.
- RHS: $\frac{1}{m_i} \frac{\nabla_i \psi}{\psi} = \frac{1}{[L]^{-1}} [L]^{-1} \frac{[\psi]}{[\psi]} = [1]$.
Dimensions match. ✓

In SI units:
- $\dot{\mathbf{X}}_i = [L T^{-1}]$.
- $\hbar = [M L^2 T^{-1}]$.
- $m_i = [M]$.
- $\nabla_i \psi / \psi = [L]^{-1}$.
Dimensions match. ✓

---

## 3. Synthesis: Comparative Axiomatic Table

The following table summarizes the formal axiomatic landscape of the major quantum interpretations in the context of Maudlin's Trilemma.

| Interpretation | Ontological Primitive | Evolution | Denies Trilemma Statement | Classicality Mechanism |
|----------------|-----------------------|-----------|----------------------------|------------------------|
| **Copenhagen** | Wavefunction $|\psi\rangle$ | Unitary + Projection | **B (Linearity)** | Classical measurement |
| **GRW**        | Wavefunction $|\psi\rangle$ | Stochastic, Non-linear | **B (Linearity)** | Dynamical collapse |
| **Many-Worlds**| Universal $|\Psi\rangle$ | Purely Unitary | **C (Definiteness)** | Decoherence + Branching |
| **Bohmian**    | Wavefunction + Particles | Unitary + Deterministic | **A (Completeness)** | Definite particle positions |

### Summary of Solutions to the Measurement Problem:

1.  **Collapse Theories (Copenhagen, GRW)** resolve the problem by modifying the Schrödinger equation (rejecting Statement B).
2.  **Many-Worlds** resolves the problem by allowing for all macroscopic outcomes to exist (rejecting Statement C).
3.  **Bohmian Mechanics** resolves the problem by adding extra variables that ensure a single definite outcome is tracked (rejecting Statement A).

Each interpretation is mathematically consistent within its own axiomatic framework but makes different claims about the fundamental nature of reality and the completeness of the wavefunction description.
