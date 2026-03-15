# Quantum Mechanics Mathematical Framework

% ASSERT_CONVENTION: natural_units=natural, metric_signature=mostly-minus, fourier_convention=2pi_in_dk, state_normalization=normalized_to_unity, commutation_convention=canonical, coordinate_system=Cartesian, index_positioning=Greek: 0..3, Latin: 1..3, levi_civita_sign=epsilon_0123 = +1

## 1. Standard Quantum Mechanics Axioms

Following standard NRQM (Non-Relativistic Quantum Mechanics) formalism in Dirac notation.

### Axiom 1: Hilbert Space and State Representation
The state of a quantum system is represented by a normalized vector (ray) $|\psi\rangle$ in a complex Hilbert space $\mathcal{H}$.
- For a single particle in 3D: $\mathcal{H} = L^2(\mathbb{R}^3)$.
- For a multi-particle system: $\mathcal{H} = \mathcal{H}_1 \otimes \mathcal{H}_2 \otimes \dots \otimes \mathcal{H}_N$.

**Normalization:**
$$ \langle \psi | \psi \rangle = 1 $$

### Axiom 2: Observables
Physical observables are represented by linear Hermitean operators $A$ acting on $\mathcal{H}$.
- $A = A^\dagger$.
- Eigenvalues $a_n$ are real and represent possible measurement outcomes.

### Axiom 3: Unitary Evolution (Schrödinger Equation)
The time evolution of a closed quantum system is governed by the linear Schrödinger equation:
$$ i \hbar \frac{\partial}{\partial t} |\psi(t)\rangle = H |\psi(t)\rangle $$
where $H$ is the Hamiltonian operator (the observable for total energy).
In natural units ($\hbar = 1$):
$$ i \frac{\partial}{\partial t} |\psi(t)\rangle = H |\psi(t)\rangle \implies |\psi(t)\rangle = e^{-iHt} |\psi(0)\rangle $$
The evolution operator $U(t) = e^{-iHt}$ is unitary ($U^\dagger U = I$), preserving the norm of $|\psi\rangle$.

### Axiom 4: The Born Rule
The probability of obtaining eigenvalue $a_n$ when measuring observable $A$ on state $|\psi\rangle$ is:
$$ P(a_n) = |\langle a_n | \psi \rangle|^2 = \langle \psi | P_n | \psi \rangle $$
where $P_n = |a_n\rangle\langle a_n|$ is the projector onto the eigenspace of $a_n$.

### Axiom 5: Wavefunction Collapse (Projection Postulate)
If a measurement of $A$ yields outcome $a_n$, the state immediately after measurement is the normalized projection:
$$ |\psi\rangle \to \frac{P_n |\psi\rangle}{\sqrt{\langle \psi | P_n | \psi \rangle}} $$

---

## 2. Verification of Axioms

### Dimensional Analysis
- **Wavefunction $[\psi]$**: For a single particle in position space, $\int |\psi(x)|^2 d^3x = 1$. Since $d^3x$ has dimensions $[L]^3$, $|\psi|^2$ must have dimensions $[L]^{-3}$, so $[\psi] = [L]^{-3/2}$.
- **Hamiltonian $[H]$**: Energy dimension. In SI: $[M L^2 T^{-2}]$. In natural units ($\hbar=c=1$): $[M]$.
- **Born Rule Probability**: $P(a_n) = |\langle a_n | \psi \rangle|^2$. Since states are normalized, probabilities are dimensionless.

### Unitarity Check
The evolution operator $U(t) = e^{-iHt}$.
$$ U^\dagger(t) = (e^{-iHt})^\dagger = e^{iH^\dagger t} = e^{iHt} $$ (since $H=H^\dagger$)
$$ U^\dagger U = e^{iHt} e^{-iHt} = e^{0} = I $$
Normalization check:
$$ \langle \psi(t) | \psi(t) \rangle = \langle \psi(0) | U^\dagger U | \psi(0) \rangle = \langle \psi(0) | I | \psi(0) \rangle = 1 $$
Unitarity is preserved.
