"""Verify the distributed files and replay the computational checks."""
from hashlib import sha256
from pathlib import Path
from subprocess import check_output
from argparse import ArgumentParser
import sys

if __name__=='__main__':
    if not __debug__:sys.exit('Run without Python optimization.')
    parser=ArgumentParser()
    parser.add_argument('--quick',action='store_true',help='Skip direct multiset calculations')
    args=parser.parse_args()
    folder=Path(__file__).resolve().parent
    root=folder.parent
    rows=(folder/'SHA256SUMS').read_text().splitlines()
    for row in rows:
        digest,rel=row.split('  ')
        path=root/rel
        if not path.resolve().is_relative_to(root):sys.exit('Outside archive '+rel)
        if sha256(path.read_bytes()).hexdigest()!=digest:sys.exit('Hash mismatch for '+rel)
    print('Verified',len(rows),'files',flush=True)
    tests=[(folder,name) for name in ('bounds','casimir','strips','recovery','positivity','one_letter','channel')]
    tests.append((root/'scalar-channel','sorting'))
    if not args.quick:tests.append((folder,'finite'))
    for directory,name in tests:
        out=check_output([sys.executable,'-B',name+'.py'],cwd=directory)
        if out!=(directory/(name+'.txt')).read_bytes():sys.exit('Transcript mismatch for '+name)
        print(name,'matched',flush=True)
