import numpy as np
import math


class QuantumCircuit:
    """
    A simple Quantum Circuit Simulator.
    Supports H, X, Z, CNOT gates and Measurement.
    """

    def __init__(self, num_qubits):
        self.num_qubits = num_qubits
        self.state = np.zeros(2**num_qubits, dtype=complex)
        self.state[0] = 1.0  # Initialize to |00...0>

    def h(self, qubit):
        """Apply Hadamard gate"""
        self._apply_gate(qubit, np.array([[1, 1], [1, -1]]) / math.sqrt(2))

    def x(self, qubit):
        """Apply Pauli-X (NOT) gate"""
        self._apply_gate(qubit, np.array([[0, 1], [1, 0]]))

    def z(self, qubit):
        """Apply Pauli-Z gate"""
        self._apply_gate(qubit, np.array([[1, 0], [0, -1]]))

    def cnot(self, control, target):
        """Apply CNOT gate"""
        # Construct full operator (simplified for 2-3 qubits)
        # For general case, we swap qubits to be adjacent, apply, then swap back
        # Here we implement a manual state update for simplicity
        new_state = np.zeros_like(self.state)
        N = self.num_qubits

        for i in range(len(self.state)):
            if abs(self.state[i]) > 0:
                # Check control bit
                if (i >> (N - 1 - control)) & 1:
                    # Flip target bit
                    target_idx = i ^ (1 << (N - 1 - target))
                    new_state[target_idx] += self.state[i]
                else:
                    new_state[i] += self.state[i]
        self.state = new_state

    def cz(self, control, target):
        """Apply controlled-Z: phase-flip states where both qubits are 1"""
        N = self.num_qubits
        for i in range(len(self.state)):
            if (i >> (N - 1 - control)) & 1 and (i >> (N - 1 - target)) & 1:
                self.state[i] = -self.state[i]

    def _apply_gate(self, qubit, gate_matrix):
        # Tensor product construction
        # I (x) ... (x) Gate (x) ... (x) I
        N = self.num_qubits

        # Construct full operator
        op = np.array([[1]])
        for i in range(N):
            if i == qubit:
                op = np.kron(op, gate_matrix)
            else:
                op = np.kron(op, np.eye(2))

        self.state = np.dot(op, self.state)

    def measure(self):
        """Measure all qubits"""
        probs = np.abs(self.state) ** 2
        outcome = np.random.choice(len(probs), p=probs)
        return f"{outcome:0{self.num_qubits}b}"


def teleport(payload_ops):
    """Teleport qubit 0's state to qubit 2, using qubit 1 as the shared resource.

    payload_ops: gate names ("h", "x", "z") applied to qubit 0 first, to prepare
    the state being sent. Returns the circuit after the protocol.

    The measurement and classically controlled corrections are replaced by
    their quantum-controlled equivalents (the principle of deferred
    measurement): X on q2 controlled by q1, then Z on q2 controlled by q0.
    """
    qc = QuantumCircuit(3)
    for op in payload_ops:
        getattr(qc, op)(0)

    # Bell pair between q1 and q2
    qc.h(1)
    qc.cnot(1, 2)

    # Bell-basis change on q0 and q1
    qc.cnot(0, 1)
    qc.h(0)

    # Corrections
    qc.cnot(1, 2)
    qc.cz(0, 2)
    return qc


def qubit_state(qc, qubit):
    """Reduced density matrix of one qubit"""
    psi = np.moveaxis(qc.state.reshape([2] * qc.num_qubits), qubit, 0).reshape(2, -1)
    return psi @ psi.conj().T


def run_teleportation_demo():
    print("=== Quantum Teleportation Protocol ===")
    print("Goal: Teleport state of Qubit 0 to Qubit 2 using Qubit 1 as resource.")
    print("Steps: prepare q0, entangle q1-q2, Bell-basis change on q0-q1, corrections on q2.")
    print()

    for name, ops in [("|0>", []), ("|1>", ["x"]), ("|+>", ["h"]), ("|->", ["x", "h"])]:
        qc = teleport(ops)
        rho = qubit_state(qc, 2)
        # Bloch vector of q2: (Tr ρX, Tr ρY, Tr ρZ)
        bloch = [
            np.real(np.trace(rho @ m))
            for m in (np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]]))
        ]
        print(f"Sent {name:4s} -> qubit 2 Bloch vector ({bloch[0]:+.2f}, {bloch[1]:+.2f}, {bloch[2]:+.2f})")

    print()
    print(f"Sample measurement of all three qubits after sending |+>: |{teleport(['h']).measure()}>")


if __name__ == "__main__":
    run_teleportation_demo()
