"""The four-letter target core, including one deficit variable."""
from source import coefficient

v = coefficient(20, (22, 22, 22, 22, 2), 15, 15, 3)
assert v == 14413839
print("a=19 b=20 target", v)
