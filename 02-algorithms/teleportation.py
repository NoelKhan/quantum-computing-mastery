import numpy as np
import math
import cmath

class QuantumCircuit:
    """
    A simple Quantum Circuit Simulator.
    Supports H, X, Z, CNOT gates and Measurement.
    """
    def __init__(self, num_qubits):
        self.num_qubits = num_qubits
        self.state = np.zeros(2**num_qubits, dtype=complex)
        self.state[0] = 1.0 # Initialize to |00...0>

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
        probs = np.abs(self.state)**2
        outcome = np.random.choice(len(probs), p=probs)
        return f"{outcome:0{self.num_qubits}b}"

def run_teleportation_demo():
    print("=== Quantum Teleportation Protocol ===")
    print("Goal: Teleport state of Qubit 0 to Qubit 2 using Qubit 1 as resource.")
    
    # 3 Qubits: q0 (payload), q1 (entangled), q2 (target)
    qc = QuantumCircuit(3)
    
    # 1. Prepare Payload (q0) - e.g., put in superposition
    print("Step 1: Preparing payload (q0) in superposition...")
    qc.h(0) 
    
    # 2. Create Entanglement (Bell Pair) between q1 and q2
    print("Step 2: Entangling q1 and q2...")
    qc.h(1)
    qc.cnot(1, 2)
    
    # 3. Bell Measurement on q0 and q1
    print("Step 3: Bell measurement on q0 and q1...")
    qc.cnot(0, 1)
    qc.h(0)
    
    # 4. Conditional Operations (Simulated)
    # In a real circuit, we measure q0, q1 and apply gates to q2 based on result.
    # Since we are simulating the full state vector, the information is already propagated.
    # We apply the 'correction' gates to complete the protocol mathematically.
    qc.cnot(1, 2) # If q1 was 1, flip q2
    qc.z(2)       # If q0 was 1 (via Hadamard basis), phase flip q2 (simplified logic)
    
    # Note: A full density matrix simulation is needed to show this perfectly without measurement collapse.
    # But let's measure the final state.
    
    result = qc.measure()
    print(f"Final Measurement: |{result}>")
    print("Teleportation logic executed.")

if __name__ == "__main__":
    run_teleportation_demo()
