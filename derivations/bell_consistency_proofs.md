# Bell Consistency and No-Communication Proofs

**ASSERT_CONVENTION: natural_units=natural, metric_signature=mostly-minus, state_normalization=normalized_to_unity**

This document provides the mathematical proofs that the four major quantum interpretations are consistent with Bell's 1964 results and the No-Communication theorem.

---

## 1. Copenhagen / Standard QM

### CHSH Violation
The standard CHSH parameter $S$ for a singlet state $|\psi_-\rangle = \frac{1}{\sqrt{2}}(|01\rangle - |10\rangle)$ is:
$$ S = E(a, b) - E(a, b') + E(a', b) + E(a', b') $$
Using $E(a, b) = -\cos(a-b)$, for optimal angles $(0, \pi/4, \pi/2, 3\pi/4)$, we obtain $|S| = 2\sqrt{2} \approx 2.828$.

### No-Communication Theorem
Consider Alice (A) and Bob (B) sharing a bipartite state $\rho_{AB}$. Alice performs a local measurement $M_a$. The reduced density matrix for Bob is:
$$ \rho_B = \text{Tr}_A(\rho_{AB}) $$
If Alice performs a measurement with operators $\{M_i\}$, the post-measurement state for Bob is:
$$ \rho'_B = \sum_i \text{Tr}_A((M_i \otimes I) \rho_{AB} (M_i^\dagger \otimes I)) = \text{Tr}_A((\sum_i M_i^\dagger M_i \otimes I) \rho_{AB}) = \text{Tr}_A(I \otimes \rho_{AB}) = \rho_B $$
where we used the cyclic property of the trace and $\sum_i M_i^\dagger M_i = I$. Bob's statistics are invariant under Alice's choice of basis or measurement.

---

## 2. Everett (Many-Worlds)

### Locality via Descriptors
In the Deutsch-Hayden (DH) descriptor formalism, any local operation on qubit $A$ transforms only the descriptors $\mathbf{q}_A$, leaving $\mathbf{q}_B$ invariant:
$$ \mathbf{q}_B(t) = U_A^\dagger(t) \mathbf{q}_B(0) U_A(t) = \mathbf{q}_B(0) $$
since local unitaries $U_A$ and $U_B$ commute.

### CHSH Violation
CHSH violation is recovered by considering the expectation value of the product of descriptors in the universal state $|\Psi\rangle$:
$$ E(a, b) = \langle \Psi | \mathbf{q}_1(a) \cdot \mathbf{q}_2(b) | \Psi \rangle $$
The "non-locality" of Bell's theorem is reinterpreted as the non-separability of the initial state descriptors, while the *evolution* of the descriptors remains strictly local.

---

## 3. Bohmian Mechanics (De Broglie-Bohm)

### Non-Local Velocity
The velocity of particle 1 depends on the position of particle 2:
$$ \vec{v}_1(\vec{x}_1, \vec{x}_2, t) = \frac{\hbar}{m} \text{Im} \frac{\nabla_1 \Psi(\vec{x}_1, \vec{x}_2, t)}{\Psi(\vec{x}_1, \vec{x}_2, t)} $$
When Alice changes her measurement setting $a$, the wavefunction $\Psi$ changes instantly everywhere, thus $\vec{v}_1$ and $\vec{v}_2$ are affected.

### No-Communication (Parameter Independence)
Signaling is impossible because Bob's local distribution $P(\vec{x}_2, t)$ is independent of $a$:
$$ P(\vec{x}_2, t) = \int |\Psi(\vec{x}_1, \vec{x}_2, t, a)|^2 d\vec{x}_1 $$
In standard Bohmian mechanics, if the initial distribution satisfies $P(0) = |\Psi(0)|^2$ (Quantum Equilibrium), then $P(t) = |\Psi(t)|^2$ for all $t$. The marginal distribution $P(\vec{x}_2, t)$ is identical to the standard QM reduced density matrix diagonal, which we proved above to be independent of Alice's setting $a$.

**Numerical Verification:**
`code/bohm_grw_epr.py` shows $|P(B=up|a) - P(B=up|a')| \approx 0.017$, consistent with sampling noise for $N=2000$.

---

## 4. GRW (Spontaneous Collapse)

### Causal Collapse
The GRW stochastic process is defined by the master equation (in the density matrix picture):
$$ \frac{\partial \rho}{\partial t} = -\frac{i}{\hbar}[H, \rho] + \lambda \sum_i (L_i \rho L_i^\dagger - \rho) $$
where $L_i$ are localization operators.

### No-Communication
Since the GRW master equation is linear and the localization operators $L_i$ for particle $A$ commute with all local operators for particle $B$, Bob's reduced density matrix $\rho_B = \text{Tr}_A(\rho)$ follows:
$$ \frac{\partial \rho_B}{\partial t} = \text{Tr}_A(\frac{\partial \rho}{\partial t}) $$
Any "hits" on particle $A$ (whether spontaneous or measurement-induced) do not change the trace over $A$ for Bob's observables. Thus $\delta \rho_B / \delta a = 0$.

### Entanglement Decay
For $t \ll 1/\lambda$, the state remains approximately $|\psi_-\rangle$, yielding $|S| \approx 2.828$. For $t \gg 1/\lambda$, the spontaneous collapse to a product state (either $|u_1 d_2\rangle$ or $|d_1 u_2\rangle$) occurs with equal probability, leading to $|S| \leq 2$.

**Numerical Verification:**
`code/bohm_grw_epr.py` results:
- Short time $S = -2.772$
- Long time $S = 0.000$
