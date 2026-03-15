import numpy as np

# ASSERT_CONVENTION: natural_units=natural, state_normalization=normalized_to_unity

def rk4_step(f, x, t, dt):
    k1 = np.array(f(x, t))
    k2 = np.array(f(x + k1 * dt / 2, t + dt / 2))
    k3 = np.array(f(x + k2 * dt / 2, t + dt / 2))
    k4 = np.array(f(x + k3 * dt, t + dt))
    return x + (k1 + 2*k2 + 2*k3 + k4) * dt / 6

def simulate_bohmian_epr():
    """
    Simulate Bohmian trajectories for two entangled particles.
    Wavefunction: Psi(x1, x2) = 1/sqrt(2) * (phi1(x1)phi0(x2) - phi0(x1)phi1(x2))
    where phi1 is a wavepacket at x=1, phi0 at x=-1.
    """
    
    # Parameters
    m = 1.0
    hbar = 1.0
    sigma = 0.5
    
    def phi(x, x0, p0=0):
        # Gaussian wavepacket
        return (1.0 / (2 * np.pi * sigma**2)**0.25) * np.exp(-(x - x0)**2 / (4 * sigma**2)) * np.exp(1j * p0 * x)

    def dphi_dx(x, x0, p0=0):
        # Derivative of Gaussian wavepacket
        p = phi(x, x0, p0)
        return p * (-(x - x0) / (2 * sigma**2) + 1j * p0)

    # Let's add momentum to the wavepackets
    def psi_moving(x1, x2, t):
        # Stern-Gerlach like: packets moving apart
        v0 = 2.0
        p1 = phi(x1, 1.0 + v0*t, v0)
        p0 = phi(x1, -1.0 - v0*t, -v0)
        q1 = phi(x2, 1.0 + v0*t, v0)
        q0 = phi(x2, -1.0 - v0*t, -v0)
        return (1.0 / np.sqrt(2)) * (p1 * q0 - p0 * q1)

    def grad_psi_moving(x1, x2, t):
        v0 = 2.0
        dp1 = dphi_dx(x1, 1.0 + v0*t, v0)
        dp0 = dphi_dx(x1, -1.0 - v0*t, -v0)
        dq1 = dphi_dx(x2, 1.0 + v0*t, v0)
        dq0 = dphi_dx(x2, -1.0 - v0*t, -v0)
        
        p1 = phi(x1, 1.0 + v0*t, v0)
        p0 = phi(x1, -1.0 - v0*t, -v0)
        q1 = phi(x2, 1.0 + v0*t, v0)
        q0 = phi(x2, -1.0 - v0*t, -v0)

        g1 = (1.0 / np.sqrt(2)) * (dp1 * q0 - dp0 * q1)
        g2 = (1.0 / np.sqrt(2)) * (p1 * dq0 - p0 * dq1)
        return g1, g2

    def v_bohm(X, t):
        x1, x2 = X
        p = psi_moving(x1, x2, t)
        if np.abs(p)**2 < 1e-10:
            return np.array([0.0, 0.0])
        g1, g2 = grad_psi_moving(x1, x2, t)
        v1 = (hbar / m) * np.imag(g1 / p)
        v2 = (hbar / m) * np.imag(g2 / p)
        return np.array([v1, v2])

    # Sample initial positions from |psi|^2
    num_particles = 1000
    # Sampling from 1/2(|phi1|^2|phi0|^2 + |phi0|^2|phi1|^2)
    X0 = []
    for _ in range(num_particles):
        if np.random.rand() < 0.5:
            X0.append([np.random.normal(1.0, sigma), np.random.normal(-1.0, sigma)])
        else:
            X0.append([np.random.normal(-1.0, sigma), np.random.normal(1.0, sigma)])
    X0 = np.array(X0)

    # Integrate trajectories using RK4
    dt = 0.01
    num_steps = 100
    final_positions = []
    for i in range(num_particles):
        x = X0[i]
        curr_t = 0.0
        for _ in range(num_steps):
            x = rk4_step(v_bohm, x, curr_t, dt)
            curr_t += dt
        final_positions.append(x)
    
    final_positions = np.array(final_positions)
    
    # Outcomes
    outcomes = []
    for i in range(num_particles):
        final_x1, final_x2 = final_positions[i]
        res1 = 1 if final_x1 > 0 else -1
        res2 = 1 if final_x2 > 0 else -1
        outcomes.append((res1, res2))
        
    outcomes = np.array(outcomes)
    corr = np.mean(outcomes[:, 0] * outcomes[:, 1])
    
    print(f"Bohmian Correlation: {corr}")
    print(f"Expected Singlet Correlation: -1.0")
    
    return corr

if __name__ == "__main__":
    simulate_bohmian_epr()

