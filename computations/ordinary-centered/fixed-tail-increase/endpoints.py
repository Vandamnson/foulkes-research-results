from fractions import Fraction as F
ln2lower=F(693,1000)
ln2upper=F(694,1000)
# 2 arctanh(1/3) = log 2, geometric tail upper bound
series=sum(F(2, (2*i+1)*3**(2*i+1)) for i in range(8))
assert ln2lower<series<series+F(2*9, 8*17*3**17)<ln2upper

a=2**48
log2a=49*ln2upper
assert 1500*log2a*2**31<a
assert F(12000,2**25)<F(1,128)-F(1,4*a)
assert F(1500,2**24)<F(1,10000)
assert F(1,2**24)/(49*ln2lower)<F(1,2)
assert 2**24>16*3*2
print("a >= 2^48, area and height estimates passed")

# If d>2a+1 and E<1024s**2, then E>=a/2.
assert a//2>1024*(2**18)**2
assert F(642,2**18)+F(1,16)/(49*ln2lower)<2
assert 3<49*ln2lower
print("small E bound passed")

a=2**40000
assert 2**25*(40001*ln2upper)<=2**40
assert 40001*ln2lower>1000
assert a+2-2**1600>=max(2**31,1024*2**3200)
print("a >= 2^40000, overlap passed")
