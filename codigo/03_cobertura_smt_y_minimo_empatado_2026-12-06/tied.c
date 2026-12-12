/* Independent exact greedy suffix profile; tied minima only. */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <inttypes.h>
#define L 512
static int64_t f[10][L],dif[L];
static int tail[10],w[9],a[5],p[5],used[5],u,branch;
static uint64_t R[2],M[2],Q[2],P[2],maxA;
static FILE *csv,*ms;
static int profile(const int h[5],int64_t *out){
 for(int i=0;i<9;i++)w[i]=(i&1)?1:h[i/2];tail[9]=0;f[9][0]=1;
 for(int i=8;i>=0;i--){int n=tail[i]=w[i]+tail[i+1];if(n+2>=L)abort();memset(dif,0,(n+2)*sizeof(dif[0]));dif[0]=1;dif[1]=-1;int m=0;
  for(int j=i;j<9;j++)if(w[j]>m){int lo=m+1,hi=w[j];m=hi;for(int k=0;k<=tail[j+1];k++){int64_t v=f[j+1][k];dif[k+lo]+=v;dif[k+hi+1]-=v;}}
  int64_t v=0;for(int k=0;k<=n;k++){v+=dif[k];f[i][k]=v;if(v<0)abort();}}
 memcpy(out,f[0],(tail[0]+1)*sizeof(*out));return tail[0];}
static void perm(int i){if(i==5){P[branch]++;int cmp=0;for(int j=0;j<5;j++)if(p[j]!=p[4-j]){cmp=p[j]<p[4-j]?-1:1;break;}if(cmp>0)return;if(!cmp)Q[branch]++;R[branch]++;int64_t f0[L];int n=profile(p,f0),down=0;for(int j=1;j<=n;j++){if(f0[j]<f0[j-1])down=1;if(down&&f0[j]>f0[j-1]){fprintf(stderr,"INVERSION u=%d %d %d %d %d %d\n",u,p[0],p[1],p[2],p[3],p[4]);exit(2);}}
 if(u==2){int j=(n+1)/2+1;fprintf(csv,"%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%" PRId64 ",%" PRId64 ",%" PRId64 ",%" PRId64 "\n",branch,a[0],a[1],a[2],a[3],a[4],p[0],p[1],p[2],p[3],p[4],f0[j]-f0[j-1],f0[j+1]-f0[j],f0[j+2]-f0[j+1],f0[j+3]-f0[j+2]);}return;}
 for(int j=0;j<5;j++)if(!used[j]&&!(j&&a[j]==a[j-1]&&!used[j-1])){used[j]=1;p[i]=a[j];perm(i+1);used[j]=0;}}
static void run(int C,int B,int A){a[0]=a[1]=u;a[2]=C;a[3]=B;a[4]=A;if(!(u<=C&&C<=B&&B<=A))abort();M[branch]++;if((uint64_t)A>maxA)maxA=A;uint64_t r=R[branch],q=Q[branch],pp=P[branch];perm(0);if(u==2)fprintf(ms,"%d,%d,%d,%d,%d,%d,%" PRIu64 ",%" PRIu64 ",%" PRIu64 "\n",branch,u,u,C,B,A,P[branch]-pp,Q[branch]-q,R[branch]-r);}
int main(int argc,char **argv){if(argc>1&&!strcmp(argv[1],"profile")){if(argc!=7)return 1;int h[5];for(int i=0;i<5;i++)h[i]=atoi(argv[i+2]);int64_t out[L];int n=profile(h,out);for(int j=0;j<=n;j++)printf("%s%" PRId64,j?",":"",out[j]);puts("");return 0;}
 csv=fopen("orbitas_u2.csv","w");ms=fopen("multiconjuntos_u2.csv","w");if(!csv||!ms)return 1;fprintf(csv,"rama,u1,u2,C,B,A,h1,h2,h3,h4,h5,d1,d2,d3,d4\n");fprintf(ms,"rama,u1,u2,C,B,A,P,Q,R\n");puts("u,small_multis,large_multis,small_orbits,large_orbits,total,ordered,palindromes,max_A,bad");
 for(u=2;u<=12;u++){memset(R,0,sizeof R);memset(M,0,sizeof M);memset(Q,0,sizeof Q);memset(P,0,sizeof P);maxA=0;int S=2*u+4;
 branch=0;for(int C=u;C<=u+2;C++)for(int d=0;d<=S+C;d++){int cap=(S+C+8-d)/2;if(cap<C+1)cap=C+1;for(int B=C;B<=cap;B++)run(C,B,B+d);}
 branch=1;for(int k=0;k<=2*S+7;k++){int lo=u+3;if(lo<k-S)lo=k-S;int cap=k+1;for(int C=lo;C<=cap;C++)for(int B=C;B<=cap;B++)run(C,B,B+C+S-k);}
 if(2*(R[0]+R[1])!=P[0]+P[1]+Q[0]+Q[1])abort();printf("%d,%" PRIu64 ",%" PRIu64 ",%" PRIu64 ",%" PRIu64 ",%" PRIu64 ",%" PRIu64 ",%" PRIu64 ",%" PRIu64 ",0\n",u,M[0],M[1],R[0],R[1],R[0]+R[1],P[0]+P[1],Q[0]+Q[1],maxA);fflush(stdout);}
 fclose(csv);fclose(ms);return 0;}
