"""Build the bundle with the complete previous review directory as dependencies."""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile,ZIP_DEFLATED

root=Path(__file__).resolve().parent
base=root.parent
earlier=base/'harmonic-products'/'SHA256SUMS'


if __name__=='__main__':
    paths=[p for p in root.iterdir() if p.suffix in ('.md','.py','.txt')]
    for row in earlier.read_text().splitlines():
        digest,rel=row.split('  ')
        p=base/rel
        assert sha256(p.read_bytes()).hexdigest()==digest,rel
        paths.append(p)
    paths.append(earlier)
    extra=base/'deficit-comparison'/'SHA256SUMS'
    for row in extra.read_text().splitlines():
        digest,rel=row.split('  ')
        p=(extra.parent/rel).resolve()
        assert sha256(p.read_bytes()).hexdigest()==digest,rel
        paths.append(p)
    paths.append(extra)
    paths=sorted(set(paths))
    manifest=root/'SHA256SUMS'
    manifest.write_text(''.join(f'{sha256(p.read_bytes()).hexdigest()}  {p.relative_to(base)}\n'
                                for p in paths))
    with ZipFile(base/'Unequal-deficits-review.zip','w',ZIP_DEFLATED) as archive:
        for p in paths+[manifest]:
            archive.write(p,Path('ordinary-centered')/p.relative_to(base))
    print('Saved',len(paths),'files and manifest')

