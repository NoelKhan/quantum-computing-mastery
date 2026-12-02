"""Every runnable script in the project runs to completion.

Each script runs headless (matplotlib's Agg backend) in a temporary folder, so
the plots it saves don't land in the working tree. Runtime warnings (overflow,
divide by zero, invalid values) fail the run, so a numeric bug can't pass.
"""

import os
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SKIP = {"run_demos.py"}  # interactive menu
SKIP_DIRS = {"tests", "venv", ".venv"}


def runnable_scripts():
    for path in sorted(ROOT.rglob("*.py")):
        rel = path.relative_to(ROOT)
        if rel.parts[0] in SKIP_DIRS or path.name in SKIP or path.name.startswith("verify_"):
            continue
        if "__main__" in path.read_text(encoding="utf-8"):
            yield rel


@pytest.mark.parametrize("script", list(runnable_scripts()), ids=str)
def test_script_runs(script, tmp_path):
    env = {**os.environ, "MPLBACKEND": "Agg", "PYTHONHASHSEED": "0"}
    result = subprocess.run(
        [sys.executable, "-W", "error::RuntimeWarning", str(ROOT / script)],
        cwd=tmp_path,
        env=env,
        stdin=subprocess.DEVNULL,
        capture_output=True,
        text=True,
        timeout=120,
    )
    assert result.returncode == 0, result.stderr[-2000:]
