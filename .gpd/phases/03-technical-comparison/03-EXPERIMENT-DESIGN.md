# Experiment Design: Technical Comparison of QM Interpretations

> **For gpd-executor:** This file contains parameter specifications, convergence criteria, and statistical analysis plans. Use these when executing computational tasks in this phase.

## Objective
To numerically evaluate and compare the technical consistency of Copenhagen, Everett, Bohmian, and GRW interpretations. The focus is on verifying that all recover standard QM observables (Bell violations) while satisfying causality (No-Communication) and explaining the emergence of classicality (Decoherence).

## Target Quantities
| Quantity | Symbol | Dimensions | Expected Range | Required Accuracy | Validation |
|----------|--------|------------|----------------|-------------------|------------|
| CHSH Parameter | $S$ | dimensionless | $[0, 2\sqrt{2}]$ | $10^{-4}$ | Standard QM Bell violation |
| Purity | $P = \text{Tr}(\rho_s^2)$ | dimensionless | $[0.5, 1.0]$ | $10^{-5}$ | $1.0$ for pure, $0.5$ for maximally mixed (qubit) |
| Decoherence Rate | $\Gamma$ | $[T]^{-1}$ | $[0, 100]$ | $5\%$ | Match analytical $\Gamma = 2\gamma m k_B T / \hbar^2$ for Caldeira-Leggett |
| Causality Deviation | $\delta \rho$ | dimensionless | $\sim 0$ | $10^{-12}$ | No-Communication Theorem ($\delta \rho = 0$) |
| Bohmian Correlation | $C_{Bohm}$ | dimensionless | $[-1, 1]$ | $1\%$ | Match $\langle \sigma_1 \sigma_2 \rangle$ from wavefunction |
| GRW Purity Decay | $P_{GRW}(t)$ | dimensionless | $[0.5, 1.0]$ | $1\%$ | Match $\exp(-\lambda t)$ for simple collapse models |

## Control Parameters
| Parameter | Symbol | Range | Sampling | N_points | Rationale |
|-----------|--------|-------|----------|----------|-----------|
| Coupling Strength | $\gamma$ | $[0, 1.0]$ | Logarithmic | 10 | Spans from unitary to Zeno-like regime |
| Env. Temperature | $T$ | $[0, 10]$ | Uniform | 5 | Tests thermal vs vacuum decoherence |
| GRW Hit Rate | $\lambda$ | $[10^{-16}, 10^{-2}]$ | Logarithmic | 10 | Spans physical ($\sim 10^{-16}$) to simulation-visible rates |
| Bell Angle | $\theta$ | $[0, \pi]$ | Uniform | 16 | Maps out the CHSH violation curve |

## Numerical Parameters and Convergence
| Parameter | Symbol | Values | Expected Order | Convergence Criterion |
|-----------|--------|--------|----------------|----------------------|
| Timestep | $dt$ | $[0.1, 0.05, 0.025, 0.0125]$ | $p=2$ (RK2) | Relative change $< 10^{-4}$ |
| Env. Modes | $N$ | $[10, 20, 40, 80, 160]$ | $O(1/N)$ | $P(t)$ asymptotic convergence |
| Trajectories | $N_{traj}$ | $[10^3, 10^4, 10^5]$ | $O(1/\sqrt{N})$ | Statistical error $\sigma < 0.01$ |
| Grid Spacing | $\Delta x$ | $[0.2, 0.1, 0.05]$ | $O(\Delta x^2)$ | Wavepacket normalization preservation |

## Grid Specification
1. **Bell-CHSH Sweep**: Standard QM, Everett (descriptors), Bohmian (trajectories), and GRW (stochastic collapse). 16 angles for $\theta$, fixed system size (2 qubits).
2. **Decoherence Study**: Qubit coupled to Bosonic bath ($N=100$). Sweep $\gamma$ (10 points) and $T$ (5 points).
3. **Causality Check**: Two spatially separated qubits. Apply local unitary $U(t)$ to Qubit A. Measure $\rho_B$. Test for all interpretations.

## Statistical Analysis Plan
- **Equilibration**: For decoherence, ensure the environment reaches thermal equilibrium before coupling (if not using zero-T vacuum).
- **Production**: $10^5$ samples for Bohmian/GRW to reach $1\%$ precision on correlations.
- **Error estimation**: Jackknife resampling for CHSH parameter $S$ computed from stochastic trajectories.
- **Statistical tests**: Chi-squared test to verify that Bohmian/GRW results are statistically indistinguishable from Copenhagen for local observables.

## Expected Scaling
- **Decoherence**: $\tau_d \propto 1/\gamma T$.
- **GRW Collapse**: Mean time to collapse $\tau_c = 1/(N \lambda)$ where $N$ is number of particles.
- **Bohmian**: Computational cost scales as $O(N_{traj} \times \text{Volume} / \Delta x^d)$.

## Computational Cost Estimate
| Run Type | N_points | System Size | Steps/Samples | Est. Time/Point | Total Time |
|----------|----------|-------------|---------------|-----------------|------------|
| CHSH Sweep | 16 | 2 qubits | $10^5$ samples | 10s | 3 min |
| Decoherence | 50 | Qubit + 100 modes | 1000 steps | 20s | 15 min |
| Bohmian EPR | 5 | 2 particles | $10^4$ steps | 120s | 10 min |
| GRW Sweep | 10 | 2 particles | 5000 steps | 60s | 10 min |
| **Total** | | | | | **~1 hour** |

## Execution Order
1. **Phase 3.1: Bell Baseline**: Validate CHSH recovery in all four frameworks using current code (`chsh_standard_qutip.py`, `everett_descriptors.py`, `bohm_grw_epr.py`).
2. **Phase 3.2: Decoherence Scaling**: Implement the spin-boson model in QuTiP. Measure $P(t)$ vs $\gamma, T$.
3. **Phase 3.3: Causality Stress Test**: Perform the remote-action test on GRW and Bohmian code to confirm no superluminal signaling.
4. **Phase 3.4: Preferred Basis Emergence**: Identify the pointer basis by diagonalizing $\rho_s(t)$ in the strong coupling limit.

## Suggested Task Breakdown (for planner)

| Task | Type | Dependencies | Est. Complexity |
|------|------|-------------|-----------------|
| `sim-bell-consistency` | sim | none | medium |
| `sim-decoherence-einselection` | sim | none | medium |
| `validate-no-communication` | validate | `sim-bell-consistency` | small |
| `analysis-technical-ranking` | analysis | all | medium |
