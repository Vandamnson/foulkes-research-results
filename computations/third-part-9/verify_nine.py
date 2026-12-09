"""Replay the degree-nine slice computations and all necessary auxiliary checks."""
from pathlib import Path
import subprocess,sys
import verify_two_row

root=Path(__file__).resolve().parent
checks=[
    (['newton-nine.py','strip'],'newton-nine-strip'),
    (['newton-nine.py','small'],'newton-nine-small'),
    (['newton-nine.py','finite'],'newton-nine-finite'),
    (['newton-nine-bulk.py'],'newton-nine-bulk'),
    (['audit_nine.py'],'audit-nine'),
    (['check_odd_gaussian.py'],'odd-gaussian'),
    (['check_small_odd_transfer.py'],'small-odd-transfer'),
]

def main():
    verify_two_row.main()
    for command,name in checks:
        print('Running',*command,flush=True)
        actual=subprocess.check_output([sys.executable,'-B',*command],cwd=root)
        expected=(root/(name+'-checks.txt')).read_bytes()
        if actual.splitlines()!=expected.splitlines():
            sys.stdout.buffer.write(actual)
            raise RuntimeError('Output mismatch in '+name)
        print('Matched',name,flush=True)
    print('All fifteen checks passed. The unbounded deductions require mathematical review.')

if __name__=='__main__':
    main()
