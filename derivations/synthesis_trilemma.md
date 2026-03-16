<!-- ASSERT_CONVENTION: natural_units=natural, metric_signature=mostly-minus, state_normalization=normalized_to_unity, commutation_convention=canonical -->

# Derivation: Synthesis of Interpretations via Maudlin's Trilemma

**Phase:** 04-synthesis-and-validation
**Plan:** 01
**Task:** trilemma-mapping

## 1. Introduction: Maudlin's Trilemma

Maudlin (1995) identified three mutually inconsistent claims that any quantum theory might attempt to satisfy:

1.  **Completeness ($\mathcal{C}$):** The wavefunction $\psi$ provides a complete description of the physical state of the system.
2.  **Linearity ($\mathcal{L}$):** The wavefunction always evolves according to a linear, deterministic dynamical equation (e.g., the Schrödinger equation: $i \hbar \frac{\partial}{\partial t} |\psi\rangle = \hat{H} |\psi\rangle$).
3.  **Definiteness ($\mathcal{D}$):** Measurements always yield definite, determinate outcomes (i.e., the "pointer" of a measurement device ends up in a specific state, not a superposition).

The inconsistency is formally stated as:
$$ (\mathcal{C} \land \mathcal{L} \land \mathcal{D}) \Rightarrow \perp $$

## 2. Mapping Major Interpretations

Each major interpretation of quantum mechanics can be characterized by which of these three axioms it chooses to deny.

### 2.1 Copenhagen Interpretation (Standard/von Neumann)
*   **Axiom Denied:** Linearity ($\mathcal{L}$).
*   **Mechanism:** The "Collapse Postulate" (von Neumann's Process 1). During a measurement, the state $|\psi\rangle$ undergoes a non-linear, stochastic jump to an eigenstate of the observable being measured.
*   **Ambiguity Note:** Some variants of Copenhagen (e.g., Bohr) are occasionally interpreted as denying Completeness ($\mathcal{C}$) by suggesting that the wavefunction is a tool for calculation rather than a direct representation of reality, but the mathematical formalism most clearly violates Linearity.

### 2.2 Everett / Many-Worlds Interpretation
*   **Axiom Denied:** Definiteness ($\mathcal{D}$).
*   **Mechanism:** Unitary evolution is maintained strictly ($\mathcal{L}$ is preserved). The wavefunction is considered complete ($\mathcal{C}$ is preserved). Consequently, all possible outcomes of a measurement occur in different branches of a global universal wavefunction. From a global perspective, there is no single definite outcome.

### 2.3 Bohmian Mechanics (De Broglie-Bohm)
*   **Axiom Denied:** Completeness ($\mathcal{C}$).
*   **Mechanism:** The state of a system is described by $(\psi, Q)$, where $Q$ represents the definite positions of particles (the "hidden variables"). The wavefunction $\psi$ is a "guiding field" for the particles. Since $\psi$ alone does not specify the particle positions, it is incomplete.
*   **Result:** Linearity ($\mathcal{L}$) for $\psi$ and Definiteness ($\mathcal{D}$) for $Q$ are both maintained.

### 2.4 GRW (Ghirardi-Rimini-Weber) / Objective Collapse
*   **Axiom Denied:** Linearity ($\mathcal{L}$).
*   **Mechanism:** Explicitly modifies the Schrödinger equation with a stochastic, non-linear collapse term. The collapse occurs spontaneously at a rate $\lambda$ (e.g., $\lambda \approx 10^{-16} \text{ s}^{-1}$ per particle), ensuring macroscopic definiteness while remaining approximately linear for microscopic systems.

## 3. Summary Table

| Interpretation | Denies Axiom | Fundamental "Cost" |
| :--- | :--- | :--- |
| **Copenhagen** | Linearity (Collapse) | Dual dynamics; observer-dependency |
| **Everett** | Definiteness | Ontological abundance; branching |
| **Bohm** | Completeness | Additional ontology (particles); non-locality |
| **GRW** | Linearity (Stochastic) | Modified dynamics; new physical constants |

## 4. Verification

*   **Dimensional Consistency:** The GRW collapse rate $\lambda$ has dimensions of $[T^{-1}]$. In natural units ($[E][T]=1$), $\lambda$ corresponds to an energy scale. The logical structure remains invariant.
*   **Symmetry Check:** Everett and Bohm preserve the unitary symmetry of the Schrödinger equation for the wavefunction $\psi$ at all times. Copenhagen and GRW break this symmetry during "collapse" events.

---
**Status:** [CONFIDENCE: HIGH] - Mapping is consistent with Maudlin (1995) and the axiomatic foundations established in Phase 01.
