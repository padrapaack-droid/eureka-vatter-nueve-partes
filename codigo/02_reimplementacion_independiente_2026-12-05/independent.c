// EUREKA01, 2026-12-05. Independent integer certificate, C11.
// This source is written from the mathematical reduction; it does not execute or translate verificar.js.
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <inttypes.h>
#define MAXW 2048
#define N 9
static uint64_t f[10][MAXW+1],pref[10][MAXW+2];
static int deg[10];
static int w[N],vals[5],used[5];
static uint64_t ntot=0,nlow=0,nray=0,ntie=0,nslope=0;
static int cur_u,cur_branch;static int64_t d0[4],d1[4];
static double t0;
static int64_t floordiv(int64_t a,int64_t b){if(b<0){a=-a;b=-b;}int64_t q=a/b,r=a%b;return q - (r<0);}
static int64_t ceildiv(int64_t a,int64_t b){return -floordiv(-a,b);}
static int range_below(int64_t a,int64_t b,int64_t *lo,int64_t *up){
 // a + b*t < 0, t>=0
 *lo=0;*up=INT64_MAX/4;
 if(b==0)return a<0;
 if(b>0)*up=floordiv(-1-a,b);
 else *lo=ceildiv(-1-a,b);
 return *up>=*lo;
}
static int range_above(int64_t a,int64_t b,int64_t *lo,int64_t *up){
 // a + b*t > 0, t>=0
 *lo=0;*up=INT64_MAX/4;
 if(b==0)return a>0;
 if(b>0)*lo=ceildiv(1-a,b);
 else *up=floordiv(1-a,b);
 return *up>=*lo;
}
static int dense_profile(const int x[N],int64_t diff[4]) {
 int sum=0;for(int i=0;i<N;i++){sum+=x[i];if(sum>=MAXW-4)return -1;}
 memset(f,0,sizeof(f));memset(pref,0,sizeof(pref));
 deg[N]=0;f[N][0]=1;pref[N][1]=1;
 for(int i=N-1;i>=0;i--){
   deg[i]=deg[i+1]+x[i]; f[i][0]=1;
   int oldmax=0;
   for(int p=i;p<N;p++){
     int lower=oldmax+1,upper=x[p];
     if(lower<=upper){
       int tail=deg[p+1],rhi=upper+tail;
       for(int r=lower;r<=rhi;r++){
         int ia=r-lower+1,ib=r-upper;
         if(ia>tail+1)ia=tail+1;
         if(ib<0)ib=0;
         f[i][r]+=pref[p+1][ia]-pref[p+1][ib];
       }
     }
     if(x[p]>oldmax)oldmax=x[p];
   }
   for(int r=0;r<=deg[i];r++)pref[i][r+1]=pref[i][r]+f[i][r];
 }
 int j=(sum+1)/2+1;for(int r=0;r<4;r++){
   if(j+r>sum){fprintf(stderr,"invalid rank\n");exit(12);}
   diff[r]=(int64_t)f[0][j+r]-(int64_t)f[0][j+r-1];
 }
 return sum;
}
static void fail_w(const char *msg,int64_t tt,int x,int y){
 fprintf(stderr,"FAIL %s u=%d branch=%d w=",msg,cur_u,cur_branch);
 for(int i=0;i<9;i++)fprintf(stderr,"%d%s",w[i],i<8?",":"");
 fprintf(stderr," t=%"PRId64" pair=%d,%d diff=",tt,x,y);
 for(int j=0;j<4;j++)fprintf(stderr,"%"PRId64"%s",d0[j],j<3?",":"");
 fprintf(stderr,"\n");exit(10);
}
static void check_word(void){
 int sum=dense_profile(w,d0);if(sum<0)fail_w("too large",0,-1,-1);
 for(int j=0;j<4;j++)for(int k=j+1;k<4;k++)if(d0[j]<0&&d0[k]>0)fail_w("static inversion",0,j,k);
 ntot++;
 if(cur_branch==0)nlow++;else if(cur_branch==1)nray++;else ntie++;
 if(cur_branch==1){
   int wx[N];for(int l=0;l<N;l++)wx[l]=w[l]+((l%2==0&&w[l]>cur_u)?1:0);
   if(dense_profile(wx,d1)<0)fail_w("t1 too large",1,-1,-1);
   nslope++;
   for(int j=0;j<4;j++)for(int k=j+1;k<4;k++){
     int64_t a0,b0,a1,b1;int64_t s0=d1[j]-d0[j],s1=d1[k]-d0[k];
     if(range_below(d0[j],s0,&a0,&b0)&&range_above(d0[k],s1,&a1,&b1)){
       int64_t low=a0>a1?a0:a1,up=b0<b1?b0:b1;
       if(low<=up)fail_w("ray inversion",low,j,k);
     }
   }
 }
 if((ntot%1000000)==0){fprintf(stderr,"u=%d reps=%"PRIu64" sec=%.1f\n",cur_u,ntot,(double)(clock()-t0)/CLOCKS_PER_SEC);fflush(stderr);}
}
static void permute(int depth){
 if(depth==5){
   // Keep first lexicographic representative of each reversal orbit.
   for(int j=0;j<2;j++){
     if(w[2*j]<w[8-2*j])break;
     if(w[2*j]>w[8-2*j])return;
   }
   check_word();return;
 }
 int last=-1;
 for(int j=0;j<5;j++)if(!used[j]&&vals[j]!=last){last=vals[j];used[j]=1;w[depth*2]=vals[j];permute(depth+1);used[j]=0;}
}
static void run_sorted(int u,int z1,int z2,int z3,int z4,int branch){
 if(z4<z3)return;
 vals[0]=u;vals[1]=z1;vals[2]=z2;vals[3]=z3;vals[4]=z4;
 cur_branch=branch;memset(used,0,sizeof(used));for(int i=1;i<9;i+=2)w[i]=1;permute(0);
}
static void run_u(int u){
 cur_u=u;int S=u+4,K=2*S+2*u+9;
 for(int k=0;k<=K;k++){
   const int cap=((k+1)>(u+1)?k+1:u+1);
   for(int c1=u+1;c1<=cap;c1++)for(int c2=c1;c2<=cap;c2++)for(int c3=c2;c3<=cap;c3++){
     int c4=S+c1+c2+c3-k;
     if(c4>=c3)run_sorted(u,c1,c2,c3,c4,k<2*S+6?0:1);
   }
 }
 int S2=2*u+4;
 for(int c=u;c<=u+2;c++){
   for(int delta=0;delta<=S2+c;delta++){
     int cap=(S2+c+7-delta+1)/2;if(cap<c+1)cap=c+1;
     for(int b=c;b<=cap;b++)run_sorted(u,u,c,b,b+delta,2);
   }
 }
 for(int k=0;k<=2*S2+7;k++){
   int low=k-S2;if(low<u+3)low=u+3;
   for(int c=low;c<=k+1;c++)for(int b=c;b<=k+1;b++)
     run_sorted(u,u,c,b,S2+b+c-k,2);
 }
 printf("{\"u\":%d,\"lowDeficit\":%"PRIu64",\"affineRays\":%"PRIu64",\"tiedMinimum\":%"PRIu64",\"total\":%"PRIu64",\"t1_direct\":%"PRIu64",\"elapsed_cpu_sec\":%.3f}\n",u,nlow,nray,ntie,ntot,nslope,(double)(clock()-t0)/CLOCKS_PER_SEC);fflush(stdout);
}
int main(int argc,char **argv){
 if(argc==11 && !strcmp(argv[1],"-p")) {for(int j=0;j<N;j++)w[j]=atoi(argv[j+2]);int64_t d[4];int total=dense_profile(w,d);for(int i=0;i<=total;i++)printf("%"PRIu64"%s",f[0][i],i<total?",":"\n");return 0;}
 int lo=argc>1?atoi(argv[1]):2,hi=argc>2?atoi(argv[2]):lo;
 for(int u=lo;u<=hi;u++){
   ntot=nlow=nray=ntie=nslope=0;t0=clock();run_u(u);
 }
 return 0;
}
