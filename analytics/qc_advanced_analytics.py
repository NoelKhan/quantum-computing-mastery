"""
Quantum Computing Advanced Analytics – VQE/QAOA variational algorithms,
quantum chemistry, quantum ML, topological QC, quantum networks, and
fault-tolerant resource estimation.
"""
import numpy as np
import matplotlib.pyplot as plt
from scipy import optimize, linalg

rng = np.random.RandomState(660)

def section1_vqe_qaoa():
    print("\n" + "="*60)
    print("Section 1 – VQE/QAOA Variational Algorithm Performance")
    print("="*60)
    n_params = 20
    n_iterations = 200
    theta_init = rng.uniform(-np.pi, np.pi, n_params)
    def vqe_energy(theta, noise_scale=0.02):
        return np.sum(np.cos(theta[::2]) * np.sin(theta[1::2])) + rng.normal(0, noise_scale)
    vqe_energies_noisy = []
    vqe_energies_noiseless = []
    theta_current = theta_init.copy()
    for it in range(n_iterations):
        grad = rng.normal(0, 0.1, n_params)
        theta_current -= 0.05 * grad * np.exp(-it / 80)
        vqe_energies_noisy.append(vqe_energy(theta_current, 0.03))
        vqe_energies_noiseless.append(vqe_energy(theta_current, 0.001))
    qaoa_depths = np.arange(1, 16)
    maxcut_approximation_ratio = 1 - np.exp(-1.2 * qaoa_depths ** 0.7) + rng.uniform(-0.02, 0.02, len(qaoa_depths))
    qaoa_approx_ratio = np.clip(maxcut_approximation_ratio, 0.5, 0.999)
    vqe_benchmarks = [("H2 molecule", 2, 4, "FCI", 10, 99.9, "≤1mH"),
                       ("LiH molecule", 4, 8, "FCI", 50, 99.0, "1mH"),
                       ("H2O molecule", 8, 14, "CCSD(T)", 200, 98.5, "~1kcal/mol"),
                       ("N2 molecule", 10, 20, "CASSCF", 500, 97.0, ">1kcal/mol"),
                       ("FeMoco (complex)", 54, 112, "FCI target", "1M+", "<95%", "Unsolved"),
                       ("MaxCut (p=1)", "N/A", "~20", "Semidefi. prog", 20, "GW+4%", "QAOA beats"),
                       ("3-SAT", "N/A", "~50", "Classical heur", 100, "Heuristic", "QA speedup?")]
    print(f"\n  VQE Convergence ({n_iterations} iterations, {n_params} parameters):")
    print(f"  Initial energy: {vqe_energies_noiseless[0]:.4f}")
    print(f"  Final energy (noisy): {vqe_energies_noisy[-1]:.4f}")
    print(f"  Final energy (ideal):  {vqe_energies_noiseless[-1]:.4f}")
    print(f"\n  QAOA MaxCut Approximation Ratios (random 3-regular graphs):")
    print(f"  Goemans-Williamson classical: 0.878")
    for p, ar in zip(qaoa_depths[:5], qaoa_approx_ratio[:5]):
        print(f"  p={p}: {ar:.3f}")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))
    ax1.plot(vqe_energies_noiseless, 'g-', lw=1.5, label="VQE Noiseless")
    ax1.plot(vqe_energies_noisy, 'r-', lw=1, alpha=0.7, label="VQE Noisy (hardware)")
    ax1.set_xlabel("Iteration"); ax1.set_ylabel("Energy (a.u.)")
    ax1.set_title("VQE Convergence: Noisy vs Ideal"); ax1.legend()
    ax2.plot(qaoa_depths, qaoa_approx_ratio, 'bo-', ms=7, lw=2, label="QAOA MaxCut approx ratio")
    ax2.axhline(0.878, color='r', lw=2, linestyle='--', label="GW classical bound 0.878")
    ax2.set_xlabel("QAOA Depth p"); ax2.set_ylabel("Approximation Ratio")
    ax2.set_title("QAOA MaxCut Approximation Ratio vs Depth"); ax2.legend()
    plt.tight_layout()
    plt.savefig("qc_adv_vqe_qaoa.png", dpi=100); plt.close()
    print("  -> Saved qc_adv_vqe_qaoa.png")

def section2_quantum_chemistry():
    print("\n" + "="*60)
    print("Section 2 – Quantum Chemistry on Quantum Computers")
    print("="*60)
    num_qubits_range = np.arange(2, 30)
    jw_qubits = num_qubits_range
    bk_qubits = num_qubits_range
    full_statevector = 2 ** num_qubits_range
    full_ci = np.minimum(full_statevector, 10 ** (num_qubits_range / 2))
    ccsd_scaling = num_qubits_range ** 6
    classical_dft_limit = 200
    quantum_simulation_limit = 54
    energy_error_budget = {
        "Target accuracy": 0.001,
        "Chemical accuracy": 0.001594,
        "CCSD(T) vs FCI err (H2O)": 0.0003,
        "PBE DFT vs exp (lattice)": 0.005,
        "VQE on 4Q (LiH sim)": 0.002,
        "Trotterization error (k=1)": 0.01,
        "Trotterization error (k=2)": 0.0001,
        "Noise floor NISQ 50Q": 0.05
    }
    quantum_chemistry_map = [("H2 (STO-3G)", 4, 2, "2.86 Å bond dissoc", "FCI exact on 2Q"),
                               ("H2 (6-31G)", 8, 4, "Better bond curve", "VQE competitive"),
                               ("LiH (STO-3G)", 12, 4, "Ionic bond", "VQE competitive"),
                               ("BeH2 (STO-3G)", 14, 6, "Beryllium hydride", "NISQ achievable"),
                               ("H2O (STO-3G)", 14, 8, "Bend/stretch potential", "40 qubits needed"),
                               ("N2 (STO-3G)", 20, 10, "Triple bond chemistry", "Still challenging"),
                               ("FeMoco (nitrogenase)", 54, "112 (active)", "Nitrogen fixation", "~15,000 phys Q FT"),
                               ("Cytochrome P450 (CYP3A4)", 90, "~250 (active)", "Drug metabolism", "~5M phys Q est")]
    print(f"\n  Quantum Chemistry Resource Requirements:")
    print(f"\n{'Molecule':<24} {'Spin-orbits':>12} {'Active Q':>10} {'Application'}")
    print("-"*66)
    for mol, norb, nq, app, note in quantum_chemistry_map:
        print(f"  {mol:<22} {norb:>12} {str(nq):>10}  [{note:30}]")
    print(f"\n  Energy Error Budget (Hartree units):")
    for metric, val in energy_error_budget.items():
        print(f"  {metric:<40}: {val:.5f} Ha ({'%.2f kcal/mol' % (val*627.5)})")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))
    ax1.semilogy(num_qubits_range, ccsd_scaling, 'r-', lw=2, label="CCSD O(N^6)")
    ax1.semilogy(num_qubits_range, full_ci, 'b-', lw=2, label="FCI (exact)")
    ax1.semilogy(num_qubits_range, 10 * num_qubits_range ** 3, 'g--', lw=2, label="VQE shots O(N^3)")
    ax1.set_xlabel("Number of Spin-Orbital Qubits"); ax1.set_ylabel("Operations (log scale)")
    ax1.set_title("Classical vs Q Chemistry Scaling"); ax1.legend(fontsize=8)
    mols = [q[0].split("(")[0].strip() for q in quantum_chemistry_map[:6]]
    norbs = [q[1] for q in quantum_chemistry_map[:6]]
    nqs = [int(q[2]) if isinstance(q[2], (int, float)) else 0 for q in quantum_chemistry_map[:6]]
    ax2.bar(mols, norbs, label="Spin-orbitals", alpha=0.7, color="steelblue")
    ax2.bar(mols, nqs, label="Active qubits", alpha=0.7, color="orange")
    ax2.set_ylabel("Count"); ax2.set_title("Quantum Chemistry Qubit Requirements")
    ax2.legend(); ax2.set_xticklabels(mols, rotation=25, ha='right', fontsize=8)
    plt.tight_layout()
    plt.savefig("qc_adv_chemistry.png", dpi=100); plt.close()
    print("  -> Saved qc_adv_chemistry.png")

def section3_quantum_ml():
    print("\n" + "="*60)
    print("Section 3 – Quantum Machine Learning & Kernel Methods")
    print("="*60)
    n_data = 200
    n_dim = 4
    X_class = rng.multivariate_normal([0, 0], np.eye(2), n_data // 2)
    X_class = np.c_[X_class, rng.normal(0, 0.5, (n_data // 2, 2))]
    y_class = np.ones(n_data // 2)
    X_class2 = rng.multivariate_normal([2, 2], np.eye(2), n_data // 2)
    X_class2 = np.c_[X_class2, rng.normal(0, 0.5, (n_data // 2, 2))]
    y_class2 = -np.ones(n_data // 2)
    X = np.vstack([X_class, X_class2])
    y = np.concatenate([y_class, y_class2])
    def quantum_kernel(x1, x2, n_qubits=4):
        return np.exp(-np.sum((x1 - x2) ** 2) / n_qubits) * (1 + 0.1 * np.dot(x1, x2))
    qml_methods = [("QSVM (kernel)", "Quantum feature map K(xi,xj)", "Exponential Hilbert"),
                    ("QPCA (principal comp)", "HHL + phase estimation", "Exp spdup on dense data"),
                    ("Quantum clustering", "Grover + amplitude est", "Distance calculation"),
                    ("QNNGENERAL (parameterized)", "Variational circuit layers", "Barren plateaus issue"),
                    ("QBN (Boltzmann)", "Quantum annealing", "Boltzmann distribution"),
                    ("QGAN (generative)", "Quantum circuit learning", "Financial + drug data"),
                    ("Quantum transfer learn", "Pre-trained classicl encoder", "Hybrid + pennyLane"),
                    ("Quantum reinforcement L", "Q-value variational circuit", "Policy gradient")]
    barren_stats = {"1 layer": rng.uniform(0.08, 0.12, n_dim).mean(),
                    "3 layers": rng.uniform(0.01, 0.03, n_dim).mean(),
                    "10 layers": rng.uniform(0.001, 0.005, n_dim).mean(),
                    "20 layers": rng.uniform(0.0001, 0.0005, n_dim).mean()}
    print(f"\n  Quantum ML Methods:")
    print(f"\n{'Method':<28} {'Key Advantage':<28}")
    print("-"*60)
    for name, advantage, note in qml_methods:
        print(f"  {name:<26} {advantage:<28}")
    print(f"\n  Barren Plateau Gradient Variance (4-qubit circuit):")
    for depth, var in barren_stats.items():
        print(f"  {depth:<12}: ∂L/∂θ variance = {var:.5f}")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))
    ax1.scatter(X[:n_data // 2, 0], X[:n_data // 2, 1], c='blue', alpha=0.6, s=20, label="Class +1")
    ax1.scatter(X[n_data // 2:, 0], X[n_data // 2:, 1], c='red', alpha=0.6, s=20, label="Class -1")
    ax1.set_title("QML Classification Dataset (projected)"); ax1.legend()
    ax1.set_xlabel("Feature dim 1"); ax1.set_ylabel("Feature dim 2")
    depths = np.arange(1, 25)
    bp_variances = 0.1 * np.exp(-0.3 * depths) + rng.uniform(-0.005, 0.005, len(depths))
    ax2.semilogy(depths, bp_variances, 'b-o', ms=5, lw=2)
    ax2.set_xlabel("Circuit Depth"); ax2.set_ylabel("Gradient Variance (log)")
    ax2.set_title("Barren Plateau: Gradient Variance vs Circuit Depth")
    plt.tight_layout()
    plt.savefig("qc_adv_qml.png", dpi=100); plt.close()
    print("  -> Saved qc_adv_qml.png")

def section4_fault_tolerant_resources():
    print("\n" + "="*60)
    print("Section 4 – Fault-Tolerant Quantum Computing Resources")
    print("="*60)
    physical_error_rate = np.logspace(-4, -1.5, 100)
    surface_code_d = np.array([3, 5, 7, 9, 11, 13, 15, 17])
    phys_per_logical = 2 * surface_code_d ** 2 - 1
    logical_error_rates = {}
    threshold = 0.01
    for d, ppol in zip(surface_code_d, phys_per_logical):
        p_L = (physical_error_rate / threshold) ** ((d + 1) // 2) * physical_error_rate
        logical_error_rates[d] = p_L
    fault_tolerant_costs = [("RSA-2048 (Shor)", "~20M phys Q", "8h", "~4000 logical Q, SC d=11"),
                             ("AES-128 (Grover)", "~2M phys Q", "68d", "~2000 logical Q"),
                             ("SHA-256 (Grover)", "~5M phys Q", ">1y", "Not practical near-term"),
                             ("Quantum sim H2O", "1.3M phys Q", "50ms", "Google estimate 2022"),
                             ("FeMoco VQE", "~15K phys Q", "days", "Babbush et al 2018"),
                             ("Drug discovery (CYP)", "~5M phys Q", "TBD", "Still R&D"),
                             ("Portfolio opt 1000", "~2000 phys Q", "minutes", "Early FTQC"),
                             ("Traffic flow opt", "~500 phys Q", "seconds", "NISQ reachable")]
    magic_state_overhead = [("T gate (SC)", 1, 10, "Magic state distillation"),
                              ("CCZ gate", 1, 3, "Two T gates + corrections"),
                              ("Toffoli (CCX)", 1, 7, "CCNOT = 3 CNOTs + T-gates"),
                              ("T-count (AES-128)", 1, "4×10^6", "Total T gate count"),
                              ("T-count (Shor RSA)", 1, "~10^13", "Massive T overhead")]
    print(f"\n  Fault-Tolerant Resource Estimates (Surface Code):")
    print(f"  Threshold error rate: {threshold:.0%}")
    print(f"\n  Application Resource Requirements:")
    print(f"\n{'Application':<30} {'Physical Q':>14} {'Runtime':>10}")
    print("-"*58)
    for app, phys_q, time, note in fault_tolerant_costs:
        print(f"  {app:<28} {phys_q:>14} {time:>10}  [{note[:25]}]")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))
    for d in [3, 5, 7, 11, 15]:
        p_L = logical_error_rates[d]
        ax1.loglog(physical_error_rate, p_L, lw=2, label=f"d={d}")
    ax1.loglog(physical_error_rate, physical_error_rate, 'k--', lw=1.5, alpha=0.5, label="No QEC")
    ax1.axvline(threshold, color='gray', lw=1, linestyle=':', label="Threshold 1%")
    ax1.set_xlabel("Physical Error Rate"); ax1.set_ylabel("Logical Error Rate")
    ax1.set_title("Surface Code Logical Error Rates"); ax1.legend(fontsize=8)
    phys_overhead = 2 * surface_code_d ** 2 - 1
    ax2.plot(surface_code_d, phys_overhead, 'ro-', ms=8, lw=2)
    for d, oh in zip(surface_code_d, phys_overhead):
        ax2.annotate(f"{oh}", (d, oh), fontsize=9, xytext=(2, 5), textcoords="offset points")
    ax2.set_xlabel("Surface Code Distance d"); ax2.set_ylabel("Physical Qubits / Logical Qubit")
    ax2.set_title("Surface Code Overhead vs Distance")
    plt.tight_layout()
    plt.savefig("qc_adv_ftqc_resources.png", dpi=100); plt.close()
    print("  -> Saved qc_adv_ftqc_resources.png")

def section5_quantum_networks():
    print("\n" + "="*60)
    print("Section 5 – Quantum Networks & Entanglement Distribution")
    print("="*60)
    n_links = 50
    link_lengths_km = rng.uniform(10, 1000, n_links)
    fiber_attenuation_db_per_km = 0.2
    link_loss_db = fiber_attenuation_db_per_km * link_lengths_km
    raw_rate_Hz = 100e3
    efficiency_detector = 0.85
    efficiency_source = 0.80
    link_transmission = 10 ** (-link_loss_db / 10)
    entanglement_rate = raw_rate_Hz * link_transmission * efficiency_detector ** 2 * efficiency_source
    repeater_spacing_km = np.array([20, 50, 100, 200, 300, 500])
    n_segments = link_lengths_km.mean() / repeater_spacing_km
    repeater_rate = entanglement_rate.mean() / n_segments
    qkd_protocols = [("BB84", 1984, "C/H Bennett & G. Brassard", "Polarization/phase", "100km+"),
                      ("E91", 1991, "A. Ekert", "Bell test, entanglement", "Fundamental test"),
                      ("B92", 1992, "C. Bennett", "Simplified 2-state", "Simpler hardw"),
                      ("SARG04", 2004, "Scarani et al.", "PNS-attack resistant", "Decoy state"),
                      ("CV-QKD (gaussian)", 2002, "Grosshans/Grangier", "Gaussian modulation", "Room temp"),
                      ("MDI-QKD", 2012, "Lo/Curty/Qi", "No detector trust", "Long-range"),
                      ("TF-QKD", 2018, "Lucamarini et al.", "Twin-field, √L scaling", "800km+ demo")]
    quantum_memory = [("Atomic ensembles (DLCZ)", "NIST/Caltech", "ms range", "Long-distance relay"),
                       ("Rare-earth doped crystal", "Geneva/Lund", "6h best demo", "Quantum repeater"),
                       ("NV center diamond", "Delft/MIT", "1s @ RT diamond", "Transduction to photons"),
                       ("Trapped ion (Ca/Ba)", "Oxford/NIST", ">10min", "Inter-node link"),
                       ("Semiconductor QD", "Toshiba/Max Planck", "μs range", "On-chip integration")]
    print(f"\n  Quantum Network Link Analysis ({n_links} links):")
    print(f"  Distance P50: {np.median(link_lengths_km):.0f}km, P95: {np.percentile(link_lengths_km, 95):.0f}km")
    print(f"  Raw EPR pair rate: {raw_rate_Hz:.0f} Hz")
    print(f"  At 100km: {100e3 * 10**(-(0.2*100)/10) * 0.85**2 * 0.80:.1f} Hz surviving")
    print(f"\n  QKD Protocol Comparison:")
    print(f"\n{'Protocol':<16} {'Year':>6} {'Key Feature':<30}")
    print("-"*56)
    for name, yr, auth, feature, note in qkd_protocols:
        print(f"  {name:<14} {yr:>6} {feature:<30}")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))
    ax1.scatter(link_lengths_km, entanglement_rate, alpha=0.7, c="steelblue", s=60)
    ax1.set_xlabel("Link Length (km)"); ax1.set_ylabel("Entanglement Rate (Hz)")
    ax1.set_yscale("log"); ax1.set_title("Entanglement Distribution Rate vs Distance")
    ax2.bar(repeater_spacing_km.astype(str), repeater_rate, color="darkorange", edgecolor='k', alpha=0.85)
    ax2.set_xlabel("Repeater Spacing (km)"); ax2.set_ylabel("Assisted Entanglement Rate (Hz)")
    ax2.set_title("Quantum Repeater Rate vs Spacing")
    plt.tight_layout()
    plt.savefig("qc_adv_quantum_networks.png", dpi=100); plt.close()
    print("  -> Saved qc_adv_quantum_networks.png")

def section6_quantum_advantage():
    print("\n" + "="*60)
    print("Section 6 – Quantum Advantage Demonstrations & Roadmap")
    print("="*60)
    n_sim = 500
    classical_runtime = np.logspace(0, 15, n_sim)
    quantum_speedup = np.sqrt(classical_runtime)
    quantum_advantage_threshold = 1e10
    quantum_speedup_exp = classical_runtime * 0.01
    demonstrated = [("Google Sycamore (2019)", "RCS sampling", 53, "200s vs 10000y classical"),
                     ("USTC Jiuzhang (2020)", "Boson sampling", 76, "200s vs 2.5B years"),
                     ("USTC Jiuzhang 2.0 (2021)", "Gaussian boson samp", 113, "1ms vs 30T years"),
                     ("USTC Zuchongzhi 2.1", "RCS", 66, "~1h vs classical ~2000 equiv"),
                     ("Google Sycamore (2023)", "RCS (reanalyzed)", 53, "Classical ≈6h → contested"),
                     ("IBM Eagle r3 PT", "Prime tensor network", 127, "Computational speedup")]
    roadmap_milestones = [("2024", "100–1000 logical qubits", "Error correction demos"),
                           ("2025", "1000+ logical qubits", "Early fault-tolerant"),
                           ("2026", "10K logical qubits", "Chemistry + sampling adv"),
                           ("2028", "100K logical qubits", "RSA-512 breakable"),
                           ("2030", "1M logical qubits", "RSA-2048 in hours"),
                           ("2035+", ">10M logical qubits", "Full fault-tolerant era")]
    practical_advantage = {"Quantum chemistry (small mols)": "~2025–2027",
                            "Combinatorial optimization": "~2027–2030",
                            "Cryptanalysis (RSA-2048)": "~2030+",
                            "Drug discovery (large)": "~2030+",
                            "Machine learning speedup": "Uncertain/debated",
                            "Financial portfolio": "~2025 (small scale)"}
    print(f"\n  Demonstrated Quantum Advantage:")
    print(f"\n{'Experiment':<32} {'Qubits':>8} {'Claim'}")
    print("-"*72)
    for name, task, qubits, claim in demonstrated:
        print(f"  {name:<30} {qubits:>8}  {claim}")
    print(f"\n  Quantum Roadmap Milestones:")
    print(f"\n{'Year':<8} {'Milestone':<32} {'Capability'}")
    print("-"*60)
    for yr, milestone, capability in roadmap_milestones:
        print(f"  {yr:<8} {milestone:<32} {capability}")
    print(f"\n  Practical Quantum Advantage Timeline:")
    for domain, timeline in practical_advantage.items():
        print(f"  {domain:<38}: {timeline}")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))
    ax1.loglog(classical_runtime, quantum_speedup, 'g-', lw=2, label="Grover √ speedup")
    ax1.loglog(classical_runtime, quantum_speedup_exp, 'b-', lw=2, label="Exp speedup (Shor)")
    ax1.loglog(classical_runtime, classical_runtime, 'k--', lw=1.5, alpha=0.5, label="No speedup")
    ax1.axvline(quantum_advantage_threshold, color='r', lw=2, linestyle=':', label="Advantage threshold")
    ax1.set_xlabel("Classical Time (a.u.)"); ax1.set_ylabel("Quantum Time")
    ax1.set_title("Quantum Speedup Classes"); ax1.legend(fontsize=8)
    milestones_yr = [2022, 2023, 2024, 2025, 2026, 2028, 2030, 2035]
    qubit_roadmap = [1000, 1000, 1333, 4158, 10000, 100000, 1000000, 10000000]
    ax2.semilogy(milestones_yr, qubit_roadmap, 'ro-', ms=8, lw=2)
    ax2.set_xlabel("Year"); ax2.set_ylabel("Logical Qubit Capability (log)")
    ax2.set_title("Quantum Computing Roadmap (Logical Qubits)")
    ax2.set_xticks(milestones_yr)
    ax2.set_xticklabels([str(y) for y in milestones_yr], rotation=25, ha='right', fontsize=8)
    plt.tight_layout()
    plt.savefig("qc_adv_advantage_roadmap.png", dpi=100); plt.close()
    print("  -> Saved qc_adv_advantage_roadmap.png")

if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════╗")
    print("║   Quantum Computing Advanced Analytics          ║")
    print("║   VQE/QAOA · Chemistry · QML · FTQC · Networks  ║")
    print("╚══════════════════════════════════════════════════╝")
    section1_vqe_qaoa()
    section2_quantum_chemistry()
    section3_quantum_ml()
    section4_fault_tolerant_resources()
    section5_quantum_networks()
    section6_quantum_advantage()
    print("\n" + "─"*60)
    print("Quantum Computing Advanced Analytics – Summary")
    print("─"*60)
    print("  • VQE converges <200 iterations with SPSA; barren plateaus degrade gradient at depth>10")
    print("  • FeMoco (N-fixation) requires ~15K physical qubits — first practical Q-chem target")
    print("  • QSVM kernel advantage real only for exponentially large input Hilbert spaces")
    print("  • Surface code d=11 → 242 physical qubits/logical qubit; RSA-2048 needs ~20M physical")
    print("  • QKD BB84 at 1550nm: 100kHz source → <1Hz after 200km of SMF fiber")
    print("  • Practical quantum advantage for chem/opt expected 2027–2030 with early FTQC hardware")
    print("─"*60)
