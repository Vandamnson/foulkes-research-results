"""Build the local review archive from the selected dependency files."""
from pathlib import Path
from os.path import relpath
from hashlib import sha256
from zipfile import ZipFile, ZIP_DEFLATED

base = Path(__file__).resolve().parent
root = base.parent
files = [p for p in base.iterdir() if p.suffix in ('.md','.py','.txt')]
files += [root/'second-width'/n for n in ('vertices.py','monomials.py')]
files += [root/'dual-count'/n for n in ('Slices.md','Corrections.md','Bounded.md',
                                        'small.py','rectangle.py')]
files += [root/'reserve'/n for n in ('Reserve.md','Restriction.md','Profiles.md')]
files += [root/'slot-interpolation'/n for n in ('main.tex','area.pdf','supports.pdf',
                                                'Review.md')]
files += [root.parent/'ordinary-1015'/n for n in ('fixed-distance-rectangle-theorem.txt',
                                                  'rectangles-and-first-row.txt',
                                                  'adjacent-rectangle-theorem.txt',
                                                  'width-propagation.txt','balanced-lift.txt',
                                                  'bottom-transfer.txt','bottom-comparison.txt')]
manifest = base/'SHA256SUMS'
manifest.write_text(''.join(sha256(p.read_bytes()).hexdigest()+'  '+relpath(p,base)+'\n'
                            for p in sorted(files)))
path = root/'Disjoint-transfer-review.zip'
with ZipFile(path,'w',compression=ZIP_DEFLATED) as z:
    for f in sorted(files+[manifest]):
        z.write(f,f.relative_to(root.parent))
with ZipFile(path) as z:
    assert z.testzip() is None
    print(len(z.namelist()),'verified archive entries')
