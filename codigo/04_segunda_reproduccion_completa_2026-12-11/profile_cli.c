#define main replica_runner_main
#include "replica_sigma.c"
#undef main
int main(int argc, char **argv){
 if(argc!=10) return 2;
 int v[9],sum=0;for(int j=0;j<9;j++){v[j]=atoi(argv[j+1]);sum+=v[j];}
 int64_t d[4];profile_base(v,d);
 for(int j=0;j<=sum;j++)printf("%"PRIu64"%s",f[0][j],j<sum?",":"\n");
 return 0;
}
