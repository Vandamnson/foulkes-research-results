"""Verify file hashes, compare two independent calculations and replay the tests."""
from argparse import ArgumentParser
from ast import literal_eval
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
from subprocess import check_output,run
import sys

tests=('test_cases','edges','width','two_donors','limits','characters','derivative','residual')
here=Path(__file__).resolve().parent
root=here.parent

def check_examples():
    observed={}
    for row in (here/'test_cases.txt').read_text().splitlines()[1:]:
        s,a,data=row.split(' ',2)
        shape,_,rest=data.partition(') ')
        pair,_,values=rest.partition(') ')
        left,right,gap=map(int,values.split())
        assert right-left==gap and literal_eval(pair+')')
        observed[int(a),int(s),literal_eval(shape+')')]=gap
    data=(here/'characters.txt').read_text().split('a s tail U power-sum-input gap\n')[1]
    predicted={}
    for row in data.splitlines():
        a,s,rest=row.split(' ',2)
        shape,_,values=rest.partition(') ')
        total,cost,gap=map(int,values.split())
        assert total-cost==gap
        predicted[int(a),int(s),literal_eval(shape+')')]=gap
    assert len(predicted)==7 and observed==predicted
    print('All seven ordinary gaps match the character calculation.',flush=True)

def replay(name):
    data=check_output([sys.executable,'-B',name+'.py'],cwd=here)
    if data!=(here/(name+'.txt')).read_bytes():
        raise RuntimeError('Transcript mismatch for '+name)
    print(name,'matched',flush=True)

if __name__=='__main__':
    if not __debug__:sys.exit('Run without Python optimization.')
    parser=ArgumentParser()
    parser.add_argument('--previous',action='store_true',help='Also replay all three companion suites')
    parser.add_argument('--quick',action='store_true',help='Skip the slow seven direct examples only')
    parser.add_argument('--jobs',type=int,choices=(1,2,3),default=1)
    args=parser.parse_args()
    rows=(here/'SHA256SUMS').read_text().splitlines()
    for row in rows:
        h,rel=row.split('  ')
        p=root/rel
        if not p.resolve().is_relative_to(root):sys.exit('Outside archive '+rel)
        if sha256(p.read_bytes()).hexdigest()!=h:sys.exit('Hash mismatch for '+rel)
    print('Verified',len(rows),'files',flush=True)
    check_examples()
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        work=[pool.submit(replay,name) for name in tests if name!='test_cases' or not args.quick]
        for task in work:task.result()
    if args.previous:
        run([sys.executable,'-B','reproduce.py','--jobs',str(args.jobs),'--previous'],
            cwd=root/'critical-kernel',check=True)
    print('All requested checks matched.',flush=True)
