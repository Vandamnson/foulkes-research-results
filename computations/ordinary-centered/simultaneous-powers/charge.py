"""Check the scalar inequality in Charge.md by hook-content specialization.

No project dependencies. Test K up to 36 at the most demanding exponent and
all larger e at K up to 16. Only tails c with c+e<=K can contribute.
"""


def partitions(weight, upper):
    if not weight:
        yield ()
    for first in range(min(weight, upper), 0, -1):
        for rest in partitions(weight - first, first):
            yield (first,) + rest


def bars(shape):
    # Cells in row order with zero-based indices.
    heights = [sum(size > j for size in shape) for j in range(shape[0])]
    for i, size in enumerate(shape):
        for j in range(size):
            yield (size - j + heights[j] - i - 1, j - i)


def principal(shape, K):
    # Infinite principal specialization, plus numerator shifts for a cap.
    v = sum(i * size for i, size in enumerate(shape))
    if v > K:
        return None, ()
    series = [0] * (K + 1)
    series[v] = 1
    contents = []
    for hook, content in bars(shape):
        for i in range(v + hook, K + 1):
            series[i] += series[i - hook]
        contents.append(content)
    return series, sorted(contents)


def centered_difference(series, contents, K, e):
    # In scalar degree t truncate at each individual D = K-t+e+1.
    centered = [series[0]] + [b-a for a, b in zip(series, series[1:])]
    result = 0
    for t in range(K, (K+e)//2, -1):
        D = K - t + e + 1
        assert 2*t-1 <= len(contents) * (D-1)
        capped = centered[:t+1]
        for content in contents:
            step = D + content
            if step > t:
                break
            if step <= 0:
                capped = [0] * (t+1)
                break
            for i in range(t, step-1, -1):
                capped[i] -= capped[i-step]
        assert 0 <= capped[t] <= centered[t]
        result += centered[t] - capped[t]
    return result


def sweep():
    vectors = pairs = active = sharp = short = 0
    last = {}
    for K in range(3, 37):
        for Q in sorted({1, 2, 3, 4, 8, K}):
            N = K + Q
            for c in range(K//2 + 1):
                for kappa in partitions(c, c):
                    e0 = max(3, c)
                    if K < c + e0:
                        continue
                    vectors += 1
                    source, _ = principal((N-c,) + kappa, K-1)
                    target, contents = principal((N+1-c,) + kappa, K)
                    rhs = source[K-1] if source is not None else 0
                    previous = None
                    for e in range(e0, K-c+1 if K <= 16 else e0+1):
                        lhs = (centered_difference(target, contents, K, e)
                               if target is not None else 0)
                        assert previous is None or previous >= lhs
                        assert lhs <= rhs, (K, Q, e, kappa, lhs, rhs)
                        previous = lhs
                        pairs += 1
                        active += lhs > 0
                        sharp += 0 < lhs == rhs
                        if kappa and lhs:
                            v = sum((i+1)*part for i, part in enumerate(kappa))
                            R = N-c-kappa[0]
                            L = K-v-2-R
                            branch = ('short' if R < L else 'long' if L >= 0
                                      else 'unrestricted')
                            short += R < L
                            last[branch] = K, Q, e, kappa, lhs, rhs
    print('distinct (K,Q,kappa)', vectors)
    print('tested (K,Q,e,kappa)', pairs)
    print('positive left side', active)
    print('positive equalities', sharp)
    print('positive cases in the R<L branch at least cost', short)
    for key in sorted(last):
        print('example', key, last[key])


if __name__ == '__main__':
    sweep()
