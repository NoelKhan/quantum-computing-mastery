# Qubits and Superposition

## The qubit

- A classical bit is 0 or 1.
- A qubit's state is a normalized combination of |0⟩ and |1⟩:
  $|\psi\rangle = \alpha|0\rangle + \beta|1\rangle$, with $|\alpha|^2 + |\beta|^2 = 1$.
- Measuring it gives 0 with probability $|\alpha|^2$ and 1 with probability $|\beta|^2$, and
  leaves it in the state that was measured.

## The Bloch sphere

Up to a global phase, every single-qubit state is a point on a unit sphere:
$|\psi\rangle = \cos(\theta/2)|0\rangle + e^{i\varphi}\sin(\theta/2)|1\rangle$.

- North pole: |0⟩. South pole: |1⟩.
- Equator: equal superpositions, such as $|+\rangle = (|0\rangle + |1\rangle)/\sqrt{2}$ and
  $|-\rangle = (|0\rangle - |1\rangle)/\sqrt{2}$.
- Single-qubit gates are rotations of the sphere.

## Entanglement

Two qubits in a pure joint state are entangled when that state can't be written as one qubit's
state times the other's. The Bell state $(|00\rangle + |11\rangle)/\sqrt{2}$, built in `quantum_sim.py`, is the
simplest example: each qubit alone measures 0 or 1 at random, but when both are measured in the 0/1 basis the two results always agree.
The correlation can't carry a message by itself; teleportation (`../04-algorithms/`) still needs
two classical bits sent from Alice to Bob.

## Gates used here

- **X**: the quantum NOT. Swaps |0⟩ and |1⟩.
- **H** (Hadamard): turns |0⟩ into |+⟩ and |1⟩ into |−⟩.
- **CNOT**: flips the target qubit when the control is |1⟩. H on the control followed by CNOT
  turns |00⟩ into a Bell state.
