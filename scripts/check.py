#!/usr/bin/env python3
"""Check the deposited sources, recorded audits and finite comparisons. Requires Python 3."""
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def manifest(path, base):
    lines = path.read_text().splitlines()
    seen = set()
    for line in lines:
        digest, name = line.split("  ", 1)
        if name in seen or not re.fullmatch(r"[0-9a-f]{64}", digest):
            raise ValueError(f"Invalid hash entry in {path}: {name}")
        seen.add(name)
        data = (base / name).read_bytes()
        if sha256(data).hexdigest() != digest:
            raise ValueError(f"File hash mismatch: {base / name}")
    print(f"{len(seen):4} files match {path.relative_to(ROOT)}", flush=True)


def main():
    f = ROOT / "formal"
    manifest(f / "verification/SHA256SUMS", f)
    manifest(ROOT / "verification/UPSTREAM.sha256", ROOT)
    for p in sorted((ROOT / "computations").glob("*/SHA256SUMS.txt")):
        manifest(p, p.parent)

    # Re-add the ten disjoint length classes from the independent reader.
    p = ROOT / "computations/ordinary-1015/full/exact-checks.txt"
    rows = [list(map(int, line.split())) for line in p.read_text().splitlines()
            if re.fullmatch(r"\d+(?: \d+){5}", line)]
    if [r[0] for r in rows] != list(range(1, 11)):
        raise ValueError("Missing length class in the (10,15) receipt")
    strict = sum(r[3] + r[4] for r in rows)
    equal = sum(r[1] + r[2] for r in rows)
    failures = sum(r[5] for r in rows)
    if (strict, equal, failures) != (128002147, 3220, 0):
        raise ValueError("Unexpected (10,15) receipt")
    print(f"(10,15): {strict:,} strict, {equal:,} equal, {failures} violations")
    case = ROOT / "computations/ordinary-1016"
    result = subprocess.run([sys.executable, "-B", "verify_manifest.py",
                             "expected/streamed/blocks.txt"],
                            cwd=case, text=True, capture_output=True, check=True)
    if "Compared 210440370 strict 210437106 equal 3264 violations 0" not in result.stdout:
        raise ValueError("Unexpected (10,16) manifest result")
    print(result.stdout.strip())
    print("Receipt checks passed. These checks do not regenerate coefficient tables.")


if __name__ == "__main__":
    main()
