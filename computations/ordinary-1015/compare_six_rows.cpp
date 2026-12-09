// Uses the published plethysm.hpp and a8/band-pieri.hpp from
// Galuisss/foulkes-verification, revision 351cfd82b8fb782f1cc2dcd7b5f95d450eb471bc.
// Put both headers on the include path. Requires GMP and C++17.
#define FOULKES_ROWS 6
#define FOULKES_MOD107
#include "plethysm.hpp"
#include "band-pieri.hpp"
#include <atomic>
#include <thread>
#include <gmpxx.h>

Table final_layer(const Partitions& index, int inner, int outer) {
    std::vector<Table> layers{{1}};
    for (int j = 1; j <= outer; ++j) {
        const int degree = inner*j;
        const auto shapes = index.shapes(degree);
        const auto& previous = layers.back();
        Table prefix(previous.size()+1);
        for (size_t i = 0; i < previous.size(); ++i) {
            prefix[i+1] = prefix[i];
            add(prefix[i+1], previous[i]);
        }
        const int inverse = newton_inverse(j);
        Table next(shapes.size());
        std::atomic<size_t> block{0};
        auto compute = [&] {
            for (size_t lo = block.fetch_add(128); lo < shapes.size(); lo = block.fetch_add(128)) {
                for (size_t k = lo; k < std::min(shapes.size(),lo+128); ++k) {
                    const auto& beta = shapes[k];
                    if (index.rank(beta,degree) != int(k)) std::abort();
                    if (j < rows && beta[j] > rows-1-j) continue;
                    next[k] = band_coefficient(index,layers,prefix,beta,inner,j,inverse);
                }
            }
        };
        std::thread one(compute), two(compute);
        compute();
        one.join();
        two.join();
        layers.push_back(std::move(next));
        std::cerr << "inner=" << inner << " outer=" << j << " shapes=" << shapes.size() << '\n';
    }
    return std::move(layers.back());
}

mpz_class integer(Count n) {
    if (n < 0) std::abort();
    mpz_class result;
    mpz_import(result.get_mpz_t(),1,1,sizeof(n),0,0,&n);
    return result;
}

mpz_class binomial(unsigned long n, unsigned long k) {
    mpz_class value;
    mpz_bin_uiui(value.get_mpz_t(),n,k);
    return value;
}

int main() {
    Partitions index(150);
    auto source = final_layer(index,15,10);
    auto target = final_layer(index,10,15);
    auto shapes = index.shapes(150);
    mpz_class source_dim=0, target_dim=0;
    Count denominator=1;
    for (int i=0; i<rows; ++i)
        for (int j=i+1; j<rows; ++j) denominator *= j-i;
    size_t equal[7]{}, positive[7]{}, negative[7]{};
    for (size_t k=0; k<shapes.size(); ++k) {
        const auto& beta = shapes[k];
        Count numerator=1;
        int length=0;
        for (int i=0; i<rows; ++i) {
            length += beta[i] > rows-1-i;
            for (int j=i+1; j<rows; ++j) numerator *= beta[i]-beta[j];
        }
        mpz_class dimension = integer(numerator/denominator);
        source_dim += dimension * integer(source[k]);
        target_dim += dimension * integer(target[k]);
        if (source[k] < target[k]) ++positive[length];
        else if (source[k] == target[k]) ++equal[length];
        else ++negative[length];
    }
    // Every nonnegative reduced residue is <= the actual multiplicity.
    // A dimension equality separately for each representation proves exactness.
    if (source_dim != binomial(binomial(20,5).get_ui()+9,10)
        || target_dim != binomial(binomial(15,5).get_ui()+14,15)) {
        std::cerr << "Dimension-sum check failed; residues do not certify exact values.\n";
        return 2;
    }
    std::cout << "rows tested strict equal violations\n";
    for (int r=1; r<=6; ++r)
        std::cout << r << ' ' << positive[r]+equal[r]+negative[r] << ' ' << positive[r]
                  << ' ' << equal[r] << ' ' << negative[r] << '\n';
    std::cout << "exact dimensions " << source_dim << ' ' << target_dim << '\n';
    return std::any_of(negative,negative+7,[](size_t count){return count>0;});
}
