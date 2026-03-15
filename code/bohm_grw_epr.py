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

def simulate_grw_epr():
    """
    Simulate GRW spontaneous collapse for two entangled particles.
    Initial state: \Psi = 1/sqrt(2) * (phi1(x1)phi0(x2) - phi0(x1)phi1(x2))
    """
    
    # Parameters
    hbar = 1.0
    sigma = 0.5
    a_grw = 0.5 # Localization width
    lambda_grw = 1.0 # Hit rate per particle
    
    def phi_gauss(x, x0, s):
        return (1.0 / (2 * np.pi * s**2)**0.25) * np.exp(-(x - x0)**2 / (4 * s**2))

    # We represent the wavefunction as a sum of two terms: c1 * phi_a(x1) * phi_b(x2) + c2 * phi_c(x1) * phi_d(x2)
    # Initially: c1=1/sqrt(2), a=1, b=-1, c=-1, d=1
    state = {
        'c': np.array([1.0/np.sqrt(2), -1.0/np.sqrt(2)]),
        'x1': np.array([1.0, -1.0]),
        'x2': np.array([-1.0, 1.0]),
        's1': np.array([sigma, sigma]),
        's2': np.array([sigma, sigma])
    }

    def normalize(state):
        # Calculate norm squared: sum_i sum_j ci* cj * <phi_i1|phi_j1> * <phi_i2|phi_j2>
        norm_sq = 0
        n = len(state['c'])
        for i in range(n):
            for j in range(n):
                # Overlap of Gaussians: <phi(x0, s) | phi(x1, s)>
                # assuming s is same for now to simplify
                # integral dx exp(-(x-x0)^2/4s^2) exp(-(x-x1)^2/4s^2) / sqrt(2pi s^2)
                # = exp(-(x0-x1)^2 / 8s^2)
                overlap1 = np.exp(-(state['x1'][i] - state['x1'][j])**2 / (4 * (state['s1'][i]**2 + state['s1'][j]**2))) * np.sqrt(2 * state['s1'][i] * state['s1'][j] / (state['s1'][i]**2 + state['s1'][j]**2))
                overlap2 = np.exp(-(state['x2'][i] - state['x2'][j])**2 / (4 * (state['s2'][i]**2 + state['s2'][j]**2))) * np.sqrt(2 * state['s2'][i] * state['s2'][j] / (state['s2'][i]**2 + state['s2'][j]**2))
                norm_sq += np.conj(state['c'][i]) * state['c'][j] * overlap1 * overlap2
        
        state['c'] = state['c'] / np.sqrt(np.real(norm_sq))
        return state

    def apply_hit(state, particle_idx, q_hit):
        # Operator L_i(q) = exp(-(xi - q)^2 / 2a^2) / (a sqrt(2pi))
        # When applied to phi(x, x0, s), it results in a new Gaussian
        # phi' ~ exp(-(x-q)^2/2a^2) exp(-(x-x0)^2/4s^2)
        # = exp( - [ 2s^2(x-q)^2 + a^2(x-x0)^2 ] / 4s^2 a^2 )
        # New center x' = (2s^2 q + a^2 x0) / (2s^2 + a^2)
        # New width s' = s a / sqrt(2s^2 + a^2)
        # New coefficient has a factor exp(-(q-x0)^2 / (2a^2 + 4s^2))
        
        n = len(state['c'])
        new_c = []
        new_x1 = []
        new_x2 = []
        new_s1 = []
        new_s2 = []
        
        for i in range(n):
            if particle_idx == 1:
                x0 = state['x1'][i]
                s0 = state['s1'][i]
                
                # New parameters
                denom = 2*s0**2 + a_grw**2
                x_new = (2*s0**2 * q_hit + a_grw**2 * x0) / denom
                s_new = s0 * a_grw / np.sqrt(denom)
                
                # Prefactor from Gaussian multiplication
                factor = np.exp(-(q_hit - x0)**2 / (2 * denom))
                
                new_c.append(state['c'][i] * factor)
                new_x1.append(x_new)
                new_s1.append(s_new)
                new_x2.append(state['x2'][i])
                new_s2.append(state['s2'][i])
            else:
                x0 = state['x2'][i]
                s0 = state['s2'][i]
                
                denom = 2*s0**2 + a_grw**2
                x_new = (2*s0**2 * q_hit + a_grw**2 * x0) / denom
                s_new = s0 * a_grw / np.sqrt(denom)
                
                factor = np.exp(-(q_hit - x0)**2 / (2 * denom))
                
                new_c.append(state['c'][i] * factor)
                new_x1.append(state['x1'][i])
                new_s1.append(state['s1'][i])
                new_x2.append(x_new)
                new_s2.append(s_new)
        
        new_state = {
            'c': np.array(new_c),
            'x1': np.array(new_x1),
            'x2': np.array(new_x2),
            's1': np.array(new_s1),
            's2': np.array(new_s2)
        }
        return normalize(new_state)

    # Time evolution
    dt = 0.1
    t_max = 10.0
    t_points = np.arange(0, t_max, dt)
    
    # Track CHSH parameter (simplified: just track concurrence or purity)
    # For this 2-term state, if |c1| -> 1, it's a product state.
    # Concurrence C = 2 * |c1 * c2| * Overlap
    # Wait, CHSH S depends on measurement settings. 
    # Let's just monitor the "Entanglement weight"
    entanglement_history = []
    
    curr_state = normalize(state)
    
    for t in t_points:
        # Prob of hit for particle 1 and 2
        prob_hit = lambda_grw * dt
        
        for p_idx in [1, 2]:
            if np.random.rand() < prob_hit:
                # Choose hit location q
                # Simplified: sample from the current distribution rho(x)
                # rho(x) = sum_i |ci|^2 |phi_i(x)|^2 + interference
                # We sample from one of the centers x_i with prob |ci|^2
                probs = np.abs(curr_state['c'])**2
                probs /= np.sum(probs)
                idx = np.random.choice(len(probs), p=probs)
                if p_idx == 1:
                    q_hit = np.random.normal(curr_state['x1'][idx], curr_state['s1'][idx])
                else:
                    q_hit = np.random.normal(curr_state['x2'][idx], curr_state['s2'][idx])
                
                curr_state = apply_hit(curr_state, p_idx, q_hit)
                print(f"Hit at t={t:.1f} on particle {p_idx} at q={q_hit:.2f}")

        # Measure entanglement: 2 * |c1 * c2| (assuming overlaps are small)
        c1 = curr_state['c'][0]
        c2 = curr_state['c'][1]
        weight = 2 * np.abs(c1 * c2)
        entanglement_history.append(weight)

    print(f"Final Entanglement Weight: {entanglement_history[-1]:.4f}")
    if entanglement_history[-1] < 0.1:
        print("Entanglement significantly decayed due to spontaneous collapse.")
    else:
        print("Entanglement persisted (low hit rate).")
    
    return entanglement_history

if __name__ == "__main__":
    print("--- Bohmian Simulation ---")
    simulate_bohmian_epr()
    print("\n--- GRW Simulation ---")
    simulate_grw_epr()

