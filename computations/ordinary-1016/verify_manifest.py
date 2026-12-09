"""Verify the checkpoint chain, partition counts, dimensions and two characters."""
from argparse import ArgumentParser
from hashlib import sha256
from math import comb, factorial, prod
from pathlib import Path

P = 2**31 - 1
BLOCK = 16384


def hash_string(s):
    return sha256(s.encode('ascii')).hexdigest()


def partition_counts(n):
    table = [1] + [0] * n
    result = [0]
    for k in range(1, 11):
        for j in range(k,n+1):
            table[j] += table[j-k]
        result.append(table[n])
    return [result[i]-result[i-1] for i in range(1,11)]


def character(d,j):
    # h_d(x) for x=(1,q,...,q^9) is the Gaussian binomial [d+9 choose 9]_q.
    # Newton's identity on its power sums computes the outer symmetric power.
    q = 37
    complete = [1]
    powers = [0]
    for i in range(1,j+1):
        t = pow(q,i,P)
        numerator = prod((1-pow(t,d+r,P))%P for r in range(1,10)) % P
        denominator = prod((1-pow(t,r,P))%P for r in range(1,10)) % P
        powers.append(numerator*pow(denominator,-1,P)%P)
        complete.append(sum(powers[k]*complete[i-k] for k in range(1,i+1))*pow(i,-1,P)%P)
    return complete[j]


def verify(path,b,partial=False):
    count=0
    chain=hash_string('Foulkes-stream-v1-'+str(b))
    sums=[0,0]; chars=[0,0]; rows=[[0]*5 for _ in range(10)]
    row_sizes=partition_counts(b*10)
    with path.open('rb') as f:
        for line in f:
            if partial and not line.endswith(b'\n'):
                break
            assert line.endswith(b'\n')
            payload, sig=line.rstrip(b'\n').decode('ascii').rsplit(' ',1)
            chain=hash_string(chain+' '+payload)
            assert sig==chain
            fields=payload.split()
            assert len(fields)==61
            first,n=map(int,fields[:2])
            assert first==count and first%BLOCK==0 and 0<n<=BLOCK
            assert all(len(bytes.fromhex(h))==32 for h in fields[2:4])
            sample,a,bv=map(int,fields[4:7])
            assert (sample==-1 and a==bv==0) or (first<=sample<first+n and 0<=a<=bv)
            data=list(map(int,fields[7:]))
            for i in (0,1):
                sums[i]+=data[i];chars[i]=(chars[i]+data[2+i])%P
            tests=data[4:]
            assert all(x>=0 for x in tests) and sum(tests)==n
            for i in range(10):
                for k in range(5):
                    rows[i][k]+=tests[5*i+k]
            count+=n
    strict=sum(r[2]+r[3] for r in rows);equal=sum(r[0]+r[1] for r in rows)
    assert count==strict+equal
    print('Compared',count,'strict',strict,'equal',equal,'violations',sum(r[4] for r in rows))
    if partial:
        return
    assert [sum(row) for row in rows]==row_sizes
    den=prod(factorial(i) for i in range(1,10))
    for side,(outer,inner) in enumerate(((10,b),(b,10))):
        expected=comb(comb(inner+9,9)+outer-1,outer)
        assert sums[side]==den*expected and chars[side]==character(inner,outer)
        print(f'h{outer}[h{inner}] exact dimension',expected,'specialization',chars[side])
    print('rows both_zero equal_positive target_only both_positive_strict violations')
    for i,row in enumerate(rows,1):
        print(i,*row)
    print('manifest root',chain)


if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('file',type=Path)
    parser.add_argument('--case',type=int,default=16)
    parser.add_argument('--partial',action='store_true')
    args=parser.parse_args()
    verify(args.file,args.case,args.partial)
