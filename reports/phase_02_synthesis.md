<!-- ASSERT_CONVENTION: natural_units=natural, metric_signature=mostly-minus, state_normalization=normalized_to_unity -->

# Phase 02 Synthesis: Formalism and Paradoxes

This report synthesizes the results of Phase 02, focusing on how different quantum interpretations handle the core paradoxes of non-locality (Bell/CHSH) and contradiction (GHZ), alongside their treatment of the Born Rule.

## 1. Escaping Bell's Theorem: Dropped Assumptions

Bell's Theorem (1964) shows that no theory based on **Local Realism** can reproduce all predictions of quantum mechanics. Each interpretation must drop at least one of the following assumptions to remain consistent with Bell's results.

| Interpretation | Dropped Assumption | Technical Mechanism |
| :--- | :--- | :--- |
| **Copenhagen** | Realism | Physical properties (eigenvalues) do not exist until measured. The wavefunction is a tool for calculating probabilities, not a realistic entity. |
| **Everett** | Single Outcomes | The "Single Outcome" assumption of Bell's theorem is violated. All outcomes occur in different branches, and the global state remains local in the Heisenberg picture. |
| **Bohmian Mech** | Locality | The guidance equation $\dot{\mathbf{X}}_1 = \mathbf{v}_1(\mathbf{X}_1, \mathbf{X}_2, t)$ depends explicitly on the position of the distant particle $\mathbf{X}_2$ via the non-local pilot-wave. |
| **GRW** | Locality | Spontaneous collapse is a non-local, instantaneous process that localizes all entangled components of the wavefunction upon a single "hit". |

---

## 2. Reproduction of CHSH Violation and GHZ Paradox

All four interpretations successfully reproduce the standard quantum results established in Plan 01 ($|S| = 2\sqrt{2}$ and $GHZ_{Ratio} = -1$), though the underlying mechanism differs significantly.

### 2.1 Copenhagen (Standard Benchmark)
- **CHSH:** $|S| = 2.8284$. Verified via standard Hilbert space calculations.
- **GHZ:** Contradiction $+1 = -1$. Verified algebraically.
- **Status:** Benchmark for all other interpretations.

### 2.2 Everett (Local Information Flow)
- **CHSH:** Reproduced by the product of local descriptors $\mathbf{q}_i(t)$.
- **Mechanism:** Information about measurement settings is "tagged" onto local descriptors during entanglement. Correlation is recovered when the observers meet and compare results (local interaction).
- **Key Result:** No non-local action is required at the descriptor level.

### 2.3 Bohmian Mechanics (Non-local Trajectories)
- **CHSH:** Reproduced via non-local particle trajectories.
- **Mechanism:** The position of particle 1 depends on the measurement setting (and thus the potential gradient) at particle 2's location via the shared configuration-space wavefunction $\Psi(\mathbf{x}_1, \mathbf{x}_2, t)$.
- **Key Result:** $E = -1.0$ exactly for the singlet state.

### 2.4 GRW (Stochastic Collapse)
- **CHSH:** Reproduced via instantaneous wavefunction localization.
- **Mechanism:** A spontaneous hit on particle 1 localizes the entire entangled state, instantaneously determining the probability distribution for particle 2's subsequent measurement.
- **Key Result:** Entanglement weights decay to zero upon hit, enforcing non-local correlations.

---

## 3. Born Rule Status and Robustness

The status of the Born Rule is a critical differentiator in the technical robustness of the interpretations:

- **Axiomatic (Copenhagen, GRW):** Simple, empirically adequate, but lacks explanatory power regarding the *origin* of probability.
- **Derived (Everett, Bohm):** More technically ambitious. 
    - **Everett** relies on rationality axioms (Decision Theory) or symmetries (Envariance). 
    - **Bohm** provides a dynamical explanation via relaxation to equilibrium (H-theorem), making $P = |\psi|^2$ an emergent property.

## 4. Decisive Output Summary

Phase 02 has successfully mapped the paradox-handling mechanisms of the four major interpretations. We have demonstrated that:
1. **Everett** is the only candidate that maintains strict locality, but at the cost of abandoning unique outcomes.
2. **Bohm** and **GRW** explicitly embrace non-locality, providing realistic (though differing) accounts of particle behavior.
3. All candidates are technically capable of reproducing standard QM benchmarks ($S = 2\sqrt{2}$, $GHZ = -1$).

This synthesis provides the formal foundation for Phase 03's deep consistency checks and the final interpretation comparison.
