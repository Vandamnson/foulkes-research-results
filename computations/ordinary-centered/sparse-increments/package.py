"""Make a portable review archive. Includes the two earlier proof dependencies."""
from hashlib import sha256
from zipfile import ZipFile, ZIP_DEFLATED
from reproduce import tests,here,root

def add_previous(files,directory,selected=None):
    manifest=root/directory/'SHA256SUMS'
    if selected is None:
        files.add(manifest)
        lines=manifest.read_text().splitlines()
    elif manifest.exists():
        lines=[line for line in manifest.read_text().splitlines()
               if line.split('  ')[1] in selected]
    else:
        # Repacking from the portable archive needs only the selected files.
        lines=[line for line in (here/'SHA256SUMS').read_text().splitlines()
               if line.split('  ')[1] in selected]
    if selected and len(lines)!=len(selected):raise ValueError(directory)
    for line in lines:
        h,rel=line.split('  ')
        p=root/rel
        if not p.resolve().is_relative_to(root):raise ValueError(rel)
        if sha256(p.read_bytes()).hexdigest()!=h:raise ValueError('Prior hash mismatch for '+rel)
        files.add(p)

if __name__=='__main__':
    files={here/name for name in ('README.md','REVIEW.md','Critical.md','Blocks.md','Comparison.md',
        'Sparse.md','Surplus.md','package.py','reproduce.py','reading_copy.py',
        'output/pdf/Pairs-and-triples.pdf','output/pdf/Sparse-increments.pdf')}
    files.update(here/(name+suffix) for name in tests for suffix in ('.txt','.py'))
    add_previous(files,'separated-coordinate')
    add_previous(files,'distributed-shear',{'distributed-shear/Comparison.md',
                                    'distributed-shear/output/pdf/Distributed-shear.pdf'})
    sums=here/'SHA256SUMS'
    sums.write_text(''.join(f'{sha256(p.read_bytes()).hexdigest()}  {p.relative_to(root)}\n'
                            for p in sorted(files)))
    with ZipFile(root/'Sparse-increments-review.zip','w',ZIP_DEFLATED) as z:
        for p in sorted(files|{sums}):
            z.write(p,'ordinary-centered/'+str(p.relative_to(root)))
    print('Archived',len(files),'files and manifest.')
