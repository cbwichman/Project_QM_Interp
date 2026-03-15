# Bohmian Non-locality and GRW Spontaneous Collapse Mechanisms

<!-- ASSERT_CONVENTION: natural_units=natural, metric_signature=mostly-minus, fourier_convention=physics -->

This derivation explores the technical mechanisms of non-locality in Bohmian mechanics and GRW spontaneous collapse, focusing on their consistency with Bell's results.

## Part 1: Bohmian Guidance and Non-local Trajectories

### 1.1 The 2-Particle Wavefunction

In Bohmian mechanics, the state is described by a wavefunction $\psi(\mathbf{q}_1, \mathbf{q}_2, t)$ and actual particle positions $(\mathbf{X}_1(t), \mathbf{X}_2(t))$. For an entangled state of two spin-1/2 particles, the wavefunction is a spinor in the configuration space.

Let $\psi(x_1, x_2, t)$ be the spatial part. For a Bell singlet state in a Stern-Gerlach setup, we consider the spin components. The total wavefunction is:

$$ \Psi(x_1, x_2, t) = \frac{1}{\sqrt{2}} \left( \phi_+(x_1, t) \uparrow_1 \phi_-(x_2, t) \downarrow_2 - \phi_-(x_1, t) \downarrow_1 \phi_+(x_2, t) \uparrow_2 \right) $$

where $\phi_\pm$ are wave packets moving in the Stern-Gerlach fields.

### 1.2 The Non-local Guidance Equation

The velocity of particle 1 is given by the ratio of the probability current to the probability density:

$$ \dot{\mathbf{X}}_1(t) = \mathbf{v}_1(\mathbf{X}_1, \mathbf{X}_2, t) = \frac{\mathbf{j}_1}{\rho} = \frac{\hbar}{m_1} \text{Im} \left( \frac{\Psi^\dagger \nabla_1 \Psi}{\Psi^\dagger \Psi} \right) \bigg|_{\mathbf{x}_1=\mathbf{X}_1, \mathbf{x}_2=\mathbf{X}_2} $$

Substituting the entangled wavefunction $\Psi$:

$$ \Psi^\dagger \Psi = \frac{1}{2} \left( |\phi_+(x_1)|^2 |\phi_-(x_2)|^2 + |\phi_-(x_1)|^2 |\phi_+(x_2)|^2 \right) $$

(Assuming spatial overlap $\phi_+ \cdot \phi_- \approx 0$ after some time).

The current $\mathbf{j}_1$:

$$ \mathbf{j}_1 = \frac{\hbar}{m_1} \text{Im} \left[ \frac{1}{2} \left( \phi_+^* \nabla \phi_+ |\phi_-|^2 + \phi_-^* \nabla \phi_- |\phi_+|^2 \right) \right] $$

Crucially, the velocity $\mathbf{v}_1$ depends on $\mathbf{X}_2$ through the terms $|\phi_\pm(x_2)|^2$. If particle 2 is measured and its position $\mathbf{X}_2$ enters one of the packets (say $\phi_-$), the velocity of particle 1 is immediately influenced by which packet particle 2 is in, even before a "measurement" is completed in the standard QM sense.

### 1.3 Analytical Non-locality

The non-locality is "hidden" in the configuration space $\mathcal{Q} = \mathbb{R}^3 \times \mathbb{R}^3$. Because the wavefunction is defined on $\mathcal{Q}$, the gradient with respect to $x_1$ evaluated at $(X_1, X_2)$ carries the information of $X_2$ to the guidance of particle 1.

This dependence is instantaneous: a change in the potential $V_2$ affecting $\Psi$ immediately changes $\nabla_1 \Psi$ everywhere in configuration space, and thus changes $\dot{\mathbf{X}}_1$.

## Part 2: GRW Spontaneous Collapse

### 2.1 The Stochastic Jump Process

The Ghirardi-Rimini-Weber (GRW) theory proposes that each particle in a system is subject to spontaneous, random localization "hits". For a wavefunction $\Psi(\mathbf{x}_1, \dots, \mathbf{x}_N, t)$, the evolution consists of:
1. Linear, unitary Schrodinger evolution between hits.
2. Sudden, non-unitary localization hits: $\Psi \to \frac{L_i(\mathbf{q}) \Psi}{\|L_i(\mathbf{q}) \Psi\|}$
where $L_i(\mathbf{q})$ is a Gaussian localization operator on particle $i$ at position $\mathbf{q}$.

### 2.2 Instantaneous Localization and Bell Tests

For an entangled singlet state $\Psi = \frac{1}{\sqrt{2}} (\phi_1(x_1)\phi_0(x_2) - \phi_0(x_1)\phi_1(x_2))$, where $\phi_1$ and $\phi_0$ are spatially separated packets:

If particle 1 undergoes a hit at position $q \approx 1$ (near the packet $\phi_1$), the localization operator $L_1(q)$ effectively picks out the $\phi_1(x_1)$ component and suppresses the $\phi_0(x_1)$ component.

Because the state is entangled, the localization of particle 1 *instantaneously* localizes particle 2 into the state $\phi_0(x_2)$, since the term $\phi_0(x_1)\phi_1(x_2)$ is suppressed. The state collapses to a product state:
$$ \Psi \xrightarrow{\text{hit on 1}} \phi_1(x_1) \phi_0(x_2) $$

This physical collapse occurs spontaneously, without any observer. In a Bell test, if a hit occurs before the measurement, the entanglement is destroyed and the correlation becomes local. However, for a sufficiently low hit rate (as in standard GRW), the entanglement is preserved for microscopic systems long enough to observe CHSH violations.

### 2.3 Non-locality Mechanism

The non-locality in GRW is manifest in the *jump rule*: the probability of a hit on particle $i$ at position $\mathbf{q}$ depends on the *full* configuration-space wavefunction $\Psi$. Consequently, a hit on one particle instantaneously updates the "available" states for all other entangled particles across arbitrary distances.
