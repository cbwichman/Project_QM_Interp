<!-- ASSERT_CONVENTION: natural_units=natural, metric_signature=mostly-minus, state_normalization=normalized_to_unity -->

# Born Rule Status Mapping

This document formalizes the status of the Born Rule (probability $P = |\psi|^2$) across major quantum interpretations, distinguishing between its role as an axiom and its emergence as a derived result.

## 1. Copenhagen Interpretation
**Status:** Axiomatic

The Born Rule is a fundamental postulate of the standard formalism, often integrated with the projection postulate.

**Postulate:**
Given a quantum state $|\psi\rangle$ and an observable $A$ with spectral decomposition $A = \sum_i a_i |a_i\rangle\langle a_i|$, the probability of obtaining eigenvalue $a_i$ upon measurement is:
$$ P(a_i) = |\langle a_i | \psi \rangle|^2 $$

**Logic:**
Empirical necessity. The theory provides the amplitudes $\langle a_i | \psi \rangle$; the transition to probabilities requires an external rule that is not contained within the unitary Schrödinger evolution.

---

## 2. Everett (Many-Worlds)
**Status:** Derived (or attempted derivation)

Everettian mechanics aims to derive the Born Rule from the unitary evolution of the universal wavefunction $|\Psi\rangle$ alone, without adding collapse or external postulates.

### 2.1 Decision Theory (Deutsch-Wallace)
**Mechanism:**
Based on the work of David Deutsch and David Wallace, the derivation uses decision theory to argue that a rational agent in an Everettian universe must weight branches by their squared amplitudes $|\psi_i|^2$ when making choices.

**Assumption:**
Rationality axioms (e.g., ordering, transitivity, continuity) and the "Equivalence" principle (agents don't care about branch identity, only branch weight).

### 2.2 Envariance (Zurek)
**Mechanism:**
"Environment-assisted invariance." For an entangled state $|\psi\rangle_{SE} = \sum_i \alpha_i |s_i\rangle|e_i\rangle$, if a local unitary $U_S$ on the system can be undone by a unitary $U_E$ on the environment such that the global state is invariant, then the probabilities associated with states $|s_i\rangle$ and $|s_j\rangle$ with $|\alpha_i| = |\alpha_j|$ must be equal.

**Assumption:**
Probabilities are determined by the physical state (envariance) and are additive.

---

## 3. Bohmian Mechanics
**Status:** Derived (Relaxation to Equilibrium)

In Bohmian mechanics, the particles have definite positions $X(t)$, and $P = |\psi|^2$ is a special distribution known as "Quantum Equilibrium."

**Mechanism: Valentini's H-theorem**
Similar to the H-theorem in classical statistical mechanics, Valentini showed that for any initial distribution $P(\mathbf{x}, 0)$, the quantity:
$$ H = \int P \ln \left( \frac{P}{|\psi|^2} \right) d\mathbf{x} $$
monotonically decreases (or remains constant) under the guidance equation. This implies that $P$ relaxes toward $|\psi|^2$.

**Assumption:**
The universe began in (or reached) a state of quantum equilibrium. Initial non-equilibrium $P \neq |\psi|^2$ is possible but unobserved in current experiments.

---

## 4. GRW (Spontaneous Collapse)
**Status:** Axiomatic (Jump Law)

GRW replaces the Schrödinger equation with a stochastic process where the wavefunction undergoes spontaneous localization ("jumps").

**Mechanism:**
A jump on particle $i$ at position $\mathbf{x}$ occurs with a probability density:
$$ P_i(\mathbf{x}) = \langle \psi | L_i^\dagger(\mathbf{x}) L_i(\mathbf{x}) | \psi \rangle $$
where $L_i(\mathbf{x})$ is a localization operator (Gaussian):
$$ L_i(\mathbf{x}) = \left( \frac{\alpha}{\pi} \right)^{3/4} \exp \left( -\frac{\alpha}{2} (\hat{q}_i - \mathbf{x})^2 \right) $$

**Logic:**
The Born Rule is "built-in" to the stochastic law that governs the collapse. In the limit of narrow localization ($\alpha \to \infty$), $L_i^\dagger L_i \to \delta(\hat{q}_i - \mathbf{x})$, and the jump probability density recovers the standard $|\psi|^2$ distribution.

---

## Technical Summary Table

| Interpretation | Born Rule Status | Key Mechanism | Supporting Assumption |
| :--- | :--- | :--- | :--- |
| **Copenhagen** | Axiom | Projection Postulate | Empirical Adequacy |
| **Everett** | Derived | Decision Theory / Envariance | Rationality / Symmetry |
| **Bohm** | Derived | Quantum H-theorem | Equilibrium Hypothesis |
| **GRW** | Axiom | Jump Probability Law | Stochastic Dynamics |
