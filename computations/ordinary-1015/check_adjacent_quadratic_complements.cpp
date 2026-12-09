// Exact finite Schur-coefficient lower bounds for complement widths 4, 6 and 8.
// Compile with clang++ -O3 -std=c++17 check_adjacent_quadratic_complements.cpp.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <unordered_map>
#include <vector>

using Weight = std::uint64_t;
using Polynomial = std::unordered_map<Weight, std::int64_t>;

void add_product(Polynomial &result, const Polynomial &first,
                 const Polynomial &second, int sign) {
    for (const auto &[alpha, v] : first)
        for (const auto &[beta, w] : second)
            result[alpha + beta] += sign * v * w;
}

void monomials(Polynomial &result, int width, int remaining, int first,
               bool exterior, Weight weight) {
    if (remaining == 0) {
        ++result[weight];
        return;
    }
    for (int i = first; i < width; ++i)
        monomials(result, width, remaining - 1, exterior ? i + 1 : i,
                  exterior, weight + (Weight(1) << (4*i)));
}

Polynomial homogeneous(int width, int degree, bool exterior) {
    Polynomial result;
    monomials(result, width, degree, 0, exterior, 0);
    return result;
}

Polynomial residual(int width) {
    const int bound = std::max(4, width - 4);
    std::vector<Polynomial> cubic(bound + 1);
    cubic[0][0] = 1;
    for (const auto &[monomial, multiplicity] : homogeneous(width, 3, true)) {
        if (multiplicity != 1) throw std::runtime_error("unexpected exterior weight");
        for (int i = bound; i >= 1; --i)
            for (const auto &[alpha, v] : cubic[i-1])
                cubic[i][alpha+monomial] += v;
    }
    Polynomial result;
    for (int j = 0; j <= 4; j += 2)
        for (const auto &[alpha, v] : cubic[j]) result[alpha] += v;
    for (int j = 0; j <= width - 4; ++j) {
        for (int q = 0; q <= width - 4 - j; ++q) {
            const int height = j + q + 4;
            Polynomial hook;
            // Pieri for the conjugate of (height,1^q).
            for (int r = 0; r <= q; ++r)
                add_product(hook, homogeneous(width, height + r, true),
                            homogeneous(width, q - r, false), r % 2 ? -1 : 1);
            add_product(result, cubic[j], hook, q % 2 ? 1 : -1);
        }
    }
    return result;
}

struct Term {
    std::array<int, 8> exponent{};
    std::int64_t multiplicity;
};

std::int64_t coefficient(int width, const std::array<int, 8> &shifted,
                         const std::vector<Term> &terms) {
    std::int64_t result = 0;
    for (const Term &term : terms) {
        std::array<int, 8> sorted{};
        int sign = 1;
        bool valid = true;
        for (int i = 0; i < width; ++i) {
            const int power = shifted[i] - term.exponent[i];
            if (power < 0) { valid = false; break; }
            int j = i;
            while (j > 0 && sorted[j-1] < power) {
                sorted[j] = sorted[j-1];
                --j;
                sign = -sign;
            }
            if (j > 0 && sorted[j-1] == power) { valid = false; break; }
            sorted[j] = power;
        }
        if (valid) for (int i = 0; i < width; i += 2) {
            if (sorted[i] != sorted[i+1] + 1) { valid = false; break; }
        }
        if (valid) result += sign * term.multiplicity;
    }
    return result;
}

void verify(int width) {
    std::vector<Term> terms;
    int cap = 0;
    for (const auto &[weight, multiplicity] : residual(width)) {
        if (multiplicity == 0) continue;
        Term term{};
        term.multiplicity = multiplicity;
        for (int i = 0; i < width; ++i) {
            term.exponent[i] = (weight >> (4*i)) & 15;
            cap = std::max(cap, term.exponent[i] + 1);
        }
        terms.push_back(term);
    }
    int count = 1;
    for (int i = 0; i < width/2; ++i) count *= cap + 1;
    int searched = 0, rescued = 0;
    std::int64_t minimum = 1000000;
    for (int state = 0; state < count; ++state) {
        int code = state, size = 0;
        std::array<int, 4> numbers{};
        for (int i = 0; i < width/2; ++i) {
            numbers[i] = code % (cap + 1);
            code /= cap + 1;
            size += (i + 1) * numbers[i];
        }
        if (numbers[width/2-1] == 0 || size < 3 || size + 3 < width) continue;
        std::array<int, 8> shifted{};
        int height = 0;
        for (int i = width/2 - 1; i >= 0; --i) {
            height += numbers[i];
            shifted[2*i] = height + width - 1 - 2*i;
            shifted[2*i+1] = shifted[2*i] - 1;
        }
        std::int64_t value = coefficient(width, shifted, terms);
        if (width == 8 && numbers[3] >= 3) {
            if (value == 0) ++rescued;
            ++value; // the det^3 line in exterior^8(exterior^3 C^8)
        }
        if (value < 1) throw std::runtime_error("nonpositive multiplicity bound");
        minimum = std::min(minimum, value);
        ++searched;
    }
    std::cout << "width " << width << ", " << terms.size() << " weights, cap " << cap
              << ", " << searched << " states, " << rescued << " rescued, minimum "
              << minimum << '\n';
}

int main() {
    for (int width : {4, 6, 8}) verify(width);
}
