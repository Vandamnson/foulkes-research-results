"""Build a portable review archive with the sibling scalar computation."""
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED

if __name__=='__main__':
    here=Path(__file__).resolve().parent
    root=here.parent
    companion=root/'scalar-channel'
    current=['README.md','Projection.md','REVIEW.md','output/pdf/Separated-coordinate.pdf',
             'package.py','reproduce.py','reading_copy.py']
    for name in ('channel','casimir','strips','bounds','recovery','positivity','one_letter','finite'):
        current.extend([name+'.py',name+'.txt'])
    files=[here/name for name in current]
    manifest=companion/'SHA256SUMS'
    files.append(manifest)
    for row in manifest.read_text().splitlines():
        digest,rel=row.split('  ')
        path=companion/rel
        if not path.resolve().is_relative_to(companion):raise ValueError(rel)
        if sha256(path.read_bytes()).hexdigest()!=digest:raise ValueError('Companion hash mismatch for '+rel)
        files.append(path)
    files.sort()
    sums=here/'SHA256SUMS'
    sums.write_text(''.join(f'{sha256(p.read_bytes()).hexdigest()}  {p.relative_to(root)}\n' for p in files))
    dest=root/'Separated-coordinate-review.zip'
    with ZipFile(dest,'w',ZIP_DEFLATED) as z:
        for p in files+[sums]:
            z.write(p,Path('ordinary-centered')/p.relative_to(root))
    print('Archived',len(files),'files and manifest')
