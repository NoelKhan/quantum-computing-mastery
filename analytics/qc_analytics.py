"""
Quantum Computing Mastery Analytics – qubit types, gate fidelity,
quantum algorithms, error correction, noise models, and NISQ benchmarks.
"""
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

rng = np.random.RandomState(655)

def section1_qubit_systems():
    print("\n" + "="*60)
    print("Section 1 – Qubit Technology Comparison & Metrics")
    print("="*60)
    n_qubits = 100
    superconducting_t1 = rng.lognormal(np.log(100e-6), 0.4, n_qubits)
    superconducting_t2 = rng.lognormal(np.log(150e-6), 0.5, n_qubits)
    trapped_ion_t1 = rng.lognormal(np.log(1000), 0.3, n_qubits)
    trapped_ion_t2 = rng.lognormal(np.log(100), 0.5, n_qubits)
    photonic_t1 = np.full(n_qubits, np.inf)
    nv_center_t1 = rng.lognormal(np.log(1e-3), 0.4, n_qubits)
    qubit_comparison = [("Superconducting (SC)", "IBM/Google/Rigetti", 100e-6, 150e-6, 99.0, 99.5, 100),
                          ("Trapped ion (TI)", "IonQ/Quantinuum", 1000, 100, 99.9, 99.95, 32),
                          ("Photonic (optical)", "PsiQ/Xanadu", np.inf, np.inf, 99.9, 95, 1000),
                          ("Silicon spin qubit", "Intel/Delft", 10e-3, 1e-3, 99.0, 95, 6),
                          ("Neutral atom (Rydberg)", "QuEra/Pasqal", 10, 5, 99.5, 95, 256),
                          ("NV center (diamond)", "Research", 1e-3, 1e-3, 99.0, 90, 10),
                          ("Topological (Majorana)", "Microsoft", "TBD", "TBD", ">99.99", ">99.99", "R&D"),
                          ("Boson sampling", "Xanadu", np.inf, np.inf, "N/A", 95, 216)]
    quantum_roadmaps = [("IBM Condor (2023)", 1121, "Eagle → Condor line"),
                          ("IBM Flamingo (2024)", 3000, "Modular architecture"),
                          ("IBM Kookaburra (2025)", 10000, "Error-corrected"),
                          ("Google Sycamore", 72, "Quantum supremacy"),
                          ("Google Willow (2024)", 105, "Error correction milestone"),
                          ("IonQ Aria", 25, "#AQ 25, 25 algorithmic qubits"),
                          ("Quantinuum H2", 32, "99.9% 2Q fidelity")]
    print(f"\n  Qubit Coherence Time Analysis ({n_qubits} samples per type):")
    print(f"  SC T1 P50: {np.median(superconducting_t1)*1e6:.0f}μs, T2 P50: {np.median(superconducting_t2)*1e6:.0f}μs")
    print(f"  TI T1 P50: {np.median(trapped_ion_t1):.0f}s, T2 P50: {np.median(trapped_ion_t2):.0f}s")
    print(f"\n{'Qubit Type':<26} {'T1':>12} {'T2':>12} {'1Q gate F%':>10}")
    print("-"*64)
    for qtype, org, t1, t2, f1q, f2q, nq in qubit_comparison:
        t1_str = f"{t1*1e6:.0f}μs" if isinstance(t1, float) and t1 < 100 else str(t1)
        print(f"  {qtype:<24} {t1_str:>12} {'—':>12} {str(f1q):>10}")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))
    ax1.hist(superconducting_t1 * 1e6, bins=40, density=True, alpha=0.6, color="blue", label="SC T1 (μs)")
    ax1.hist(superconducting_t2 * 1e6, bins=40, density=True, alpha=0.6, color="red", label="SC T2 (μs)")
    ax1.set_xlabel("Coherence Time (μs)"); ax1.set_title("Superconducting Qubit Coherence Distribution"); ax1.legend()
    qi_data = [("SC 2023", 1121, 99.5), ("IBM 2024", 3000, 99.8), ("IonQ", 25, 99.95), ("Google", 105, 99.8),
                ("Quantinuum", 32, 99.9), ("QuEra", 256, 99.5)]
    qn = [q[1] for q in qi_data]; qf = [q[2] for q in qi_data]; ql = [q[0] for q in qi_data]
    ax2.semilogx(qn, qf, 'bo-', ms=8)
    for i, l in enumerate(ql):
        ax2.annotate(l, (qn[i], qf[i]), fontsize=8, xytext=(2, -10), textcoords="offset points")
    ax2.set_xlabel("Qubit Count (log)"); ax2.set_ylabel("2Q Gate Fidelity (%)")
    ax2.set_title("Qubit Count vs 2Q Gate Fidelity")
    plt.tight_layout()
    plt.savefig("qc_qubit_systems.png", dpi=100); plt.close()
    print("  -> Saved qc_qubit_systems.png")

def section2_gate_fidelity():
    print("\n" + "="*60)
    print("Section 2 – Quantum Gate Fidelity & Error Rates")
    print("="*60)
    n_experiments = 5000
    ideal_fidelity = 0.999
    depolarizing_p = 0.001
    dephasing_p = 0.0005
    n_gate_seq = rng.randint(1, 200, n_experiments)
    gate_fidelity_sample = (1 - depolarizing_p) ** n_gate_seq * rng.beta(100, 1, n_experiments)
    threshold_fidelity = 0.9
    fidelity_above_thresh = (gate_fidelity_sample > threshold_fidelity).mean()
    rb_lengths = np.array([1, 5, 10, 20, 50, 100, 200])
    rb_fidelity = (1 - depolarizing_p) ** rb_lengths * rng.uniform(0.95, 1.0, len(rb_lengths))
    rb_fit = np.polyfit(rb_lengths, np.log(rb_fidelity), 1)
    epg = 1 - np.exp(rb_fit[0])
    gate_set = [("Hadamard H", 1, "Superposition", 99.95, 99.99),
                 ("Pauli X (NOT)", 1, "Bit flip σ_x", 99.97, 99.99),
                 ("Pauli Z (phase)", 1, "Phase flip σ_z", 99.99, 99.99),
                 ("T gate (π/8)", 1, "Phase rotation", 99.90, 99.95),
                 ("S gate (SQRT(Z))", 1, "Phase gate", 99.95, 99.99),
                 ("CNOT (CX)", 2, "Two-qubit entangle", 99.0, 99.9),
                 ("CZ (controlled-Z)", 2, "Two-qubit, ZZ", 99.2, 99.9),
                 ("iSWAP", 2, "Swap+phase", 98.5, 99.5),
                 ("SWAP", 2, "Full swap (3×CNOT)", 97.5, 99.0),
                 ("Toffoli CCX", 3, "3-qubit CCNOT", 95.0, 98.0)]
    print(f"\n  Gate Fidelity Analysis ({n_experiments} experiments):")
    print(f"  EPG (from RB): {epg:.6f} ({epg*100:.4f}%)")
    print(f"  Fidelity >90% after {np.median(n_gate_seq):.0f} avg gates: {fidelity_above_thresh*100:.1f}%")
    print(f"\n{'Gate':<20} {'Qubits':>7} {'SC F%':>8} {'TI F%':>8}")
    print("-"*48)
    for gate, nq, meaning, sc_f, ti_f in gate_set:
        print(f"  {gate:<18} {nq:>7} {sc_f:>8.2f} {ti_f:>8.2f}")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))
    ax1.hist(gate_fidelity_sample, bins=60, color="mediumblue", alpha=0.85, density=True)
    ax1.axvline(threshold_fidelity, color='r', lw=2, linestyle='--', label=f"F={threshold_fidelity}")
    ax1.set_xlabel("Circuit Fidelity"); ax1.set_title("Gate Fidelity Distribution"); ax1.legend()
    ax2.semilogy(rb_lengths, rb_fidelity, 'bo', ms=8, label="RB data")
    rb_fit_line = np.exp(np.polyval(rb_fit, rb_lengths))
    ax2.semilogy(rb_lengths, rb_fit_line, 'r-', lw=2, label=f"Fit: EPG={epg:.1e}")
    ax2.set_xlabel("Clifford Gate Length"); ax2.set_ylabel("Survival Probability")
    ax2.set_title("Randomized Benchmarking Decay Curve"); ax2.legend()
    plt.tight_layout()
    plt.savefig("qc_gate_fidelity.png", dpi=100); plt.close()
    print("  -> Saved qc_gate_fidelity.png")

def section3_quantum_algorithms():
    print("\n" + "="*60)
    print("Section 3 – Quantum Algorithm Complexity & Speedup")
    print("="*60)
    n_vals = np.array([10, 50, 100, 500, 1000, 5000, 10000])
    classical_sort = n_vals * np.log2(n_vals)
    grover_search = np.sqrt(n_vals)
    shors_factor = (np.log(n_vals)) ** 3
    classical_factor = np.exp(n_vals ** (1/3))
    vqe_shots = n_vals ** 2
    qaoa_depth = np.sqrt(n_vals)
    algorithms = [("Shor's (factoring)", "Exp BQP", "Poly classical->Poly quantum", "O(log³n)", "RSA break"),
                   ("Grover (unstruc search)", "√ speedup", "O(N) → O(√N)", "O(√N)", "DB search"),
                   ("QFT (Fourier)", "Exp speedup", "O(N logN) → O(log²N)", "O(log²N)", "Shor sub"),
                   ("HHL (linear sys)", "Exp spdup*", "O(N) → O(log N) (s,κ cond)", "O(log³N)", "ML potential"),
                   ("VQE (variational)", "Heuristic", "No proven speedup yet", "O(N³) shots", "Quantum chem"),
                   ("QAOA (opt)", "Heuristic", "Approx, parameter tune", "O(γ×depth)", "Comb opt"),
                   ("QSVM (ML)", "Exponential*", "Feature map Hilbert", "O(log N) classify", "QML kernel"),
                   ("Quantum walk", "Polynomial", "Graph problems", "O(t√N)", "Search+sim")]
    print(f"\n  Algorithm Complexity Scaling:")
    print(f"  {'N':<8} {'Classical O(N logN)':>20} {'Grover O(√N)':>15} {'Shor O(log³N)':>15}")
    print("-"*62)
    for i, n in enumerate(n_vals):
        print(f"  {n:<8} {classical_sort[i]:>20.1f} {grover_search[i]:>15.1f} {shors_factor[i]:>15.1f}")
    print(f"\n{'Algorithm':<28} {'Quantum Speedup':<20}")
    print("-"*52)
    for name, complexity, speedup, formal, app in algorithms:
        print(f"  {name:<26} {speedup:<20} [{app}]")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))
    ax1.loglog(n_vals, classical_sort, 'b-o', ms=6, label="Classical sort O(N logN)")
    ax1.loglog(n_vals, grover_search, 'g-s', ms=6, label="Grover O(√N)")
    ax1.loglog(n_vals, shors_factor, 'r-^', ms=6, label="QFT/Shor O(log³N)")
    ax1.set_xlabel("Problem Size N"); ax1.set_ylabel("Operations (log scale)")
    ax1.set_title("Quantum vs Classical Algorithm Scaling"); ax1.legend(fontsize=8)
    grover_speedup = classical_sort / grover_search
    ax2.loglog(n_vals, grover_speedup, 'g-o', ms=7, label="Grover vs classical sort")
    ax2.set_xlabel("N"); ax2.set_ylabel("Speedup factor")
    ax2.set_title("Grover Speedup vs Problem Size"); ax2.legend()
    plt.tight_layout()
    plt.savefig("qc_algorithms.png", dpi=100); plt.close()
    print("  -> Saved qc_algorithms.png")

def section4_error_correction():
    print("\n" + "="*60)
    print("Section 4 – Quantum Error Correction & Fault Tolerance")
    print("="*60)
    physical_error_rates = np.logspace(-4, -1, 100)
    repetition_code_3 = physical_error_rates ** 2 * 3
    repetition_code_5 = physical_error_rates ** 3 * 10
    surface_code_d3 = (physical_error_rates / 0.01) ** 2 * physical_error_rates
    surface_code_d5 = (physical_error_rates / 0.01) ** 3 * physical_error_rates
    threshold = 0.01
    qec_codes = [("Repetition code (3)", 3, 1, 1, "Bit or phase errors, not both"),
                  ("Steane [[7,1,3]]", 7, 1, 3, "Correct any 1-qubit error"),
                  ("Surface code (d=3)", 9, 1, 3, "Planar, topological"),
                  ("Surface code (d=5)", 25, 1, 5, "Planar, higher distance"),
                  ("Surface code (d=11)", 121, 1, 11, "IBM Condor target"),
                  ("Color code", 7, 1, 3, "Transversal T gate"),
                  ("Bivariate bicycle", 144, 12, 12, "2023 IBM bicycle code"),
                  ("GKP (bosonic)", 1, 1, "bosonic", "Oscillator encoding"),
                  ("Toric code", 2*17**2, 2, 17, "Periodic boundary"),
                  ("Floquet code", 6, 1, 3, "Periodic QEC circuit")]
    resource_overhead = [("Physical qubits/logical", n[1], "Physical overhead ratio") for n in qec_codes[:6]]
    print(f"\n  Quantum Error Correction Codes:")
    print(f"  Threshold error rate: {threshold:.0%}")
    print(f"\n{'QEC Code':<26} {'Phys qubits':>12} {'Dist':>6}")
    print("-"*46)
    for name, n_phys, n_logical, dist, note in qec_codes:
        print(f"  {name:<24} {n_phys:>12} {str(dist):>6}  [{note[:30]}]")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))
    ax1.loglog(physical_error_rates, physical_error_rates, 'k--', lw=1.5, alpha=0.5, label="No correction")
    ax1.loglog(physical_error_rates, repetition_code_3, 'b-', lw=2, label="Repetition=3")
    ax1.loglog(physical_error_rates, repetition_code_5, 'g-', lw=2, label="Repetition=5")
    ax1.loglog(physical_error_rates, surface_code_d3, 'r-', lw=2, label="Surface d=3")
    ax1.loglog(physical_error_rates, surface_code_d5, 'm-', lw=2, label="Surface d=5")
    ax1.axvline(threshold, color='gray', lw=1.5, linestyle=':', label=f"Threshold={threshold:.0%}")
    ax1.set_xlabel("Physical Error Rate"); ax1.set_ylabel("Logical Error Rate")
    ax1.set_title("Error Correction Threshold Analysis"); ax1.legend(fontsize=7)
    qec_names = [q[0].split("(")[0].strip() for q in qec_codes[:6]]
    qec_oh = [q[1] for q in qec_codes[:6]]
    ax2.bar(qec_names, qec_oh, color="steelblue", alpha=0.85, edgecolor='k')
    ax2.set_ylabel("Physical Qubit Overhead"); ax2.set_title("QEC Code Physical Qubit Overhead")
    ax2.set_xticklabels(qec_names, rotation=25, ha='right', fontsize=8)
    plt.tight_layout()
    plt.savefig("qc_error_correction.png", dpi=100); plt.close()
    print("  -> Saved qc_error_correction.png")

def section5_noise_models():
    print("\n" + "="*60)
    print("Section 5 – Quantum Noise Models & Channel Capacity")
    print("="*60)
    n_noise_sim = 1000
    p_depolarize = 0.005
    p_dephase = 0.002
    p_amplitude_damp = 0.003
    ideal_states = rng.uniform(0, 1, (n_noise_sim, 2))
    ideal_probs = np.exp(ideal_states) / np.sum(np.exp(ideal_states), axis=1, keepdims=True)
    depolarized = ideal_probs * (1 - p_depolarize) + p_depolarize * 0.5
    channel_fidelity_dep = (ideal_probs * depolarized).sum(axis=1)
    channel_fidelity_ideal = (ideal_probs ** 2).sum(axis=1)
    noise_channels = [("Depolarizing (p)", "Fully mixed → p/2(I)", "Universal gate noise", "p"),
                       ("Dephasing (T2)", "Off diag decay", "Phase noise, T2", "1 - e^(-t/T2)"),
                       ("Amplitude damp (T1)", "Relax to |0>", "Energy loss, T1", "1 - e^(-t/T1)"),
                       ("Bit flip (p_x)", "X error prob p", "Hamiltonian perturb", "p_x"),
                       ("Phase flip (p_z)", "Z error prob p", "Dephasing equiv", "p_z"),
                       ("Generalized amp damp", "Thermal relax", "Finite temperature", "(n_th+1)/T1"),
                       ("Coherent error", "Systematic rotation", "Crosstalk/calibration", "Δθ over-rotate"),
                       ("Readout error", "SPAM error", "State prep + measure", "1-F_SPAM")]
    error_mitigation = [("Zero Noise Extrapolation (ZNE)", "Amplify noise, extrapolate to 0"),
                          ("Probabilistic Error Cancel (PEC)", "Quasi-probability Monte Carlo"),
                          ("Clifford Data Regression (CDR)", "Learn error model from Cliffords"),
                          ("Virtual Distillation", "Multi-copy purification"),
                          ("Measurement Error Mitigation", "Calibration matrix inversion"),
                          ("DD (Dynamical Decoupling)", "Pulse sequence refocusing")]
    dep_avg = channel_fidelity_dep.mean()
    ideal_avg = channel_fidelity_ideal.mean()
    print(f"\n  Quantum Noise Channel Simulation ({n_noise_sim} states):")
    print(f"  Ideal fidelity: {ideal_avg:.4f}")
    print(f"  After depolarizing (p={p_depolarize}): {dep_avg:.4f}")
    print(f"  Fidelity degradation: {(1-dep_avg/ideal_avg)*100:.2f}%")
    print(f"\n{'Noise Channel':<28} {'Error Source':<24}")
    print("-"*56)
    for channel, math, source, param in noise_channels:
        print(f"  {channel:<26} {source:<24} [{param}]")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))
    ax1.hist(channel_fidelity_ideal, bins=50, density=True, alpha=0.6, color="green", label="Ideal")
    ax1.hist(channel_fidelity_dep, bins=50, density=True, alpha=0.6, color="red", label=f"Depolarizing (p={p_depolarize})")
    ax1.set_xlabel("State Fidelity"); ax1.set_title("Fidelity: Ideal vs Depolarizing Channel"); ax1.legend()
    t_rel = np.linspace(0, 5, 200)
    ax2.plot(t_rel, np.exp(-t_rel), 'b-', lw=2, label="T1 (amplitude damp)")
    ax2.plot(t_rel, np.exp(-t_rel / 0.5), 'r--', lw=2, label="T2 (dephasing, T2<T1)")
    ax2.plot(t_rel, np.exp(-t_rel) * np.cos(20 * t_rel) ** 2, 'g:', lw=1.5, label="Ramsey decay")
    ax2.set_xlabel("Time (t/T1)"); ax2.set_ylabel("Population / Coherence")
    ax2.set_title("Relaxation Decay Curves"); ax2.legend()
    plt.tight_layout()
    plt.savefig("qc_noise_models.png", dpi=100); plt.close()
    print("  -> Saved qc_noise_models.png")

def section6_nisq_benchmarks():
    print("\n" + "="*60)
    print("Section 6 – NISQ Benchmarks & Quantum Volume")
    print("="*60)
    n_devices = 20
    qubit_counts = rng.choice([5, 10, 25, 32, 65, 72, 105, 127, 156, 433, 1121], n_devices,
                               replace=True)
    qv_values = np.clip(2 ** np.log2(qubit_counts) * rng.uniform(0.3, 1.2, n_devices), 8, 65536).astype(int)
    clops = rng.lognormal(np.log(5000), 0.5, n_devices)
    nisq_benchmarks = [("Quantum Volume (QV)", "2^d circuit fidelity", "IBM standard", "Higher=better"),
                         ("CLOPS", "Circuit layer ops/s", "IBM throughput", "Higher=better"),
                         ("#AQ (algorithmic Q)", "IonQ metric", "Circuit success at size n", "Higher=better"),
                         ("Mirror benchmarking", "Bidirectional circuits", "Cross-platform", "Fidelity"),
                         ("Randomized benchmarks", "EPG per Clifford", "Universal", "Error/gate"),
                         ("Application bench (QASMbench)", "App circuits", "NAS benchmark equiv", "Success rate"),
                         ("Q-score (Atos)", "MaxCut approx", "Graph optimization", "Higher=better")]
    qv_best = [("IBM Eagle r3 (127Q)", 512, 5000, 2022),
                ("IonQ Aria (25Q)", 4000000, 25, 2023),
                ("Quantinuum H2 (32Q)", "TBD", 32, 2023),
                ("Google Sycamore (72Q)", 64, "N/A", 2021),
                ("Rigetti Aspen M-3", 64, 1000, 2022)]
    print(f"\n  NISQ Device Benchmark Analysis ({n_devices} devices):")
    print(f"  QV range: {qv_values.min()} – {qv_values.max()}")
    print(f"  CLOPS P50: {np.median(clops):.0f}, P95: {np.percentile(clops, 95):.0f}")
    print(f"\n{'Benchmark':<26} {'What Measures':<24} {'Better':>8}")
    print("-"*62)
    for name, measures, origin, better in nisq_benchmarks:
        print(f"  {name:<24} {measures:<24} {better:>8}")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))
    ax1.scatter(qubit_counts, qv_values, c=np.log10(clops), cmap="viridis", s=80, alpha=0.8)
    ax1.set_xlabel("Qubit Count"); ax1.set_ylabel("Quantum Volume")
    ax1.set_xscale("log"); ax1.set_yscale("log")
    ax1.set_title("Quantum Volume vs Qubit Count (color=CLOPS)")
    plt.colorbar(ax1.collections[0], ax=ax1, label="log10(CLOPS)")
    ax2.hist(np.log10(np.maximum(clops, 1)), bins=15, color="darkorange", alpha=0.85, edgecolor='k')
    ax2.set_xlabel("log10(CLOPS)"); ax2.set_ylabel("Count (devices)")
    ax2.set_title("CLOPS Distribution Across NISQ Devices")
    plt.tight_layout()
    plt.savefig("qc_nisq_benchmarks.png", dpi=100); plt.close()
    print("  -> Saved qc_nisq_benchmarks.png")

if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════╗")
    print("║   Quantum Computing Mastery Analytics           ║")
    print("║   Qubits · Fidelity · Algo · QEC · Noise · NISQ ║")
    print("╚══════════════════════════════════════════════════╝")
    section1_qubit_systems()
    section2_gate_fidelity()
    section3_quantum_algorithms()
    section4_error_correction()
    section5_noise_models()
    section6_nisq_benchmarks()
    print("\n" + "─"*60)
    print("Quantum Computing Analytics – Summary")
    print("─"*60)
    print("  • Trapped ion T1>1000s dominates coherence; SC qubits win on gate speed")
    print("  • RB extracts EPG ~0.001 — below 0.01 threshold needed for fault tolerance")
    print("  • Grover provides √N search speedup; Shor provides exponential factoring speedup")
    print("  • Surface code threshold ~1%: below this, QEC overhead helps not hurts")
    print("  • Depolarizing noise at p=0.005 reduces average circuit fidelity by ~0.5%")
    print("  • IonQ #AQ metric bridges gap: 32 #AQ >> 127 physical qubits with poor fidelity")
    print("─"*60)
