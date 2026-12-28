"""Build and run the short-output check, then count the tested indices again."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run, check_output
import os

with TemporaryDirectory() as td:
    exe = Path(td)/"verify"
    run([os.environ.get("CXX", "c++"), "-std=c++17", "-O3", "finite.cpp",
         "-o", str(exe)], check=True)
    report = check_output([str(exe)], text=True)

triples = checks = 0
for t in range(4, 270):
    for u in range(4, (270-t)//2):
        for v in range(u+3, 270-t-u, 2):
            N = t+u+v
            degree = u*v+t*(u+v)+t+v-u-1
            assert degree >= N-1
            triples += 1
            checks += len(range(degree%2, N, 2))
assert report.splitlines()[-1].startswith(
    f"through 269 triples {triples} short multiplicities {checks} zero ")
print(report, end="")
