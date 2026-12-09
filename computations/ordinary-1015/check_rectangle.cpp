#define FOULKES_ROWS 10
#include "plethysm.hpp"
#include <fstream>
struct Capped {
 Shape cap{};
 int ways[11][32][91]{};
 Capped(const Shape& bounds):cap(bounds) {
  for(int m=0;m<32;++m)ways[rows][m][0]=1;
  for(int j=rows-1;j>=0;--j)
   for(int m=0;m<32;++m)
    for(int w=0;w<=90;++w)
     ways[j][m][w]=(m?ways[j][m-1][w]:0)+(m<=w&&m<=cap[j]?ways[j+1][m][w-m]:0);
 }
 int rank(const Shape& l,int w)const {
  int k=0;
  for(int j=0;j<rows;++j){
   int v=l[j]-(rows-1-j);
   if(v)k+=ways[j][v-1][w];
   w-=v;
  }
  return k;
 }
 int size(int w)const{return ways[0][31][w];}
 void fill(std::vector<Shape>& out, Shape& l,int j,int mx,int w)const{
  if(j==rows){out.push_back(l);return;}
  for(int v=0;v<=std::min({cap[j],mx,w});++v)if(ways[j+1][v][w-v]){
   l[j]=v+rows-1-j;fill(out,l,j+1,v,w-v);
  }
 }
 std::vector<Shape> shapes(int w)const{
  std::vector<Shape> out;out.reserve(size(w));Shape l{};fill(out,l,0,31,w);return out;
 }
};
int main() {
 std::vector<Shape> queries;Shape q{},cap{};
 while(std::cin>>q[0]){
  for(int j=1;j<10;++j)std::cin>>q[j];
  for(int j=0;j<10;++j)cap[j]=std::max(cap[j],q[j]);
  queries.push_back(q);
 }
 Capped p(cap);
 const auto table=plethysm(p,6,15).back();
 for(auto l:queries){
  for(int j=0;j<10;++j){std::cout<<l[j]+6<<' ';l[j]+=rows-1-j;}
  Count k=table[p.rank(l,90)];if(k>(1ULL<<62))std::abort();std::cout<<static_cast<long long>(k)<<'\n';
 }
}
