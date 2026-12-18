"""Make a compact portable review archive, including all imported companion modules."""
from hashlib import sha256
from zipfile import ZipFile,ZIP_DEFLATED
from reproduce import here,root,tests

def inputs():
    files={here/name for name in ('README.md','REVIEW.md','Separation.md',
        'package.py','reproduce.py','reading_copy.py','output/pdf/Cap-separation.pdf')}
    files.update(here/(test+suffix) for test in tests for suffix in ('.txt','.py'))
    companions={
        'block-restriction':('One-site.md','Adjacent.md','residual.py','characters.py',
                             'test_cases.py','two_donors.py'),
        'sparse-increments':('Blocks.md','blocks.py','increments.py','quotient.py'),
        'critical-kernel':('small.py','evaluation.py'),
        'scalar-channel':('direct.py',)}
    files.update(root/d/name for d,names in companions.items() for name in names)
    return sorted(files)

if __name__=='__main__':
    files=inputs()
    sums=here/'SHA256SUMS'
    sums.write_text(''.join(f'{sha256(p.read_bytes()).hexdigest()}  {p.relative_to(root)}\n'
                            for p in files))
    with ZipFile(root/'Cap-separation-review.zip','w',ZIP_DEFLATED) as archive:
        for p in files+[sums]:
            archive.write(p,'ordinary-centered/'+str(p.relative_to(root)))
    print('Archived',len(files),'files and manifest.')
