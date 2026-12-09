#define FOULKES_ROWS 10
#define FOULKES_MOD107
#include "plethysm.hpp"
#include "band-pieri.hpp"
#include "tail-ideal.hpp"
#include <chrono>
#include <numeric>

void generate(std::vector<Shape>& seeds, Shape& l,int j,int left,int previous) {
 if(j==rows){
   if(!left){
      Shape s=l; for(int i=0;i<rows;++i) s[i]+=rows-1-i;
      seeds.push_back(s);
   }
   return;
 }
 for(int x=std::min(left,previous);x>=0&&left<=(rows-j)*x;--x){l[j]=x;generate(seeds,l,j+1,left-x,x);}
}
int main(int argc,char**argv){
 int cap=argc>1?std::atoi(argv[1]):12;
 if(cap<1||cap>30)return 2;
 Shape shape{};std::vector<Shape> seeds; generate(seeds,shape,2,cap,cap);
 TailIdeal index(seeds,150);std::cerr<<"cap="<<cap<<" final shapes="<<index.size(150)<<std::endl;
 auto get=[&](int inner,int outer){
   auto start=std::chrono::steady_clock::now();std::vector<Table> t{{1}};
   for(int j=1;j<=outer;++j){t.push_back(band_layer(index,inner,j,t));
      if(j>=outer-2)std::cerr<<inner<<" "<<j<<" "<<t.back().size()<<" "<<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<"\n";
   } return std::move(t.back());
 };
 auto src=get(15,10),tgt=get(10,15);
 auto shapes=index.shapes(150);
 std::array<int,11> eq{},strict{},neg{};
 for(size_t i=0;i<src.size();++i){
   int len=0;for(int j=0;j<rows;++j) if(shapes[i][j]>rows-1-j) ++len;
   if(tgt[i]<src[i]) {++neg[len];for(int j=0;j<rows;++j)std::cerr<<shapes[i][j]-(rows-1-j)<<' ';std::cerr<<"failed!\n";}else if(src[i]==tgt[i]) ++eq[len];else ++strict[len];
 }
 for(int i=1;i<=rows;++i)std::cout<<i<<" rows: equal="<<eq[i]<<" residue_above="<<strict[i]<<" failures="<<neg[i]<<"\n";
 return std::accumulate(neg.begin(),neg.end(),0)?1:0;
}
