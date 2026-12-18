"""Rebuild the standalone manifest and review archive after intentional edits."""
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED

if __name__=='__main__':
    root=Path(__file__).resolve().parent
    files=['README.md','Scalar.md','REVIEW.md','output/pdf/Scalar-projection.pdf',
           'reading_copy.py','reproduce.py','package.py']
    for name in ['bounds','isometry','sorting','increments','direct']:
        files.extend([name+'.py',name+'.txt'])
    files.sort()
    (root/'SHA256SUMS').write_text(''.join(
        f'{sha256((root/p).read_bytes()).hexdigest()}  {p}\n' for p in files))
    with ZipFile(root.parent/'Scalar-projection-review.zip','w',ZIP_DEFLATED) as z:
        for p in files+['SHA256SUMS']:
            z.write(root/p,Path('scalar-channel')/p)
    print('Archived',len(files),'files and manifest')
