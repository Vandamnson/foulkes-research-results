"""All-entry width fingerprints by the Pfaffian minor-summation identity."""

from functools import cache
from math import factorial
from pathlib import Path
from subprocess import check_output, run
from sys import argv
from tempfile import TemporaryDirectory

from audit_width_boundary import class_data


def pfaffian(matrix):
    @cache
    def pf(indices):
        if not indices:
            return 1
        i,*rest=indices
        return sum((-1)**k * matrix[i][j] * pf(tuple(rest[:k]+rest[k+1:]))
                   for k,j in enumerate(rest))
    return pf(tuple(range(len(matrix))))


def rectangular_trace(h,width,rows,u):
    # A has entries 1 above its diagonal, so every even principal Pfaffian is 1.
    # Append a final mandatory dummy row if the exterior degree is odd.
    dimension=rows+rows%2
    colsums=[0]*dimension
    skew=[[0]*dimension for _ in range(dimension)]
    def add(row):
        for i in range(dimension):
            for j in range(i+1,dimension):
                skew[i][j]+=colsums[i]*row[j]-colsums[j]*row[i]
        for i,value in enumerate(row):
            colsums[i]+=value
    for site in range(rows+width):
        add([(u**site * h[site-i] if site>=i else 0) for i in range(rows)]
            +[0]*(rows%2))
    if rows%2:
        add([0]*rows+[1])
    shift=u**(rows*(rows-1)//2)
    value,remainder=divmod(pfaffian(skew),shift)
    assert not remainder
    return value


@cache
def invariant_sum(n,width,rows,u):
    worst=width+rows-1
    trace=sum(count*rectangular_trace(h,width,rows,u)
              for count,h in class_data(n,worst))
    value,remainder=divmod(trace,factorial(n))
    assert remainder==0
    return value


def boundary(m,u):
    rows=m-2
    def exact_width(n):
        return invariant_sum(n,m,rows,u)-invariant_sum(n,m-1,rows,u)
    source=exact_width(m-1)
    target=exact_width(m)
    for j in range(1,rows+1):
        target+=(-1)**j*u**(m*j)*invariant_sum(m-j,m,rows-j,u)
        if m%2==0:
            break
    return source,target



def comparison_fingerprint(m):
    """Instrument only the existing boundary loop in an isolated temporary copy."""
    original=Path(__file__).with_name('check_width_boundary.cpp').read_text()
    start=original.index('    void run()')
    stop=original.index('    void direct(',start) if '    void direct(' in original[start:] else len(original)
    loop=original[start:stop]
    loop=loop.replace('Count maxgap=0;', 'Count maxgap=0, sumS=0, sumT=0; uint64_t uS=0,uT=0;')
    extra="""
            unsigned area=0, row=0;
            for(unsigned k=0;k<(unsigned)sites;++k) if((shapes[i]>>k)&1){area+=k-row; ++row;}
            sumS+=source; sumT+=target;
            if(area<64) { uS+=uint64_t(source)<<area; uT+=uint64_t(target)<<area; }
            ++checked;"""
    loop=loop.replace('++checked;',extra,1)
    extra='std::cout<<"aggregates "<<decimal(sumS)<<" "<<decimal(sumT)<<" "<<uS<<" "<<uT<<"\\n";'
    loop=loop.replace('if (failures) std::exit(1);',extra+' if (failures) std::exit(1);',1)
    with TemporaryDirectory() as tmp:
        cpp=Path(tmp)/'width.cpp'
        exe=Path(tmp)/'width'
        cpp.write_text(original[:start]+loop+original[stop:])
        run(['clang++','-O3','-std=c++20',str(cpp),'-o',str(exe)],check=True)
        output=check_output([str(exe),str(m)],text=True)
    row=next(line for line in output.splitlines() if line.startswith('aggregates '))
    return tuple(map(int,row.split()[1:]))


if __name__=='__main__':
    m=int(argv[1])
    expected=[]
    for u in (1,2):
        s,t=boundary(m,u)
        print(f'm={m} u={u} sum(u^|tail| source)={s} sum(u^|tail| target)={t}',flush=True)
        print(f'low64 {s % 2**64} {t % 2**64}',flush=True)
        expected.extend([s,t] if u==1 else [s%2**64,t%2**64])
    if '--compare-cpp' in argv:
        assert tuple(expected)==comparison_fingerprint(m)
        print('All four all-entry fingerprints match the independent C++ accumulation.')
