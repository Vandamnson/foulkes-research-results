"""Collect research notes, local dependencies, scripts, and recorded outputs."""
from pathlib import Path
from os.path import relpath
from hashlib import sha256
from zipfile import ZipFile,ZIP_DEFLATED

base=Path(__file__).resolve().parent
root=base.parent
files=[p for p in base.iterdir() if p.suffix in ('.md','.py','.txt')]
files += [root/'second-width'/n for n in ('vertices.py','monomials.py','main.tex')]
files += [root/'centered-flags'/n for n in ('main.tex','tail.pdf')]
files += [root/'degree-profiles'/'Degree-profiles.md',root/'binary-asymptotics'/'Growing-tails.md']
files += [root.parent/'ordinary-1015'/n for n in ('fixed-distance-rectangle-theorem.txt',
                                                'rectangles-and-first-row.txt')]
manifest=base/'SHA256SUMS'
manifest.write_text(''.join(sha256(p.read_bytes()).hexdigest()+'  '+relpath(p,base)+'\n'
                            for p in sorted(files)))
path=root/'Dual-count-review.zip'
with ZipFile(path,'w',compression=ZIP_DEFLATED) as z:
    for f in sorted(files+[manifest]):
        z.write(f,f.relative_to(root.parent))
with ZipFile(path) as z:
    assert z.testzip() is None
    print(len(z.namelist()),'verified archive entries')

