// A dual GL(6) calculation of the target at the last streamed rank.
#define FOULKES_ROWS 6
#include "plethysm.hpp"
#include <map>

class RectangleIndex {
    std::array<std::vector<Shape>,97> layers;
    std::map<Shape,int> positions;
    void enumerate(Shape& l,int row,int cap,int total){
        if(row==6){
            auto& bucket=layers[total];
            positions.emplace(l,int(bucket.size()));bucket.push_back(l);return;
        }
        for(int part=0;part<=cap;++part){
            l[row]=part+5-row;enumerate(l,row+1,part,total+part);
        }
    }
public:
    RectangleIndex(){Shape l{};enumerate(l,0,16,0);}
    int size(int weight)const{return int(layers[weight].size());}
    const std::vector<Shape>& shapes(int weight)const{return layers[weight];}
    int rank(const Shape& shifted,int)const{return positions.at(shifted);}
};

int main(){
    RectangleIndex p;
    auto tables=plethysm(p,6,16);
    if(tables.back().size()!=1||tables.back()[0]!=718663)return 1;
    std::cout<<"GL(6) rectangle (16^6), coefficient in h16[h6] "
             <<static_cast<unsigned long long>(tables.back()[0])<<'\n';
}
