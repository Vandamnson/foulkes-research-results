"""Integer tests of the combined criterion, support counts and scalar coding."""
from random import Random

assert __debug__


def count(K, q, D):
    return 4*D**2*(q+1)**2*(D+1)**2 + 2*D**2*(D+1)


def step(M, D, q):
    K = M+D
    a = M+q+1
    B = a+K+1
    assert D>=2 and M>=max(2**18, 9*D)
    assert 9*B+10*q<=19*a-1
    assert D == B+q-2*a
    assert a*(M-1)+2*q-2*K-2 > 0
    if 3*q<=2*K:
        l = q+K//2
        if q>=D:
            H = (l*q)//(a-2)+3*D-3
            assert H<=min(9*K//10, 2*(a-l-2))
        return False
    assert K<=a-1 and q<=K**4
    k = D-1
    Q = q-k
    assert a-1<3*(Q-1) and 1+3*k<Q
    assert M-D+1>K//5
    assert 2*(M+1)>K
    assert (a-1)*M-2*(D-1)>=2*K
    L = 13*(K-1).bit_length()
    assert count(K, q, D)<=K**13<=2**L
    assert 4*D+(L+3)**2<9*K//10<a-1
    return True


def pack(K, D, q, marks, record):
    assert sum(marks)<=D and all(x>0 for x in marks)
    L = 13*(K-1).bit_length()
    assert record<2**L
    scalars = [2*x for x in marks]+[2*L+1,2*L+3]
    scalars += [2*i+1 for i in range(L) if (record>>i)&1]
    final = 9*K//10-sum(scalars)
    assert final>max(scalars) and len(scalars)+1<=K+q-D
    values = sorted(scalars+[final])
    values.pop()
    assert [x//2 for x in values if x%2==0]==sorted(marks)
    odds = [x for x in values if x%2]
    assert odds[-2:]==[2*L+1,2*L+3]
    assert record==sum(1<<(x//2) for x in odds[:-2])


if __name__=="__main__":
    small = wide = 0
    for M in range(2**18, 2**18+20000):
        D = M//9
        K = M+D
        for q in (2*K//3, 2*K//3+1, M, 3*M, 2**36*(K+1)-M-2):
            for j in (0, 1, D//2, D-2):
                used = step(M, D-j, q)
                small += not used
                wide += used
    print("smaller and larger third rows, including shifts", small, wide)
    for M in range(2**18):
        k = M+M//9+1
        assert k<2**19 and k*2**36<=2**55 and 2*k*50000<=2**55
    print("small-distance reductions",2**18)
    rng = Random(1189)
    total = 0
    for r in range(18, 81):
        for M in (2**r, 2**r+1, 2**(r+1)-1):
            for D in (2,3,M//9):
                K = M+D
                q = K**4
                assert step(M,D,q)
                records = count(K,q,D)
                L = 13*(K-1).bit_length()
                for record in (0,1,records-1,rng.randrange(records),2**L-1):
                    for marks in ([], [D], [1,D-1], [1]*min(D,512)):
                        pack(K,D,q,marks,record)
                        total += 1
    print("decoded scalar records", total)
