# Everettian Locality: Deutsch-Hayden Descriptor Formalism

% ASSERT_CONVENTION: natural_units=natural, metric_signature=mostly-minus, picture=Heisenberg, descriptors=Deutsch-Hayden

## Objective
Demonstrate the locality of information flow in Everettian mechanics using the Deutsch-Hayden (DH) Heisenberg-picture descriptor formalism for an EPR setup.

## 1. Formalism Overview
In the Deutsch-Hayden formalism (Deutsch & Hayden, 2000), a system of $n$ qubits is described by $3n$ "descriptors" $\{\mathbf{q}_{i,x}(t), \mathbf{q}_{i,y}(t), \mathbf{q}_{i,z}(t)\}_{i=1}^n$. 

### Initial Descriptors (t=0)
At $t=0$, the descriptors are defined as:
$$ \mathbf{q}_{i,\alpha}(0) = \underbrace{I \otimes \dots \otimes I}_{i-1} \otimes \sigma_\alpha \otimes \underbrace{I \otimes \dots \otimes I}_{n-i} $$
where $\sigma_\alpha$ is the Pauli matrix $\alpha \in \{x, y, z\}$.

### Unitary Evolution
The descriptors evolve according to the Heisenberg picture:
$$ \mathbf{q}_{i,\alpha}(t) = U^\dagger(t) \mathbf{q}_{i,\alpha}(0) U(t) $$
The state of the system is fixed as the reference state $|\Psi\rangle$, typically $|00\dots0\rangle$.

## 2. EPR Setup
Consider two qubits, 1 (Alice) and 2 (Bob).

### Initial State
Reference state: $|\Psi\rangle = |00\rangle$.
Initial descriptors:
$$ \mathbf{q}_{1,\alpha}(0) = \sigma_\alpha \otimes I $$
$$ \mathbf{q}_{2,\alpha}(0) = I \otimes \sigma_\alpha $$

### Entanglement Process
To create the Bell state $|\Psi^-\rangle = \frac{1}{\sqrt{2}}(|01\rangle - |10\rangle)$, we apply a sequence of local and entangling gates:
1. $H_1$: Hadamard on qubit 1.
2. $CNOT_{12}$: CNOT with qubit 1 as control and 2 as target.
3. $Z_1, X_2$: Local gates to rotate to $|\Psi^-\rangle$.

Let $U_{ent}$ be the total unitary. 
$$ \mathbf{q}_i(t_{ent}) = U_{ent}^\dagger \mathbf{q}_i(0) U_{ent} $$

### Locality Analysis
A unitary $U$ acting on a set of qubits $\mathcal{S}$ only affects the descriptors of qubits in $\mathcal{S}$. 
Specifically, if $U$ is a gate on qubit 1, then:
$$ \mathbf{q}_{1}(t) = U^\dagger \mathbf{q}_1(0) U $$
$$ \mathbf{q}_{2}(t) = I \otimes \mathbf{q}_2(0) = \mathbf{q}_2(0) $$
The descriptors of qubit 2 remain strictly unchanged by any operation on qubit 1.

## 3. Local Information and Correlations
In the DH formalism, "correlations" are not stored in a non-local state vector but are embedded in the descriptors. 

### Local Observables
A local observable at site $i$, $A_i = \sum \alpha_k \mathbf{q}_{i,k}$, has expectation value:
$$ \langle A_i \rangle = \langle \Psi | A_i(t) | \Psi \rangle $$
Because $A_i(t)$ only depends on local descriptors and descriptors of systems it has interacted with, its expectation value is locally determined.

### Bell Correlations
The CHSH correlation $E(a, b) = \langle \Psi | (\mathbf{a} \cdot \mathbf{q}_1(t)) (\mathbf{b} \cdot \mathbf{q}_2(t)) | \Psi \rangle$ involves the *product* of descriptors. Even if $\mathbf{q}_1$ and $\mathbf{q}_2$ are separated, their evolution has "tagged" them with information about the entanglement interaction.

## 4. Verification
### Descriptor Locality
For the EPR pair, if Alice performs a measurement at angle $\theta_a$ (a local rotation $R(\theta_a)$ followed by a $Z$-descriptor check), Bob's descriptors $\mathbf{q}_2$ are mathematically invariant under Alice's choice of $\theta_a$. 

### Reduced Density Matrix
The reduced density matrix $\rho_i$ for qubit $i$ can be reconstructed from the descriptors:
$$ \rho_i = \frac{1}{2} \left( I + \sum_\alpha \langle \Psi | \mathbf{q}_{i,\alpha}(t) | \Psi \rangle \sigma_\alpha \right) $$
For the Bell singlet $|\Psi^-\rangle$, $\langle \mathbf{q}_{i,\alpha} \rangle = 0$ for all $\alpha$, yielding $\rho_i = I/2$ (maximally mixed), consistent with standard QM.

## Conclusion
Information flow is strictly local. Non-locality is an artifact of the state-vector representation; in the Heisenberg descriptor picture, all changes propagate via local interactions.
