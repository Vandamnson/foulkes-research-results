"""Cross-check boundary.txt by the repository's mixed Newton recurrence."""
import sys
from pathlib import Path
here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'mixed-center'))
from mixed import mixed

lines = (here/'boundary.txt').read_text().splitlines()
assert len(lines)==18
for b,line in enumerate(lines,5):
    result = []
    for i,X in enumerate([(b-2,1),(b-1,1)]):
        Y = (b-1,)+((1,) if i else ())
        source = mixed(b-1,0,(-1)**b,Y,X)
        target = mixed(b,1,(-1)**b,(b,)+Y,X)
        assert target>=source>=0
        result.append((source,target))
    assert line == 'b = %d (source,target) at e=a-2,a-1 %s'%(b,result)
    print('agrees at b =',b)
