"""Reproduce all the finite logs from the extracted directory."""
from pathlib import Path
from subprocess import check_output
from sys import executable

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    base=Path(__file__).resolve().parent
    for name in ('small','profile','audit','binary'):
        out=check_output([executable,'-B',name+'.py'],cwd=base,text=True)
        assert out==(base/(name+'.txt')).read_text(),name
        print(name+' passed',flush=True)

