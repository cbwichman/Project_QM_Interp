# Notation and Conventions: QM Interpretations Comparison

## Overview

- **Subfield**: Quantum Mechanics Foundations
- **Scope**: Phase 03: Technical Comparison
- **Effective Date**: 2026-04-01

## Spacetime Conventions

| Category | Choice | Rationale |
|----------|--------|-----------|
| **Metric Signature** | (+, -, -, -) (mostly-minus) | Standard for technical QM/QFT comparison (Peskin & Schroeder) |
| **Coordinate System**| Cartesian | Standard for foundational derivations |
| **Index Notation** | Greek: 0..3 (spacetime), Latin: 1..3 (spatial) | Standard convention |
| **Levi-Civita Sign** | epsilon^0123 = +1 | Consistent with mostly-minus metric |

## Quantum Conventions

| Category | Choice | Rationale |
|----------|--------|-----------|
| **Natural Units** | hbar = c = 1 | Simplifies technical comparison between QM/QFT |
| **Fourier Convention**| Physics asymmetric (2pi in dk) | f(x) = \int dk/(2pi) f_tilde(k) e^{ikx} |
| **Commutation** | [x_i, p_j] = i hbar delta_ij | Canonical commutation relations |
| **State Normalization**| <psi|psi> = 1 (unity) | Standard for interpretation analysis |
| **Spin Basis** | z-axis | Standard quantization axis |

## Field and Interaction Conventions

| Category | Choice | Rationale |
|----------|--------|-----------|
| **Gauge Choice** | Lorenz | Standard for relativistic consistency in QFT |
| **Regularization** | Dimensional | Default for gauge-invariant regularization |
| **Renormalization** | MS-bar | Standard for perturbative QFT comparisons |
| **Coupling** | e_positive | e > 0, electron charge is -e |
| **Time Ordering** | Dyson | Standard T-product for Green's functions |
| **Generator Normalization** | trace_half | Tr(Ta Tb) = 1/2 delta_ab |
| **Covariant Derivative** | D = partial + i e A | Consistent with q = -e and P&S convention |
| **Gamma Matrices** | Dirac | Dirac-Pauli basis for non-relativistic limits |
| **Creation/Annihilation** | Normal Ordered | Standard operator ordering |

## Test Values

| Convention | Test | Expected Result |
|-----------|------|-----------------|
| Metric signature (+,-,-,-) | On-shell timelike 4-momentum p^mu = (E, **0**) | p^2 = p_mu p^mu = +E^2 |
| Fourier: f(x) = \int dk/(2pi) f_tilde(k) e^{ikx} | FT[delta(x)] | = 1 |
| Natural units hbar = c = 1 | Energy of photon with frequency omega | E = omega |
| Commutation [x, p] = i hbar | Action on wavefunction | (xp - px)psi = i hbar psi |
| State normalization | Norm of discrete state | \sum |c_n|^2 = 1 |
| Covariant Derivative | [D_mu, D_nu] for electron | -ie F_mu_nu |
| Gamma Matrices | (gamma^0)^2 | I |

## Factor Registry

| Factor Source | Value | Convention Pair |
|--------------|-------|-----------------|
| 2pi in Fourier | 2pi in dk measure | Fourier + normalization |
| i in Commutation | +i | [x, p] = i hbar |
| Trace Factor | 1/2 | Generator normalization |

## Symbol Glossary

| Symbol | Description | Units |
| ------ | ----------- | ----- |
| psi | Wavefunction | [L]^-3/2 |
| H | Hamiltonian | [E] |
| tau_d | Decoherence time | [T] |
| X_B | Bohmian particle position | [L] |
| lambda | GRW collapse frequency | [T]^-1 |
| a | GRW localization width | [L] |

## Reference Convention Maps

| Source | Convention Map | Notes |
|--------|----------------|-------|
| Bell (1964) | NRQM: explicit hbar | Standard NRQM foundations |
| Everett (1957) | NRQM/QFT hybrid | Units often kept explicit |
| Maudlin (1995) | Qualitative / Formal | Logical consistency focus |
| Peskin & Schroeder | QFT standard | Primary reference for Phase 03 technical details |

## Locked Conventions Snapshot

- `metric_signature`: "mostly-minus"
- `fourier_convention`: "2pi_in_dk"
- `natural_units`: "hbar=c=1"
- `coordinate_system`: "Cartesian"
- `state_normalization`: "normalized_to_unity"
- `commutation_convention`: "canonical"
- `index_positioning`: "Greek: 0..3, Latin: 1..3"
- `levi_civita_sign`: "epsilon_0123 = +1"
- `spin_basis`: "z-axis"
- `gauge_choice`: "Lorenz"
- `regularization_scheme`: "dimensional_regularization"
- `renormalization_scheme`: "MS-bar"
- `coupling_convention`: "e_positive"
- `time_ordering`: "Dyson"
- `generator_normalization`: "trace_half"
- `covariant_derivative_sign`: "plus_ieA"
- `gamma_matrix_convention`: "Dirac"
- `creation_annihilation_order`: "normal_ordered"
