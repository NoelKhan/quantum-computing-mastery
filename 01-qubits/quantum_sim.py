import numpy as np

# Define Quantum Gates (Matrices)
# Identity
I = np.array([[1, 0],
              [0, 1]], dtype=complex)

# Hadamard (Superposition)
H = (1/np.sqrt(2)) * np.array([[1, 1],
                               [1, -1]], dtype=complex)

# Pauli-X (NOT Gate)
X = np.array([[0, 1],
              [1, 0]], dtype=complex)

# CNOT (Controlled NOT) - 4x4 Matrix for 2 qubits
CNOT = np.array([[1, 0, 0, 0],
                 [0, 1, 0, 0],
                 [0, 0, 0, 1],
                 [0, 0, 1, 0]], dtype=complex)

def get_state_vector(state):
    """Pretty print the state vector."""
    # For 2 qubits: |00>, |01>, |10>, |11>
    labels = ["|00>", "|01>", "|10>", "|11>"]
    res = ""
    for i in range(len(state)):
        if abs(state[i]) > 0.001:
            res += f"{state[i]:.2f}{labels[i]} + "
    return res.strip(" + ")

def main():
    print("--- Quantum Circuit Simulation (Bell State) ---")
    
    # 1. Initialize 2 Qubits in state |00>
    # q0 = |0>, q1 = |0>
    # System state = |0> ⊗ |0> = [1, 0, 0, 0]^T
    psi = np.array([1, 0, 0, 0], dtype=complex)
    print(f"Initial State: {get_state_vector(psi)}")
    
    # 2. Apply Hadamard to q0
    # Circuit: H(q0) ⊗ I(q1)
    # This puts q0 into superposition: (|0> + |1>) / sqrt(2)
    # System state becomes: (|00> + |10>) / sqrt(2)
    op1 = np.kron(H, I) # Kronecker product to make 4x4 operator
    psi = np.dot(op1, psi)
    print(f"After H(q0):   {get_state_vector(psi)}")
    
    # 3. Apply CNOT (Control: q0, Target: q1)
    # If q0 is 0, q1 stays 0. If q0 is 1, q1 flips to 1.
    # Since q0 is in superposition, we entangle them!
    # State becomes: (|00> + |11>) / sqrt(2) -> The Bell State
    psi = np.dot(CNOT, psi)
    print(f"After CNOT:    {get_state_vector(psi)}")
    
    print("\n--- Measurement ---")
    # Simulate measurement by sampling probability distribution
    probs = np.abs(psi)**2
    print(f"Probabilities: |00>: {probs[0]:.2f}, |01>: {probs[1]:.2f}, |10>: {probs[2]:.2f}, |11>: {probs[3]:.2f}")
    
    # Collapse wavefunction
    outcome = np.random.choice([0, 1, 2, 3], p=probs)
    labels = ["00", "01", "10", "11"]
    print(f"Measured:      {labels[outcome]}")
    print("Notice: You will never measure 01 or 10. The qubits are entangled!")

if __name__ == "__main__":
    main()
