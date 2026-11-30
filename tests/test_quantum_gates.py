"""Correctness checks for the state-vector simulator in 02-quantum-gates-circuits.

Qubit 0 is the most significant bit of a basis-state index, matching how
QuantumCircuit.run reports measurement outcomes.
"""

import importlib.util
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("quantum_gates", ROOT / "02-quantum-gates-circuits" / "quantum_gates.py")
qg = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(qg)

S = 1 / np.sqrt(2)


def final_state(circuit, initial=None):
    return circuit.run(initial_state=initial)["final_state"].amplitudes


def basis(num_qubits, bits):
    return qg.QuantumState.basis(num_qubits, int(bits, 2))


def test_bell_state():
    amps = final_state(qg.QuantumCircuit(2).h(0).cnot(0, 1))
    np.testing.assert_allclose(amps, [S, 0, 0, S], atol=1e-12)


def test_ghz_state_with_non_adjacent_cnot():
    amps = final_state(qg.QuantumCircuit(3).h(0).cnot(0, 1).cnot(0, 2))
    expected = np.zeros(8)
    expected[0b000] = expected[0b111] = S
    np.testing.assert_allclose(amps, expected, atol=1e-12)


@pytest.mark.parametrize(
    "control, target, start, end",
    [
        (1, 0, "01", "11"),  # control below target
        (1, 0, "10", "10"),  # control is 0: nothing happens
        (0, 2, "100", "101"),  # skips a qubit
        (2, 0, "001", "101"),  # skips a qubit, reversed
        (1, 2, "010", "011"),
    ],
)
def test_cnot_on_any_pair_of_qubits(control, target, start, end):
    n = len(start)
    amps = final_state(qg.QuantumCircuit(n).cnot(control, target), basis(n, start))
    np.testing.assert_allclose(amps, basis(n, end).amplitudes, atol=1e-12)


def test_swap_non_adjacent_qubits():
    amps = final_state(qg.QuantumCircuit(3).swap(0, 2), basis(3, "100"))
    np.testing.assert_allclose(amps, basis(3, "001").amplitudes, atol=1e-12)


def test_ghz_measurements_only_all_zeros_or_all_ones():
    np.random.seed(0)
    counts = qg.QuantumCircuit(3).h(0).cnot(0, 1).cnot(0, 2).measure_all().run(shots=400)
    assert set(counts) <= {"000", "111"}
    assert sum(counts.values()) == 400
    assert 150 < counts.get("000", 0) < 250


def test_gates_are_unitary():
    for gate in [
        qg.SingleQubitGates.H(),
        qg.SingleQubitGates.T(),
        qg.SingleQubitGates.Rx(0.3),
        qg.TwoQubitGates.CNOT(),
        qg.TwoQubitGates.SWAP(),
        qg.TwoQubitGates.CZ(),
    ]:
        assert gate.is_unitary()
