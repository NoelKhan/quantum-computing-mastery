# Quantum Computing Mastery

Quantum computing from first principles, simulated in plain NumPy: state vectors, gates and
circuits, the standard algorithms, and quantum error correction. No quantum SDK is needed; every
gate is a small matrix applied to a vector of amplitudes, so each step can be read and checked.

The test suite checks the physics, not just that the code runs: Grover's search finds its
target, the QFT circuit equals the discrete Fourier transform, teleportation delivers the sent
state, and the error-correcting codes recover from every single-qubit error.

## What's here

| Folder                         | Contents                                                                                                                                 |
| ------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------- |
| `01-qubits/`                   | Notes on qubits, the Bloch sphere and entanglement, and a Bell state built by hand with Kronecker products.                              |
| `02-quantum-gates-circuits/`   | `QuantumState`, the standard one- and two-qubit gates, and a `QuantumCircuit` that applies gates to any qubits and samples measurements. |
| `03-quantum-simulator/`        | A second circuit simulator with Grover's search (multi-controlled-Z oracle and diffusion), the QFT circuit, and the four Bell states.    |
| `04-algorithms/`               | Teleportation, with the measurement-based corrections written as controlled gates (deferred measurement).                                |
| `05-quantum-algorithms/`       | Deutsch-Jozsa, Bernstein-Vazirani, Simon, Grover, QFT, phase estimation, Shor's factoring (with classical period finding), VQE and QAOA. |
| `06-error-correction/`         | A classical warm-up: the 9-bit majority-vote structure of Shor's code.                                                                   |
| `07-quantum-error-correction/` | Pauli error models; the 3-qubit bit-flip code; Shor, Steane, repetition and surface codes.                                               |
| `analytics/`                   | Plots comparing qubit technologies, gate fidelities, algorithms, error-correction overheads and NISQ benchmarks (illustrative figures).  |

Qubit 0 is the most significant bit of a basis-state index throughout, so `|q0 q1 q2⟩` reads
left to right.

## Running it

```bash
python -m venv .venv && source .venv/bin/activate
make setup        # numpy, scipy, matplotlib, pytest
make test         # the test suite
python 03-quantum-simulator/quantum_simulator.py
python 04-algorithms/teleportation.py
python 05-quantum-algorithms/algorithms.py
```

The analytics scripts save their figures as PNG files in the current directory.
`python run_demos.py` opens a small menu for running things interactively.

## Tests

`tests/` holds two kinds of check:

- **Correctness:** CNOT and SWAP on adjacent, non-adjacent and reversed qubits; GHZ and Bell
  states; Grover on 2-5 qubits; the QFT circuit against the DFT matrix; teleportation of
  `|0⟩`, `|1⟩`, `|+⟩` and `|−⟩`; Deutsch-Jozsa; Shor factoring 15, 21 and 35; the bit-flip
  code against each single flip; and the Shor code's states against every single-qubit X, Y and
  Z error.
- **Smoke:** every script with a `__main__` block runs to completion, headless.

CI runs the same checks on every push and pull request (`.github/workflows/ci.yml`).

## Limits

These are teaching simulators. A state vector of n qubits holds 2^n amplitudes, so they are
practical up to roughly 20 qubits. There is no noise model in the circuit simulators, and Shor's
algorithm finds the period classically.

## License

[MIT](LICENSE)
