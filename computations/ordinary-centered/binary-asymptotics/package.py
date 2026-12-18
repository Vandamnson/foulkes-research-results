"""Bundle only the proofs, checks, and the two helper files they use."""
from hashlib import sha256
from os.path import relpath
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
base=Path(__file__).resolve().parent
root=base.parent
files=[p for p in base.iterdir() if p.suffix in ('.py','.md','.txt')]
files+=[root/'common-roots'/n for n in ('cluster.py','full.py')]
files+=[root/'super-characters'/n for n in ('Shifted.md','Adjacent.md','One-two.md')]
manifest=base/'SHA256SUMS'
manifest.write_text(''.join(sha256(p.read_bytes()).hexdigest()+'  '+relpath(p,base)+'\n' for p in sorted(files)))
zipfile=root/'Growing-tails-review.zip'
with ZipFile(zipfile,'w',compression=ZIP_DEFLATED) as z:
    for f in sorted(files+[manifest]):
        z.write(f,f.relative_to(root))
with ZipFile(zipfile) as z:
    assert z.testzip() is None
    print(len(z.namelist()),'verified archive entries')

