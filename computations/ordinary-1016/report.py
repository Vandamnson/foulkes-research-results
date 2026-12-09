"""Write the finite-case report after all independent receipts exist."""
from pathlib import Path
from hashlib import sha256
import re

base=Path(__file__).resolve().parent
main=(base/'streamed/result.txt').read_text()
independent=(base/'manifest-check.txt').read_text()

def fields(pattern,text):
    match=re.search(pattern,text,re.M)
    if match is None:
        raise ValueError(pattern)
    return match.groups()

n,s,e,v=map(int,fields(r'^TOTAL (\d+) strict (\d+) equal (\d+) violations (\d+)$',main))
assert (n,s,e,v)==tuple(map(int,fields(r'^Compared (\d+) strict (\d+) equal (\d+) violations (\d+)$',independent)))
assert n==210440370 and s+e==n and not v
root=fields(r'^manifest root ([0-9a-f]{64})$',main)[0]
assert fields(r'^manifest root ([0-9a-f]{64})$',independent)==(root,)
rows=[tuple(map(int,l.split())) for l in independent.splitlines() if re.fullmatch(r'\d+(?: \d+){5}',l)]
assert len(rows)==10 and [r[0] for r in rows]==list(range(1,11))
totals=[sum(r[k] for r in rows) for k in range(1,6)]
assert totals[0]+totals[1]==e and totals[2]+totals[3]==s and not totals[4]
samples=[]
for name in ['raw107-final.txt','raw31-final.txt']:
    text=(base/name).read_text()
    a,b=map(int,fields(r'^matched (\d+) source and target samples among (\d+) streamed positions$',text))
    assert b==n and a>3000
    samples.append(a)
assert samples[0]==samples[1]
replayed=int(fields(r'^Reproduced both block hashes for (\d+) pairs$',(base/'hash-replay.txt').read_text())[0])
assert replayed>200000
twist=(base/'determinant-check.txt').read_text()
sub=int(fields(r'^Determinant twist matched (\d+) stored precursor coefficients$',twist)[0])
lower=int(fields(r'^Determinant twist matched all (\d+) final source coefficients with tenth row at least six$',twist)[0])
assert sub>1000000 and lower==6292069
dim=re.findall(r'^h\d+\[h\d+\] exact GL10 dimension (\d+) principal specialization (\d+)$',main,re.M)
assert len(dim)==2
manifest_bytes=(base/'streamed/blocks.txt').read_bytes()
manifest_sha=sha256(manifest_bytes).hexdigest()
header='  rows      compared          strict      equal   violations'
table=[header]
for r,z,a,t,b,f in rows:
    table.append(f'{r:6}  {z+a+t+b+f:12,}  {t+b:14,}  {z+a:9,}  {f:11,}')
report=f'''Ordinary Foulkes inequality at (10,16)

For every partition lambda of 160 over the complex numbers, its Schur
coefficient in h16[h10] is at least its coefficient in h10[h16].
The exhaustive calculation gave {s:,} strict inequalities, {e:,}
equalities and zero violations on all {n:,} partitions with at most
ten rows. Above ten rows the source multiplicity vanishes by the Pieri
rule, and target multiplicities are nonnegative.

Both multiplicities are zero in {totals[0]:,} equalities and positive in
{totals[1]:,} equalities. The strict cases comprise {totals[2]:,} positive targets
with zero source and {totals[3]:,} positive pairs.

{chr(10).join(table)}

The exact GL(10) representation dimensions recovered from every coefficient
agree with both nested binomial dimensions.

  h10[h16]  {dim[0][0]}
  h16[h10]  {dim[1][0]}

The GL(10) principal-specialization checks at q=37 modulo 2,147,483,647
also agree. The respective residues are {dim[0][1]} and {dim[1][1]}.
The unbatched reference recurrence checked {samples[0]:,} deterministic
sampled coefficients on each side using each of two coprime moduli.
Their product exceeds the proved maximum multiplicity. Independently
recomputed blocks reproduced both full SHA-256 digests across
{replayed:,} coefficient pairs.

Twisting the balanced Schur weight spaces by the even determinant
power six independently identified {lower:,} final source coefficients
and {sub:,} precursor coefficients with entries from the older h_j[h10]
tables. Every coefficient in the identified rank intervals agreed.

The {len(manifest_bytes.splitlines()):,} committed blocks retain all counts,
checksums and sampled multiplicities. Reproduction instructions and the
precursor bounds are in README.txt.

  Manifest chain root  {root}
  Manifest SHA-256     {manifest_sha}
'''
(base/'RESULTS.txt').write_text(report)
print(f'Final report verified, {n:,} pairs and {v} violations')
