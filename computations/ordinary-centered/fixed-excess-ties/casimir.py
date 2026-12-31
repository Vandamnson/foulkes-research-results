"""Check the Casimir spectra by applying matrix units to actual monomials."""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, product
from functools import lru_cache


def compositions(d, r):
    if r == 1:
        yield (d,)
    else:
        for z in range(d+1):
            for tail in compositions(d-z, r-1):
                yield (z,) + tail


def pieri(shape, d):
    for change in compositions(d, len(shape)):
        target = tuple(a+b for a, b in zip(shape, change))
        if all(c <= p for c, p in zip(target[1:], shape)):
            yield target


@lru_cache(None)
def height_weight(shape, weight):
    if not shape:
        return int(not weight)
    if sum(weight) != sum(shape) or len(shape) != len(weight):
        return 0
    # Branch by the final letter. Each interlacing shape occurs once.
    return sum(height_weight(sub, weight[:-1]) for sub in product(
        *(range(y,x+1) for x,y in zip(shape,shape[1:]))))


def predictions(ds, dim):
    labels = Counter({(0,) * dim: 1})
    for d in ds:
        nxt = Counter()
        for shape, copies in labels.items():
            for larger in pieri(shape,d):
                nxt[larger] += copies
        labels = nxt
    result = []
    for shape, copies in labels.items():
        double = sum(d * (d - 1 - 2*i) for i,d in enumerate(shape))
        double -= sum(d * (d-1) for d in ds)
        assert double % 2 == 0 and double <= shape[0] * sum(ds)
        if len(ds) == 2:
            h = shape[1]
            assert double == 2*(ds[0]*ds[1] - h*(sum(ds)+1-h))
        result.append((shape, copies, double//2))
    return result


def operator(words, dim):
    index = {w:i for i,w in enumerate(words)}
    matrix = []
    for w in words:
        col = Counter()
        for i,j in combinations(range(len(w)),2):
            for x,y in product(range(dim), repeat=2):
                c = w[i][y] * w[j][x]
                if c:
                    new = [list(part) for part in w]
                    new[i][x] += 1
                    new[i][y] -= 1
                    new[j][y] += 1
                    new[j][x] -= 1
                    col[index[tuple(map(tuple,new))]] += c
        matrix.append(col)
    return matrix


def verify(matrix, expected):
    # Evaluate the predicted annihilator polynomial on every basis vector.
    # Moments up through degree (# distinct eigenvalues - 1) fix multiplicities.
    values = sorted(expected)
    traces = [0]*len(values)
    for i in range(len(matrix)):
        col = {i:1}
        for j,eig in enumerate(values):
            traces[j] += col.get(i,0)
            nxt = defaultdict(int)
            for k,a in col.items():
                nxt[k] -= a*eig
                for l,c in matrix[k].items():
                    nxt[l] += a*c
            col = {k:a for k,a in nxt.items() if a}
        assert not col
    poly = {x:1 for x in values}
    for val, trace in zip(values, traces):
        assert sum(poly[x]*expected[x] for x in values) == trace
        poly = {x:y*(x-val) for x,y in poly.items()}


for dim, sites, limit in [(2,2,8), (3,2,5), (3,3,4), (4,4,2)]:
    samples = total = blocks = largest = 0
    for ds in combinations_with_replacement(range(1,limit+1), sites):
        samples += 1
        pred = predictions(ds, dim)
        spaces = defaultdict(list)
        for w in product(*(compositions(d,dim) for d in ds)):
            weight = tuple(map(sum,zip(*w)))
            spaces[weight].append(w)
        for weight, words in spaces.items():
            expected = Counter()
            for shape,copies,val in pred:
                count = copies*height_weight(shape,weight)
                if count:
                    expected[val] += count
            assert sum(expected.values()) == len(words)
            verify(operator(words,dim), expected)
            largest = max(largest, len(words))
            total += len(words)
            blocks += 1
    print('rank',dim,'sites',sites,'degree lists',samples,'blocks',blocks,
          'largest block',largest,'monomials',total)
