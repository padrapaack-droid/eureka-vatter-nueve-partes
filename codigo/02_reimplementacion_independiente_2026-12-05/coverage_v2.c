// EUREKA01 coverage test. Independent deterministic reducer, 2026-12-05.
// This includes only the dense rank evaluator from independent.c; the reducer is new.
#define main independent_program_main
#include "independent.c"
#undef main
#include <assert.h>
static int raw5[5],map5[5],perm_index[5],stages[8][5],step_type[8],step_units[8],nstages;
static uint64_t checked=0,all_orbits=0,analytics=0,dominants=0,thirteen=0,dominated=0,mapped=0,affine=0,recut=0,two=0,three=0,tied=0,unique=0;
static uint64_t max_model=0;
static int four_shift=0,three_shift=0,two_shift=0,used_cap=0;
static int cap(int a,int b){return a<b?a:b;}
static int imax(int a,int b){return a>b?a:b;}
static int ceilhalf(int a){return (a+1)/2;}
static int valid_repr(const int v[5]){
 int u=v[0];if(v[1]>u){
  int S=u+4,G=v[1]+v[2]+v[3]-v[4],k=S+G,K=2*S+2*u+9;
  int T=imax(u+1,k+1);
  return k>=0&&k<=K&&v[1]<=T&&v[2]<=T&&v[3]<=T;
 }
 int S=2*u+4,C=v[2],B=v[3],A=v[4],D=A-B;
 if(C<=u+2){int top=imax(C+1,ceilhalf(S+C+7-D));return D>=0&&D<=S+C&&B<=top;}
 int k=S+B+C-A;
 return k>=0&&k<=2*S+7&&B<=k+1&&C<=k+1;
}
static void bad(const char *msg,const int p[5]){
 fprintf(stderr,"COVERAGE_FAIL %s sorted=[",msg);
 for(int j=0;j<5;j++)fprintf(stderr,"%d%s",raw5[j],j<4?",":"");
 fprintf(stderr,"] reduced=[");for(int j=0;j<5;j++)fprintf(stderr,"%d%s",p[j],j<4?",":"");
 fprintf(stderr,"] 4step=%d 3step=%d 2step=%d cap=%d\n",four_shift,three_shift,two_shift,used_cap);exit(99);
}
static void snapshot(int type,int units,const int p[5]){
  if(nstages>=7){fprintf(stderr,"Too many steps\n");exit(96);}
  step_type[nstages]=type;step_units[nstages]=units;
  memcpy(stages[nstages],p,5*sizeof(int));nstages++;
}
static int classify(const int o[5],int v[5]){
 memcpy(v,o,sizeof(int)*5);four_shift=three_shift=two_shift=used_cap=0;nstages=0;snapshot(0,0,v);
 int u=o[0];if(u>=13)return 0; // proved analytically by separate theorem, not mapped
 int S=(o[1]==u)?2*u+4:u+4;
 int k=(o[1]==u)?S+v[2]+v[3]-v[4]:S+v[1]+v[2]+v[3]-v[4];
 if(k<0)return 1; // negative peak deficit, covered by external midpoint/peak identity
 if(o[1]>u){
   int G=k-S,limit=2*S+6;
   if(k>=limit){
     int maxsteps=v[1]-u-1,margin=(G-S-6)/2;
     four_shift=imax(0,cap(maxsteps,margin));
     for(int j=1;j<=4;j++)v[j]-=four_shift;
     G-=2*four_shift;k-=2*four_shift; if(four_shift)snapshot(1,four_shift,v);
     if(v[1]==u+1 && G>S+2*v[1]+7){
       if(v[2]<=v[1]+2)bad("three shift violates C>D",v);
       int r1=ceilhalf(v[2]-v[1]-2),r2=ceilhalf(G-(S+2*v[1]+7));
       three_shift=cap(r1,r2);if(three_shift<1)bad("three shift nonpositive",v);
       for(int j=2;j<=4;j++)v[j]-=2*three_shift;
       G-=2*three_shift;k-=2*three_shift;snapshot(2,three_shift,v);
     }
   }
   if(k<0||k>2*S+2*u+9)bad("unique deficit not bounded",v);
   int T=imax(u+1,k+1);
   for(int j=1;j<=3;j++){int n=cap(v[j],T);if(n!=v[j])used_cap=1;v[j]=n;}
   v[4]=v[1]+v[2]+v[3]-G;if(used_cap)snapshot(4,0,v);
   if(v[4]<v[3]||v[1]<=u)bad("unique order violation",v);
   if(!valid_repr(v))bad("unique not enumerated",v);
   return 2;
 }
 // A tied minimum leaves three large variables: V[2],V[3],V[4].
 int C=v[2],B=v[3],A=v[4],G=B+C-A;
 if(C>=u+3 && G>=S+8){
   int r1=ceilhalf(C-u-2),r2=ceilhalf(G-(S+7));
   three_shift=cap(r1,r2);if(three_shift<1)bad("tied 3shift bad",v);
   for(int j=2;j<=4;j++)v[j]-=2*three_shift;
   C=v[2];B=v[3];A=v[4];G=B+C-A;snapshot(2,three_shift,v);
 }
 if(C<=u+2){
   int D=A-B,capB=imax(C+1,ceilhalf(S+C+7-D));
   if(D>S+C)bad("tied dominated after valid initial",v);
   if(B>capB){two_shift=B-capB;v[3]-=two_shift;v[4]-=two_shift;snapshot(3,two_shift,v);}
 }else{
   int kk=S+G;
   if(kk<0||kk>2*S+7)bad("tied k unbounded",v);
   int T=imax(u,kk+1);
   for(int j=2;j<=3;j++){int n=cap(v[j],T);if(n!=v[j])used_cap=1;v[j]=n;}
   v[4]=v[2]+v[3]-G;if(used_cap)snapshot(4,0,v);
   if(v[4]<v[3])bad("tied order violation",v);
 }
 if(!valid_repr(v))bad("tied not enumerated",v);
 return 3;
}
// Check the transformation on every lexicographically chosen representative of reversal.
static int make_stage(int step,int result[N]){
 for(int l=0;l<5;l++)result[l*2]=stages[step][perm_index[l]];
 for(int l=1;l<9;l+=2)result[l]=1;
 return 0;
}
static void peak_values(const int w0[N],int k,int64_t p[256]){
 int total=0;for(int z=0;z<N;z++)total+=w0[z];
 const int M=imax(w0[0],imax(w0[2],imax(w0[4],imax(w0[6],w0[8]))));
 const int W=total-M;
 if(k!=W-M){fprintf(stderr,"peak k does not match: %d / %d\n",k,W-M);exit(95);}
 for(int h=0;h<=k/2;h++){
   int idx=W-h;
   p[h]=(int64_t)f[0][idx]-(int64_t)f[0][idx+1];
 }
}
static void check_perm(int depth,const int v[5],int mode){
 if(depth==5){
   for(int j=0;j<2;j++){if(w[2*j]<w[8-2*j])break;if(w[2*j]>w[8-2*j])return;}
   int src[N],dst[N],plus[N],tmp[N];int64_t before[4],after[4],up[4],pd0[256],pd1[256];
   make_stage(0,src);dense_profile(src,before);
   int fell=0;for(int h=0;h<4;h++){
     if(fell&&before[h]>0)bad("direct rank nonunimodality",v);
     if(before[h]<0)fell=1;
   }
   all_orbits++;
   if(mode==0||mode==1){if(mode==0)analytics++;else dominants++;return;}
   // Each transformation is tested only on its mathematically asserted domain.
   for(int step=1;step<nstages;step++){
     make_stage(step-1,src);make_stage(step,dst);
     int kind=step_type[step],t=step_units[step];
     dense_profile(src,before);
     if(kind==4){
       int M=src[0];for(int j=2;j<N;j+=2)M=imax(M,src[j]);
       int Nsrc=0;for(int j=0;j<N;j++)Nsrc+=src[j];
       int k=Nsrc-2*M;
       if(k<0)bad("cap applied with k<0",v);
       peak_values(src,k,pd0);
       dense_profile(dst,after);peak_values(dst,k,pd1);
       for(int h=0;h<=k/2;h++)if(pd0[h]!=pd1[h]){
         fprintf(stderr,"CAP mismatch h=%d original=%"PRId64" reduced=%"PRId64"\n",h,pd0[h],pd1[h]);
         bad("fixed-deficit invariant violated",v);
       }
     }else{
       dense_profile(dst,after);
       if(kind==1){
         memcpy(plus,dst,sizeof(dst));
         // The base of this four-high ray has exactly one minimum u.
         for(int j=0;j<N;j+=2)if(plus[j]>raw5[0])plus[j]++;
         dense_profile(plus,up);
         for(int h=0;h<4;h++)if(before[h]!=after[h]+t*(up[h]-after[h])){
           fprintf(stderr,"FOUR mismatch h=%d before=%"PRId64" after=%"PRId64" slope=%"PRId64" t=%d\n",h,before[h],after[h],up[h]-after[h],t);
           bad("four-high affine invariant violated",v);
         }
       }else{
         for(int h=0;h<4;h++)if(before[h]!=after[h]){
           fprintf(stderr,"TRANSPORT mismatch kind=%d h=%d before=%"PRId64" after=%"PRId64" t=%d\n",kind,h,before[h],after[h],t);
           bad("transport invariant violated",v);
         }
       }
     }
   }
   checked++;
   if(mode==2){unique++;if(four_shift)affine++;if(three_shift)three++;}
   else{tied++;if(three_shift)three++;if(two_shift)two++;}
   if(used_cap)recut++;
   int top=v[4];if((uint64_t)top>max_model)max_model=top;
   return;
 }
 int last=-1;
 for(int j=0;j<5;j++)if(!used[j]&&vals[j]!=last){last=vals[j];used[j]=1;perm_index[depth]=j;w[depth*2]=vals[j];check_perm(depth+1,v,mode);used[j]=0;}
}
static void check_sorted(const int o[5]){
 memcpy(raw5,o,sizeof(raw5));int mode=classify(o,map5);
 if(mode==0)thirteen++;else if(mode==1)dominated++;else mapped++;
 memcpy(vals,o,sizeof(vals));memset(used,0,sizeof(used));for(int j=1;j<9;j+=2)w[j]=1;
 check_perm(0,map5,mode);
}
int main(int argc,char **argv){
 int lo=argc>1?atoi(argv[1]):2,hi=argc>2?atoi(argv[2]):lo;
 for(int max=lo;max<=hi;max++){
   for(int a=2;a<=max;a++)for(int b=a;b<=max;b++)for(int c=b;c<=max;c++)for(int d=c;d<=max;d++){
     int sorted[5]={a,b,c,d,max};check_sorted(sorted);
   }
   printf("max=%d; representative_multisets=%"PRIu64"; analytic_multisets=%"PRIu64"; dominant_multisets=%"PRIu64"; tested_orbits=%"PRIu64"; all_orbits=%"PRIu64"; analytic_orbits=%"PRIu64"; dominant_orbits=%"PRIu64"; affine=%"PRIu64"; three=%"PRIu64"; two=%"PRIu64"; recut=%"PRIu64"; max_rep=%"PRIu64"\n",max,mapped,thirteen,dominated,checked,all_orbits,analytics,dominants,affine,three,two,recut,max_model);fflush(stdout);
 }
}
