"""Run the nine certificates and audits from an unpacked copy of the bundle."""
import hashlib
import os
from pathlib import Path
import shlex
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
PYTHON = [sys.executable, '-B']
CHECKS = [
    ('eight_uniform.py', 'eight-uniform'),
    ('eight_uniform_audit.py', 'eight-uniform-audit'),
    ('check_eight_fixed.py', 'eight-fixed'),
    ('eight_fixed_audit.py', 'eight-fixed-audit'),
    ('newton_alt_eight.py', 'newton-alt-eight'),
    ('audit_eight.py', 'audit-eight'),
    ('check_eight_prefix.cpp', 'eight-prefix'),
    ('eight_middle_prefix.cpp', 'eight-middle-prefix'),
    ('eight_middle.cpp', 'eight-middle'),
]

def run(cmd, data=None):
    return subprocess.run(cmd, cwd=ROOT, input=data, check=True,
                          stdout=subprocess.PIPE).stdout

def main():
    if not __debug__ or os.environ.get('PYTHONOPTIMIZE'):
        raise SystemExit('Please enable assertions and unset PYTHONOPTIMIZE.')
    manifest = ROOT / 'SHA256SUMS.txt'
    if manifest.exists():
        for row in manifest.read_text().splitlines():
            digest, name = row.split('  ', 1)
            if hashlib.sha256((ROOT / name).read_bytes()).hexdigest() != digest:
                raise SystemExit('File has changed: ' + name)
        print('Manifest verified.', flush=True)
    with tempfile.TemporaryDirectory() as folder:
        for source, tag in CHECKS:
            print('Checking', source, flush=True)
            if source.endswith('.py'):
                actual = run(PYTHON + [source])
            else:
                exe = str(Path(folder) / tag)
                cmd = shlex.split(os.environ.get('CXX', 'c++'))
                cmd += ['-O3', '-std=c++17', source, '-o', exe]
                tables = None
                if source == 'eight_middle.cpp':
                    tables = run(PYTHON + ['eight_middle_tables.py'])
                else:
                    prefix = Path(os.environ.get('GMP_PREFIX', '/opt/homebrew'))
                    if prefix.is_dir():
                        cmd += ['-I'+str(prefix/'include'), '-L'+str(prefix/'lib')]
                    cmd += ['-lgmpxx', '-lgmp']
                run(cmd)
                actual = run([exe], tables)
            expected = (ROOT / (tag+'-checks.txt')).read_bytes()
            if actual.splitlines() != expected.splitlines():
                sys.stdout.buffer.write(actual)
                raise SystemExit('Output differs from the transcript for '+source)
            print('Matched', tag+'-checks.txt', flush=True)
    print('All nine transcripts match. The written arguments require separate review.')

if __name__ == '__main__':
    main()
