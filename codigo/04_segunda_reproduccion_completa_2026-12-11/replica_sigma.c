// EUREKA01, 2026-12-11. Independent arithmetic reproduction of the ray certificate.
// Purpose: compute the central rank differences at t=0 using suffix-greedy DP;
// advance them for ALL integer t>=0 with the proved closed form for sigma.
// This does not execute or translate E01's original verificar.js.
#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
#include <inttypes.h>
#define L 9
#define MAX_WEIGHT 1400
static uint64_t f[L+1][MAX_WEIGHT+2], accum[L+1][MAX_WEIGHT+3];
static int part[L], sorted[5], perm[5], used[5];
static int minpart, branch;
static uint64_t branches[3], total, ray_total, tests, tie_count, edge_count;
static int64_t mind[4], min_slope, max_slope;
static double tstart;
static inline int max2(int a,int b){return a>b?a:b;}
static inline int64_t max64(int64_t a,int64_t b){return a>b?a:b;}
static inline int64_t min64(int64_t a,int64_t b){return a<b?a:b;}
static int64_t div_floor(int64_t a,int64_t b){if(b<0){a=-a;b=-b;}int64_t q=a/b,r=a%b;return q-(r<0);}
static int64_t div_ceil(int64_t a,int64_t b){return -div_floor(-a,b);}
static void failure(const char *msg,const int64_t *d,const int64_t *sigma,int p,int q,int64_t t){
 fprintf(stderr,"FAIL %s u=%d branch=%d part=(",msg,minpart,branch);
 for(int i=0;i<9;i++)fprintf(stderr,"%d%s",part[i],i<8?",":")");
 fprintf(stderr," d=[");for(int i=0;i<4;i++)fprintf(stderr,"%"PRId64"%s",d[i],i<3?",":"]");
 if(sigma){fprintf(stderr," sigma=[");for(int i=0;i<4;i++)fprintf(stderr,"%"PRId64"%s",sigma[i],i<3?",":"]");}
 fprintf(stderr," earlier=%d later=%d first_t=%"PRId64"\n",p,q,t);exit(99);
}
static void profile_base(const int word[9],int64_t diff[4]){
 int deg[10];deg[9]=0;
 for(int i=8;i>=0;i--)deg[i]=deg[i+1]+word[i];
 if(deg[0]>=MAX_WEIGHT){fprintf(stderr,"max weight hit: %d\n",deg[0]);exit(55);}
 // Suffix-greedy fibers: after an empty prefix of the output, the first
 // selected position p has a value strictly above skipped capacities.
 for(int i=9;i>=0;i--){
   int D=deg[i];
   memset(f[i],0,(D+1)*sizeof(uint64_t));
   memset(accum[i],0,(D+2)*sizeof(uint64_t));
   f[i][0]=1;
   if(i<9){
     int minval=1;
     for(int p=i;p<9;p++){
       int hi=word[p],suffix=deg[p+1];
       if(hi>=minval){
         for(int s=minval;s<=hi+suffix;s++){
            int right=s-minval+1,left=s-hi;
            if(right>suffix+1)right=suffix+1;
            if(left<0)left=0;
            if(left<=suffix+1)f[i][s]+=accum[p+1][right]-accum[p+1][left];
         }
       }
       if(hi>=minval)minval=hi+1;
     }
   }
   for(int s=0;s<=D;s++)accum[i][s+1]=accum[i][s]+f[i][s];
 }
 int j=(deg[0]+1)/2+1;
 for(int r=0;r<4;r++)diff[r]=(int64_t)f[0][j+r]-(int64_t)f[0][j+r-1];
}
static bool negative_range(int64_t a,int64_t b,int64_t *lo,int64_t *hi){
 *lo=0;*hi=INT64_MAX/8;
 if(b==0)return a<0;
 if(b>0)*hi=div_floor(-1-a,b);
 else *lo=div_ceil(-1-a,b);
 return *lo<=*hi;
}
static bool positive_range(int64_t a,int64_t b,int64_t *lo,int64_t *hi){
 *lo=0;*hi=INT64_MAX/8;
 if(b==0)return a>0;
 if(b>0)*lo=div_ceil(1-a,b);
 else *hi=div_floor(1-a,b);
 return *lo<=*hi;
}
static void test_permutation(void){
 for(int i=0;i<2;i++){
    if(part[i*2]<part[8-i*2])break;
    if(part[i*2]>part[8-i*2])return;
 }
 int64_t d[4],sigma[4]={0};
 profile_base(part,d);
 branches[branch]++;total++;
 // A finite static case: the rank difference window must never have a valley.
 for(int i=0;i<4;i++){
   if(d[i]<mind[i])mind[i]=d[i];
   for(int j=i+1;j<4;j++)if(d[i]<0&&d[j]>0)failure("static sign inversion",d,NULL,i,j,0);
 }
 if(branch!=1)return;
 ray_total++;
 int sum=0,pmin=-1;
 for(int i=0;i<9;i++)sum+=part[i];
 for(int i=0;i<5;i++)if(part[2*i]==minpart){pmin=i;break;}
 if(pmin<0)failure("missing min",d,NULL,-1,-1,0);
 const bool end=(pmin==0||pmin==4);
 const int64_t base=end?(112LL*minpart+36):(112LL*minpart-20);
 const int64_t rate=end?(16LL*minpart+8):(16LL*minpart);
 const int first=(sum+1)/2+1;
 for(int j=0;j<4;j++){
   int64_t delta=2LL*(first+j)-sum;
   sigma[j]=base-rate*delta;
   if(sigma[j]<min_slope)min_slope=sigma[j];
   if(sigma[j]>max_slope)max_slope=sigma[j];
 }
 // Intersect sign intervals for every j<k: an earlier strictly negative
 // difference followed by a later strictly positive one falsifies unimodality.
 for(int j=0;j<4;j++)for(int k=j+1;k<4;k++){
   int64_t lo1,hi1,lo2,hi2;
   if(negative_range(d[j],sigma[j],&lo1,&hi1)&&positive_range(d[k],sigma[k],&lo2,&hi2)){
     int64_t lo=max64(lo1,lo2),hi=min64(hi1,hi2);
     if(lo<=hi)failure("ray inversion",d,sigma,j,k,lo);
   }
   tests++;
 }
 // Optional 3-point check for the closed slope formula on a sparse sample.
 if(ray_total%250000==0){
    int word1[9];memcpy(word1,part,sizeof(word1));
    for(int j=0;j<9;j+=2)if(word1[j]>minpart)word1[j]++;
    int64_t compare[4];profile_base(word1,compare);
    for(int j=0;j<4;j++)if(compare[j]-d[j]!=sigma[j])failure("incorrect sigma",d,sigma,j,j,1);
 }
 if(ray_total%1000000==0){fprintf(stderr,"progress u=%d ray=%"PRIu64" total=%"PRIu64" cpu=%.1fs\n",minpart,ray_total,total,(double)(clock()-tstart)/CLOCKS_PER_SEC);fflush(stderr);}
}
static void permutation(int level){
 if(level==5){test_permutation();return;}
 int previous=-1;
 for(int i=0;i<5;i++){
   if(used[i]||sorted[i]==previous)continue;
   previous=sorted[i];used[i]=1;part[2*level]=sorted[i];
   permutation(level+1);
   used[i]=0;
 }
}
static void check_sorted(int u,int a,int b,int c,int d,int group){
 if(d<c) return;
 sorted[0]=u;sorted[1]=a;sorted[2]=b;sorted[3]=c;sorted[4]=d;
 branch=group;memset(used,0,sizeof used);
 for(int k=1;k<9;k+=2)part[k]=1;
 permutation(0);
}
static void run(int u){
 minpart=u;branches[0]=branches[1]=branches[2]=total=ray_total=tests=0;
 min_slope=INT64_MAX;max_slope=INT64_MIN;
 for(int j=0;j<4;j++)mind[j]=INT64_MAX;
 tstart=clock();
 const int S=u+4,K=2*S+2*u+9;
 for(int k=0;k<=K;k++){
   int cap=max2(u+1,k+1);
   for(int a=u+1;a<=cap;a++)for(int b=a;b<=cap;b++)for(int c=b;c<=cap;c++){
     int d=a+b+c+S-k;
     if(d>=c)check_sorted(u,a,b,c,d,k<2*S+6?0:1);
   }
 }
 // Duplicate minimum: the exact two disjoint representative regions.
 const int S2=2*u+4;
 for(int C=u;C<=u+2;C++)for(int dd=0;dd<=S2+C;dd++){
   int bound=max2(C+1,(S2+C+8-dd)/2);
   for(int B=C;B<=bound;B++)check_sorted(u,u,C,B,B+dd,2);
 }
 for(int k=0;k<=2*S2+7;k++){
   int lower=max2(u+3,k-S2);
   for(int C=lower;C<=k+1;C++)for(int B=C;B<=k+1;B++){
     int A=B+C+S2-k;
     check_sorted(u,u,C,B,A,2);
   }
 }
 printf("{\"u\":%d,\"lowDeficit\":%"PRIu64",\"affineRays\":%"PRIu64",\"tiedMinimum\":%"PRIu64",\"total\":%"PRIu64",\"pairsOfSigns\":%"PRIu64",\"minSlope\":%"PRId64",\"maxSlope\":%"PRId64",\"elapsedCPU\":%.2f}\n",
   u,branches[0],branches[1],branches[2],total,tests,min_slope,max_slope,(double)(clock()-tstart)/CLOCKS_PER_SEC);
 fflush(stdout);
}
int main(int argc,char **argv){
 if(argc<2){fprintf(stderr,"usage: %s MIN_U [MAX_U]\n",argv[0]);return 2;}
 int lo=atoi(argv[1]),hi=argc>=3?atoi(argv[2]):lo;
 for(int u=lo;u<=hi;u++)run(u);
 return 0;
}
