"""Rebuild the review archive. Files are relative to ordinary-centered."""
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import sys

root=Path(__file__).resolve().parent
base=root.parent


def files():
    own=[p for p in root.iterdir() if p.suffix in ('.md','.txt','.py')]
    inherited=base/'balanced-flags'
    aux=[inherited/'SHA256SUMS']
    aux += [inherited/row.split('  ')[1] for row in aux[0].read_text().splitlines()]
    aux += [base/name for name in ('bernstein/Complex.md','centered-flags/main.tex',
             'centered-flags/check.py','dual-count/Corrections.md','dual-count/small.py',
             'second-width/vertices.py','second-width/monomials.py')]
    return sorted(own+aux)


if __name__=='__main__':
    manifest=root/'SHA256SUMS'
    paths=files()
    manifest.write_text(''.join(f'{sha256(p.read_bytes()).hexdigest()}  {p.relative_to(base)}\n'
                                for p in paths))
    with ZipFile(base/'Logarithmic-traces-review.zip','w',ZIP_DEFLATED) as z:
        for p in paths+[manifest]:
            z.write(p,Path('ordinary-centered')/p.relative_to(base))
    print('Saved',len(paths),'files and manifest.')

