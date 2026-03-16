# Phase 1: Axiomatic Foundation - Research

**Researched:** 2026-03-15
**Domain:** Foundations of Quantum Mechanics / Interpretations
**Confidence:** HIGH

## Summary

This phase establishes the foundational axioms and the mathematical framework required to compare the four major interpretations of quantum mechanics: Copenhagen (standard), Everett (Many-Worlds), Bohm (Pilot-Wave), and GRW (Spontaneous Collapse). The research identifies Maudlin’s 1995 Trilemma as the most effective "Unified Mathematical Framework" for technical comparison, as it categorizes interpretations based on which of three mutually inconsistent claims they reject: Completeness, Linearity, or Definite Outcomes.

**Primary recommendation:** Adopt the **Maudlin Trilemma** (1995) as the primary framework for the "Unified Mathematical Framework" requirement [DERV-01], and use the **von Neumann measurement scheme** as the standard interaction model for all interpretations.

## User Constraints

See phase CONTEXT.md for locked decisions and user constraints that apply to this phase.

Key constraints affecting this research:
- **Hilbert space approach** (standard Dirac notation) is mandatory.
- **Non-relativistic QM** is the primary domain (consistency with Bell-1964).
- **Linearity of Schrödinger evolution** is assumed exact until interpretation-specific modifications (like GRW jumps) are introduced.
- **Agent's Discretion:** Specific notation for environment coupling and reduced density matrices has been selected (see Conventions).

## Active Anchor References

| Anchor / Artifact | Type | Why It Matters Here | Required Action | Where It Must Reappear |
| ----------------- | ---- | ------------------- | --------------- | ---------------------- |
| [Ref-Bell-1964] | Paper | Benchmark for non-locality/realism checks | Read/Use/Cite | Plan / Execution / Verification |
| [Ref-Everett-Thesis] | Paper | Primary source for relative states/branching | Read/Use/Cite | Plan / Execution / Verification |

## Conventions

| Choice           | Convention         | Alternatives   | Source             |
| ---------------- | ------------------ | -------------- | ------------------ |
| State Notation   | $|\psi\rangle \in \mathcal{H}$ | $\psi(x)$ (wavefcn) | Dirac / Standard |
| Metric signature | (+,+,+) (Euclidean 3D) | (-,+,+,+)      | Non-relativistic domain |
| Units            | Natural ($\hbar=1$ usually) | SI, Gaussian   | Standard Foundations |
| Subsystem S      | System under study | System A       | —                  |
| Apparatus A      | Measuring device   | Environment E  | von Neumann (1932) |
| Environment E    | Decoherence source | Reservoir      | Zurek (2003)       |

**CRITICAL: All comparisons of "measurement" must start from the ideal von Neumann interaction: $|s_i\rangle |A_0\rangle \to |s_i\rangle |A_i\rangle$.**

## Mathematical Framework

### The Unified Framework: Maudlin's Trilemma (1995)
To satisfy [DERV-01], we use the "Three Measurement Problems" formulation. The problem consists of three claims that cannot all be true simultaneously:
1.  **Completeness (C):** The wavefunction $|\psi\rangle$ provides a complete physical description.
2.  **Linearity (L):** $|\psi\rangle$ always evolves according to a linear equation (Schrödinger).
3.  **Definiteness (D):** Measurements always have single, definite outcomes.

| Interpretation | Reject C | Reject L | Reject D |
| -------------- | -------- | -------- | -------- |
| **Copenhagen** | (Ambiguous) | Yes (Collapse) | No |
| **Bohmian**    | **Yes**  | No       | No       |
| **GRW**        | No       | **Yes**  | No       |
| **Everett**    | No       | No       | **Yes**  |

### Key Equations and Starting Points

| Equation                | Name/Description | Source                  | Role in This Phase |
| ----------------------- | ---------------- | ----------------------- | ------------------ |
| $i\partial_t |\psi\rangle = \hat{H}|\psi\rangle$ | Schrödinger Equation | Standard | Base evolution for all |
| $\rho = \text{Tr}_E |\Psi\rangle\langle\Psi|$ | Reduced Density Matrix | von Neumann / Zurek | For decoherence / branching |
| $\frac{d\mathbf{q}}{dt} = \text{Im} \frac{\nabla \psi}{\psi}$ | Guidance Equation | Bohm (1952) | Essential for Bohmian set |
| $d\rho = \mathcal{L}(\rho)dt$ | Lindblad Equation | Lindblad (1976) | For open system models |

## Standard Approaches (Axiomatic Sets)

### 1. Copenhagen (Orthodox)
**Axioms:**
- State is $|\psi\rangle \in \mathcal{H}$.
- Evolution is unitary UNTIL measurement.
- **Projection Postulate:** Upon measurement, $|\psi\rangle \to |a_i\rangle$ with probability $|\langle a_i|\psi\rangle|^2$.
- **Heisenberg Cut:** A necessary but ill-defined boundary between quantum and classical systems.

### 2. Everett (Many-Worlds)
**Axioms:**
- The universal wavefunction $|\Psi\rangle$ is the only physical entity.
- Evolution is **always unitary** (no collapse).
- **Relative State:** States of subsystems are defined only relative to others (entanglement).
- **Branching:** Apparent collapse is an effect of decoherence (Preferred Basis Problem).

### 3. Bohmian Mechanics (Pilot-Wave)
**Axioms:**
- **Primitive Ontology:** Particles exist with definite positions $\mathbf{Q}(t)$.
- **Wave Function:** $\psi(\mathbf{x}, t)$ is a "guiding field" for the particles.
- **Guidance Equation:** $m \dot{\mathbf{Q}} = \hbar \text{Im}(\nabla \psi / \psi)$.
- **Quantum Equilibrium:** $P(\mathbf{Q}, t) = |\psi(\mathbf{Q}, t)|^2$ (assumed or derived from $t \to \infty$).

### 4. GRW (Spontaneous Localization)
**Axioms:**
- Schrödinger evolution is modified by a stochastic, non-linear term.
- **Localization Jumps:** Every particle undergoes a spontaneous collapse $|\psi\rangle \to L_x |\psi\rangle$ at random times.
- **Parameters:** Collapse frequency $\lambda \approx 10^{-16} \text{ s}^{-1}$ and width $a \approx 10^{-7} \text{ m}$.
- No "observer" needed; collapse is an objective physical event.

## Existing Results to Leverage

### Established Results (DO NOT RE-DERIVE)

| Result                    | Exact Form          | Source                       | How to Use           |
| ------------------------- | ------------------- | ---------------------------- | -------------------- |
| Bell's Inequality         | $S \leq 2$          | Bell (1964)                  | Benchmark for non-locality |
| Born Rule                 | $P = |\psi|^2$      | Born (1926)                  | Target for all interpretations |
| Zurek's Einselection      | —                   | Zurek (1981)                 | Explaining the classical limit |
| GRW Energy Increase       | $\frac{dE}{dt} = \frac{3 \hbar^2 \lambda}{4 m a^2}$ | GRW (1986) | Pitfall check for GRW |

## Computational Tools

| Tool          | Purpose        | Why Standard         |
| ------------- | -------------- | -------------------- |
| **SymPy**     | Symbolic algebra for Bell states and density matrices | Python-native, verifiable |
| **QuTiP**     | Simulating Lindblad evolution and decoherence | Standard in Quantum Optics/Computing |

## Validation Strategies

### Internal Consistency Checks
- **Unitary Limit:** If $\lambda \to 0$ (GRW) or hidden variables are ignored (Bohm), do we recover standard Schrödinger evolution?
- **Normalization:** Does the stochastic evolution in GRW/CSL preserve $\text{Tr}(\rho) = 1$?
- **Probability Conservation:** Does the Guidance Equation in Bohmian mechanics satisfy the continuity equation $\partial_t \rho + \nabla \cdot \mathbf{j} = 0$?

### Known Limits and Benchmarks
- **Large N Limit:** In GRW, do macroscopic objects ($N \approx 10^{23}$) collapse fast enough to ensure classicality?
- **Infinite Time Limit:** Does Bohmian "Quantum Non-Equilibrium" relax to $|\psi|^2$ (Valentini's H-theorem)?

## Common Pitfalls

### Pitfall 1: Preferred Basis Problem
**What goes wrong:** In Everettian QM, the "branches" are defined by the basis in which decoherence occurs. Without a specific basis, the branching is ambiguous.
**Avoidance:** Explicitly identify the environment coupling $\hat{H}_{int}$ and the resulting eigenbasis of the pointer observable.

### Pitfall 2: The Tail Problem (GRW)
**What goes wrong:** GRW collapse uses a Gaussian localization, which means the wavefunction still has "tails" extending to infinity. Technically, the cat is still $10^{-30}$ alive.
**Avoidance:** Clarify that "Definiteness" in GRW is approximate (FAPP) rather than absolute.

### Pitfall 3: Empty Waves (Bohm)
**What goes wrong:** Particles only inhabit one branch of the wavefunction, but the "empty" branches still exist and can theoretically interfere if brought back together.
**Avoidance:** Ensure the framework accounts for the potential (though decohered) influence of empty branches.

## Level of Rigor
**Required for this phase:** **Physicist's Proof / Axiomatic Formulation**.
We must ensure that the axioms are mathematically precise enough to derive the measurement outcome statistics in Phase 2.

## Sources

### Primary (HIGH confidence)
- **Maudlin, T. (1995).** "Three Measurement Problems." *Topoi*, 14(1), 7-15.
- **Bell, J. S. (1964).** "On the Einstein Podolsky Rosen paradox." *Physics Physique Fizika*, 1(3), 195.
- **Everett, H. (1957).** "'Relative State' Formulation of Quantum Mechanics." *Rev. Mod. Phys.*, 29, 454.
- **Ghirardi, G.C., Rimini, A., and Weber, T. (1986).** "Unified dynamics for microscopic and macroscopic systems." *Phys. Rev. D*, 34, 470.
- **Bohm, D. (1952).** "A Suggested Interpretation of the Quantum Theory in Terms of 'Hidden' Variables." *Phys. Rev.*, 85, 166.

### Secondary (MEDIUM confidence)
- **Zurek, W. H. (2003).** "Decoherence, einselection, and the quantum origins of the classical." *Rev. Mod. Phys.*, 75, 715.
- **Deutsch, D., & Hayden, P. (2000).** "Information Flow in Entangled Quantum Systems." *Proc. Roy. Soc. Lond. A*, 456, 1759. (For Everettian Locality).

## Metadata
**Confidence breakdown:**
- Mathematical framework: HIGH - Maudlin's Trilemma is widely accepted.
- Standard approaches: HIGH - Axiomatic sets are well-documented.
- Computational tools: MEDIUM - QuTiP is standard, but phase 1 is mostly analytical.

**Research date:** 2026-03-15
