"""Compare (12) with Pascal recursion and test (13) on the entire window."""
assert __debug__


def qpascal(n, width):
    row = [[1]]
    for j in range(1, n+1):
        old = row
        row = [[1]]
        for i in range(1, min(width, j)+1):
            v = [0]*(i*(j-i)+1)
            if i < j:
                for k, x in enumerate(old[i]):
                    v[k] += x
            for k, x in enumerate(old[i-1]):
                v[k+j-i] += x
            row.append(v)
    return row


def test(limit):
    count = entries = negative = strings = 0
    for d in range(2, limit+1):
        odd = qpascal(2*d-1, d-1)
        even = qpascal(2*d, d-1)
        for j in range(1, d):
            c = odd[j][:]
            for k, x in enumerate(odd[j-1]):
                c[k+d-j] -= x
            assert c == c[::-1] and min(c) >= 0
            l = [0]*(len(c)+d)
            for k, x in enumerate(c):
                l[k] += x
                l[k+d] -= x
            for k, x in enumerate(even[j]):
                l[k] -= x
                l[k+d-j] += x
            assert not any(l)
            count += 1
            entries += len(c)
            negative += any(x < c[k-1] for k, x in enumerate(c[:(len(c)+1)//2]) if k)
            if d > 8:
                continue
            # Multiply by strings directly and extract successive differences.
            T = len(c)-1
            for v in range(2*T+3):
                poly = [0]*(len(c)+v)
                for k, x in enumerate(c):
                    for shift in range(v+1):
                        poly[k+shift] += x
                for k in range(v//2+1):
                    value = poly[k]-(poly[k-1] if k else 0)
                    assert value == (c[k] if k < len(c) else 0)
                    strings += 1
    print("through d", limit, "adjacent differences", count, "weights", entries,
          "with negative highest multiplicity", negative)
    print("string coefficients at or above largest weight through d 8", strings)


if __name__ == "__main__":
    test(40)
