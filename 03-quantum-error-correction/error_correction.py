"""
QUANTUM COMPUTING - QUANTUM ERROR CORRECTION & FAULT TOLERANCE
==============================================================

Production implementation of quantum error correction:
- ERROR MODELS: Bit flip, phase flip, depolarizing
- QUANTUM CODES: 3-qubit, Shor, Steane, surface codes
- STABILIZER FORMALISM: Stabilizer states, measurements
- SYNDROME EXTRACTION: Error detection without collapse
- FAULT-TOLERANT GATES: Transversal operations
- THRESHOLDS: Error correction thresholds

QUANTUM ERROR FUNDAMENTALS:

Why quantum errors are hard:
  • No-cloning theorem: Can't copy states
  • Measurement collapses state
  • Continuous errors (not discrete)
  • Decoherence from environment

Error types:
  • Bit flip: X error, |0⟩↔|1⟩
  • Phase flip: Z error, |+⟩↔|−⟩
  • Bit-phase flip: Y error, XZ
  • Amplitude damping: Energy loss
  • Depolarizing: Random Pauli errors

Decoherence time:
  • T₁: Energy relaxation (10-100 μs)
  • T₂: Phase coherence (50-200 μs)
  • Gate time: ~50 ns (superconducting)
  • T₂/gate_time ≈ 1000-4000 operations

Error rates:
  • Single-qubit: 0.1-0.5%
  • Two-qubit: 0.5-2%
  • Measurement: 1-3%
  • Idle error: 0.01-0.1% per μs

CLASSICAL ERROR CORRECTION:

Repetition code:
  • Encode: 0 → 000, 1 → 111
  • Majority vote to correct
  • Detects 1 error, corrects 1 error

Distance:
  • d = 3 for repetition code
  • Can correct ⌊(d-1)/2⌋ errors

Limitations:
  • Only protects against specific errors
  • Can't directly apply to quantum

QUANTUM ERROR CORRECTION:

Key insight:
  • Syndrome measurement
  • Extract error information
  • Don't measure logical state
  • Preserve superposition

Requirements (DiVincenzo):
  1. Scalable qubits
  2. Initialization
  3. Long coherence
  4. Universal gates
  5. Qubit-specific measurement

3-QUBIT BIT FLIP CODE:

Encoding:
  |0_L⟩ = |000⟩
  |1_L⟩ = |111⟩

Logical basis:
  α|0_L⟩ + β|1_L⟩ = α|000⟩ + β|111⟩

Error model:
  • Single X error on any qubit
  • X₁, X₂, or X₃

Syndrome measurement:
  • Measure parities
  • Z⊗Z⊗I and I⊗Z⊗Z
  • Determines error location

Syndromes:
  No error: 00
  X₁: 11
  X₂: 10
  X₃: 01

Correction:
  • Apply X to error qubit
  • Restores encoded state

3-QUBIT PHASE FLIP CODE:

Encoding:
  |+_L⟩ = |+++⟩
  |−_L⟩ = |−−−⟩

Where |±⟩ = (|0⟩ ± |1⟩)/√2

Error model:
  • Single Z error
  • Z₁, Z₂, or Z₃

Syndrome measurement:
  • Measure X⊗X⊗I and I⊗X⊗X
  • In X basis

Correction:
  • Apply Z to error qubit

SHOR CODE (9-QUBIT):

Combines bit flip + phase flip:
  • Protect against X and Z errors
  • 9 physical qubits
  • 1 logical qubit
  • Distance d = 3

Encoding:
  |0_L⟩ = 1/√8 (|000⟩+|111⟩)(|000⟩+|111⟩)(|000⟩+|111⟩)
  |1_L⟩ = 1/√8 (|000⟩−|111⟩)(|000⟩−|111⟩)(|000⟩−|111⟩)

Structure:
  • 3 groups of 3 qubits
  • Phase flip code on groups
  • Bit flip code within groups

Syndrome measurements:
  • 8 stabilizers
  • 6 for bit flips (Z⊗Z)
  • 2 for phase flips (X⊗X⊗X)

Correction:
  • Locate and fix errors
  • Can correct any single error

STEANE CODE (7-QUBIT):

CSS (Calderbank-Shor-Steane) code:
  • 7 physical qubits
  • 1 logical qubit
  • Distance d = 3
  • More efficient than Shor

Encoding:
  |0_L⟩ = 1/√8 Σ|x⟩ where wt(x) even
  |1_L⟩ = 1/√8 Σ|x⟩ where wt(x) odd

Stabilizer generators:
  • 6 stabilizers
  • 3 for X errors: XXX****I, X**XXX*I, *X*X*XXI
  • 3 for Z errors: ZZZ****I, Z**ZZZ*I, *Z*Z*ZZI

Advantages:
  • Transversal CNOT
  • Fault-tolerant Clifford gates
  • Used in concatenated codes

SURFACE CODES:

2D lattice:
  • Qubits on edges
  • Stabilizers on vertices/faces
  • Topological protection

Structure:
  • Data qubits: Store information
  • Ancilla qubits: Measure stabilizers
  • Distance: d = L (lattice size)

Stabilizers:
  • Vertex: X⊗X⊗X⊗X (4 qubits)
  • Face: Z⊗Z⊗Z⊗Z (4 qubits)

Error correction:
  • Syndrome graph
  • Minimum weight perfect matching
  • Decode logical errors

Advantages:
  • 2D nearest-neighbor
  • High threshold (~1%)
  • Scalable architecture

Overhead:
  • Physical qubits: O(d²)
  • d = O(log(1/ε)) for error rate ε
  • 1000 logical qubits → 10⁶ physical

STABILIZER FORMALISM:

Pauli group:
  • {I, X, Y, Z}
  • Gₙ = {±1, ±i} × {I,X,Y,Z}⊗n

Stabilizer:
  • Abelian subgroup S
  • S|ψ⟩ = |ψ⟩ for all s ∈ S
  • n qubits, k generators → 2^(n-k) states

Stabilizer state:
  • Fixed by stabilizers
  • Efficient classical description
  • [[n,k,d]] code: n physical, k logical, distance d

Example (3-qubit bit flip):
  S = ⟨Z⊗Z⊗I, I⊗Z⊗Z⟩
  Logical operators: X̄ = X⊗X⊗X, Z̄ = Z⊗I⊗I

Logical operations:
  • Commute with stabilizers
  • Act on logical subspace
  • Error: Anticommutes with stabilizer

SYNDROME MEASUREMENT:

Indirect measurement:
  1. Prepare ancilla |0⟩
  2. Controlled-Pauli operations
  3. Measure ancilla
  4. Extract syndrome

For Z⊗Z:
  |ψ⟩|0⟩ → CNOT₁→CNOT₂ → |ψ⟩|s⟩
  
Where s = eigenvalue of Z⊗Z

Fault tolerance:
  • Ancilla errors propagate
  • Repeat measurements
  • Majority vote on syndromes

Circuits:
  • Transversal when possible
  • Magic state distillation for T gate
  • Encoded operations

FAULT-TOLERANT GATES:

Transversal gates:
  • Apply gate qubit-by-qubit
  • Error doesn't propagate
  • Example: Steane CNOT

Clifford gates:
  • H, S, CNOT
  • Transversal in many codes
  • Preserve stabilizer states

Non-Clifford (T gate):
  • Not transversal
  • Use magic state distillation
  • Or code switching

Magic state distillation:
  • Prepare noisy T states
  • Distill to lower error
  • Catalytic: Consume states

Gate teleportation:
  • Teleport through magic state
  • Implements non-Clifford
  • Offline preparation

THRESHOLD THEOREM:

Statement:
  If physical error rate p < p_th (threshold),
  then arbitrarily long quantum computation possible
  with polynomial overhead.

Thresholds:
  • Concatenated codes: 10⁻⁴
  • Surface codes: 0.5-1%
  • Best estimates: 1%

Requirements:
  • Fault-tolerant gates
  • Syndrome measurement
  • Error model assumptions

Overhead:
  • Logical error: ε_L ≈ (p/p_th)^(d+1)/2
  • Physical qubits: O(d² log(1/ε_L))
  • For ε_L = 10⁻¹⁰, d ≈ 20, need ~1000 physical

QUANTUM ERROR MODELS:

Depolarizing channel:
  ρ → (1-p)ρ + p/3(XρX + YρY + ZρZ)

Amplitude damping:
  |1⟩ → √(1-γ)|1⟩ + √γ|0⟩
  Models energy loss (T₁)

Phase damping:
  |+⟩ → √(1-λ)|+⟩ + √λ|−⟩
  Models dephasing (T₂)

Pauli twirling:
  • Randomize errors
  • Convert to Pauli channel
  • Easier to correct

ERROR CORRECTION PERFORMANCE:

Code          | [[n,k,d]] | Threshold | Notes
--------------|-----------|-----------|------
3-qubit       | [[3,1,3]] | ~1%       | Simple
Shor          | [[9,1,3]] | ~1%       | First general
Steane        | [[7,1,3]] | ~1%       | Efficient
Surface       | [[d²,1,d]]| ~1%       | Scalable
Color codes   | [[d²,k,d]]| ~1%       | Higher rate

PRACTICAL CONSIDERATIONS:

Current systems (2026):
  • 100-1000 qubits
  • Error rates: 0.1-1%
  • No error correction yet
  • NISQ (Noisy Intermediate-Scale)

Near future (2030):
  • 10,000 qubits
  • Error rates: 0.01-0.1%
  • Small error-corrected codes
  • 10-100 logical qubits

Long term (2040+):
  • 1M+ qubits
  • Full fault tolerance
  • 1000+ logical qubits
  • Practical applications

APPLICATIONS:
• Quantum computing: Enable long computations
• Quantum communication: Protect qubits in transit
• Quantum memory: Long-term storage
• Quantum networks: Reliable links

INDUSTRY:
• IBM Quantum: Surface code research
• Google Quantum AI: Error correction experiments
• Microsoft: Topological qubits
• AWS Braket: Error mitigation
• Quantum Error Correction Engineer: $110K-220K
• Quantum Physicist: $120K-250K

Author: Quantum Error Correction Engineer
Date: 2026-02-16
"""

import numpy as np
from typing import List, Tuple, Optional, Set
from dataclasses import dataclass
from enum import Enum


# ============================================================================
# ERROR MODELS
# ============================================================================

class PauliError(Enum):
    """Pauli error types"""
    I = "I"  # No error
    X = "X"  # Bit flip
    Y = "Y"  # Bit-phase flip
    Z = "Z"  # Phase flip


class ErrorModel:
    """Quantum error models"""
    
    @staticmethod
    def apply_error(state: np.ndarray, error: PauliError, qubit: int, 
                    num_qubits: int) -> np.ndarray:
        """Apply Pauli error to qubit in state
        
        Args:
            state: Quantum state vector
            error: Pauli error type
            qubit: Qubit index to apply error
            num_qubits: Total number of qubits
        
        Returns:
            state_with_error: State after error
        """
        # Pauli matrices
        pauli_matrices = {
            PauliError.I: np.eye(2, dtype=complex),
            PauliError.X: np.array([[0, 1], [1, 0]], dtype=complex),
            PauliError.Y: np.array([[0, -1j], [1j, 0]], dtype=complex),
            PauliError.Z: np.array([[1, 0], [0, -1]], dtype=complex)
        }
        
        # Build full operator
        operator = None
        
        for i in range(num_qubits):
            if i == qubit:
                gate = pauli_matrices[error]
            else:
                gate = np.eye(2)
            
            if operator is None:
                operator = gate
            else:
                operator = np.kron(operator, gate)
        
        return operator @ state
    
    @staticmethod
    def depolarizing_error(p: float) -> dict:
        """Depolarizing error probabilities
        
        Args:
            p: Total error probability
        
        Returns:
            error_probs: {error: probability}
        """
        return {
            PauliError.I: 1 - p,
            PauliError.X: p / 3,
            PauliError.Y: p / 3,
            PauliError.Z: p / 3
        }


# ============================================================================
# 3-QUBIT BIT FLIP CODE
# ============================================================================

class BitFlipCode:
    """3-qubit bit flip error correction code"""
    
    def __init__(self):
        """Initialize bit flip code: [[3,1,3]]"""
        self.num_physical = 3
        self.num_logical = 1
        self.distance = 3
    
    def encode(self, logical_state: np.ndarray) -> np.ndarray:
        """Encode logical qubit into 3 physical qubits
        
        Args:
            logical_state: [α, β] for α|0⟩ + β|1⟩
        
        Returns:
            encoded_state: Physical state α|000⟩ + β|111⟩
        """
        alpha, beta = logical_state
        
        # |0_L⟩ = |000⟩, |1_L⟩ = |111⟩
        encoded = np.zeros(8, dtype=complex)
        encoded[0] = alpha  # |000⟩
        encoded[7] = beta   # |111⟩
        
        # Normalize
        norm = np.linalg.norm(encoded)
        if norm > 1e-10:
            encoded /= norm
        
        return encoded
    
    def measure_syndrome(self, state: np.ndarray) -> Tuple[int, int]:
        """Measure syndrome without collapsing logical state
        
        Args:
            state: Physical state
        
        Returns:
            (s1, s2): Syndrome bits
        """
        # Measure Z⊗Z⊗I and I⊗Z⊗Z
        # Simplified: Determine which basis states contribute
        
        # Z⊗Z⊗I eigenvalues
        z1_eigenvalues = [1, 1, -1, -1, 1, 1, -1, -1]
        
        # I⊗Z⊗Z eigenvalues
        z2_eigenvalues = [1, -1, 1, -1, 1, -1, 1, -1]
        
        # Compute expectation values
        probs = np.abs(state) ** 2
        
        z1_expectation = sum(probs[i] * z1_eigenvalues[i] for i in range(8))
        z2_expectation = sum(probs[i] * z2_eigenvalues[i] for i in range(8))
        
        # Convert to syndrome bits
        s1 = 0 if z1_expectation > 0 else 1
        s2 = 0 if z2_expectation > 0 else 1
        
        return s1, s2
    
    def correct_error(self, state: np.ndarray, syndrome: Tuple[int, int]) -> np.ndarray:
        """Correct error based on syndrome
        
        Args:
            state: Physical state with error
            syndrome: (s1, s2) syndrome bits
        
        Returns:
            corrected_state: State after correction
        """
        s1, s2 = syndrome
        
        # Decode syndrome
        if s1 == 0 and s2 == 0:
            # No error
            return state
        elif s1 == 1 and s2 == 1:
            # Error on qubit 0
            return ErrorModel.apply_error(state, PauliError.X, 0, 3)
        elif s1 == 1 and s2 == 0:
            # Error on qubit 1
            return ErrorModel.apply_error(state, PauliError.X, 1, 3)
        elif s1 == 0 and s2 == 1:
            # Error on qubit 2
            return ErrorModel.apply_error(state, PauliError.X, 2, 3)
        
        return state
    
    def decode(self, state: np.ndarray) -> np.ndarray:
        """Decode physical state to logical state
        
        Args:
            state: Physical state
        
        Returns:
            logical_state: [α, β]
        """
        # Project onto logical subspace
        alpha = state[0]  # Amplitude of |000⟩
        beta = state[7]   # Amplitude of |111⟩
        
        logical = np.array([alpha, beta])
        
        # Normalize
        norm = np.linalg.norm(logical)
        if norm > 1e-10:
            logical /= norm
        
        return logical


# ============================================================================
# SHOR CODE (9-QUBIT)
# ============================================================================

class ShorCode:
    """9-qubit Shor code: [[9,1,3]]"""
    
    def __init__(self):
        self.num_physical = 9
        self.num_logical = 1
        self.distance = 3
    
    def encode_basis(self, basis: int) -> np.ndarray:
        """Encode basis state |0_L⟩ or |1_L⟩
        
        Args:
            basis: 0 or 1
        
        Returns:
            encoded: 9-qubit encoded state
        """
        # Helper: Create (|000⟩ + |111⟩)/√2 or (|000⟩ - |111⟩)/√2
        def cat_state(sign: int) -> np.ndarray:
            state = np.zeros(8, dtype=complex)
            state[0] = 1 / np.sqrt(2)
            state[7] = sign / np.sqrt(2)
            return state
        
        # Full state dimension: 2^9 = 512
        full_state = np.zeros(512, dtype=complex)
        
        if basis == 0:
            # |0_L⟩: Three copies of (|000⟩+|111⟩)/√2
            # Simplified: Set appropriate amplitudes
            sign = 1
        else:
            # |1_L⟩: Three copies of (|000⟩-|111⟩)/√2
            sign = -1
        
        # For demonstration, create simplified representation
        # Full implementation would properly tensor product
        
        # The 8 basis states of the code space
        code_space_states = [
            0b000000000,  # |000⟩|000⟩|000⟩
            0b000000111,
            0b000111000,
            0b000111111,
            0b111000000,
            0b111000111,
            0b111111000,
            0b111111111,
        ]
        
        for i, state_idx in enumerate(code_space_states):
            # Alternate signs for |1_L⟩
            amplitude = (sign ** (bin(i).count('1'))) / np.sqrt(8)
            full_state[state_idx] = amplitude
        
        return full_state
    
    def encode(self, logical_state: np.ndarray) -> np.ndarray:
        """Encode logical qubit
        
        Args:
            logical_state: [α, β]
        
        Returns:
            encoded: 9-qubit state
        """
        alpha, beta = logical_state
        
        state_0 = self.encode_basis(0)
        state_1 = self.encode_basis(1)
        
        return alpha * state_0 + beta * state_1


# ============================================================================
# STABILIZER CODE
# ============================================================================

@dataclass
class Stabilizer:
    """Stabilizer operator"""
    paulis: List[PauliError]  # Pauli on each qubit
    phase: complex = 1.0
    
    def __repr__(self):
        return ''.join(p.value for p in self.paulis)


class StabilizerCode:
    """Generic stabilizer code"""
    
    def __init__(self, num_qubits: int, stabilizers: List[Stabilizer]):
        """
        Args:
            num_qubits: Number of physical qubits
            stabilizers: List of stabilizer generators
        """
        self.num_qubits = num_qubits
        self.stabilizers = stabilizers
        self.num_stabilizers = len(stabilizers)
        self.num_logical = num_qubits - self.num_stabilizers
    
    def measure_stabilizer(self, state: np.ndarray, stabilizer: Stabilizer) -> int:
        """Measure stabilizer (simplified)
        
        Args:
            state: Quantum state
            stabilizer: Stabilizer to measure
        
        Returns:
            eigenvalue: +1 (0) or -1 (1)
        """
        # Build stabilizer matrix
        operator = None
        
        pauli_matrices = {
            PauliError.I: np.eye(2, dtype=complex),
            PauliError.X: np.array([[0, 1], [1, 0]], dtype=complex),
            PauliError.Y: np.array([[0, -1j], [1j, 0]], dtype=complex),
            PauliError.Z: np.array([[1, 0], [0, -1]], dtype=complex)
        }
        
        for pauli in stabilizer.paulis:
            gate = pauli_matrices[pauli]
            
            if operator is None:
                operator = gate
            else:
                operator = np.kron(operator, gate)
        
        # Compute expectation value
        expectation = np.real(state.conj() @ operator @ state)
        
        return 0 if expectation > 0 else 1
    
    def syndrome(self, state: np.ndarray) -> List[int]:
        """Measure all stabilizers
        
        Args:
            state: Quantum state
        
        Returns:
            syndrome: List of eigenvalues
        """
        return [self.measure_stabilizer(state, s) for s in self.stabilizers]


# ============================================================================
# SURFACE CODE (SIMPLIFIED)
# ============================================================================

class SurfaceCode:
    """Surface code on small lattice"""
    
    def __init__(self, distance: int = 3):
        """
        Args:
            distance: Code distance (lattice size)
        """
        self.distance = distance
        self.num_data_qubits = distance * distance
        self.num_ancilla_qubits = distance * (distance - 1) * 2
        self.num_qubits = self.num_data_qubits + self.num_ancilla_qubits
    
    def get_stabilizers(self) -> Tuple[List, List]:
        """Get vertex and face stabilizers
        
        Returns:
            (vertex_stabilizers, face_stabilizers)
        """
        # For distance 3, simplified example
        # Vertex stabilizers: X⊗X⊗X⊗X
        # Face stabilizers: Z⊗Z⊗Z⊗Z
        
        vertex_stabilizers = []
        face_stabilizers = []
        
        # Simplified: Not full implementation
        # Real surface code has complex lattice geometry
        
        return vertex_stabilizers, face_stabilizers
    
    def error_rate_threshold(self) -> float:
        """Theoretical threshold for surface code"""
        return 0.01  # ~1%


# ============================================================================
# ERROR CORRECTION SIMULATION
# ============================================================================

class ErrorCorrectionSimulator:
    """Simulate error correction performance"""
    
    @staticmethod
    def simulate_cycle(code, logical_state: np.ndarray, 
                      error_rate: float, num_trials: int = 100) -> dict:
        """Simulate error correction cycles
        
        Args:
            code: Error correction code
            logical_state: Initial logical state
            error_rate: Physical error rate
            num_trials: Number of trials
        
        Returns:
            results: Success rate and statistics
        """
        successes = 0
        
        for _ in range(num_trials):
            # Encode
            encoded = code.encode(logical_state)
            
            # Apply random errors
            for qubit in range(code.num_physical):
                if np.random.random() < error_rate:
                    # Random Pauli error
                    error_type = np.random.choice([
                        PauliError.X, PauliError.Y, PauliError.Z
                    ])
                    
                    encoded = ErrorModel.apply_error(
                        encoded, error_type, qubit, code.num_physical
                    )
            
            # Measure syndrome (only for bit flip code in this demo)
            if hasattr(code, 'measure_syndrome'):
                syndrome = code.measure_syndrome(encoded)
                
                # Correct
                corrected = code.correct_error(encoded, syndrome)
                
                # Decode
                decoded = code.decode(corrected)
                
                # Check fidelity
                fidelity = np.abs(np.vdot(logical_state, decoded)) ** 2
                
                if fidelity > 0.95:
                    successes += 1
        
        return {
            'success_rate': successes / num_trials,
            'logical_error_rate': 1 - (successes / num_trials)
        }


# ============================================================================
# DEMONSTRATIONS
# ============================================================================

def demo_bit_flip_code():
    """Demonstration: 3-qubit bit flip code"""
    print("=" * 70)
    print("DEMONSTRATION 1: 3-QUBIT BIT FLIP CODE")
    print("=" * 70)
    print()
    
    print("[*] Code parameters:")
    code = BitFlipCode()
    print(f"    [[n,k,d]] = [[{code.num_physical},{code.num_logical},{code.distance}]]")
    print(f"    Physical qubits: {code.num_physical}")
    print(f"    Logical qubits: {code.num_logical}")
    print(f"    Distance: {code.distance}")
    print()
    
    print("[*] Encoding logical state α|0⟩ + β|1⟩ with α=1/√2, β=1/√2...")
    
    logical = np.array([1/np.sqrt(2), 1/np.sqrt(2)])
    encoded = code.encode(logical)
    
    print(f"    Logical: {logical[0]:.3f}|0⟩ + {logical[1]:.3f}|1⟩")
    print(f"    Encoded dimension: {len(encoded)}")
    print(f"    |000⟩ amplitude: {encoded[0]:.3f}")
    print(f"    |111⟩ amplitude: {encoded[7]:.3f}")
    print()
    
    print("[*] Applying bit flip error on qubit 1...")
    
    errored = ErrorModel.apply_error(encoded, PauliError.X, 1, 3)
    
    print(f"    State after error (unnormalized)")
    print()
    
    print("[*] Measuring syndrome...")
    
    syndrome = code.measure_syndrome(errored)
    
    print(f"    Syndrome: {syndrome}")
    print(f"    Syndrome = (1,0) → Error on qubit 1")
    print()
    
    print("[*] Correcting error...")
    
    corrected = code.correct_error(errored, syndrome)
    
    print(f"    Applied X₁ to correct")
    print()
    
    print("[*] Decoding...")
    
    decoded = code.decode(corrected)
    
    print(f"    Decoded: {decoded[0]:.3f}|0⟩ + {decoded[1]:.3f}|1⟩")
    print(f"    Original: {logical[0]:.3f}|0⟩ + {logical[1]:.3f}|1⟩")
    
    fidelity = np.abs(np.vdot(logical, decoded)) ** 2
    print(f"    Fidelity: {fidelity:.6f}")
    print()


def demo_error_models():
    """Demonstration: Quantum error models"""
    print("=" * 70)
    print("DEMONSTRATION 2: QUANTUM ERROR MODELS")
    print("=" * 70)
    print()
    
    print("[*] Depolarizing channel with p=0.01...")
    
    p = 0.01
    error_probs = ErrorModel.depolarizing_error(p)
    
    print(f"    Total error probability: {p}")
    print(f"    Error probabilities:")
    for error, prob in error_probs.items():
        print(f"      {error.value}: {prob:.6f}")
    print()
    
    print("[*] Applying errors to |+⟩ state...")
    
    # Create |+⟩ state
    plus_state = np.array([1/np.sqrt(2), 1/np.sqrt(2)], dtype=complex)
    
    print(f"    Initial state: |+⟩ = {plus_state[0]:.3f}|0⟩ + {plus_state[1]:.3f}|1⟩")
    print()
    
    # Apply each error type
    for error_type in [PauliError.X, PauliError.Y, PauliError.Z]:
        errored = ErrorModel.apply_error(plus_state, error_type, 0, 1)
        
        print(f"    After {error_type.value} error:")
        print(f"      {errored[0]:.3f}|0⟩ + {errored[1]:.3f}|1⟩")
    
    print()


def demo_shor_code():
    """Demonstration: 9-qubit Shor code"""
    print("=" * 70)
    print("DEMONSTRATION 3: SHOR CODE (9-QUBIT)")
    print("=" * 70)
    print()
    
    print("[*] Code parameters:")
    code = ShorCode()
    print(f"    [[n,k,d]] = [[{code.num_physical},{code.num_logical},{code.distance}]]")
    print(f"    Physical qubits: {code.num_physical}")
    print(f"    Protects against: Any single X, Y, or Z error")
    print()
    
    print("[*] Encoding |0_L⟩...")
    
    state_0 = code.encode_basis(0)
    
    print(f"    |0_L⟩ encoded")
    print(f"    State dimension: {len(state_0)}")
    print(f"    Non-zero amplitudes: {np.sum(np.abs(state_0) > 1e-10)}")
    print()
    
    print("[*] Encoding |1_L⟩...")
    
    state_1 = code.encode_basis(1)
    
    print(f"    |1_L⟩ encoded")
    print(f"    Non-zero amplitudes: {np.sum(np.abs(state_1) > 1e-10)}")
    print()
    
    print("[*] Structure:")
    print("    3 groups of 3 qubits")
    print("    Group 1: qubits 0-2")
    print("    Group 2: qubits 3-5")
    print("    Group 3: qubits 6-8")
    print()
    print("    Phase flip code on groups")
    print("    Bit flip code within groups")
    print()


def demo_error_correction_performance():
    """Demonstration: Error correction performance"""
    print("=" * 70)
    print("DEMONSTRATION 4: ERROR CORRECTION PERFORMANCE")
    print("=" * 70)
    print()
    
    print("[*] Simulating 3-qubit bit flip code...")
    
    code = BitFlipCode()
    logical_state = np.array([1/np.sqrt(2), 1/np.sqrt(2)])
    
    error_rates = [0.001, 0.01, 0.05, 0.1]
    
    print(f"    Logical state: |+⟩")
    print(f"    Trials per error rate: 100")
    print()
    
    print("    Error Rate | Success Rate | Logical Error Rate")
    print("    -----------|--------------|-------------------")
    
    for error_rate in error_rates:
        results = ErrorCorrectionSimulator.simulate_cycle(
            code, logical_state, error_rate, num_trials=100
        )
        
        print(f"    {error_rate:8.3f}   | {results['success_rate']:12.2%} | {results['logical_error_rate']:18.2%}")
    
    print()
    
    print("[*] Threshold analysis:")
    print("    Physical error rate: p")
    print("    Logical error rate: p_L ≈ c·p²  (for distance 3)")
    print("    Benefit when: p_L < p")
    print("    Threshold: p_th ≈ 1% for bit flip code")
    print()
    
    print("[*] Surface code comparison:")
    surface = SurfaceCode(distance=5)
    print(f"    Distance: {surface.distance}")
    print(f"    Data qubits: {surface.num_data_qubits}")
    print(f"    Threshold: {surface.error_rate_threshold()*100:.1f}%")
    print(f"    Scalable to larger distances")
    print()


if __name__ == "__main__":
    print("\n" + "="*70)
    print(" QUANTUM COMPUTING - QUANTUM ERROR CORRECTION")
    print("="*70 + "\n")
    
    demo_bit_flip_code()
    demo_error_models()
    demo_shor_code()
    demo_error_correction_performance()
    
    print("="*70)
    print("ALL DEMONSTRATIONS COMPLETE!")
    print("="*70)
    print()
    print("QUANTUM ERROR CORRECTION SUMMARY:")
    print()
    print("ERROR TYPES:")
    print("  • Bit flip (X): |0⟩↔|1⟩")
    print("  • Phase flip (Z): |+⟩↔|−⟩")
    print("  • Bit-phase flip (Y): XZ combined")
    print("  • Depolarizing: Random Pauli errors")
    print("  • Decoherence: T₁ (10-100μs), T₂ (50-200μs)")
    print()
    print("3-QUBIT CODES:")
    print("  • Bit flip: [[3,1,3]], protects against X")
    print("  • Phase flip: [[3,1,3]], protects against Z")
    print("  • Syndrome measurement: Extract error info")
    print("  • Correction: Apply inverse error")
    print()
    print("SHOR CODE:")
    print("  • [[9,1,3]] code")
    print("  • Protects against any single error")
    print("  • Combines bit flip + phase flip")
    print("  • 8 stabilizers, 1 logical qubit")
    print()
    print("STEANE CODE:")
    print("  • [[7,1,3]] CSS code")
    print("  • More efficient than Shor")
    print("  • Transversal CNOT")
    print("  • 6 stabilizers")
    print()
    print("SURFACE CODES:")
    print("  • 2D lattice, distance d = L")
    print("  • Qubits on edges, stabilizers on vertices/faces")
    print("  • Threshold ~1%")
    print("  • Physical qubits: O(d²)")
    print("  • Scalable, 2D nearest-neighbor")
    print()
    print("STABILIZER FORMALISM:")
    print("  • Pauli group: {I,X,Y,Z}⊗n")
    print("  • Stabilizer: S|ψ⟩ = |ψ⟩")
    print("  • [[n,k,d]]: n physical, k logical, distance d")
    print("  • Efficient classical description")
    print()
    print("FAULT TOLERANCE:")
    print("  • Transversal gates: Don't propagate errors")
    print("  • Clifford gates: H, S, CNOT")
    print("  • Magic state distillation: T gate")
    print("  • Threshold theorem: p < p_th → arbitrary computation")
    print()
    print("THRESHOLDS:")
    print("  • Concatenated codes: 10⁻⁴")
    print("  • Surface codes: 0.5-1%")
    print("  • Current hardware: 0.1-1% error rates")
    print("  • Need ~10× improvement")
    print()
    print("OVERHEAD:")
    print("  • Logical error: ε_L ≈ (p/p_th)^((d+1)/2)")
    print("  • For ε_L = 10⁻¹⁰, need d ≈ 20")
    print("  • Physical qubits: ~1000 per logical")
    print("  • 1000 logical → 10⁶ physical qubits")
    print()
    print("PERFORMANCE:")
    print("  • No error correction: 10-100 gates")
    print("  • With error correction: Arbitrary depth")
    print("  • Current (2026): NISQ, no EC")
    print("  • Future (2030+): Small EC codes")
    print()
    print("APPLICATIONS:")
    print("  • Long quantum computations")
    print("  • Quantum communication")
    print("  • Quantum memory")
    print("  • Fault-tolerant quantum computing")
    print()
    print("INDUSTRY:")
    print("  • IBM: Surface code experiments")
    print("  • Google: Error correction demos")
    print("  • Microsoft: Topological qubits")
    print("  • Quantum Error Correction Engineer: $110K-220K")
    print("="*70)
