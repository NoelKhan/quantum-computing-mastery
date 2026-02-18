# Quantum Computing Mastery - Quick Start

## 5-Minute Setup

### 1. Install Dependencies

```bash
cd quantum-computing-mastery
make setup
# or manually:
pip install -r requirements.txt
```

### 2. Run First Demo

```bash
make demo
# or:
python3 run_demos.py
```

---

## Learning Path

### Phase 1: Qubits & Quantum States (1-2 weeks)

**Topics:**
- Qubit representation (Bloch sphere)
- Superposition & entanglement
- Quantum gates (X, Y, Z, H, CNOT)
- Measurement

**Projects:**

```bash
cd 01-qubits
python3 bloch_sphere.py
python3 bell_states.py
```

**Key Concepts:**
- Qubit state: `|ψ⟩ = α|0⟩ + β|1⟩` where `|α|² + |β|² = 1`
- Hadamard gate: `H = (1/√2)[[1, 1], [1, -1]]`
- Bell state: `|Φ+⟩ = (|00⟩ + |11⟩)/√2`

---

### Phase 2: Quantum Algorithms (3-4 weeks)

**Topics:**
- Deutsch-Jozsa algorithm
- Grover's search algorithm
- Shor's factoring algorithm
- Quantum Fourier Transform (QFT)

**Projects:**

```bash
cd 02-algorithms
python3 deutsch_jozsa.py
python3 grover_search.py
python3 shor_algorithm.py
```

**Applications:**
- Database search (quadratic speedup)
- Factorization (exponential speedup)
- Period finding

---

### Phase 3: Error Correction (2-3 weeks)

**Topics:**
- Quantum noise & decoherence
- Bit-flip & phase-flip codes
- Shor code (9-qubit)
- Surface codes

**Projects:**

```bash
cd 03-error-correction
python3 bit_flip_code.py
python3 shor_code.py
```

**Why Important:**
- Real quantum computers are noisy (NISQ era)
- Error rates ~0.1-1% per gate
- Need 1000+ physical qubits per logical qubit

---

## Quick Reference

### Create Bell State

```python
from qiskit import QuantumCircuit

# 2-qubit circuit
qc = QuantumCircuit(2, 2)

# Hadamard on qubit 0
qc.h(0)

# CNOT (control=0, target=1)
qc.cx(0, 1)

# Measure
qc.measure([0, 1], [0, 1])

# Draw circuit
print(qc.draw())
```

### Run on Simulator

```python
from qiskit_aer import AerSimulator

# Simulate
simulator = AerSimulator()
job = simulator.run(qc, shots=1000)
result = job.result()
counts = result.get_counts()
print(counts)  # {'00': ~500, '11': ~500}
```

### Grover's Algorithm

```python
from qiskit import QuantumCircuit
import numpy as np

n = 3  # Search 2^3 = 8 items
qc = QuantumCircuit(n, n)

# Initialize superposition
qc.h(range(n))

# Oracle (mark target state)
qc.cz(0, 2)

# Diffusion operator
qc.h(range(n))
qc.x(range(n))
qc.h(2)
qc.ccx(0, 1, 2)
qc.h(2)
qc.x(range(n))
qc.h(range(n))

qc.measure(range(n), range(n))
```

---

## Tech Stack

**Quantum Frameworks:**
- **Qiskit** (IBM) - Most popular, this course uses it
- Cirq (Google) - Alternative
- PennyLane (Xanadu) - Quantum ML
- Q# (Microsoft) - Quantum development kit

**Hardware Access:**
- IBM Quantum Experience (free tier)
- AWS Braket
- Azure Quantum

**Simulators:**
- Qiskit Aer (local)
- IBM Quantum Simulator (cloud)

---

## Career Applications

**Job Roles:**
- Quantum Algorithm Developer
- Quantum Software Engineer
- Quantum Research Scientist
- Quantum Cryptographer

**Industries:**
- Finance (portfolio optimization)
- Pharma (drug discovery)
- Cryptography (post-quantum)
- Materials science
- Optimization problems

**Average Salary:** $120,000 - $200,000 (US)

**Note:** Field is still emerging, most roles require PhD

---

## Practical Applications

### 1. Quantum Cryptography (QKD)

```bash
python3 examples/quantum_key_distribution.py
```

### 2. Molecular Simulation

```bash
pip install qiskit-nature
python3 examples/h2_molecule.py
```

### 3. Optimization (QAOA)

```bash
python3 examples/max_cut_qaoa.py
```

---

## Quantum vs Classical

| Task | Classical | Quantum | Speedup |
|------|-----------|---------|---------|
| **Database Search** | O(N) | O(√N) | Quadratic |
| **Factorization** | Exponential | Polynomial | Exponential |
| **Simulation** | Exponential | Polynomial | Exponential |
| **ML Training** | Varies | Potentially faster | TBD |

---

## Hardware Constraints (2024)

**IBM Quantum:**
- 127 qubits (largest public)
- ~0.1% error rate per gate
- Coherence time ~100 μs

**Limitations:**
- NISQ (Noisy Intermediate-Scale Quantum)
- Limited circuit depth (~100 gates)
- No fault-tolerant error correction yet

**Future (2030s):**
- 1,000+ logical qubits
- Fault-tolerant quantum computing
- Practical applications

---

## Troubleshooting

### Qiskit Installation Error

```bash
pip install --upgrade pip setuptools wheel
pip install qiskit --no-cache-dir
```

### IBM Quantum Access

```python
from qiskit_ibm_runtime import QiskitRuntimeService

# Save account (one time)
QiskitRuntimeService.save_account(channel="ibm_quantum", token="YOUR_TOKEN")

# Use account
service = QiskitRuntimeService()
backend = service.least_busy(operational=True, simulator=False)
```

### Circuit Too Deep

Reduce circuit depth:

- Use native gates (U3, CX for IBM)
- Optimize transpilation
- Run on simulator

---

## Learning Resources

**Books:**
- "Quantum Computation and Quantum Information" - Nielsen & Chuang
- "Dancing with Qubits" - Robert Sutor (beginner-friendly)

**Online:**
- [Qiskit Textbook](https://qiskit.org/textbook/)
- [IBM Quantum Learning](https://learning.quantum.ibm.com/)

**YouTube:**
- Qiskit YouTube Channel
- Microsoft Quantum (Kat Lik)

---

## Next Steps

1. Complete all 3 modules
2. Get IBM Quantum account (free)
3. Run circuits on real hardware
4. Explore Qiskit Nature (chemistry)
5. Try Qiskit Machine Learning

**See also:**
- [README.md](README.md) - Full documentation
- [dsp-signal-processing-mastery](../dsp-signal-processing-mastery/) - Classical signal processing

---

**Built for Quantum Engineers** ⚛️🔬  
**Part of Self-Made University**
