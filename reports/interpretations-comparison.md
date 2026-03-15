<!-- ASSERT_CONVENTION: natural_units=natural, metric_signature=mostly-minus, state_normalization=normalized_to_unity -->

# Exhaustive Technical Comparison of Quantum Mechanics Interpretations

This report provides a formal, mathematical comparison of major quantum mechanics interpretations, focusing on their axiomatic foundations, handling of quantum paradoxes, and the measurement problem.

## 1. Unified Mathematical Framework

All major interpretations share a common mathematical core (Hilbert space, operators, Schrödinger equation), but they diverge in their foundational axioms and interpretation of the wavefunction.

| Component | Copenhagen | Everett | Bohmian Mechanics | GRW |
| :--- | :--- | :--- | :--- | :--- |
| **Wavefunction $\psi$** | Probability amplitude | Realistic universal state | Pilot-wave for particles | Realistic state with jumps |
| **Evolution** | Unitary (except collapse) | Strictly Unitary | Strictly Unitary | Stochastic Jump Dynamics |
| **Ontology** | Operational (eigenvalues) | Many-Worlds (branches) | Particles in Config Space | Spontaneous Collapses |
| **Born Rule** | Fundamental Axiom | Derived (Decision Theory) | Derived (Quantum Equilibrium) | Axiomatic Jump Law |

---

## 2. Paradox Handling: Non-Locality and Bell's Theorem

We have formalized the handling of the EPR paradox and Bell's inequalities (CHSH/GHZ) across these interpretations.

### 2.1 Dropped Assumptions in Bell's Theorem
To remain consistent with the maximal CHSH violation $|S| = 2\sqrt{2}$ and the GHZ contradiction $-1 = +1$, each interpretation must drop at least one assumption of local realism.

- **Copenhagen Interpretation**: Drops **Realism**. It denies that physical quantities have definite values independent of measurement.
- **Everettian Mechanics**: Drops **Single Outcomes**. All outcomes occur in separate branches, preserving locality in the Heisenberg picture through local descriptor evolution.
- **Bohmian Mechanics**: Drops **Locality**. The guidance equation is explicitly non-local, depending on the instantaneous positions of all particles via the pilot-wave.
- **GRW Model**: Drops **Locality**. The spontaneous collapse process is an instantaneous, non-local localization of the wavefunction.

### 2.2 Mechanism for Paradox Resolution

| Interpretation | Locality | Realism | Mechanism for Bell Violation |
| :--- | :--- | :--- | :--- |
| **Copenhagen** | Local | Non-Realistic | Wavefunction collapse is non-local but unobservable as a physical process. |
| **Everett** | Strictly Local | Realistic (Branching) | Local information "tagging" on descriptors (Deutsch-Hayden). |
| **Bohm** | Non-Local | Strictly Realistic | Non-local pilot-wave guidance of particles. |
| **GRW** | Non-Local | Stochastic Realism | Instantaneous spontaneous localization hits. |

---

## 3. Born Rule Status

The status of $P = |\psi|^2$ distinguishes interpretations by their explanatory power:

1. **Axiomatic (Copenhagen, GRW):** The Born Rule is a postulate required to bridge the gap between amplitudes and experimental statistics.
2. **Derived (Everett, Bohm):** These interpretations provide a deeper origin for the rule.
   - **Everett** uses decision theory and symmetry (Envariance) to show that racional agents must weigh branches by $|\psi|^2$.
   - **Bohm** uses a relaxation mechanism (Valentini's H-theorem) to show that any initial distribution relaxes toward $|\psi|^2$ (Quantum Equilibrium).

---

## 4. Current Status and Next Steps

Phase 02 has established the formal mechanisms for handling quantum paradoxes and finalized the status of the Born Rule. The project now proceeds to Phase 03 for exhaustive technical consistency checks and a detailed analysis of the preferred basis problem in decoherence.
