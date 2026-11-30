"""Correctness checks for 07-quantum-error-correction/error_correction.py."""

import contextlib
import importlib.util
import io
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location(
    "error_correction", ROOT / "07-quantum-error-correction" / "error_correction.py"
)
ec = importlib.util.module_from_spec(_spec)
with contextlib.redirect_stdout(io.StringIO()):
    _spec.loader.exec_module(ec)

PSI = np.array([0.6, 0.8j])  # an arbitrary logical state


@pytest.mark.parametrize("qubit, syndrome", [(None, (0, 0)), (0, (1, 0)), (1, (1, 1)), (2, (0, 1))])
def test_bit_flip_code_corrects_any_single_flip(qubit, syndrome):
    code = ec.BitFlipCode()
    state = code.encode(PSI)
    if qubit is not None:
        state = ec.ErrorModel.apply_error(state, ec.PauliError.X, qubit, 3)
    assert code.measure_syndrome(state) == syndrome
    recovered = code.decode(code.correct_error(state, code.measure_syndrome(state)))
    np.testing.assert_allclose(recovered, PSI, atol=1e-12)


def test_shor_code_logical_states_are_orthonormal():
    code = ec.ShorCode()
    zero, one = code.encode_basis(0), code.encode_basis(1)
    assert np.isclose(np.linalg.norm(zero), 1) and np.isclose(np.linalg.norm(one), 1)
    assert np.isclose(np.vdot(zero, one), 0)


@pytest.mark.parametrize("error", ["X", "Y", "Z"])
@pytest.mark.parametrize("qubit", range(9))
def test_shor_code_errors_move_states_out_of_the_code_space(error, qubit):
    """Any single-qubit Pauli error maps the code space to an orthogonal subspace
    (the Knill-Laflamme condition for this code), so it can be detected."""
    code = ec.ShorCode()
    basis = [code.encode_basis(0), code.encode_basis(1)]
    for logical in basis:
        corrupted = ec.ErrorModel.apply_error(logical, getattr(ec.PauliError, error), qubit, 9)
        for other in basis:
            assert abs(np.vdot(other, corrupted)) < 1e-12
