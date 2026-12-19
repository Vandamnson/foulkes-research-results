"""Verify the submitted files and replay each calculation with assertions enabled."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
from subprocess import check_output
import sys

here=Path(__file__).resolve().parent
root=here.parent
tests=('small','first','reserve','alternate','allocation','intersections','last_block','audit')
native=('partial','ranks')
papers=('Comparison','Derivative','Powers','Detection','Separation','Reserve')
def files():
    names={here/name for name in ('README.md','REVIEW.md','demand.py','reading_copy.py',
              'package.py','reproduce.py','output/pdf/Three-a.pdf')}
    names.update(here/(paper+'.md') for paper in papers)
    names.update(here/(test+suffix) for test in tests+native for suffix in ('.py','.txt'))
    return names

def replay(name):
    result=check_output([sys.executable,'-B',name+'.py'],cwd=here)
    expected=(here/(name+'.txt')).read_bytes()
    if result!=expected:
        raise RuntimeError('Transcript mismatch for '+name)
    print(name,'matched',flush=True)

def main():
    if not __debug__:sys.exit('Run without Python optimization.')
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('--jobs',type=int,choices=(1,2,3),default=1)
    parser.add_argument('--hashes-only',action='store_true',help='Verify the files without rerunning the tests.')
    parser.add_argument('--extended',action='store_true',help='Also rerun the partial detection and transfer ranks with a C++17 compiler.')
    args=parser.parse_args()
    chosen=native+tests if args.extended else tests
    rows=(here/'SHA256SUMS').read_text().splitlines()
    checked=set()
    for row in rows:
        h,rel=row.split('  ')
        file=(root/rel).resolve()
        if not file.is_relative_to(root) or file in checked:sys.exit('Invalid path '+rel)
        if sha256(file.read_bytes()).hexdigest()!=h:sys.exit('Hash mismatch for '+rel)
        checked.add(file)
    required=files()
    if not required<=checked:sys.exit('Incomplete test manifest.')
    print('Verified',len(rows),'files',flush=True)
    if args.hashes_only:return
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        for result in pool.map(replay,chosen):pass
    print('Reproduced',len(chosen),'transcripts.',flush=True)

if __name__=='__main__':main()
