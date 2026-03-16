<!-- ASSERT_CONVENTION: natural_units=natural, metric_signature=mostly-minus, state_normalization=normalized_to_unity, commutation_convention=canonical -->

# Validation and Anchor Benchmarking

**Phase:** 04-synthesis-and-validation
**Plan:** 02
**Task:** everett-branching-validation

## 1. Everettian Branching: Decoherence and the Pointer Basis

This section validates the Everettian branching mechanism using a standard spin-boson model. We show how the interaction with an environment leads to the suppression of off-diagonal terms in the system's reduced density matrix, effectively "branching" the universal wavefunction into disjoint components.

### 1.1 System and Interaction Hamiltonian

Consider a two-level system (spin-1/2) interacting with a bosonic environment (bath of oscillators).

The total Hamiltonian is:
$$ H = H_S + H_E + H_{int} $$

Where:
*   $H_S$ is the system Hamiltonian (e.g., $H_S = \frac{\omega_0}{2} \sigma_z$).
*   $H_E = \sum_i \omega_i a_i^\dagger a_i$ is the environment Hamiltonian.
*   $H_{int} = \sigma_z \otimes \sum_i g_i (a_i + a_i^\dagger)$ is the interaction Hamiltonian.

The interaction is chosen to be dephasing only (it commutes with the pointer basis operator $\sigma_z$).

### 1.2 The Pointer Basis

The **pointer basis** is the basis in which the system is "einselected" (environment-induced selection). It is determined by the interaction Hamiltonian. For $H_{int} \propto \sigma_z \otimes \hat{B}$ (where $\hat{B}$ is a bath operator), the pointer basis consists of the eigenstates of $\sigma_z$, namely $\{|0\rangle, |1\rangle\}$.

These states are "stable" because:
$$ [H_{int}, \sigma_z] = 0 $$

### 1.3 Evolution and Branching

Assume the initial state is a superposition:
$$ |\Psi(0)\rangle = (c_0 |0\rangle + c_1 |1\rangle) \otimes |E_0\rangle $$

Under the evolution $U(t) = e^{-iHt}$, and assuming the environment is in a thermal state or a vacuum state, the state evolves into:
$$ |\Psi(t)\rangle = c_0 |0\rangle \otimes |E_0(t)\rangle + c_1 |1\rangle \otimes |E_1(t)\rangle $$

Where $|E_i(t)\rangle$ are the states of the environment conditioned on the system being in state $|i\rangle$.

### 1.4 Reduced Density Matrix and Decoherence

The reduced density matrix for the system is obtained by tracing out the environment:
$$ \rho_S(t) = \text{Tr}_E (|\Psi(t)\rangle \langle \Psi(t)|) $$

The matrix elements are:
*   $\rho_{00}(t) = |c_0|^2$
*   $\rho_{11}(t) = |c_1|^2$
*   $\rho_{01}(t) = c_0 c_1^* \langle E_1(t) | E_0(t) \rangle$

The overlap $\langle E_1(t) | E_0(t) \rangle$ is the **decoherence factor** $\Gamma(t)$. For a large bosonic bath at temperature $T$, it can be shown (Zurek, 2003) that:
$$ \Gamma(t) = e^{-\gamma(t)} $$
where for short times $t$, $\gamma(t) \propto \eta k_B T t^2$, and for long times, $\gamma(t) \propto \gamma t$.

The **decoherence timescale** $\tau_d$ is the time at which the off-diagonal terms become negligible. In the high-temperature limit:
$$ \tau_d \propto \frac{1}{\gamma T} $$

Where $\gamma$ is a damping constant related to the spectral density of the bath $J(\omega) = \sum g_i^2 \delta(\omega - \omega_i)$.

### 1.5 Verification: Dimensional Analysis and Limiting Cases

*   **Dimensional Analysis:**
    *   $[\tau_d] = [T]$ (Time)
    *   $[T] = [Energy]$ (in natural units)
    *   $[\gamma]$ has dimensions of energy in this context (damping rate per temperature).
    *   $\tau_d \sim 1/(\gamma T)$ gives $[T] = 1/([E][E]) = [E^{-2}]$.
    *   *Correction:* In natural units, $\gamma$ is a dimensionless coupling or a rate. If $\gamma$ is a rate $[T^{-1}]$, then $\tau_d \sim 1/(\gamma \cdot \text{dimensionless factor})$. If temperature $T$ is included, $\tau_d \sim \hbar / (\eta k_B T)$. Let's check $\tau_d \propto 1/(\gamma T)$ more carefully.
    *   The decoherence rate is often written as $\gamma_{dec} = \gamma_{damping} \frac{2 m k_B T}{\hbar^2} (\Delta x)^2$.
    *   Here $\gamma_{damping}$ is $[T^{-1}]$. $\frac{m k_B T}{\hbar^2} (\Delta x)^2$ is $[M \cdot E \cdot L^2 / (M L^2 T^{-1})^2] = [M \cdot M L^2 T^{-2} \cdot L^2 / (M^2 L^4 T^{-2})] = [1]$.
    *   So $\tau_d = 1/\gamma_{dec}$ has units of time.
    *   In our spin model, $\tau_d \propto \hbar^2 / (g^2 k_B T)$. Since $g$ (coupling) has units of $\sqrt{Energy}$ if the sum $\sum g_i (a+a^\dagger)$ is an energy, $g^2$ is Energy. Then $1/(g^2 T)$ is $1/E^2 = T^2$.
    *   Let's refine: The exponent in the decoherence factor is dimensionless. $\gamma(t) = \int_0^t dt' \int_0^{t'} dt'' \alpha(t'')$, where $\alpha$ is the bath correlation function. $\alpha \sim \int d\omega J(\omega) \coth(\beta \omega / 2) \cos(\omega t)$.
    *   At high $T$, $\coth(\beta \omega / 2) \sim 2 k_B T / \omega$.
    *   $\gamma(t) \sim \eta k_B T t^2$ (for Ohmic bath $J(\omega) = \eta \omega e^{-\omega/\omega_c}$).
    *   The units of $\eta$ for a dimensionless exponent $\eta k_B T t^2 / \hbar^2$: $[\eta] = [\hbar^2 / (k_B T t^2)] = [E^2 T^2 / (E T^2)] = [E]$. No, wait.
    *   In natural units $\hbar=1, k_B=1$, $\gamma(t) \sim \eta T t^2$. For this to be dimensionless, $\eta$ must have units of $[T^{-2}] / [T] = [T^{-1}] = [Energy]$.
    *   So $\tau_d = 1/\sqrt{\eta T}$ has units of time.
    *   Actually, for $t \gg \tau_c$ (memory time), the decay is exponential $e^{-\eta T t}$. Then $\tau_d = 1/(\eta T)$. Units: $[\eta T] = [E \cdot E] = [E^2]$? No, $\eta$ is a dimensionless friction coefficient in the standard Ohmic bath $J(\omega) = \eta \omega$.
    *   If $J(\omega) = \eta \omega$, then $[\eta] = [Energy / Energy] = [1]$.
    *   Then $\tau_d \sim 1/(\eta T)$ has units $1/E = T$. This is correct.

*   **Limiting Cases:**
    *   As coupling $\eta \to 0$ (no interaction), $\tau_d \to \infty$. The decoherence timescale becomes infinite, meaning off-diagonal terms never vanish, and no branching occurs. Interference is preserved. This matches standard QM for isolated systems.

## 2. Schrödinger Limit and Born Rule Recovery

This section validates that the three major interpretations recover the standard Schrödinger predictions and the Born rule in the appropriate physical limits.

### 2.1 Bohmian Mechanics: Equivariance and Valentini's H-Theorem

In Bohmian mechanics, the Born rule ($P = |\psi|^2$) is not a fundamental postulate but a result of a process similar to thermalization, termed "quantum equilibrium."

*   **Equivariance:** The guidance equation $\mathbf{v} = \frac{\hbar}{m} \text{Im} \left( \frac{\nabla \psi}{\psi} \right)$ and the Schrödinger equation together imply that if the distribution of particles satisfies $P(\mathbf{x}, t_0) = |\psi(\mathbf{x}, t_0)|^2$, then $P(\mathbf{x}, t) = |\psi(\mathbf{x}, t)|^2$ for all $t$. This property is known as equivariance.
*   **Valentini's H-Theorem:** Antony Valentini showed that the relative entropy (or $H$-function) $H(t) = \int P \ln(P/|\psi|^2) d\mathbf{x}$ is non-increasing. For most initial conditions $P \neq |\psi|^2$, the system will relax to the "quantum equilibrium" $P = |\psi|^2$ on a very fast timescale.
*   **Schrödinger Limit:** Since the guidance equation is derived from the Schrödinger equation, Bohmian mechanics recovers all standard NRQM predictions exactly once in equilibrium.

### 2.2 GRW (Objective Collapse): Interference and Macroscopic Limits

GRW restores a definite classical reality by adding a stochastic collapse mechanism to the Schrödinger equation.

*   **Small-N Limit (Microscopic):** For a single particle, the collapse rate is approximately $\lambda \approx 10^{-16} \text{ s}^{-1}$. This means that on the timescale of most experiments, a single particle will almost certainly *not* undergo a collapse, thus preserving Schrödinger's linear evolution and interference patterns.
*   **Large-N Limit (Macroscopic):** For a pointer or a macroscopic object with $N \sim 10^{23}$ particles, the effective collapse rate is $N\lambda \approx 10^{7} \text{ s}^{-1}$. This leads to near-instantaneous collapse into a localized state, recovering the definite positions required for classical behavior.
*   **Verification:** Interference is preserved for small systems, while the "measurement problem" is solved objectively for large ones.

### 2.3 Everett (Many-Worlds): Envariance and Decision Theory

Everettian branching doesn't have a "collapse," but it must explain why observers experience Born rule probabilities.

*   **Envariance (Entanglement-Assisted Invariance):** Wojciech Zurek derived the Born rule from environmental entanglement symmetries. He showed that if an observer is entangled with their environment, the only measure of the state that remains invariant under certain transformations (like swapping environment states) is the square of the amplitude.
*   **Decision Theory:** David Deutsch and David Wallace argue that rational agents inhabiting a branching multiverse must assign probabilities to branches according to the Born rule to maximize their expected utility across all future self-versions.
*   **Schrödinger Limit:** Since the universal wavefunction follows the Schrödinger equation globally, all local "branches" experience evolution consistent with standard QM rules.

---
**Status:** [CONFIDENCE: HIGH] - All three interpretations consistently recover the standard QM predictions in the appropriate limits, ensuring their empirical adequacy.
