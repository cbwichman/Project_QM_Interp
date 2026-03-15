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

---

## 3. The Measurement Problem: Maudlin's Trilemma

Maudlin (1995) identifies the "measurement problem" as a mutual inconsistency between three claims:

1.  **Statement A (Completeness)**: The wavefunction $|\psi\rangle$ provides a complete description of the physical system.
2.  **Statement B (Linearity)**: The wavefunction $|\psi\rangle$ always evolves according to the linear Schrödinger equation (Axiom 3).
3.  **Statement C (Definiteness)**: Measurements always have definite outcomes.

### Formal Proof of Inconsistency

Consider a system $S$ and an apparatus $M$.
The initial state of the system is a superposition of eigenstates $|s_n\rangle$ of some observable $A$:
$$ |\psi_S\rangle = \sum_n c_n |s_n\rangle $$
The initial state of the apparatus is $|M_0\rangle$ ("ready").

If **Statement B** holds, the evolution of the combined system $S + M$ is unitary and linear:
$$ |\Psi_{init}\rangle = |\psi_S\rangle \otimes |M_0\rangle = \left( \sum_n c_n |s_n\rangle \right) \otimes |M_0\rangle $$
$$ |\Psi_{final}\rangle = U |\Psi_{init}\rangle = \sum_n c_n U(|s_n\rangle \otimes |M_0\rangle) = \sum_n c_n (|s_n\rangle \otimes |M_n\rangle) $$
where $|M_n\rangle$ are states where the apparatus indicates outcome $n$.

If **Statement A** holds, $|\Psi_{final}\rangle$ is the *complete* physical description of the system.
However, $|\Psi_{final}\rangle$ is an entangled superposition of different macroscopic outcomes.

If **Statement C** holds, a measurement must result in a *single* definite outcome $n = k$, implying the state should be $|s_k\rangle \otimes |M_k\rangle$.

**Contradiction:**
Since $\sum_n c_n (|s_n\rangle \otimes |M_n\rangle) \neq |s_k\rangle \otimes |M_k\rangle$ for any fixed $k$ (provided at least two $c_n \neq 0$), the three statements are mutually inconsistent.

### Special Case: Schrödinger's Cat
- System: Radioactive atom ($|1\rangle$: not decayed, $|0\rangle$: decayed).
- Apparatus: Cat ($|L\rangle$: live, $|D\rangle$: dead).
- Initial state: $\frac{1}{\sqrt{2}}(|1\rangle + |0\rangle) \otimes |L\rangle$.
- Linear evolution (B): $\frac{1}{\sqrt{2}}(|1\rangle \otimes |L\rangle + |0\rangle \otimes |D\rangle)$.
- If (A) is complete, the cat is neither alive nor dead.
- If (C) is true, we always observe a live or dead cat.
- The inconsistency forces a choice:
    - Deny (A): Hidden variables (e.g., Bohmian mechanics).
    - Deny (B): Wavefunction collapse (e.g., Copenhagen, GRW).
    - Deny (C): Many-worlds (e.g., Everett).
