// EUREKA09, 11-12-2026. C++17. No leer datos ni programas de E01.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <set>
#include <stdexcept>
#include <vector>
#include <cassert>
using namespace std;
using H=array<int,5>;
using I=int64_t;
using V=array<I,4>;
ostream& operator<<(ostream& os,const H& a){for(int x:a)os<<x<<',';return os;}
ostream& operator<<(ostream& os,const V& a){for(int i=0;i<4;i++)os<<(i?",":"")<<a[i];return os;}
int mass(H h){return 4+accumulate(h.begin(),h.end(),0);}
int first(H h){return (mass(h)+1)/2+1;}
H move_high(H a,int t){int u=*min_element(a.begin(),a.end());for(auto &x:a)if(x>u)x+=t;return a;}
// Estado i = menor final posible del prefijo leído. Cada letra pasa
// determinísticamente al primer j>i que la admite. Acumular por intervalos.
V delta(H h){
 int w[10]={};for(int j=1;j<=9;j++)w[j]=(j%2?h[j/2]:1);
 int lo=first(h),m=lo+3;
 assert(m<512 && *max_element(h.begin(),h.end())<=180);
 I f[10][514];for(auto &row:f)fill(row,row+m+2,0);
 f[0][0]=1;
 V out={};
 for(int i=0;i<=9;i++){
   if(i){
     for(int k=0;k<4;k++)out[k]+=f[i][lo+k]; // diferencias antes de integrar
     for(int s=1;s<=m;s++)f[i][s]+=f[i][s-1];
   }
   int mx=0;
   for(int j=i+1;j<=9;j++)if(w[j]>mx){
      int l=mx+1,r=w[j]+1;
      for(int s=0;s<=m-l;s++)f[j][s+l]+=f[i][s];
      for(int s=0;s<=m-r;s++)f[j][s+r]-=f[i][s];
      mx=w[j];
   }
 }
 return out;
}
set<vector<int>> words;
void brute(H h,int i,vector<int>& v){
 if(i==9){words.insert(v);return;}
 brute(h,i+1,v);
 for(int x=1;x<=(i%2?1:h[i/2]);x++){v.push_back(x);brute(h,i+1,v);v.pop_back();}
}
void controls(){
 for(H h:{H{2,2,2,2,2},H{2,3,3,3,3},H{3,2,4,3,4},H{5,2,2,4,3},H{3,3,2,4,5}}){
  words.clear();vector<int> v;brute(h,0,v);V d={};
  for(const auto &a:words){int k=accumulate(a.begin(),a.end(),0)-first(h);if(k>=0&&k<4)d[k]++;if(k>=-1&&k<3)d[k+1]--;}
  assert(d==delta(h));cout<<"bruta,"<<h<<words.size()<<","<<d<<"\n";
 }
 H h{2,3,3,3,3};auto a=delta(h),b=delta(move_high(h,1)),c=delta(move_high(h,2));V sec;
 for(int i=0;i<4;i++)sec[i]=c[i]-2*b[i]+a[i];
 cout<<"fuera_de_dominio,"<<a<<","<<b<<","<<c<<","<<sec<<"\n";
 assert((sec==V{20,0,-1,-4}));
}
void fail(H h,int t,V actual,V expected){
 cerr<<"ALTO host,"<<h<<" t="<<t<<" real="<<actual<<" esperado="<<expected<<"\n";exit(1);
}
int main(){
 controls();
 ofstream f("rayos.csv"),g("pares.csv");
 f<<"u,a,b,c,d,e,G_menos_S,pos,empate,paridad,D0,D1,D2,D3,s0,s1,s2,s3,ultimo_t\n";
 g<<"u,a,b,c,d,e,k_menos_2S,pos1,pos2,eps,H,M,D0,D1,D2,D3,ultimo_t\n";
 for(int u=2;u<=6;u++){
  set<H> rays;int S=u+4;
  // Dominio 1..10 de incrementos sobre u, mínimo de los incrementos = 1.
  for(int a=1;a<=10;a++)for(int b=1;b<=a;b++)for(int c=1;c<=b;c++){
   H h={u,u+1,u+c,u+b,u+a};
   if(2*u+1+c+b-a>=S+6)do{rays.insert(h);}while(next_permutation(h.begin(),h.end()));
  }
  // Capas exactas, dispersión grande y empates. Anclas con D distinto,
  // solo si no hay ya un representante de esa dirección y traslación.
  set<H> keys;
  auto key=[&](H h){auto x=h;sort(x.begin(),x.end());return move_high(h,u+1-x[1]);};
  for(H h:rays)keys.insert(key(h));
  for(int w:{6,7,8,9})for(int D:{u+1,u+2,(S+w)/2})for(int m:{0,1,7,21})for(int s:{0,1,13}){
    int C=max(D,S+w-D)+m,B=C+s,A=B+C+D-S-w;
    H h={u,D,C,B,A};do{if(keys.insert(key(h)).second)rays.insert(h);}while(next_permutation(h.begin(),h.end()));
  }
  for(H h:rays){
    H z=h;sort(z.begin(),z.end());int G=z[1]+z[2]+z[3]-z[4];
    int pos=find(h.begin(),h.end(),u)-h.begin()+1;bool ext=pos==1||pos==5;
    assert(G>=S+6);
    V base=delta(h),slope={},end=delta(move_high(h,1));
    for(int j=0;j<4;j++)slope[j]=end[j]-base[j];
    for(int t=1;t<=50;t++){
     V got=t==1?end:delta(move_high(h,t)),target;
     for(int j=0;j<4;j++){
       int d=2*(first(h)+j)-mass(h);
       I pred=112*u+(ext?36:-20)-(16*u+(ext?8:0))*d;
       target[j]=base[j]+t*pred;
     }
     if(got!=target)fail(h,t,got,target);
    }
    f<<u<<','<<h<<G-S<<','<<pos<<','<<(adjacent_find(z.begin(),z.end())!=z.end())<<','<<mass(h)%2<<','<<base<<','<<slope<<",50\n";
  }
  cout<<"rayos,"<<u<<","<<rays.size()<<endl;
 }
 for(int u=2;u<=12;u++){
  int S=2*u+4;
  for(int w=4;w<=9;w++)for(int m:{0,1,2,8})for(int s:{0,1,2,11}){
   int C=S+w+m,B=C+s,A=B+C-S-w;
   H h={u,u,C,B,A};assert(A>=B&&B>=C);
   do{
    int i=find(h.begin(),h.end(),u)-h.begin()+1,j=find(h.begin()+i,h.end(),u)-h.begin()+1;
    int x=i,y=j;if(x+y>6){x=6-j;y=6-i;}
    I M=16*u*u,H0=112*u*u;
    switch(10*x+y){
     case 12:M+=4;H0+=8-24*u;break;
     case 13:case 14:M+=8*u;H0+=16*u-10;break;
     case 15:M+=16*u+4;H0+=72*u+8;break;
     case 23:M+=4-8*u;H0+=16-76*u;break;
     case 24:H0-=40*u;break;
     default:abort();
    }
    vector<int> v;for(int a:h)if(a>u)v.push_back(a);
    int eps=w>5?0:A==C?1:v[1]>max(v[0],v[2])?-1:0;
    V init={};
    for(int t=0;t<=50;t++){
      V got=delta(move_high(h,2*t)),target;
      for(int r=0;r<4;r++)target[r]=H0-M*(2*(first(h)+r)-mass(h))+(r==3&&t==0?eps:0);
      if(got!=target)fail(h,t,got,target);
      if(t==0)init=got;
    }
    g<<u<<','<<h<<w<<','<<i<<','<<j<<','<<eps<<','<<H0<<','<<M<<','<<init<<",50\n";
   }while(next_permutation(h.begin(),h.end()));
  }
 }
 cout<<"OK\n";
}
