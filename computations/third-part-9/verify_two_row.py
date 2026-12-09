"""Replay the bounded and symbolic certificates from an extracted archive."""
from hashlib import sha256
from pathlib import Path
import subprocess
import sys,os

root = Path(__file__).resolve().parent
checks = ['adjacent_base','adjacent_low','adjacent_midpoint','primitive_shifts',
          'adjacent_cone','odd_wronskian','odd_reflection','two_row_major']

def main():
    if not __debug__ or os.environ.get('PYTHONOPTIMIZE'):
        raise RuntimeError('Enable assertions and unset PYTHONOPTIMIZE')
    manifest = root/'SHA256SUMS.txt'
    if manifest.exists():
        for row in manifest.read_text().splitlines():
            digest,path = row.split('  ',1)
            if sha256((root/path).read_bytes()).hexdigest()!=digest:
                raise RuntimeError('File differs from manifest: '+path)
        print('Manifest verified',flush=True)
    for name in checks:
        src='check_'+name+'.py'
        exp=name.replace('_','-')+'-checks.txt'
        print('Running',src,flush=True)
        actual=subprocess.check_output([sys.executable,'-B',src],cwd=root)
        if actual.splitlines()!=(root/exp).read_bytes().splitlines():
            sys.stdout.buffer.write(actual)
            raise RuntimeError('Transcript mismatch for '+src)
        print('Matched',exp,flush=True)
    print('Eight checks passed. Read the mathematical proof for the unbounded deductions.')

if __name__=='__main__':
    main()
