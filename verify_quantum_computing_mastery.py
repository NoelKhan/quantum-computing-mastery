#!/usr/bin/env python3
"""verify_quantum_computing_mastery.py — Portfolio verification for quantum-computing-mastery."""
import sys, subprocess
from pathlib import Path

ROOT = Path(__file__).parent
PASS = FAIL = 0

def sec(t): print(f"\n{chr(9472)*60}\n  {t}\n{chr(9472)*60}")
def chk(label, ok, hint=""):
    global PASS, FAIL
    if ok: PASS += 1; print(f"  ✓  {label}")
    else: FAIL += 1; print(f"  ✗  {label}" + (f"  ← {hint}" if hint else ""))

def main():
    print("╔══════════════════════════════════════════════════════════╗")
    print("║  Quantum Computing Mastery — Verification")
    print("╚══════════════════════════════════════════════════════════╝")

    sec("1. Root-level Files")
    for f in ["README.md","Makefile","requirements.txt","run_demos.py","verify_quantum_computing_mastery.py"]:
        chk(f"File: {f}", (ROOT/f).is_file())

    sec("2. Topic Directories")
    chk(f"Dir: analytics/", (ROOT/"analytics").is_dir())

    sec("3. Analytics Scripts")
    p = ROOT/"analytics"/"qc_analytics.py"; chk(f"Exists: analytics/qc_analytics.py", p.is_file())
    if p.is_file():
        t = p.read_text(); n = len(t.splitlines())
        chk(f"  Has __main__: qc_analytics.py", "__main__" in t)
        chk(f"  >= 50 lines ({n}): qc_analytics.py", n >= 50)
    p = ROOT/"analytics"/"qc_advanced_analytics.py"; chk(f"Exists: analytics/qc_advanced_analytics.py", p.is_file())
    if p.is_file():
        t = p.read_text(); n = len(t.splitlines())
        chk(f"  Has __main__: qc_advanced_analytics.py", "__main__" in t)
        chk(f"  >= 50 lines ({n}): qc_advanced_analytics.py", n >= 50)

    sec("4. Python Syntax")
    for pyf in sorted(p for p in ROOT.rglob("*.py") if "__pycache__" not in str(p) and "venv" not in str(p)):
        r = subprocess.run([sys.executable,"-m","py_compile",str(pyf)],capture_output=True)
        chk(f"Syntax OK: {pyf.relative_to(ROOT)}", r.returncode==0,
            r.stderr.decode().strip()[:80] if r.returncode else "")

    total = PASS+FAIL; pct = int(PASS/total*100) if total else 0
    print(f"\n{chr(9552)*60}\n  Results: {PASS}/{total} ({pct}%)")
    print("  ✅  All checks passed!" if FAIL==0 else f"  ❌  {FAIL} check(s) failed.")
    print(chr(9552)*60); sys.exit(0 if FAIL==0 else 1)

if __name__ == "__main__": main()
