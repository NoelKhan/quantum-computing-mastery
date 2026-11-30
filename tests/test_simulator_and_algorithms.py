"""Correctness checks for 03-quantum-simulator, 04-algorithms and 05-quantum-algorithms.

Throughout, qubit 0 is the most significant bit of a basis-state index.
"""

import contextlib
import importlib.util
import io
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]


def load(name, relpath):
    spec = importlib.util.spec_from_file_location(name, ROOT / relpath)
    module = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(module)
    return module


qs = load("quantum_simulator", "03-quantum-simulator/quantum_simulator.py")
tp = load("teleportation", "04-algorithms/teleportation.py")
al = load("algorithms", "05-quantum-algorithms/algorithms.py")


def basis_index(qc):
    (idx,) = np.flatnonzero(np.abs(qc.get_statevector()) > 1e-9)
    return idx


# --- 03-quantum-simulator -------------------------------------------------


@pytest.mark.parametrize(
    "n, prep, control, target, expected",
    [
        (3, [0], 0, 2, 0b101),  # skips a qubit
        (2, [1], 1, 0, 0b11),  # control below target
        (3, [2], 2, 0, 0b101),
        (3, [0, 1], 1, 2, 0b111),
        (3, [1], 0, 2, 0b010),  # control is 0: nothing happens
    ],
)
def test_cnot_on_any_pair_of_qubits(n, prep, control, target, expected):
    qc = qs.QuantumCircuit(n)
    for q in prep:
        qc.x(q)
    qc.cnot(control, target)
    assert basis_index(qc) == expected


@pytest.mark.parametrize("n, target", [(2, 3), (3, 5), (3, 0), (4, 9), (5, 17)])
def test_grover_finds_the_target(n, target):
    with contextlib.redirect_stdout(io.StringIO()):
        probs = qs.grover_search(n, target).get_probabilities()
    assert probs.argmax() == target
    assert probs[target] > 0.9


@pytest.mark.parametrize("n", [1, 2, 3, 4])
def test_qft_circuit_matches_the_dft(n):
    N = 2**n
    dft = np.exp(2j * np.pi * np.outer(np.arange(N), np.arange(N)) / N) / np.sqrt(N)
    for j in range(N):
        qc = qs.QuantumCircuit(n)
        for q, bit in enumerate(format(j, f"0{n}b")):
            if bit == "1":
                qc.x(q)
        qs.quantum_fourier_transform(qc, list(range(n)))
        np.testing.assert_allclose(qc.get_statevector(), dft[:, j], atol=1e-12)


@pytest.mark.parametrize("bell_type", [0, 1, 2, 3])
def test_bell_states_are_maximally_entangled(bell_type):
    with contextlib.redirect_stdout(io.StringIO()):
        probs = qs.create_bell_state(bell_type).get_probabilities()
    assert np.isclose(probs.sum(), 1)
    assert np.count_nonzero(probs > 1e-9) == 2
    np.testing.assert_allclose(probs[probs > 1e-9], [0.5, 0.5])


# --- 04-algorithms: teleportation -----------------------------------------


def qubit_density_matrix(state, qubit, n):
    psi = np.moveaxis(state.reshape([2] * n), qubit, 0).reshape(2, -1)
    return psi @ psi.conj().T


PAYLOADS = {
    "|0>": ([], [1, 0]),
    "|1>": (["x"], [0, 1]),
    "|+>": (["h"], [1, 1]),
    "|->": (["x", "h"], [1, -1]),
}


@pytest.mark.parametrize("name", PAYLOADS)
def test_teleportation_moves_qubit_0_state_to_qubit_2(name):
    ops, vector = PAYLOADS[name]
    qc = tp.teleport(ops)
    vector = np.array(vector, dtype=complex) / np.linalg.norm(vector)
    np.testing.assert_allclose(qubit_density_matrix(qc.state, 2, 3), np.outer(vector, vector.conj()), atol=1e-12)


# --- 05-quantum-algorithms -------------------------------------------------


def test_deutsch_jozsa():
    assert al.DeutschJozsa(3, "constant").run() == "constant"
    assert al.DeutschJozsa(3, "balanced").run() == "balanced"


def test_grover_class_amplifies_the_marked_state():
    np.random.seed(0)
    results = [al.GroverSearch(4, [9]).run()[0] for _ in range(50)]
    assert results.count(9) >= 40


@pytest.mark.parametrize("n, factors", [(15, {3, 5}), (21, {3, 7}), (35, {5, 7})])
def test_shor_factors_small_semiprimes(n, factors):
    assert set(al.ShorAlgorithm.factor(n)) == factors


def test_qft_class_is_unitary_and_invertible():
    qft = al.QuantumFourierTransform(3)
    assert np.allclose(qft.matrix.conj().T @ qft.matrix, np.eye(8))
    v = np.random.default_rng(0).normal(size=8) + 0j
    v /= np.linalg.norm(v)
    np.testing.assert_allclose(qft.inverse(qft.apply(v)), v, atol=1e-12)
