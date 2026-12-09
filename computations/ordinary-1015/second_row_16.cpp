// Exact ordinary Foulkes coefficients at (10,15) on second row 16.
// Uses the same pinned plethysm.hpp as full_second_row.cpp.
#define FOULKES_SECOND_ROW 16
#include "slice_plethysm.hpp"

// Fill the lower tail by the Pieri interlacing inequalities.
Count pieri_sum(const Shape& parts, int start, int i, int extra, Shape& lower,
                const Table& coefficients, const Slice& index) {
    if (start+i==rows) {
        return extra==0 ? coefficients[index.rank(lower,(10-start)*14)] : 0;
    }
    const int top=parts[start+i];
    const int bottom=start+i+1<rows ? parts[start+i+1] : 0;
    Count sum=0;
    for (int k=0; k<=std::min(extra,top-bottom); ++k) {
        lower[i+1]=bottom+k+rows-2-i;
        add(sum,pieri_sum(parts,start,i+1,extra-k,lower,coefficients,index));
    }
    return sum;
}

int main(int argc, char** argv) {
    if (argc!=2) return 2;
    std::ofstream audit(argv[1]);
    if (!audit) return 2;
    Slice index;
    auto old=calculate(index,14,10);
    auto source=std::move(calculate(index,15,10).back());
    auto targets=calculate(index,10,15);
    auto previous_target=std::move(targets[14]);
    auto target=std::move(targets[15]);
    targets.clear();

    std::array<Count,135> trace{};
    std::array<int,11> valid{}, deficits{}, equalities{}, invalid{}, invalid_equal{};
    int ordinary_fail=0, identity_fail=0, gain_fail=0, source_grew=0, old_negative=0;
    int multiple_groups=0;
    for (size_t k=0; k<index.tails.size(); ++k) {
        const Shape beta=index.shape(k,150);
        if (beta[1]!=width+rows-2 || beta[0]<=beta[1]) continue;
        Shape parts{};
        int length=0;
        for (int i=0; i<rows; ++i) {
            parts[i]=beta[i]-(rows-1-i);
            length+=parts[i]>0;
        }
        Count weighted;
        if (__builtin_mul_overflow(source[k],complement_dimension(beta),&weighted)) std::abort();
        add(trace[parts[0]],weighted);
        const Count gap=target[k]-source[k];
        ordinary_fail+=gap<0;
        if (parts[0]<26) {
            ++invalid[length];
            invalid_equal[length]+=gap==0;
            continue;
        }
        ++valid[length];
        equalities[length]+=gap==0;
        if (length<=3)
            audit<<"three_rows "<<parts[2]<<' '<<decimal(old[10][k])<<' '
                 <<decimal(previous_target[k])<<' '<<decimal(source[k])<<' '<<decimal(target[k])<<'\n';
        const Count gain=source[k]-old[10][k];
        const Count old_surplus=previous_target[k]-old[10][k];
        source_grew+=gain>0;
        old_negative+=old_surplus<0;
        gain_fail+=target[k]-previous_target[k]<gain;
        if (old_surplus<gain) {
            ++deficits[length];
            std::cout<<"deficit";
            for (int i=0; i<length; ++i) std::cout<<' '<<parts[i];
            std::cout<<" | previous "<<decimal(old[10][k])<<' '<<decimal(previous_target[k])
                     <<" | current "<<decimal(source[k])<<' '<<decimal(target[k])<<'\n';
        }
        Count predicted=0;
        int nonzero_groups=0;
        for (int j=1; j<rows; ++j) {
            if (j>1 && parts[j-1]!=16) break;
            const int extra=parts[j]-(16-j);
            if (extra<0) continue;
            Shape lower{};
            for (int i=0; i<rows; ++i) lower[i]=rows-1-i;
            lower[0]+=parts[0]-10+j;
            const Count term=pieri_sum(parts,j,0,extra,lower,old[10-j],index);
            add(predicted,term);
            nonzero_groups+=term>0;
        }
        multiple_groups+=nonzero_groups>1;
        identity_fail+=predicted!=gain;
    }
    int total_valid=0, total_invalid=0, total_deficit=0, total_equal=0, excluded_equal=0;
    std::cout<<"length valid deficit equality invalid equality_among_invalid\n";
    for (int r=2; r<=rows; ++r) {
        std::cout<<r<<' '<<valid[r]<<' '<<deficits[r]<<' '<<equalities[r]<<' '
                 <<invalid[r]<<' '<<invalid_equal[r]<<'\n';
        total_valid+=valid[r]; total_invalid+=invalid[r]; total_deficit+=deficits[r];
        total_equal+=equalities[r]+invalid_equal[r]; excluded_equal+=invalid_equal[r];
    }
    std::cout<<"total "<<total_valid+total_invalid<<" valid "<<total_valid<<" invalid "<<total_invalid
             <<" old surplus sufficient "<<total_valid-total_deficit<<" deficits "<<total_deficit
             <<" equalities "<<total_equal<<" invalid equalities "<<excluded_equal
             <<" ordinary violations "<<ordinary_fail<<"\nsource grew "<<source_grew
             <<" gain below source on target "<<gain_fail<<" negative old surplus "<<old_negative
             <<" source formula failures "<<identity_fail<<" multiple nonzero Pieri groups "<<multiple_groups<<'\n';
    for (int L=16; L<=134; ++L) audit<<"source_trace "<<L<<' '<<decimal(trace[L])<<'\n';
    audit.close();
    return !audit || total_valid+total_invalid!=735375 || ordinary_fail || identity_fail;
}
