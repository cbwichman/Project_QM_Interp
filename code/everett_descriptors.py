import numpy as np

# ASSERT_CONVENTION: natural_units=natural, metric_signature=mostly-minus, picture=Heisenberg, descriptors=Deutsch-Hayden

# Pauli matrices
I = np.eye(2)
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.array([[1, 0], [0, -1]])

# Initial descriptors (t=0)
q1x_0 = np.kron(X, I)
q1y_0 = np.kron(Y, I)
q1z_0 = np.kron(Z, I)

q2x_0 = np.kron(I, X)
q2y_0 = np.kron(I, Y)
q2z_0 = np.kron(I, Z)

# Unitaries
# Hadamard on 1
H1 = np.kron(1/np.sqrt(2) * np.array([[1, 1], [1, -1]]), I)

# CNOT (1 control, 2 target)
CNOT = np.array([
    [1, 0, 0, 0],
    [0, 1, 0, 0],
    [0, 0, 0, 1],
    [0, 0, 1, 0]
])

# To reach |psi-> = 1/sqrt(2) * (|01> - |10>) from |00>
# H1 |00> = 1/sqrt(2) * (|00> + |10>)
# CNOT |00>+|10> = |00> + |11>
# X2 (|00> + |11>) = |01> + |10>
# Z1 (|01> + |10>) = |01> - |10>
# Bell singlet unitary
U_ent = np.kron(Z, X) @ CNOT @ H1

# Evolution
def evolve(q, U):
    return U.conj().T @ q @ U

q1x = evolve(q1x_0, U_ent)
q1y = evolve(q1y_0, U_ent)
q1z = evolve(q1z_0, U_ent)

q2x = evolve(q2x_0, U_ent)
q2y = evolve(q2y_0, U_ent)
q2z = evolve(q2z_0, U_ent)

# 1. Verify Reduced Density Matrix (Expectation values)
psi = np.array([1, 0, 0, 0]) # Reference state |00>

def expect(q, state):
    return np.real(np.vdot(state, q @ state))

print(f"Expectation 1: {expect(q1x, psi)}, {expect(q1y, psi)}, {expect(q1z, psi)}")
print(f"Expectation 2: {expect(q2x, psi)}, {expect(q2y, psi)}, {expect(q2z, psi)}")

# 2. Verify Locality: Remote operation on 1 does not affect 2
theta_a = np.pi/4
R1 = np.kron(np.cos(theta_a/2) * I - 1j * np.sin(theta_a/2) * Z, I)

q2x_after_a = evolve(q2x, R1)
print(f"Locality Check (Diff): {np.linalg.norm(q2x - q2x_after_a)}")

# 3. CHSH Correlation recovery
# Angles for maximal violation
a = 0
a_prime = np.pi/2
b = np.pi/4
b_prime = 3*np.pi/4

def rot_q(q_vec, theta):
    # Rotation in X-Z plane: cos(theta)Z + sin(theta)X
    return np.cos(theta)*q_vec[2] + np.sin(theta)*q_vec[0]

q1 = [q1x, q1y, q1z]
q2 = [q2x, q2y, q2z]

def E(angle_a, angle_b):
    qa = rot_q(q1, angle_a)
    qb = rot_q(q2, angle_b)
    # Correlation is <Psi| qa * qb |Psi>
    val = expect(qa @ qb, psi)
    return val

E_ab = E(a, b)
E_abp = E(a, b_prime)
E_apb = E(a_prime, b)
E_apbp = E(a_prime, b_prime)

print(f"E(a, b) = {E_ab}")
print(f"E(a, b') = {E_abp}")
print(f"E(a', b) = {E_apb}")
print(f"E(a', b') = {E_apbp}")

S = E_ab - E_abp + E_apb + E_apbp
print(f"CHSH S = {abs(S)}")
print(f"Target = {2 * np.sqrt(2)}")
