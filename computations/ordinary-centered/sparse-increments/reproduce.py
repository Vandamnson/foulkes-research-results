"""Verify the review bundle and compare the recorded transcripts exactly."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
from subprocess import check_output,run
import sys

tests=('critical','five','blocks','strict','paired','boundary','increments','quotient','quadratic',
       'profiles','transfer','budgets')
here=Path(__file__).resolve().parent
root=here.parent

def replay(name):
    data=check_output([sys.executable,'-B',name+'.py'],cwd=here)
    if data!=(here/(name+'.txt')).read_bytes():
        raise RuntimeError('Transcript mismatch for '+name)
    print(name,'matched',flush=True)

def previous():
    run([sys.executable,'-B','reproduce.py'],cwd=root/'separated-coordinate',check=True)
    print('Previous separated coordinate checks matched.',flush=True)

if __name__=='__main__':
    if not __debug__:sys.exit('Run without Python optimization.')
    parser=ArgumentParser()
    parser.add_argument('--previous',action='store_true',help='Also replay the preceding separated coordinate suite')
    parser.add_argument('--jobs',type=int,choices=(1,2,3),default=1)
    args=parser.parse_args()
    rows=(here/'SHA256SUMS').read_text().splitlines()
    for row in rows:
        h,rel=row.split('  ')
        p=root/rel
        if not p.resolve().is_relative_to(root):sys.exit('Outside archive '+rel)
        if sha256(p.read_bytes()).hexdigest()!=h:sys.exit('Hash mismatch for '+rel)
    print('Verified',len(rows),'files',flush=True)
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        work=[pool.submit(previous)] if args.previous else []
        work.extend(pool.submit(replay,name) for name in tests)
        for task in work:task.result()
    print('All requested checks matched.',flush=True)
