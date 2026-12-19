"""Collect the manuscripts, companion imports and recorded checks for review."""
from hashlib import sha256
from zipfile import ZipFile,ZIP_DEFLATED
from reproduce import here,root,tests

def local_files():
    files={here/name for name in ('README.md','REVIEW.md','Comparison.md','Next.md',
        'Four.md','Obstruction.md','Detection.md','reading_copy.py','package.py',
        'reproduce.py','reduction.cpp','output/pdf/One-more-box.pdf')}
    files.update(here/(test+suffix) for test in tests+('extended',) for suffix in ('.py','.txt'))
    return sorted(files)

def inputs():
    previous=root/'cap-separation'/'SHA256SUMS'
    files=set(local_files())|{previous}
    for line in previous.read_text().splitlines():
        checksum,name=line.split('  ')
        path=(root/name).resolve()
        if not path.is_relative_to(root) or sha256(path.read_bytes()).hexdigest()!=checksum:
            raise ValueError('Companion file mismatch for '+name)
        files.add(path)
    return sorted(files)

if __name__=='__main__':
    files=inputs()
    sums=here/'SHA256SUMS'
    sums.write_text(''.join(f'{sha256(p.read_bytes()).hexdigest()}  {p.relative_to(root)}\n'
                            for p in files))
    with ZipFile(root/'One-more-box-review.zip','w',ZIP_DEFLATED) as archive:
        for p in files+[sums]:
            archive.write(p,'ordinary-centered/'+str(p.relative_to(root)))
    print('Archived',len(files),'files and manifest.')
