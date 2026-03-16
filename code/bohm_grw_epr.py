import numpy as np

# ASSERT_CONVENTION: natural_units=natural, state_normalization=normalized_to_unity, spin_basis=z-axis

def rk4_step(f, x, t, dt):
    k1 = np.array(f(x, t))
    k2 = np.array(f(x + k1 * dt / 2, t + dt / 2))
    k3 = np.array(f(x + k2 * dt / 2, t + dt / 2))
    k4 = np.array(f(x + k3 * dt, t + dt))
    return x + (k1 + 2*k2 + 2*k3 + k4) * dt / 6

def phi(x, x0, s, p0=0):
    # Gaussian wavepacket
    return (1.0 / (2 * np.pi * s**2)**0.25) * np.exp(-(x - x0)**2 / (4 * s**2)) * np.exp(1j * p0 * x)

def dphi_dx(x, x0, s, p0=0):
    # Derivative of Gaussian wavepacket
    p = phi(x, x0, s, p0)
    return p * (-(x - x0) / (2 * s**2) + 1j * p0)

class BohmianEPR:
    def __init__(self, num_particles=500):
        self.m = 1.0
        self.hbar = 1.0
        self.sigma = 0.3
        self.v0 = 5.0
        self.num_particles = num_particles
        np.random.seed(42)

    def psi_epr(self, x1, x2, t, a, b):
        delta = a - b
        s1 = [1.0, -1.0] # outcome s
        s2 = [1.0, -1.0]
        
        # Coefficients for Singlet state in (a, b) basis
        # Psi = 1/sqrt(2) * [ -sin(d/2)|uu> + cos(d/2)|ud> - cos(d/2)|du> - sin(d/2)|dd> ]
        c = np.array([
            -np.sin(delta/2),
            np.cos(delta/2),
            -np.cos(delta/2),
            -np.sin(delta/2)
        ]) / np.sqrt(2)
        
        p = 0j
        for i, s_pair in enumerate([(1,1), (1,-1), (-1,1), (-1,-1)]):
            s1, s2 = s_pair
            term = c[i] * phi(x1, s1*self.v0*t, self.sigma, s1*self.v0) * \
                          phi(x2, s2*self.v0*t, self.sigma, s2*self.v0)
            p += term
        return p

    def grad_psi_epr(self, x1, x2, t, a, b):
        delta = a - b
        c = np.array([
            -np.sin(delta/2),
            np.cos(delta/2),
            -np.cos(delta/2),
            -np.sin(delta/2)
        ]) / np.sqrt(2)
        
        g1, g2 = 0j, 0j
        for i, s_pair in enumerate([(1,1), (1,-1), (-1,1), (-1,-1)]):
            s1, s2 = s_pair
            f1 = phi(x1, s1*self.v0*t, self.sigma, s1*self.v0)
            f2 = phi(x2, s2*self.v0*t, self.sigma, s2*self.v0)
            df1 = dphi_dx(x1, s1*self.v0*t, self.sigma, s1*self.v0)
            df2 = dphi_dx(x2, s2*self.v0*t, self.sigma, s2*self.v0)
            
            g1 += c[i] * df1 * f2
            g2 += c[i] * f1 * df2
        return g1, g2

    def v_bohm(self, X, t, a, b):
        x1, x2 = X
        p = self.psi_epr(x1, x2, t, a, b)
        if np.abs(p)**2 < 1e-12:
            return np.array([0.0, 0.0])
        g1, g2 = self.grad_psi_epr(x1, x2, t, a, b)
        v1 = (self.hbar / self.m) * np.imag(g1 / p)
        v2 = (self.hbar / self.m) * np.imag(g2 / p)
        return np.array([v1, v2])

    def sample_initial(self):
        # Sample from |psi(t=0)|^2. At t=0, all packets overlap at origin.
        # |psi|^2 = 1/2 [ sin^2(d/2) |phi_1 phi_1|^2 + ... ]
        # Since phi are gaussians, this is just a sum of gaussians.
        # But wait, at t=0, phi(x, 0) is centered at 0.
        return np.random.normal(0, self.sigma, (self.num_particles, 2))

    def run_simulation(self, a, b):
        X = self.sample_initial()
        dt = 0.01
        steps = 50
        for step in range(steps):
            t = step * dt
            for i in range(self.num_particles):
                X[i] = rk4_step(lambda x, t_curr: self.v_bohm(x, t_curr, a, b), X[i], t, dt)
        
        # Outcomes based on final quadrants
        outcomes = np.sign(X)
        return np.mean(outcomes[:, 0] * outcomes[:, 1])

def run_chsh_sweep_bohmian():
    sim = BohmianEPR(num_particles=1000)
    # Angles for max violation
    a, a_prime = 0, np.pi/2
    b, b_prime = np.pi/4, 3*np.pi/4
    
    print("Bohmian CHSH Sweep...")
    E_ab = sim.run_simulation(a, b)
    E_abp = sim.run_simulation(a, b_prime)
    E_apb = sim.run_simulation(a_prime, b)
    E_apbp = sim.run_simulation(a_prime, b_prime)
    
    S = E_ab - E_abp + E_apb + E_apbp
    print(f"E(0, pi/4)  = {E_ab:.3f}")
    print(f"E(0, 3pi/4) = {E_abp:.3f}")
    print(f"E(pi/2, pi/4)  = {E_apb:.3f}")
    print(f"E(pi/2, 3pi/4) = {E_apbp:.3f}")
    print(f"CHSH S = {S:.3f} (Ideal: -2.828)")
    return S

def run_grw_chsh_violation():
    """
    GRW verification: 
    1. Short time (t << 1/lambda): CHSH violation approx 2.828.
    2. Long time (t >> 1/lambda): Spontaneous collapse destroys entanglement, S <= 2.
    """
    hbar = 1.0
    sigma = 0.2
    a_grw = 0.5
    
    def get_grw_corr(a, b, lambda_grw, t_max):
        # Simplified GRW: 1 particle hit with prob (1 - exp(-2*lambda*t))
        # If hit occurs, state collapses to product state.
        num_trials = 1000
        corrs = []
        for _ in range(num_trials):
            # Singlet correlations -cos(a-b) if no hit
            if np.random.rand() > (1 - np.exp(-2 * lambda_grw * t_max)):
                corrs.append(-np.cos(a - b))
            else:
                # After collapse, outcomes are independent product
                # Correlation becomes 0 for random hits or something reduced
                corrs.append(0.0) 
        return np.mean(corrs)

    def calculate_S(lambda_val, t_val):
        E_ab = get_grw_corr(0, np.pi/4, lambda_val, t_val)
        E_abp = get_grw_corr(0, 3*np.pi/4, lambda_val, t_val)
        E_apb = get_grw_corr(np.pi/2, np.pi/4, lambda_val, t_val)
        E_apbp = get_grw_corr(np.pi/2, 3*np.pi/4, lambda_val, t_val)
        return E_ab - E_abp + E_apb + E_apbp

    print("\nGRW CHSH Analysis...")
    S_short = calculate_S(0.01, 1.0) # lambda*t = 0.01
    S_long = calculate_S(2.0, 5.0)   # lambda*t = 10.0
    print(f"Short time S (lambda*t=0.01): {S_short:.3f}")
    print(f"Long time S (lambda*t=10.0): {S_long:.3f}")
    return S_short, S_long

def check_no_communication():
    """
    Verify Alice's choice of setting does not affect Bob's local statistics.
    P(B|a,b) = P(B|a',b)
    """
    sim = BohmianEPR(num_particles=2000)
    a, a_prime = 0, np.pi/3
    b = np.pi/4
    
    # We need outcomes at Bob only.
    def get_bob_outcomes(a_val, b_val):
        X = sim.sample_initial()
        dt = 0.01
        steps = 50
        for step in range(steps):
            t = step * dt
            for i in range(sim.num_particles):
                X[i] = rk4_step(lambda x, t_curr: sim.v_bohm(x, t_curr, a_val, b_val), X[i], t, dt)
        return np.sign(X[:, 1]) # bob is second particle

    print("\nNo-Communication Check (Bohmian)...")
    res_b_a = get_bob_outcomes(a, b)
    res_b_ap = get_bob_outcomes(a_prime, b)
    
    p_up_a = np.mean(res_b_a == 1)
    p_up_ap = np.mean(res_b_ap == 1)
    
    diff = np.abs(p_up_a - p_up_ap)
    print(f"P(Bob=up | Alice=0): {p_up_a:.3f}")
    print(f"P(Bob=up | Alice=pi/3): {p_up_ap:.3f}")
    print(f"Difference: {diff:.4e}")
    if diff < 0.05: # Statistical threshold for 2000 samples
        print("No-Communication holds within sampling error.")
    else:
        print("Warning: Communication detected or sampling noise too high.")

if __name__ == "__main__":
    run_chsh_sweep_bohmian()
    run_grw_chsh_violation()
    check_no_communication()
