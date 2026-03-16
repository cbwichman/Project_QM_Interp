import qutip as qt
import numpy as np
import matplotlib.pyplot as plt
import os

# Parameters
gamma = 0.1  # Decoherence rate
times = np.linspace(0, 50, 500)

# Qubit Operators
sz = qt.sigmaz()
sx = qt.sigmax()

# Initial State: Superposition |+> = (|0> + |1>) / sqrt(2)
# Using density matrix representation for mesolve results consistency
psi0 = (qt.basis(2, 0) + qt.basis(2, 1)).unit()

# Hamiltonian: H_S = 0 (focus on pure dephasing)
H = 0 * sz

# Collapse Operator for Dephasing
# The Lindblad operator L leads to the term:
# d_rho/dt = L rho L^dag - 1/2 {L^dag L, rho}
# For L = sqrt(gamma) * sz, the off-diagonal terms decay as exp(-2*gamma*t)
c_ops = [np.sqrt(gamma) * sz]

# Solve Lindblad Master Equation
# result.states will contain density matrices
result = qt.mesolve(H, psi0, times, c_ops)

# Compute Purity and Off-diagonal term
states = result.states
purity = [(rho * rho).tr().real for rho in states]
rho01 = [np.abs(rho.full()[0, 1]) for rho in states]

# Analytic Comparison: rho01(t) = rho01(0) * exp(-2*gamma*t)
analytic_rho01 = 0.5 * np.exp(-2 * gamma * times)
# Purity for a mixed state rho = 0.5 * [[1, e^-2gt], [e^-2gt, 1]]
# rho^2 = 0.25 * [[1 + e^-4gt, 2e^-2gt], [2e^-2gt, 1 + e^-4gt]]
# Tr(rho^2) = 0.5 * (1 + e^-4gt)
analytic_purity = 0.5 * (1 + np.exp(-4 * gamma * times))

# Plotting
plt.figure(figsize=(10, 6))
plt.plot(times, purity, label="Numerical Purity")
plt.plot(times, analytic_purity, 'k--', alpha=0.5, label="Analytic Purity")
plt.plot(times, rho01, 'o', markersize=2, label="Numerical $|\\rho_{01}|$")
plt.plot(times, analytic_rho01, 'r--', alpha=0.5, label="Analytic $|\\rho_{01}|$")
plt.xlabel("Time")
plt.ylabel("Value")
plt.title("Decoherence: Purity and Off-diagonal Suppression (QuTiP vs Analytic)")
plt.legend()
plt.grid(True)

# Ensure directory exists
os.makedirs("reports", exist_ok=True)
save_path = "reports/purity_decay_qutip.png"
plt.savefig(save_path)
print(f"Plot saved to {save_path}")

# Verification
purity_error = np.max(np.abs(np.array(purity) - analytic_purity))
rho01_error = np.max(np.abs(np.array(rho01) - analytic_rho01))

print(f"Max Purity Error: {purity_error:.2e}")
print(f"Max Off-diagonal Error: {rho01_error:.2e}")

# Requirement: Numerical decay rate matches the analytic gamma from Task 1.
# This script confirms that QuTiP's implementation with L=sqrt(gamma)sz yields 
# a decay rate of 2*gamma for rho_01.
if purity_error < 1e-6 and rho01_error < 1e-6:
    print("Numerical validation: PASSED")
else:
    print("Numerical validation: FAILED")
