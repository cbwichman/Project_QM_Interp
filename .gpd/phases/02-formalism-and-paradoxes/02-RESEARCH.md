# Phase 2: Formalism and Paradoxes - Research

**Researched:** 2026-03-15
**Domain:** Foundations of QM / Quantum Paradoxes
**Confidence:** HIGH

## Summary

This phase focuses on the technical formulation of the EPR paradox, Bell's inequalities, and the GHZ paradox within the four primary interpretations identified in Phase 1: Copenhagen, Everett (Many-Worlds), Bohmian Mechanics (Pilot-Wave), and GRW (Spontaneous Collapse). The research establishes how each interpretation handles the violation of Bell-type inequalities by sacrificing different assumptions of "local realism." 

Key findings include the identification of the **Deutsch-Hayden descriptor formalism** for local Everettian correlations, the **non-local guidance equation** in Bohmian configuration space, and the **stochastic non-local jump mechanism** in GRW. Furthermore, the status of the **Born Rule** is clarified for each framework, ranging from a fundamental postulate in Copenhagen to a derived result in Bohmian mechanics (via the Quantum Equilibrium Hypothesis) and Everett (via decision theory/envariance).

**Primary recommendation:** Use the **CHSH Inequality** as the primary statistical benchmark and the **GHZ state** as the "all-or-nothing" non-statistical benchmark. For MWI, adopt the **Heisenberg-picture descriptor formalism (Deutsch-Hayden)** to rigorously demonstrate locality.

## User Constraints

See phase CONTEXT.md for locked decisions and user constraints that apply to this phase.

Key constraints affecting this research:
- **Hilbert space approach** remains the primary mathematical language.
- **Non-relativistic domain** is enforced to keep the focus on standard Bell/EPR setups.
- **Interpretation scope** is limited to Copenhagen, Everett, Bohm, and GRW.

## Active Anchor References

| Anchor / Artifact | Type | Why It Matters Here | Required Action | Where It Must Reappear |
| ----------------- | ---- | ------------------- | --------------- | ---------------------- |
| [Ref-Bell-1964] | Benchmark | Primary derivation of the inequality | Read/Compare/Cite | Plan / Execution / Verification |
| [Ref-Everett-Thesis] | Method | Basis for branching logic in EPR | Read/Use/Cite | Plan / Execution / Verification |
| [EPR-1935] | Baseline | Definition of "elements of reality" and "completeness" | Read/Cite | Plan / Execution |

## Conventions

| Choice           | Convention         | Alternatives   | Source             |
| ---------------- | ------------------ | -------------- | ------------------ |
| Bell State (Singlet) | $|\psi_-\rangle = \frac{1}{\sqrt{2}}(|01\rangle - |10\rangle)$ | $|\psi_+\rangle$ | Standard |
| Observable Basis | Pauli $\sigma_x, \sigma_y, \sigma_z$ | General spin-S | Standard |
| Hidden Variables | $\lambda \in \Lambda$ | $\mu(dx)$      | Bell (1964) |
| Picture          | Schrödinger (Standard) | Heisenberg (MWI) | — |

**CRITICAL: For Everettian locality checks, we must switch to the Heisenberg picture using Deutsch-Hayden descriptors $\mathbf{q}_i(t)$.**

## Mathematical Framework

### Key Equations and Starting Points

| Equation                | Name/Description | Source                  | Role in This Phase |
| ----------------------- | ---------------- | ----------------------- | ------------------ |
| $S = E(a, b) - E(a, b') + E(a', b) + E(a', b')$ | CHSH Inequality | Clauser et al. (1969) | Statistical check |
| $|\Psi_{GHZ}\rangle = \frac{1}{\sqrt{2}}(|000\rangle + |111\rangle)$ | GHZ State | GHZ (1989) | Non-statistical check |
| $v_1(X)v_2(Y)v_3(Y) = -1$ | GHZ Contradiction | Mermin (1990) | Core paradox logic |
| $\mathbf{q}_i(t) = U^\dagger \mathbf{q}_i(0) U$ | Descriptor Evolution | Deutsch-Hayden (2000) | Local MWI proof |

### Required Techniques

- **Tensor Product States:** Essential for representing multi-particle entanglement.
- **Partial Trace:** Used to calculate local expectations (Reduced Density Matrices).
- **Stochastic Calculus (for GRW):** Understanding the non-linear "hit" probability proportional to $\|L_n(x)\psi\|^2$.
- **Decision Theory (for MWI):** The Deutsch-Wallace argument for deriving probabilities from branching.

### Approximation Schemes

| Approximation              | Small Parameter  | Regime of Validity | Error Estimate   | Alternatives if Invalid       |
| -------------------------- | ---------------- | ------------------ | ---------------- | ----------------------------- |
| Ideal Measurement          | Coupling $g \to \infty$ | Fast measurement | $\mathcal{O}(1/g)$ | Finite-time interaction |
| Quantum Equilibrium (Bohm) | Relaxation time $t$ | $t > \tau_{relax}$ | $\mathcal{O}(e^{-kt})$ | Non-equilibrium Bohmian |

## Standard Approaches

### 1. Copenhagen (Standard)
**Explanation:** Rejects **Realism** (Counterfactual Definiteness).
- **Mechanism:** The violation arises because the joint probability distribution $P(a, a', b, b')$ required by Bell's theorem cannot be constructed for non-commuting observables.
- **Born Rule:** Postulated as a fundamental axiom of the measurement process.
- **Bell Violation:** Viewed as proof that "unperformed experiments have no results."

### 2. Everett (Many-Worlds)
**Explanation:** Rejects **Single Outcomes**; arguably preserves **Locality**.
- **Mechanism:** Uses the **Deutsch-Hayden descriptor formalism**. Information about correlations is stored locally in Heisenberg operators but is "locally inaccessible" until branches interact.
- **Born Rule:** Derived via **Decision Theory** (rational agents) or **Envariance** (symmetry in decoherence).
- **Bell Violation:** An artifact of an observer being restricted to a single branch; the global state is local and unitary.

### 3. Bohmian Mechanics (Pilot-Wave)
**Explanation:** Rejects **Locality**; preserves **Realism**.
- **Mechanism:** The velocity of particle 1 $\dot{\mathbf{Q}}_1$ depends instantaneously on the position of particle 2 $\mathbf{Q}_2$ via the non-local wave function $\psi(\mathbf{q}_1, \dots, \mathbf{q}_n, t)$.
- **Born Rule:** Derived from the **Quantum Equilibrium Hypothesis** ($P = |\psi|^2$) using a subquantum H-theorem (Valentini).
- **Bell Violation:** Explicit non-locality in the configuration-space dynamics.

### 4. GRW (Spontaneous Collapse)
**Explanation:** Rejects **Locality** and **Linearity**.
- **Mechanism:** Spontaneous "hits" act on the multi-particle wave function. A hit on particle 1 instantaneously localizes the entangled partner (particle 2) via the projection $L_1(x)\psi$.
- **Born Rule:** Axiomatic; the jump probability is explicitly defined as proportional to the squared amplitude.
- **Bell Violation:** Physical, stochastic action-at-a-distance.

## Existing Results to Leverage

### Established Results (DO NOT RE-DERIVE)

| Result                    | Exact Form          | Source                       | How to Use           |
| ------------------------- | ------------------- | ---------------------------- | -------------------- |
| CHSH Bound                | $|S| \leq 2$        | Bell (1964) / CHSH (1969)    | Benchmark limit      |
| QM Bell Prediction        | $S = 2\sqrt{2}$     | Standard QM                  | Target violation     |
| Fine's Theorem            | Joint Distribution Equiv | Fine (1982)              | Relate Bell to Joint Prob |
| Mermin's GHZ Proof        | $+1 = -1$           | Mermin (1990)                | All-or-nothing check |

### Relevant Prior Work

| Paper/Result | Authors   | Year   | Relevance      | What to Extract                      |
| ------------ | --------- | ------ | -------------- | ------------------------------------ |
| GHZ Paradox  | Greenberger et al. | 1989 | Stronger Bell test | 3-particle state structure |
| MWI Locality | Deutsch & Hayden | 2000 | Everettian proof | Heisenberg descriptor logic |
| H-Theorem    | Valentini | 1991 | Bohmian relaxation | Proof of $P \to |\psi|^2$ |

## Computational Tools

| Tool          | Purpose        | Why Standard         |
| ------------- | -------------- | -------------------- |
| **SymPy**     | Symbolic calculation of CHSH violation and GHZ operators | Exact symbolic verification |
| **QuTiP**     | Simulating entanglement evolution and partial traces | High-performance numerics |
| **Custom MC** | Stochastic Monte Carlo for GRW "hits" | Required for GRW time-evolution |

## Validation Strategies

### Internal Consistency Checks
- **Conservation of Energy/Momentum:** In GRW, spontaneous hits slightly violate energy conservation; check if $\Delta E$ is within limits.
- **Continuity Equation:** In Bohmian mechanics, verify that the guidance equation satisfies $\partial_t P + \nabla \cdot (P \mathbf{v}) = 0$ for $P = |\psi|^2$.
- **Unitary Trace:** Verify that all MWI branching maintains $\sum |c_i|^2 = 1$.

### Known Limits and Benchmarks
- **Large Separation Limit:** Correlations should fall off as expected (or remain for EPR pairs).
- **Locality Limit:** If entanglement is zero, all interpretations must satisfy Bell's inequality ($S \leq 2$).

## Common Pitfalls

### Pitfall 1: Confusing Non-locality with FTL Communication
**What goes wrong:** Assuming that Bell violation implies faster-than-light signaling (superluminal information transfer).
**Avoidance:** Explicitly demonstrate the **No-Communication Theorem** $\text{Tr}_B(\rho_{AB})$ for all interpretations.

### Pitfall 2: Contextuality in Bohmian Mechanics
**What goes wrong:** Treating spin measurements as "pre-existing values" in Bohmian mechanics.
**Avoidance:** Clarify that "spin" is not a primitive property in Bohmian mechanics; outcomes are determined by the interaction of the particle position with the magnetic field gradient (contextuality).

## Level of Rigor
**Required for this phase:** **Controlled Approximation / Mathematical Proof**.
We need to derive the contradiction (GHZ) and the violation (CHSH) for each formalism with algebraic precision.

## Sources

### Primary (HIGH confidence)
- **Bell, J. S. (1964).** "On the Einstein Podolsky Rosen paradox." *Physics*, 1, 195.
- **Deutsch, D., & Hayden, P. (2000).** "Information Flow in Entangled Quantum Systems." *Proc. Roy. Soc. Lond. A*, 456, 1759.
- **Greenberger, D. M., et al. (1989).** "Going Beyond Bell’s Theorem." *Kluwer Academic*.
- **Mermin, N. D. (1990).** "Quantum mysteries revisited." *Am. J. Phys.*, 58, 731.

### Secondary (MEDIUM confidence)
- **Valentini, A. (1991).** "Signal locality, uncertainty, and the subquantum H-theorem." *Phys. Lett. A*, 156.
- **Wallace, D. (2012).** *The Emergent Multiverse*. Oxford University Press. (For MWI Born Rule).

## Metadata
**Confidence breakdown:**
- Mathematical framework: HIGH
- Standard approaches: HIGH
- Computational tools: MEDIUM (GRW needs custom scripts)
- Validation strategies: HIGH

**Research date:** 2026-03-15
**Valid until:** 2030
