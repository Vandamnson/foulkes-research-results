"""Replay the exact ten-slice calculations and their parity prerequisites."""
from pathlib import Path
import subprocess,sys
import verify_two_row
root=Path(__file__).resolve().parent
checks=[
    ('check_odd_gaussian.py','odd-gaussian-checks.txt'),
    ('check_small_odd_transfer.py','small-odd-transfer-checks.txt'),
    ('check_strip_odd_effective.py','strip-odd-effective-checks.txt'),
    ('ten_small.py','ten_small_checks.txt'),
    ('ten_even.py','ten_even_checks.txt'),
    ('ten_odd_low.py','ten-odd-low-checks.txt'),
    ('ten_high.py','ten_high_checks.txt'),
    ('ten_finite.py','ten_finite_checks.txt'),
]
def main():
    verify_two_row.main()
    import ten_high,ten_odd_low
    assert ten_high.Y[4]==ten_odd_low.OFFSETS
    for M in (27,31,55):
        assert ten_high.transfer(4,M)==ten_odd_low.transfer(4,M)
    print('Matched the fourth transfer',flush=True)
    for script,name in checks:
        print('Running',script,flush=True)
        actual=subprocess.check_output([sys.executable,'-B',script],cwd=root)
        if actual.splitlines()!=(root/name).read_bytes().splitlines():
            sys.stdout.buffer.write(actual)
            raise RuntimeError('Transcript differs for '+script)
        print('Matched',name,flush=True)
    print('All sixteen transcripts passed. The written proof needs independent review.')
if __name__=='__main__':main()
