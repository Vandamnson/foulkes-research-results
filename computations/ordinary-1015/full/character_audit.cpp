// Verify a complete table by a principal specialization of its GL(10) character.
// This checker enumerates partitions directly and uses no plethysm recurrence.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstring>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>

using Word = uint32_t;
using Wide = unsigned __int128;
constexpr Word prime = (Word(1) << 31) - 1;
constexpr int rank = 10, max_exponent = 160;

Word add(Word a, Word b) {
    Word sum = a + b;
    return sum >= prime ? sum - prime : sum;
}
Word multiply(Word a, Word b) {
    uint64_t product = uint64_t(a) * b;
    return add(Word(product & prime), Word(product >> 31));
}
Word power(Word a, unsigned exponent) {
    Word result = 1;
    for (; exponent; exponent >>= 1, a = multiply(a, a))
        if (exponent & 1) result = multiply(result, a);
    return result;
}

// Record the multiplicity of each q^s in Sym^inner(1,q,...,q^9).
// Each contributes the Euler factor (1-t q^s)^(-multiplicity).
Word symmetric_character(int inner, int outer, Word q) {
    constexpr int limit = 15;
    Word weights[limit + 1][9 * limit + 1]{}, result[limit + 1]{};
    weights[0][0] = result[0] = 1;
    for (int variable = 0; variable < rank; ++variable)
        for (int deg = 1; deg <= inner; ++deg)
            for (int s = variable; s <= 9 * inner; ++s)
                weights[deg][s] += weights[deg - 1][s - variable];
    for (int s = 0; s <= 9 * inner; ++s) {
        Word factor[limit + 1]{}, val = power(q, s);
        factor[0] = 1;
        for (int k = 1; k <= outer; ++k)
            factor[k] = multiply(multiply(factor[k-1], val),
                                 multiply(weights[inner][s] + k - 1, power(k, prime - 2)));
        for (int k = outer; k >= 1; --k)
            for (int i = 1; i <= k; ++i)
                result[k] = add(result[k], multiply(factor[i], result[k-i]));
    }
    return result[outer];
}

struct TableAudit {
    std::array<int, rank> shifted{};
    Word differences[max_exponent][max_exponent]{};
    std::ifstream input;
    int width, outer;
    Wide previous = 0, mask;
    uint64_t count = 0;
    Word total = 0;

    TableAudit(const std::filesystem::path& path, int bytes, int n, Word q)
        :input(path, std::ios::binary), width(bytes), outer(n),
         mask(bytes == 16 ? ~Wide(0) : (Wide(1) << (8 * bytes)) - 1) {
        input.exceptions(std::ios::badbit | std::ios::failbit);
        input.read(reinterpret_cast<char*>(&previous), width);
        if(previous) throw std::runtime_error("prefix must start at zero");
        for (int i = 0; i < max_exponent; ++i)
            for (int j = 0; j < i; ++j) {
                differences[i][j] = add(power(q,i), prime - power(q,j));
                if (!differences[i][j]) throw std::runtime_error("choose q of larger order");
            }
    }

    void visit(int row, int remaining, int minimum, Word product) {
        int lo = row ? minimum : remaining;
        int hi = row >= outer ? 0 : remaining / (row + 1);
        for (int part = lo; part <= hi; ++part) {
            int beta = part + rank - 1 - row;
            shifted[row] = beta;
            Word next = product;
            for (int lower = row + 1; lower < rank; ++lower)
                next = multiply(next, differences[beta][shifted[lower]]);
            if (row) visit(row - 1, remaining - part, part, next);
            else {
                Wide prefix = 0;
                input.read(reinterpret_cast<char*>(&prefix), width);
                Word coefficient = Word(((prefix - previous) & mask) % prime);
                previous = prefix;
                total = add(total, multiply(coefficient, next));
                ++count;
            }
        }
    }

    Word check(int degree) {
        Word denominator = 1;
        for (int i = 1; i < rank; ++i)
            for (int j = 0; j < i; ++j)
                denominator = multiply(denominator, differences[i][j]);
        visit(rank - 1, degree, 0, power(denominator, prime - 2));
        return total;
    }
};

int main(int argc, char** argv) {
    try {
        if (argc != 5) throw std::runtime_error("usage: character_audit table.bin inner outer bytes");
        int d = std::stoi(argv[2]), j = std::stoi(argv[3]), width = std::stoi(argv[4]);
        if (d < 1 || d > 15 || j < 1 || j > 15 || d*j > max_exponent-rank ||
            (width != 1 && width != 2 && width != 4 && width != 8 && width != 16))
            throw std::runtime_error("invalid table parameters");
        constexpr Word q = 37;
        TableAudit audit(argv[1], width, j, q);
        Word observed = audit.check(d*j), expected = symmetric_character(d,j,q);
        if (std::filesystem::file_size(argv[1]) != (audit.count + 1) * width || expected != observed)
            throw std::runtime_error("character or table length disagrees");
        std::cout << "h" << j << "[h" << d << "] " << audit.count
                  << " coefficients, q=" << q << " mod " << prime
                  << ", character agrees at " << observed << '\n';
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}
