"""Verify the record, rebuild the six checks and compare their bytes."""
from hashlib import sha256
from pathlib import Path
from subprocess import check_output
from sys import executable

here = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Use assertions.")
manifest = here / "SHA256SUMS"
for line in manifest.read_text().splitlines():
    digest, path = line.split(None, 1)
    if sha256((here/path).read_bytes()).hexdigest() != digest:
        raise ValueError("hash mismatch for "+path)
print("hashes match", flush=True)
for test in ("characters_fixed", "rounding", "inverse", "paths", "thresholds", "ratios"):
    data = check_output([executable, "-B", test+".py"], cwd=here)
    if data != (here/(test+".txt")).read_bytes():
        raise ValueError("output mismatch for "+test)
    print(test, "matches", flush=True)
