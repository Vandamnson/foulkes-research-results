"""Collect the manuscripts, companion imports and recorded checks for review."""
from hashlib import sha256
from zipfile import ZipFile,ZIP_DEFLATED
from reproduce import here,root,files as local_files

def inputs():
    previous=root/'next-derivative'/'SHA256SUMS'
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
    with ZipFile(root/'Three-a-review.zip','w',ZIP_DEFLATED) as archive:
        for p in files+[sums]:
            archive.write(p,'ordinary-centered/'+str(p.relative_to(root)))
    print('Archived',len(files),'files and manifest.')
