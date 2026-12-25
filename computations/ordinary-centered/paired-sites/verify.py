"""Build and run the checked-integer recurrence in a temporary directory."""
import os
from pathlib import Path
import subprocess
import tempfile

base = Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as tmp:
    exe = str(Path(tmp)/"cycles")
    subprocess.run([os.environ.get("CXX", "c++"), "-std=c++17", "-O3",
                    str(base/"cycles.cpp"), "-o", exe], check=True)
    subprocess.run([exe], check=True)
