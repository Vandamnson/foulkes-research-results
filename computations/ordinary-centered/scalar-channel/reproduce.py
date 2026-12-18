"""Replay the standalone review package with standard-library Python."""
from hashlib import sha256
from pathlib import Path
from subprocess import check_output
from argparse import ArgumentParser
import sys

if __name__=='__main__':
    if not __debug__:sys.exit('Assertions must be enabled.')
    parser=ArgumentParser()
    parser.add_argument('--quick',action='store_true',help='Skip the direct multiset calculation')
    args=parser.parse_args()
    folder=Path(__file__).resolve().parent
    rows=(folder/'SHA256SUMS').read_text().splitlines()
    for row in rows:
        digest,rel=row.split('  ')
        if sha256((folder/rel).read_bytes()).hexdigest()!=digest:
            sys.exit('Hash mismatch for '+rel)
    print('Verified',len(rows),'files',flush=True)
    tests=['bounds','isometry','sorting','increments']+([] if args.quick else ['direct'])
    for name in tests:
        out=check_output([sys.executable,'-B',name+'.py'],cwd=folder)
        if out!=(folder/(name+'.txt')).read_bytes():
            sys.exit('Transcript mismatch for '+name)
        print(name,'matched',flush=True)
