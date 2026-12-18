"""Build a local review archive from the research directories, preserving relative links."""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile, ZIP_DEFLATED
from os.path import relpath
base=Path(__file__).resolve().parent
root=base.parent
prior=root/"common-roots"
files=[f for f in base.iterdir() if f.suffix in ('.md','.txt','.py')]
files+=[root/"super-characters"/name for name in ("One-two.md","one_two.py","one_two.txt",
        "Adjacent.md","adjacent.py","adjacent.txt","Shifted.md","shifted.py","shifted.txt",
        "Three.md","three.py","three.txt","Four.md","four.py","four.txt",
        "Interpolation.md")]
for line in (prior/"SHA256SUMS").read_text().splitlines():
    h,name=line.split(None,1)
    file=prior/name
    assert sha256(file.read_bytes()).hexdigest()==h
    files.append(file)
files+=[prior/"SHA256SUMS",root/"deficit-comparison"/"Free.md",
        root/"marked-line"/"Constant-tail.md",root/"marked-line"/"Full-length.md"]
manifest=base/"SHA256SUMS"
manifest.write_text("".join(sha256(f.read_bytes()).hexdigest()+"  "+relpath(f,base)+"\n" for f in sorted(files)))
archive=root/"Generators-and-contraction-review.zip"
with ZipFile(archive,"w",compression=ZIP_DEFLATED) as z:
    for f in sorted(files+[manifest]):
        z.write(f,f.relative_to(root))
with ZipFile(archive) as z:
    assert z.testzip() is None
    print(len(z.namelist()),"verified archive entries")
