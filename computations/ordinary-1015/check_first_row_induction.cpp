// Exact first-row increment check for ordinary Foulkes at (10,15).
// Use plethysm.hpp and a9/tail-ideal.hpp from verification/ at
// https://github.com/Galuisss/foulkes-verification/tree/351cfd82b8fb782f1cc2dcd7b5f95d450eb471bc
// Put both headers on the include path; compile with c++ -O3 -std=c++17.
#define FOULKES_ROWS 10
#include "plethysm.hpp"
#include "tail-ideal.hpp"

// Maximal tails whose cells below the second row sum to exactly 16.
// TailIdeal also includes every componentwise smaller tail.
void maximal_tails(std::vector<Shape>& tails, Shape& parts, int row, int left, int largest) {
    if (row == rows) {
        if (left == 0) {
            Shape shifted = parts;
            for (int i = 0; i < rows; ++i) shifted[i] += rows - 1 - i;
            tails.push_back(shifted);
        }
        return;
    }
    for (int part = std::min(left, largest); part * (rows - row) >= left; --part) {
        parts[row] = part;
        maximal_tails(tails, parts, row + 1, left - part, part);
    }
}

int main() {
    constexpr int tail_limit = 16;
    Shape parts{};
    std::vector<Shape> tails;
    maximal_tails(tails, parts, 2, tail_limit, tail_limit);
    TailIdeal index(tails, 150);
    // The upstream default is checked signed arithmetic, without a modulus.
    const auto target = plethysm(index, 10, 15);
    const auto old_sources = plethysm(index, 14, 10);
    const auto source = plethysm(index, 15, 10).back();
    const auto lower_target = plethysm(index, 9, 14).back();
    const auto shapes = index.shapes(150);
    int tested = 0, higher_target_gain = 0, source_grew = 0, high_rows = 0;
    int identity_failures = 0, increment_failures = 0, lower_target_failures = 0;
    int shapes_needing_new_target_copies = 0;

    for (size_t i = 0; i < shapes.size(); ++i) {
        const Shape& shifted = shapes[i];
        if (shifted[1] - (rows - 2) != 15) continue;
        Shape predecessor = shifted;
        predecessor[0] -= 10;
        if (predecessor[0] <= predecessor[1]) continue;
        const int old = index.rank(predecessor, 140);

        // Remove row two of length 15, then subtract 9 from row one.
        // Removing a row changes the Weyl shifts below it by one.
        Shape lower{};
        lower[0] = shifted[0] - 9;
        for (int j = 1; j + 1 < rows; ++j) lower[j] = shifted[j + 1] + 1;
        const int reduced = index.rank(lower, 126);

        Count source_gain = source[i] - old_sources[10][old];
        Count target_gain = target[15][i] - target[14][old];
        ++tested;
        high_rows += shifted[6] > rows - 1 - 6;
        source_grew += source_gain > 0;
        higher_target_gain += target_gain > source_gain;
        identity_failures += source_gain != old_sources[9][reduced];
        increment_failures += target_gain < source_gain;
        lower_target_failures += target_gain < lower_target[reduced];
        const Count old_surplus = target[14][old] - old_sources[10][old];
        if (old_surplus < source_gain) {
            ++shapes_needing_new_target_copies;
            std::cout << "New target copies needed for";
            for (int row = 0; row < rows && shifted[row] > rows - 1 - row; ++row) {
                std::cout << ' ' << shifted[row] - (rows - 1 - row);
            }
            std::cout << '\n';
        }
    }
    std::cout << "compared " << tested << ", seven or more rows " << high_rows
              << ", positive source increments " << source_grew
              << ", target increment strictly larger " << higher_target_gain
              << ", old surplus insufficient " << shapes_needing_new_target_copies
              << "\nsource identity failures " << identity_failures
              << ", target increment below source increment " << increment_failures
              << ", target increment below smaller target " << lower_target_failures << '\n';
    return identity_failures || increment_failures || lower_target_failures;
}
