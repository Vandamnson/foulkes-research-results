// Optional sparse Gaussian elimination for the largest two weights.
// The pivot column in each stored row has value one. Each pivot clears at
// most once per input row. The delayed sums fit in signed 64-bit integers
// since there are fewer than 19,001 terms of size below (1,000,003)^2.
#include <algorithm>
#include <cstdint>
#include <utility>
#include <vector>

namespace {
constexpr int prime = 1000003;
constexpr int capacity = 19000;
using value = std::int64_t;
std::vector<std::vector<std::pair<int,int>>> basis;
std::vector<value> work;

value power(value base, int exponent) {
    value result = 1;
    for (; exponent; exponent /= 2, base = base*base % prime)
        if (exponent % 2) result = result*base % prime;
    return result;
}
}

extern "C" void new_basis() {
    basis.clear();
    basis.resize(capacity);
    work.resize(capacity);
}

extern "C" int insert_row(int n, const int* keys, const int* values) {
    int hi = -1;
    std::fill(work.begin(),work.end(),0);
    for (int i=0; i<n; ++i) {
        if (keys[i]<0 || keys[i]>=capacity) return -1;
        work[keys[i]]=values[i];
        hi=std::max(hi,keys[i]);
    }
    for (int j=hi; j>=0; --j) {
        if (!work[j]) continue;
        int c=(work[j]%prime+prime)%prime;
        if (c==0) continue;
        auto& row=basis[j];
        if (row.empty()) {
            value inv=power(c,prime-2);
            for (int k=0; k<=j; ++k)
                if (work[k]%prime)
                    row.push_back({k,int((work[k]%prime+prime)*inv%prime)});
            return 1;
        }
        for (auto [k,t]:row) work[k]-=value(t)*c;
    }
    return 0;
}
