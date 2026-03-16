import qutip as qt
import numpy as np
import matplotlib.pyplot as plt
import os

# Set publication-quality style
plt.style.use('bmh')  # Using a standard style that looks decent
plt.rcParams.update({
    "font.family": "serif",
    "font.size": 10,
    "axes.labelsize": 12,
    "legend.fontsize": 10,
    "xtick.labelsize": 10,
    "ytick.labelsize": 10,
    "text.usetex": False, # Setting to False since TeX is not available
})

# Parameters
gamma = 0.1  # Decoherence rate
times = np.linspace(0, 50, 500)

# Qubit Operators
sz = qt.sigmaz()

# Initial State: Superposition |+> = (|0> + |1>) / sqrt(2)
psi0 = (qt.basis(2, 0) + qt.basis(2, 1)).unit()

# Hamiltonian: H_S = 0 (focus on pure dephasing)
H = 0 * sz

# Collapse Operator for Dephasing
c_ops = [np.sqrt(gamma) * sz]

# Solve Lindblad Master Equation
result = qt.mesolve(H, psi0, times, c_ops)

# Compute Purity and Off-diagonal term
states = result.states
purity = [(rho * rho).tr().real for rho in states]
rho01 = [np.abs(rho.full()[0, 1]) for rho in states]

# Plotting
fig, ax = plt.subplots(figsize=(6, 4))
ax.plot(times, purity, label=r"Purity $\text{Tr}(\rho^2)$", linewidth=2)
ax.plot(times, rho01, label=r"Coherence $|\rho_{01}|$", linestyle='--', linewidth=2)
ax.set_xlabel("Dimensionless Time $t$")
ax.set_ylabel("Value")
ax.set_title("Decoherence-Induced Purity Decay and Branching")
ax.legend(loc='best')
ax.grid(True, linestyle=':', alpha=0.6)

# Ensure directory exists
os.makedirs("paper/figures", exist_ok=True)
save_path = "paper/figures/purity_decay.pdf"
plt.savefig(save_path, bbox_inches='tight')
print(f"Publication figure saved to {save_path}")
