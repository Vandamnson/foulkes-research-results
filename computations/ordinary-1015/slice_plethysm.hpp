#pragma once
#define FOULKES_ROWS 10
#include "plethysm.hpp"
#include <atomic>
#include <chrono>
#include <fstream>
#include <string>
#include <thread>

constexpr int width = FOULKES_SECOND_ROW;
constexpr int sites = width + rows - 1;
struct Tail {
    std::array<uint8_t, rows-1> shifted{};
    uint8_t mass = 0;
};

// Index the nine shifted tail entries as a subset in colexicographic order.
// A signed-strip predecessor has componentwise smaller sorted entries, so
// keeping only tails whose largest part is at most the specified width is closed.
class Slice {
    int choose[sites+1][rows]{};
    void enumerate(Tail& tail, int position, int ceiling, int mass) {
        if (position == rows) {
            tail.mass = mass;
            tails.push_back(tail);
            return;
        }
        for (int x = rows-1-position; x < ceiling; ++x) {
            tail.shifted[position-1] = x;
            enumerate(tail,position+1,x,mass+x-(rows-1-position));
        }
    }
  public:
    std::vector<Tail> tails;
    Slice() {
        for (int n=0; n<=sites; ++n) {
            choose[n][0]=1;
            for (int k=1; k<rows && k<=n; ++k)
                choose[n][k]=choose[n-1][k-1]+choose[n-1][k];
        }
        tails.reserve(choose[sites][rows-1]);
        Tail tail;
        enumerate(tail,1,sites,0);
        if (tails.size()!=size_t(choose[sites][rows-1])) std::abort();
    }
    int rank(const Shape& beta, int /*weight*/) const {
        int k=0;
        for (int j=1; j<rows; ++j)
            k+=choose[beta[j]][rows-j];
        return k;
    }
    Shape shape(size_t k, int weight) const {
        Shape beta{};
        beta[0]=weight-tails[k].mass+rows-1;
        for (int j=1;j<rows;++j) beta[j]=tails[k].shifted[j-1];
        return beta;
    }
};

using Layers = std::vector<Table>;
constexpr unsigned workers = 5;
Layers calculate(const Slice& index, int inner, int outer) {
    Layers layers{{1}};
    for (int j=1; j<=outer; ++j) {
        auto begin=std::chrono::steady_clock::now();
        const int weight=j*inner;
        Table next(index.tails.size());
        std::atomic<size_t> block{0};
        auto run=[&] {
            for (size_t lo=block.fetch_add(256); lo<next.size(); lo=block.fetch_add(256)) {
                for (size_t k=lo; k<std::min(next.size(),lo+256); ++k) {
                    const Shape beta=index.shape(k,weight);
                    if (beta[0]<=beta[1] || (j<rows && beta[j]>rows-1-j)) continue;
                    if (j==outer && inner!=14 && beta[1]!=width+rows-2) continue;
                    if (index.rank(beta,weight)!=int(k)) std::abort();
                    Count sum=0;
                    for (int stride=1; stride<=j; ++stride) {
                        const int old=j-stride;
                        add(sum,Strip(index,layers[old],beta,stride,old*inner)
                            .value(inner,std::min(rows,old)));
                    }
                    if (sum<0 || sum%j) std::abort();
                    next[k]=sum/j;
                }
            }
        };
        std::vector<std::thread> pool;
        for (unsigned t=1; t<workers; ++t) pool.emplace_back(run);
        run();
        for (auto& t:pool) t.join();
        layers.push_back(std::move(next));
        const auto elapsed=std::chrono::duration<double>(std::chrono::steady_clock::now()-begin);
        std::cerr << "inner " << inner << " outer " << j << " seconds " << elapsed.count() << '\n';
    }
    return layers;
}

std::string decimal(Count n) {
    if (n<0) return "-"+decimal(-n);
    std::string s;
    do { s.push_back('0'+int(n%10)); n/=10; } while (n);
    std::reverse(s.begin(),s.end());
    return s;
}

// Dimension of S_pi(C^8), where pi is the rectangular complement of the
// last eight rows. Determinant twisting and duality preserve dimension,
// so Weyl's formula applied to those eight rows gives the same integer.
Count complement_dimension(const Shape& beta) {
    Count numerator=1, denominator=1;
    for (int i=2; i<rows; ++i)
        for (int j=i+1; j<rows; ++j) {
            if (__builtin_mul_overflow(numerator,Count(beta[i]-beta[j]),&numerator)) std::abort();
            denominator*=j-i;
        }
    if (numerator%denominator) std::abort();
    return numerator/denominator;
}

