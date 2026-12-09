"""Replay the shared certificates and the six fixed three-row widths."""
from pathlib import Path
import subprocess,sys
import verify_two_row
root=Path(__file__).resolve().parent
checks=[
    ('check_odd_gaussian.py','odd-gaussian-checks.txt'),
    ('check_small_odd_transfer.py','small-odd-transfer-checks.txt'),
    ('check_strip_odd_effective.py','strip-odd-effective-checks.txt'),
    ('odd_width.py','odd_width_checks.txt'),
    ('even_width.py','even_width_checks.txt'),
    ('even_width_odd.py','even-width-odd-checks.txt'),
]
def main():
    verify_two_row.main()
    for script,name in checks:
        print('Running',script,flush=True)
        actual=subprocess.check_output([sys.executable,'-B',script],cwd=root)
        if actual.splitlines()!=(root/name).read_bytes().splitlines():
            sys.stdout.buffer.write(actual)
            raise RuntimeError('Mismatch in '+script)
        print('Matched',name,flush=True)
    print('All fourteen transcripts passed. Proof review remains necessary.')
if __name__=='__main__':main()
