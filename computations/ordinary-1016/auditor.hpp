#pragma once
#include <gmpxx.h>
#include <map>

namespace audit {
using Word = uint32_t;
constexpr Word prime = 2147483647;
Word add(Word a,Word b) {Word s=a+b;return s>=prime?s-prime:s;}
Word mul(Word a,Word b) {
    uint64_t v=uint64_t(a)*b;
    return add(Word(v&prime),Word(v>>31));
}
Word power(Word a,unsigned k) {
    Word b=1;
    for(;k;k>>=1,a=mul(a,a))if(k&1)b=mul(b,a);
    return b;
}
void assign(mpz_class& out,U v) {mpz_import(out.get_mpz_t(),1,-1,sizeof(v),0,0,&v);}

struct Stats {
    std::array<mpz_class,2> numerator{};
    std::array<Word,2> character{};
    std::array<std::array<int,5>,11> counts{};
    void merge(const Stats& other) {
        for(int i=0;i<2;++i){numerator[i]+=other.numerator[i];character[i]=add(character[i],other.character[i]);}
        for(int r=1;r<=10;++r)for(int k=0;k<5;++k)counts[r][k]+=other.counts[r][k];
    }
};

class Checker {
    int p[11][161]{};
    Word differences[170][170]{},inverse_q=1;
    mpz_class denominator=1;
    std::map<int,std::pair<U,U>> controls;
    int degree;

    // Count completions after fixing a smallest part z and then subtracting
    // the z-by-k rectangle. This gives an independent block-start unranking.
    Shape first_shape(int k)const{
        Shape shape{};int remaining=degree, minimum=0;
        for(int parts=10;parts>=2;--parts){
            int z=minimum;
            for(;parts*z<=remaining;++z){
                int choices=p[parts-1][remaining-parts*z];
                if(k<choices)break;
                k-=choices;
            }
            require(parts*z<=remaining,"independent partition index out of range");
            shape[parts-1]=z;remaining-=z;minimum=z;
        }
        require(!k,"independent partition remainder");shape[0]=remaining;
        return shape;
    }
    void advance(Shape& l)const{
        int total=l[0];
        for(int i=1;i<10;++i){
            total+=l[i];int next=l[i]+1;
            if((i+1)*next<=total){
                for(int j=1;j<=i;++j)l[j]=next;
                l[0]=total-i*next;return;
            }
        }
        throw std::runtime_error("independent partition traversal exhausted");
    }
public:
    Checker(int d,const fs::path& control_path):degree(d){
        p[0][0]=1;
        for(int k=1;k<=10;++k)for(int n=0;n<=160;++n)
            p[k][n]=p[k-1][n]+(n>=k?p[k][n-k]:0);
        for(int i=1;i<170;++i)for(int j=0;j<i;++j){
            differences[i][j]=add(power(37,i),prime-power(37,j));
            require(differences[i][j]!=0,"principal specialization collision");
        }
        Word qden=1;
        for(int i=1;i<10;++i)for(int j=0;j<i;++j){
            denominator*=i-j;qden=mul(qden,differences[i][j]);
        }
        inverse_q=power(qden,prime-2);
        std::ifstream in(control_path);int k;unsigned long long a,b;
        while(in>>k>>a>>b)controls.emplace(k,std::make_pair(a,b));
        require(in.eof()&&!controls.empty(),"missing Gaussian controls");
    }
    int count()const{return p[10][degree];}
    int control_count()const{return int(controls.size());}
    Stats block(int first,const std::vector<U>& source,const std::vector<U>& target)const{
        Stats stats;Shape shape=first_shape(first);
        mpz_class bottom,top,c,group[2];int pos=0;
        while(pos<int(source.size())){
            int n=std::min(int(source.size())-pos,1+(shape[0]-shape[1])/2);
            Shape beta=shape;
            for(int j=0;j<10;++j)beta[j]+=9-j;
            int len=10;while(len>2&&!shape[len-1])--len;
            static_assert(sizeof(unsigned long)>=8);
            bottom=1;Word bottom_q=inverse_q;unsigned long small=1;int factors=0;
            for(int i=2;i<10;++i)for(int j=i+1;j<10;++j){
                small*=beta[i]-beta[j];bottom_q=mul(bottom_q,differences[beta[i]][beta[j]]);
                if(++factors==8){bottom*=small;small=1;factors=0;}
            }
            bottom*=small;group[0]=group[1]=0;
            for(int m=0;m<n;++m){
                const int i=pos+m,k=first+i,a=beta[0]-m,b=beta[1]+m;
                U left=source[i],right=target[i];
                int category=left>right?4:left==right?(left?1:0):left?3:2;
                ++stats.counts[shape[1]+m?len:1][category];
                if(k<=controls.rbegin()->first){
                    auto found=controls.find(k);
                    require(found==controls.end()||found->second==std::make_pair(left,right),"Gaussian coefficient mismatch");
                }
                if(left>right)throw std::runtime_error("inequality violation at rank "+std::to_string(k)+
                    " source "+decimal(left)+" target "+decimal(right));
                if(!left&&!right)continue;
                uint64_t f=1,g=1;Word q=mul(bottom_q,differences[a][b]);
                for(int j=2;j<10;++j){
                    f*=a-beta[j];g*=b-beta[j];
                    q=mul(mul(q,differences[a][beta[j]]),differences[b][beta[j]]);
                }
                // Eight factors at most 169 fit in uint64_t, and seventeen
                // such factors fit in 128 bits. GMP handles the full product.
                assign(top,U(f)*g*(a-b));
                for(int side=0;side<2;++side){
                    U v=side?right:left;assign(c,v);
                    mpz_addmul(group[side].get_mpz_t(),top.get_mpz_t(),c.get_mpz_t());
                    stats.character[side]=add(stats.character[side],mul(Word(v%prime),q));
                }
            }
            for(int side=0;side<2;++side)
                mpz_addmul(stats.numerator[side].get_mpz_t(),bottom.get_mpz_t(),group[side].get_mpz_t());
            pos+=n;
            if(pos<int(source.size())){shape[0]-=n-1;shape[1]+=n-1;advance(shape);}
        }
        return stats;
    }
    // Count monomial weights in the inner symmetric power and use their
    // multiset generating function to evaluate the outer character.
    Word expected_q(int d,int j)const{
        Word w[17][145]{},r[17]{};w[0][0]=r[0]=1;
        for(int v=0;v<10;++v)for(int k=1;k<=d;++k)for(int s=v;s<=9*d;++s)w[k][s]+=w[k-1][s-v];
        for(int s=0;s<=9*d;++s){
            Word f[17]{1},x=power(37,s);
            for(int i=1;i<=j;++i)f[i]=mul(mul(f[i-1],x),mul(w[d][s]+i-1,power(i,prime-2)));
            for(int k=j;k;--k)for(int i=1;i<=k;++i)r[k]=add(r[k],mul(f[i],r[k-i]));
        }
        return r[j];
    }
    void finish(const Stats& stats,int b,std::ostream& out)const{
        int total=0,equal=0,strict=0,negative=0;
        for(int row=1;row<=10;++row){
            auto x=stats.counts[row];int e=x[0]+x[1],s=x[2]+x[3];
            out<<row<<" rows equal "<<e<<" strict "<<s<<" violations "<<x[4]<<'\n';
            total+=e+s+x[4];equal+=e;strict+=s;negative+=x[4];
        }
        require(total==count()&&!negative,"final coverage or comparison failed");
        for(int side=0;side<2;++side){
            int d=side?10:b,j=side?b:10;mpz_class choices,expected;
            mpz_bin_uiui(choices.get_mpz_t(),d+9,9);choices+=j-1;
            mpz_bin_ui(expected.get_mpz_t(),choices.get_mpz_t(),j);
            require(stats.numerator[side]==expected*denominator,"exact Weyl dimension mismatch");
            require(stats.character[side]==expected_q(d,j),"principal specialization mismatch");
            out<<"h"<<j<<"[h"<<d<<"] exact GL10 dimension "<<expected
               <<" principal specialization "<<stats.character[side]<<'\n';
        }
        out<<"Gaussian source and target checks "<<2*control_count()<<'\n';
        out<<"TOTAL "<<total<<" strict "<<strict<<" equal "<<equal<<" violations "<<negative<<'\n';
    }
};
}
