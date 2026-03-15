
import numpy as np
import math

# ASSERT_CONVENTION: natural_units=natural, state_normalization=normalized_to_unity, bell_state=|psi_-> = 1/sqrt(2)(|01> - |10>)

def run_chsh_benchmark():
    # 1. Construct the 2-qubit Bell singlet state |psi_-> = 1/sqrt(2) (|01> - |10>)
    # |0> = [1, 0]^T, |1> = [0, 1]^T
    up = np.array([1, 0], dtype=complex)
    down = np.array([0, 1], dtype=complex)
    
    # |01> = |0> (x) |1>
    up_down = np.kron(up, down)
    # |10> = |1> (x) |0>
    down_up = np.kron(down, up)
    
    psi_minus = (up_down - down_up) / math.sqrt(2)
    
    # Pauli matrices
    sigma_x = np.array([[0, 1], [1, 0]], dtype=complex)
    sigma_z = np.array([[1, 0], [0, -1]], dtype=complex)
    identity = np.eye(2, dtype=complex)
    
    # 2. Measurement operator along unit vector n = (sin theta, 0, cos theta)
    def get_sigma_n(theta):
        return math.sin(theta) * sigma_x + math.cos(theta) * sigma_z
    
    # Expectation value E(a, b) = <psi| sigma_a (x) sigma_b |psi>
    def compute_E(theta_a, theta_b):
        op_a = get_sigma_n(theta_a)
        op_b = get_sigma_n(theta_b)
        op = np.kron(op_a, op_b)
        # <psi| op |psi>
        expect = np.vdot(psi_minus, op @ psi_minus)
        return expect.real
    
    # 3. Sweep angles to find max S
    a = 0
    a_p = math.pi / 2
    b = math.pi / 4
    b_p = 3 * math.pi / 4
    
    E_ab = compute_E(a, b)
    E_abp = compute_E(a, b_p)
    E_apb = compute_E(a_p, b)
    E_apbp = compute_E(a_p, b_p)
    
    S = E_ab - E_abp + E_apb + E_apbp
    
    print(f"E(a, b)   = {E_ab:.6f}")
    print(f"E(a, b')  = {E_abp:.6f}")
    print(f"E(a', b)  = {E_apb:.6f}")
    print(f"E(a', b') = {E_apbp:.6f}")
    print(f"CHSH S    = {S:.6f}")
    
    S_max_theory = 2 * math.sqrt(2)
    diff = abs(abs(S) - S_max_theory)
    print(f"Theory |S| = {S_max_theory:.6f}")
    print(f"Difference = {diff:.6e}")
    
    assert diff < 1e-6, f"CHSH violation {abs(S)} deviates from theory {S_max_theory}"
    
    # 4. Verify no-communication theorem
    # rho = |psi><psi|
    rho = np.outer(psi_minus, psi_minus.conj())
    
    # Partial trace over qubit 2 to get rho_1
    # rho is 4x4. Qubit 1 is first 2 dims, Qubit 2 is next 2 dims.
    # rho_1 = sum_j <j_2| rho |j_2>
    rho_1 = np.zeros((2, 2), dtype=complex)
    for j in range(2):
        # Basis for qubit 2
        basis_j = np.zeros(2)
        basis_j[j] = 1
        # Projector I (x) |j><j|
        proj = np.kron(identity, np.outer(basis_j, basis_j))
        # rho_1 += Tr_2(proj @ rho)
        # More simply:
        # rho_1_ik = sum_j rho_{ij, kj} where indices are (q1, q2)
        for i in range(2):
            for k in range(2):
                rho_1[i, k] += rho[i*2 + j, k*2 + j]
                
    print("\nReduced density matrix rho_1:")
    print(rho_1)
    
    # Verify it is identity/2
    expected_rho1 = 0.5 * identity
    rho_diff = np.linalg.norm(rho_1 - expected_rho1)
    print(f"Norm of (rho_1 - I/2) = {rho_diff:.6e}")
    assert rho_diff < 1e-10, "No-communication theorem violation suspected (rho_1 is not I/2)"
    
    # Also verify that <sigma_a (x) I> is independent of b
    def compute_A(theta_a, theta_b):
        op_a = get_sigma_n(theta_a)
        op = np.kron(op_a, identity)
        expect = np.vdot(psi_minus, op @ psi_minus)
        return expect.real
    
    A1 = compute_A(a, b)
    A2 = compute_A(a, b_p)
    print(f"<sigma_a (x) I> at b: {A1:.6f}")
    print(f"<sigma_a (x) I> at b': {A2:.6f}")
    assert abs(A1 - A2) < 1e-15, "Local expectation value depends on distant setting!"

if __name__ == "__main__":
    run_chsh_benchmark()
