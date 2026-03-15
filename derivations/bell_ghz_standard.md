# Standard Quantum Mechanical Baseline: CHSH and GHZ

**ASSERT_CONVENTION: natural_units=natural, state_normalization=normalized_to_unity, bell_state=|psi_-> = 1/sqrt(2)(|01> - |10>)**

## 1. CHSH Inequality Violation

### Symbolic Derivation

We consider a pair of qubits in the Bell singlet state:
$$ |\psi_-\rangle = \frac{1}{\sqrt{2}}(|01\rangle - |10\rangle) $$

The expectation value of joint measurements along directions $\hat{a}$ and $\hat{b}$ (parameterized by angles $\theta_a$ and $\theta_b$ in the x-z plane) is:
$$ E(\theta_a, \theta_b) = \langle \psi_- | (\vec{\sigma}_1 \cdot \hat{a}) \otimes (\vec{\sigma}_2 \cdot \hat{b}) | \psi_- \rangle $$
where $\vec{\sigma}_1 \cdot \hat{a} = \sigma_z \cos \theta_a + \sigma_x \sin \theta_a$.

Calculation yields:
$$ E(\theta_a, \theta_b) = -\cos(\theta_a - \theta_b) $$

The CHSH parameter $S$ is defined as:
$$ S = E(a, b) - E(a, b') + E(a', b) + E(a', b') $$

Using the optimal angles $\theta_a = 0, \theta_b = \pi/4, \theta_{a'} = \pi/2, \theta_{b'} = 3\pi/4$:
- $E(0, \pi/4) = -\cos(-\pi/4) = -1/\sqrt{2}$
- $E(0, 3\pi/4) = -\cos(-3\pi/4) = 1/\sqrt{2}$
- $E(\pi/2, \pi/4) = -\cos(\pi/4) = -1/\sqrt{2}$
- $E(\pi/2, 3\pi/4) = -\cos(-\pi/4) = -1/\sqrt{2}$

Summing these terms:
$$ S = -1/\sqrt{2} - 1/\sqrt{2} - 1/\sqrt{2} - 1/\sqrt{2} = -4/\sqrt{2} = -2\sqrt{2} \approx -2.8284 $$

Local realistic theories are bounded by $|S| \leq 2$. The QM result $|S| = 2\sqrt{2}$ violates this by a factor of $\sqrt{2}$.

**Dimensional Verification:** $S$ is a sum of expectation values of products of Pauli matrices, which are dimensionless. Thus $[S] = 1$.

---

## 2. GHZ Paradox

### Symbolic Derivation

We consider the three-qubit GHZ state:
$$ |\Psi_{GHZ}\rangle = \frac{1}{\sqrt{2}}(|000\rangle + |111\rangle) $$

We measure the following observables:
1. $M_1 = \sigma_x \otimes \sigma_y \otimes \sigma_y$
2. $M_2 = \sigma_y \otimes \sigma_x \otimes \sigma_y$
3. $M_3 = \sigma_y \otimes \sigma_y \otimes \sigma_x$
4. $M_4 = \sigma_x \otimes \sigma_x \otimes \sigma_x$

Expectation values for $|\Psi_{GHZ}\rangle$:
- $\langle M_1 \rangle = -1$
- $\langle M_2 \rangle = -1$
- $\langle M_3 \rangle = -1$
- $\langle M_4 \rangle = 1$

In a local realistic theory, each qubit $i$ has definite values $v_i^x, v_i^y \in \{+1, -1\}$. The observables correspond to:
1. $v_1^x v_2^y v_3^y = -1$
2. $v_1^y v_2^x v_3^y = -1$
3. $v_1^y v_2^y v_3^x = -1$

Multiplying these three equations:
$$ (v_1^x v_1^y v_1^y) (v_2^x v_2^y v_2^y) (v_3^x v_3^y v_3^y) = (-1)(-1)(-1) $$
Since $(v_i^y)^2 = 1$:
$$ v_1^x v_2^x v_3^x = -1 $$

However, QM predicts:
$$ \langle \sigma_x \otimes \sigma_x \otimes \sigma_x \rangle = 1 $$

The contradiction $-1 = 1$ is an algebraic paradox showing the incompatibility of local realism and standard quantum mechanics for single-shot measurements.
