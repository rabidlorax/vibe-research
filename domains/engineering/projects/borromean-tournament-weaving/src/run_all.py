#!/usr/bin/env python3
"""
Single-command reproduction driver for Non-transitive and Borromean multi-layer loom weaving.
Compiles all C++17 solvers into a temporary directory, runs every verification program and
the Python topological verifier, and writes exact text logs into ../results/.
"""

import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parent
RES_DIR = SRC_DIR.parent / "results"
RES_DIR.mkdir(parents=True, exist_ok=True)


def run_cmd(cmd, cwd=None):
    t0 = time.time()
    proc = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, check=True)
    return proc.stdout, time.time() - t0


def main():
    cxx = os.environ.get("CXX", "g++")
    exe_ext = ".exe" if os.name == "nt" else ""
    cpp_targets = [
        ("float_dichotomy", "float_dichotomy.txt"),
        ("disassembly_locks", "disassembly_locks.txt"),
        ("yarn_mechanics", "yarn_mechanics.txt"),
    ]

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        for name, out_file in cpp_targets:
            src = SRC_DIR / f"{name}.cpp"
            exe = tmp / f"{name}{exe_ext}"
            print(f"[compile] {cxx} -O3 -std=c++17 {src.name}")
            run_cmd([cxx, "-O3", "-std=c++17", str(src), "-o", str(exe)])
            print(f"[run]     {name}")
            out, dt = run_cmd([str(exe)])
            (RES_DIR / out_file).write_text(out, encoding="utf-8")
            print(f"          wrote results/{out_file} ({dt:.2f} s)")

    print("[run]     verify_topology.py")
    out, dt = run_cmd([sys.executable, str(SRC_DIR / "verify_topology.py")])
    (RES_DIR / "verify_topology.txt").write_text(out, encoding="utf-8")
    print(f"          wrote results/verify_topology.txt ({dt:.2f} s)")
    print("\nAll verifications completed cleanly.")


if __name__ == "__main__":
    main()
