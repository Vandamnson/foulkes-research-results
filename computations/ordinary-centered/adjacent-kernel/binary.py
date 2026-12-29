"""Exact binary weight counts by slot-index multiplicities."""
def rectangle_count(slots,degree,target):
    ways=[[0]*(target+1) for _ in range(slots+1)]
    ways[0][0]=1
    for i in range(degree+1):
        for d in range(1,slots+1):
            for j in range(i,target+1):
                ways[d][j]+=ways[d-1][j-i]
    return ways[-1][-1]-ways[-1][-2]

for m,expected in [(2,(1,0)),(4,(2,1)),(6,(4,3)),(8,(12,11)),(10,(52,72))]:
    b=m+2
    c=m*b//2
    counts=rectangle_count(m,b,c),rectangle_count(m+1,b-1,c)
    assert counts==expected
    print((m+1,b),(c+b,c),counts)
