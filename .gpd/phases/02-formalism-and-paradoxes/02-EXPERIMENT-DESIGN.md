# Experiment Design: Phase 02 - Formalism and Paradoxes

> **For gpd-executor:** This file contains parameter specifications, convergence criteria, and statistical analysis plans for simulating Bell violations and GHZ paradoxes across Copenhagen, Everett, Bohmian, and GRW interpretations.

## Objective
To numerically and symbolically formulate the EPR paradox, CHSH inequality, and GHZ paradox within four quantum interpretations, verifying their respective mechanisms for handling non-local correlations and the status of the Born Rule.

## Target Quantities

| Quantity | Symbol | Dimensions | Expected Range | Required Accuracy | Validation |
|----------|--------|------------|----------------|-------------------|------------|
| CHSH Parameter | $S$ | dimensionless | $[0, 2\sqrt{2}]$ | $10^{-3}$ | $S \approx 2.828$ at optimal angles |
| GHZ Expectation | $\langle \mathcal{O}_{GHZ} \rangle$ | dimensionless | $\{-1, 1\}$ | Exact (Symbolic) | $+1$ (Local Realism) vs $-1$ (QM) |
| KL Divergence | $D_{KL}$ | dimensionless | $[0, \infty)$ | $10^{-2}$ | $D_{KL} \to 0$ for Bohmian relaxation |
| Energy Drift | $\Delta E / \Delta t$ | Energy/Time | $\geq 0$ | $10^{-4}$ | Small linear growth in GRW |
| Reduced Trace | $\rho_A$ | dimensionless | Trace = 1 | $10^{-6}$ | Independence from $B$ measurement (No-Comm) |

## Control Parameters

| Parameter | Symbol | Range | Sampling | N_points | Rationale |
|-----------|--------|-------|----------|----------|-----------|
| Meas. Angles | $\theta_a, \theta_b, \theta_{a'}, \theta_{b'}$ | $[0, \pi]$ | Grid + Optimization | $16^4$ coarse | Find maximum violation of CHSH |
| GRW Hit Rate | $\lambda_{GRW}$ | scaled $[0.1, 10.0]$ | Logarithmic | 5 | Test sensitivity of entanglement to collapse |
| Localization | $a_{GRW}$ | scaled $[0.1, 1.0]$ | Uniform | 3 | Spatial resolution of GRW hits |
| Bohmian Start | $P(\mathbf{x}, 0)$ | Non-equilibrium | Discrete Dist. | 1000 particles | Test Born Rule derivation (H-theorem) |

## Numerical Parameters and Convergence

| Parameter | Symbol | Values | Expected Order | Convergence Criterion |
|-----------|--------|--------|----------------|----------------------|
| Time Step | $dt$ | $[10^{-2}, 10^{-4}]$ | $p=2$ (RK2/4) | $\Delta S < 10^{-4}$ between refinements |
| MC Samples | $N_{mc}$ | $[10^3, 10^5]$ | $1/\sqrt{N}$ | Statistical error $\sigma_S < 0.01$ |
| Grid Density | $N_{\theta}$ | $16, 32, 64$ | Linear | Extremum stability |
| Descriptor Dim | $d$ | 2 (qubit) | Exact | Hilbert space dimension |

## Grid Specification

### 1. CHSH Optimization Grid
- $\theta_a = 0$ (fixed reference).
- $\theta_{a'}, \theta_b, \theta_{b'}$ sampled in $[0, 2\pi]$.
- Focus on the region around $(\pi/4, \pi/2, 3\pi/4)$ for maximal violation.

### 2. Bohmian Relaxation Grid
- 1D box or harmonic oscillator potential.
- Initial $P(x)$ as a displaced Gaussian.
- Target $|\psi(x)|^2$ as the ground state.

## Statistical Analysis Plan
- **Equilibration:** For Bohmian mechanics, monitor $D_{KL}$ until it reaches a plateau (quantum equilibrium).
- **Production:** $10^5$ samples for GRW and Bohmian trajectory ensembles.
- **Error Estimation:** 
    - **Jackknife:** For the $S$ parameter (ratio of correlated averages).
    - **Flyvbjerg-Petersen:** For time-series data (energy drift).
- **Statistical Tests:** $\chi^2$ test to verify if the outcome distribution matches $|\psi|^2$ predictions.

## Expected Scaling
- **CHSH:** $S(\theta) \sim \cos(\theta_a - \theta_b)$ type correlations.
- **GRW:** Entanglement decay rate $\Gamma \propto \lambda_{GRW} \cdot (\Delta x / a)^2$ for small separations.
- **Bohm:** Relaxation $D_{KL}(t) \sim e^{-kt}$ (exponential approach to equilibrium).

## Computational Cost Estimate

| Run Type | N_points | System Size | Steps/Samples | Est. Time/Point | Total Time |
|----------|----------|-------------|---------------|-----------------|------------|
| CHSH Sweep | 1000 | 2 qubits | N/A | 0.1s | 2 min |
| GHZ Symbolic | 1 | 3 qubits | N/A | 5s | 5s |
| Bohm Traj. | 1000 | 2 particles | 1000 steps | 1s | 17 min |
| GRW MC | 5 rates | 2 particles | $10^4$ steps | 60s | 5 min |
| **Total** | | | | | **~30 min** |

## Execution Order
1. **Symbolic Verification:** Use SymPy to derive the GHZ contradiction and CHSH optimal angles.
2. **Standard QuTiP:** Benchmark CHSH violation ($2\sqrt{2}$) using the Schrödinger picture.
3. **Everettian Locality:** Implement Deutsch-Hayden descriptors in the Heisenberg picture; verify local information flow.
4. **Bohmian Trajectories:** Integrate guidance equations; verify non-locality and Born Rule relaxation.
5. **GRW Stochasticity:** Implement the Monte Carlo "hit" loop; monitor energy drift and $S$ decay.
6. **Cross-Interpretation Report:** Synthesize results into a comparative table of how each interpretation "escapes" Bell's theorem.

## Suggested Task Breakdown (for planner)

| Task | Type | Dependencies | Est. Complexity |
|------|------|-------------|-----------------|
| GHZ Symbolic Algebra | derivation | none | small |
| CHSH Angular Optimization | sim | none | small |
| Deutsch-Hayden Heisenberg Sim | sim | CHSH | medium |
| Bohmian Guidance Integration | sim | none | medium |
| GRW Stochastic Monte Carlo | sim | none | medium |
| Interpretational Synthesis | analysis | all sims | medium |

