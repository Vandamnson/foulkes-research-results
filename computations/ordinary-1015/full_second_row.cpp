// Full second-row-15 slice of h_10[h_15] and h_15[h_10].
// Requires verification/plethysm.hpp at Galuisss/foulkes-verification
// commit 351cfd82b8fb782f1cc2dcd7b5f95d450eb471bc.
// clang++ -std=c++17 -O3 -pthread -I<header-directory> full_second_row.cpp -o full_second_row
#define FOULKES_SECOND_ROW 15
#include "slice_plethysm.hpp"

struct Results {
    int valid=0, no_predecessor=0, covered=0, deficit=0;
    int equality=0, strict=0, ordinary_fail=0, identity_fail=0;
    int source_grew=0, increment_fail=0, invalid_equal=0, tail16=0, tail16_deficit=0;
};

int main(int argc, char** argv) {
    if (argc>2) return 2;
    std::ofstream audit;
    if (argc==2) {
        audit.open(argv[1]);
        if (!audit) return 2;
    }
    std::array<Count,121> trace{};
    Slice index;
    auto old=calculate(index,14,10);
    auto previous_source=std::move(old[10]);
    auto lower_source=std::move(old[9]);
    old.clear();
    auto source=std::move(calculate(index,15,10).back());
    auto tgt=calculate(index,10,15);
    auto target=std::move(tgt[15]);
    auto previous_target=std::move(tgt[14]);
    tgt.clear();
    Results all;
    std::array<int,rows+1> counts{}, deficits{}, equalities{};
    for (size_t k=0;k<index.tails.size();++k) {
        const Shape beta=index.shape(k,150);
        if (beta[1]!=width+rows-2 || beta[0]<=beta[1]) continue;
        int length=0;
        for (int j=0;j<rows;++j) length+=beta[j]>rows-1-j;
        const Count gap=target[k]-source[k];
        all.ordinary_fail+=gap<0;
        if (beta[0]-10<=beta[1]) {
            ++all.no_predecessor;
            all.invalid_equal+=gap==0;
            continue;
        }
        ++all.valid;
        ++counts[length];
        if (audit.is_open()) {
            Count weighted;
            if (__builtin_mul_overflow(source[k],complement_dimension(beta),&weighted)) std::abort();
            add(trace[beta[0]-(rows-1)-15],weighted);
            if (length<=3) {
                audit<<"three_rows "<<beta[2]-(rows-3)<<' '<<decimal(previous_source[k])<<' '
                     <<decimal(previous_target[k])<<' '<<decimal(source[k])<<' '<<decimal(target[k])<<'\n';
            }
        }
        all.strict+=gap>0;
        all.equality+=gap==0;
        equalities[length]+=gap==0;
        Shape lower{};
        lower[0]=beta[0]-9;
        for (int j=1;j+1<rows;++j) lower[j]=beta[j+1]+1;
        const Count gain=source[k]-previous_source[k];
        const Count old_gap=previous_target[k]-previous_source[k];
        all.identity_fail+=gain!=lower_source[index.rank(lower,126)];
        all.source_grew+=gain>0;
        all.increment_fail+=target[k]-previous_target[k]<gain;
        const bool small=index.tails[k].mass-15<=16;
        all.tail16+=small;
        if (old_gap>=gain) {
            ++all.covered;
            continue;
        }
        ++all.deficit;
        ++deficits[length];
        all.tail16_deficit+=small;
        std::cout << "deficit shape";
        for (int j=0;j<length;++j) std::cout << ' ' << beta[j]-(rows-1-j);
        std::cout << " | old F " << decimal(previous_source[k]) << " old T "
                  << decimal(previous_target[k]) << " new F " << decimal(source[k])
                  << " new T " << decimal(target[k]) << '\n';
    }
    std::cout<<"rows valid deficits equalities\n";
    for (int r=2;r<=rows;++r) std::cout<<r<<' '<<counts[r]<<' '<<deficits[r]<<' '<<equalities[r]<<'\n';
    std::cout<<"valid "<<all.valid<<" covered by old surplus "<<all.covered<<" deficits "<<all.deficit
             <<" source grew "<<all.source_grew<<" strict "<<all.strict<<" equal "<<all.equality
             <<"\nwithout predecessor "<<all.no_predecessor<<" equal "<<all.invalid_equal
             <<"\nordinary violations (all shapes) "<<all.ordinary_fail<<" source identity failures "
             <<all.identity_fail<<" target gain below source gain "<<all.increment_fail
             <<"\ntail at most 16, valid "<<all.tail16<<" deficits "<<all.tail16_deficit<<'\n';
    if (audit.is_open()) {
        for (int k=10; k<=120; ++k) audit<<"trace "<<k<<' '<<decimal(trace[k])<<'\n';
        audit.close();
        if (!audit) return 2;
    }
    return all.valid!=490218 || all.no_predecessor!=96 || all.ordinary_fail || all.identity_fail ||
           all.tail16!=794 || all.tail16_deficit!=1;
}
