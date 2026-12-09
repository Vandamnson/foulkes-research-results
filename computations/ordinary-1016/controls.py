"""Independent coefficient bounds and low-row characters for the streamed case."""
import argparse
from mmap import ACCESS_READ, mmap
from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'ordinary-1015' / 'full'))
from audit import gaussian, rank
from bounds import upper


def controls(outer, inner):
    n = outer * inner
    base, previous = gaussian(outer, inner), gaussian(outer - 1, inner)
    def at(table, k):
        return table[k] if 0 <= k < len(table) else 0
    def depth_one(k):
        return sum(at(previous, k-i) for i in range(inner)) - at(base, k) - at(base, k+1)
    result = {rank((n-k,k)):at(base,k)-at(base,k-1) for k in range(n//2+1)
              if not k or outer >= 2}
    if outer >= 3:
        result.update({rank((n-k-1,k,1)):depth_one(k)-depth_one(k-1)
                       for k in range(1,(n-1)//2+1)})
    return result


def check_precursors(directory):
    checks = 0
    for receipt in sorted(directory.glob('h*-h16.done')):
        outer = int(receipt.stem.split('-')[0][1:])
        if not outer:
            continue
        bits = upper(outer,16).bit_length() + 5
        width = next(w for w in (1,2,4,8,16) if 8*w >= bits)
        mask = 2**(8*width)-1
        with receipt.with_suffix('.bin').open('rb') as raw, mmap(raw.fileno(),0,access=ACCESS_READ) as data:
            for position, expected in controls(outer,16).items():
                i = width * position
                previous = int.from_bytes(data[i:i+width],'little')
                current = int.from_bytes(data[i+width:i+2*width],'little')
                assert (current-previous)&mask == expected, (outer,position)
                checks += 1
    print('Precursor Gaussian checks passed',checks)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode',choices=('precursors','controls','bounds'))
    parser.add_argument('argument',nargs='?',default='tables')
    args = parser.parse_args()
    if args.mode == 'precursors':
        check_precursors(Path(args.argument))
    elif args.mode == 'controls':
        b = int(args.argument)
        left, right = controls(10,b), controls(b,10)
        assert left.keys() == right.keys()
        for k,a in sorted(left.items()):
            print(k,a,right[k])
    else:
        for inner, maximum in [(16,10),(10,16)]:
            print(inner,[upper(j,inner).bit_length() for j in range(1,maximum+1)])
            for j in range(1,maximum+1):
                assert j * upper(j,inner) < 2**128


if __name__ == '__main__':
    main()
