# ASSERT_CONVENTION: natural_units=natural, state_normalization=normalized_to_unity, spin_basis=z-axis

import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt

def lindblad_evolution(t, rho_vec, H, L_list):
    """
    Solves the Lindblad Master Equation.
    rho_vec is a 1D complex array of length N^2.
    H is the Hamiltonian matrix.
    L_list is a list of Lindblad operators.
    """
    N = int(np.sqrt(len(rho_vec)))
    rho = rho_vec.reshape((N, N))
    
    # Unitary part
    drho = -1j * (H @ rho - rho @ H)
    
    # Dissipative part
    for L in L_list:
        L_dag = L.conj().T
        drho += L @ rho @ L_dag - 0.5 * (L_dag @ L @ rho + rho @ L_dag @ L)
        
    return drho.flatten()

def compute_purity(rho_vec):
    N = int(np.sqrt(len(rho_vec)))
    rho = rho_vec.reshape((N, N))
    return np.real(np.trace(rho @ rho))

def main():
    # Parameters
    Omega = 1.0  # Qubit frequency
    gamma = 0.1  # Decoherence rate
    T_max = 20.0
    dt = 0.1
    t_span = (0, T_max)
    t_eval = np.arange(0, T_max, dt)

    # Operators
    sigma_z = np.array([[1, 0], [0, -1]], dtype=complex)
    sigma_x = np.array([[0, 1], [1, 0]], dtype=complex)
    H = 0.5 * Omega * sigma_x  # Hamiltonian in x-basis to show non-trivial pointer basis
    L = np.sqrt(gamma) * sigma_z  # Dephasing in z-basis

    # Initial state: |+>_x state (eigenstate of sigma_x)
    # rho(0) = 1/2 (I + sigma_x)
    rho0 = 0.5 * (np.eye(2) + sigma_x)
    rho0_vec = rho0.flatten()

    # Solve
    sol1 = solve_ivp(lindblad_evolution, t_span, rho0_vec, t_eval=t_eval, args=(H, [L]), method='RK45')
    
    # Test with double gamma
    gamma2 = 2 * gamma
    L2 = np.sqrt(gamma2) * sigma_z
    sol2 = solve_ivp(lindblad_evolution, t_span, rho0_vec, t_eval=t_eval, args=(H, [L2]), method='RK45')

    # Analysis
    purities1 = np.array([compute_purity(rho_t) for rho_t in sol1.y.T])
    purities2 = np.array([compute_purity(rho_t) for rho_t in sol2.y.T])
    
    # Purity of 1/2(I + e^(-2gt)sigma_x) is 1/4( (1+e^-2gt)^2 + (1-e^-2gt)^2 ) = 1/2(1 + e^-4gt)
    # So P(t) - 0.5 = 0.5 * e^(-4 gamma t)
    # Log(P(t) - 0.5) = Log(0.5) - 4 gamma t
    # Slope should be -4 gamma
    
    mask1 = purities1 > 0.501
    slope1 = np.polyfit(sol1.t[mask1], np.log(purities1[mask1] - 0.5), 1)[0]
    
    mask2 = purities2 > 0.501
    slope2 = np.polyfit(sol2.t[mask2], np.log(purities2[mask2] - 0.5), 1)[0]
    
    print(f"\nDecoherence Scaling Check:")
    print(f"Gamma = {gamma}: Slope = {slope1:.4f} (Expected: {-4*gamma:.4f})")
    print(f"Gamma = {gamma2}: Slope = {slope2:.4f} (Expected: {-4*gamma2:.4f})")
    print(f"Ratio: {slope2/slope1:.2f} (Expected: 2.00)")

    # Plotting
    plt.figure(figsize=(10, 6))
    plt.plot(sol1.t, purities1, label=f'Purity (gamma={gamma})')
    plt.plot(sol2.t, purities2, label=f'Purity (gamma={gamma2})')
    plt.axhline(0.5, color='r', linestyle='--', label='Minimal Purity (Mixed)')
    plt.xlabel('Time (t)')
    plt.ylabel('Purity P(t)')
    plt.title('Decoherence of a Qubit in a Dephasing Environment')
    plt.legend()
    plt.grid(True)
    plt.savefig('reports/purity_decay.png')
    
    # Extract Pointer Basis
    # The pointer basis is the basis in which the system becomes diagonal.
    # We look at the long-time state.
    rho_final = sol1.y[:, -1].reshape((2, 2))
    eigenvals, eigenvecs = np.linalg.eigh(rho_final)
    
    print("Final Density Matrix:")
    print(rho_final)
    print("\nFinal Eigenvalues (Purity check):", eigenvals)
    print("\nPointer Basis (Eigenvectors of final rho):")
    print(eigenvecs)
    
    # Verification checks
    trace_final = np.trace(rho_final)
    print(f"\nTrace Preservation: Tr(rho_final) = {trace_final}")
    
    if np.all(eigenvals >= -1e-10):
        print("Positivity Check: Passed")
    else:
        print("Positivity Check: Failed")

if __name__ == "__main__":
    main()
