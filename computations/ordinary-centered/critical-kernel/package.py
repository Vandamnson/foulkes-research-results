"""Make a portable review archive. Includes the two earlier proof dependencies."""
from hashlib import sha256
from zipfile import ZipFile, ZIP_DEFLATED
from reproduce import tests,here,root

if __name__=='__main__':
    files={here/name for name in ('README.md','REVIEW.md','Kernel.md','Next.md',
        'package.py','reproduce.py','reading_copy.py','output/pdf/Critical-kernel.pdf')}
    files.update(here/(name+suffix) for name in tests for suffix in ('.txt','.py'))
    manifest=root/'sparse-increments'/'SHA256SUMS'
    files.add(manifest)
    for line in manifest.read_text().splitlines():
        h,rel=line.split('  ')
        p=root/rel
        if not p.resolve().is_relative_to(root):raise ValueError(rel)
        if sha256(p.read_bytes()).hexdigest()!=h:raise ValueError('Prior hash mismatch for '+rel)
        files.add(p)
    sums=here/'SHA256SUMS'
    sums.write_text(''.join(f'{sha256(p.read_bytes()).hexdigest()}  {p.relative_to(root)}\n'
                            for p in sorted(files)))
    with ZipFile(root/'Critical-kernel-review.zip','w',ZIP_DEFLATED) as z:
        for p in sorted(files|{sums}):
            z.write(p,'ordinary-centered/'+str(p.relative_to(root)))
    print('Archived',len(files),'files and manifest.')
