// #782: HOW MANY STEPS DOES A SKILL REALLY REST ON?   cc -O3 -march=native -o small small.c;  ./small < cones     (dump.js writes them; NI inputs, SW*64 situations drawn at random)
// Each step behind it is replaced, wherever the answer stays the same in every situation, by never, always, an input, an earlier step, or the opposite of one of those; what is dead is dropped; again until nothing changes. What is left, different functions (a thing and its opposite one), is an UPPER bound on the least that would do.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#ifndef SW
#define SW 128
#endif
typedef uint64_t u64; typedef struct{ u64 w[SW]; } R; static u64 rs=7; static u64 r64(void){ rs+=0x9E3779B97F4A7C15ull; u64 z=rs; z=(z^(z>>30))*0xBF58476D1CE4E5B9ull; z=(z^(z>>27))*0x94D049BB133111EBull; return z^(z>>31); }
#define NI 64
static R X[NI]; static R *v,*o,*sv; static int *fa,*fb; static char*lv;
#define GET(s,q) ((s)>=0?v[(s)>>1].w[q]^((s)&1?~0ull:0):(s)==-1?0ull:(s)==-2?~0ull:X[(-(s)-10)>>1].w[q]^(((-(s)-10)&1)?~0ull:0))
static int cnt(int ns){ memset(lv,0,ns); lv[ns-1]=1; for(int k=ns-1;k>=0;k--) if(lv[k]){ if(fa[k]>=0)lv[fa[k]>>1]=1; if(fb[k]>=0)lv[fb[k]>>1]=1; } u64*z=malloc(8*(ns+1)); int nz=0; for(int k=0;k<ns;k++) if(lv[k]&&fa[k]!=fb[k]){ u64 f=v[k].w[0]&1?~0ull:0,h=1; for(int q=0;q<SW;q++){ h=(h^v[k].w[q]^f)*0xBF58476D1CE4E5B9ull; h^=h>>29; } int d=0; for(int y=0;y<nz&&!d;y++)d=z[y]==h; if(!d)z[nz++]=h; } free(z); return nz; }
// what is dead leaves the array, so that a pass costs what is left
static int pack(int ns){ memset(lv,0,ns); lv[ns-1]=1; for(int k=ns-1;k>=0;k--) if(lv[k]){ if(fa[k]>=0)lv[fa[k]>>1]=1; if(fb[k]>=0)lv[fb[k]>>1]=1; } int*id=malloc(4*ns), n=0; for(int k=0;k<ns;k++) if(lv[k]){ id[k]=n; fa[n]=fa[k]>=0?id[fa[k]>>1]*2+(fa[k]&1):fa[k]; fb[n]=fb[k]>=0?id[fb[k]>>1]*2+(fb[k]&1):fb[k]; v[n]=v[k]; n++; } free(id); return n; }
static void run(int ns,int from){ for(int k=from;k<ns;k++)for(int q=0;q<SW;q++)v[k].w[q]=~(GET(fa[k],q)&GET(fb[k],q)); }
static int cmp(const void*a,const void*b){ return *(int*)a-*(int*)b; }
int main(void){ for(int i=0;i<NI;i++)for(int q=0;q<SW;q++)X[i].w[q]=r64(); char w[16]; long kd,len; int ns; static int res[2][3][4000]; int nr[2]={0};
  while(scanf(" S %15s %ld %ld %d",w,&kd,&len,&ns)==4){ v=realloc(v,sizeof(R)*(ns+1)); o=realloc(o,sizeof(R)*(ns+1)); sv=realloc(sv,sizeof(R)*(ns+1)); fa=realloc(fa,4*(ns+1)); fb=realloc(fb,4*(ns+1)); lv=realloc(lv,ns+1); for(int k=0;k<ns;k++){ int a,b; if(scanf("%d %d",&a,&b)!=2)return 1; fa[k]=a>=0?a*2:-2*(-1-a)-10; fb[k]=b>=0?b*2:-2*(-1-b)-10; }
    run(ns,0); R want=v[ns-1]; int all=cnt(ns), was=ns, first=0; for(int pass=0;pass<30;pass++){ int ch=0; memset(o,0,sizeof(R)*ns); memset(lv,0,ns); lv[ns-1]=1; memset(&o[ns-1],255,sizeof(R));
      for(int k=ns-1;k>=0;k--){ if(!lv[k])continue; if(pass>0||1)for(int e=0;e<2;e++){ int s=e?fb[k]:fa[k], t=e?fa[k]:fb[k]; if(s<0&&s>-10)continue; int j=s>=0?s>>1:0, from=-NI, tries=0; u64 z0=0,z1=0; R c; for(int q=0;q<SW;q++){ c.w[q]=o[k].w[q]&(s==t?~0ull:GET(t,q)); u64 y=GET(s,q); z0|=c.w[q]&y; z1|=c.w[q]&~y; }
          for(;tries<8;tries++){ int rep=-3; if(tries==0&&!z0)rep=-1; else if(tries==0&&!z1)rep=-2; else if(s<0)break; else for(int i=from;i<j&&rep==-3;i++){ from=i+1; u64 d0=0,d1=0; int sc=i<0?-2*(-i-1)-10:i*2; for(int q=0;q<SW&&(!d0||!d1);q++){ u64 y=GET(s,q)^GET(sc,q); d0|=c.w[q]&y; d1|=c.w[q]&~y; } if(!d0)rep=sc; else if(!d1)rep=i<0?sc-1:sc+1; }
            if(rep==-3||rep==s)break; int of=fa[k],og=fb[k]; if(s==t)fa[k]=fb[k]=rep; else if(e)fb[k]=rep; else fa[k]=rep; memcpy(sv+k,v+k,sizeof(R)*(ns-k)); run(ns,k); if(memcmp(&v[ns-1],&want,sizeof(R))){ memcpy(v+k,sv+k,sizeof(R)*(ns-k)); fa[k]=of; fb[k]=og; } else { ch++; break; } } }
        for(int e=0;e<2;e++){ int s=e?fb[k]:fa[k], t=e?fa[k]:fb[k]; if(s<0)continue; u64 any=0; for(int q=0;q<SW;q++){ u64 z=o[k].w[q]&(s==t?~0ull:GET(t,q)); o[s>>1].w[q]|=z; any|=z; } if(any)lv[s>>1]=1; } }
      ns=pack(ns); if(pass==0)first=cnt(ns); if(!ch)break; }
    int g=w[0]=='e', small=cnt(ns); res[g][0][nr[g]]=was; res[g][1][nr[g]]=first; res[g][2][nr[g]++]=small; (void)all; }
  for(int g=0;g<2;g++) if(nr[g]){ for(int k=0;k<3;k++)qsort(res[g][k],nr[g],4,cmp); int n=nr[g]; printf("%s %d skills | behind %d | after one pass %d | left %d (%d-%d) most %d\n",g?"even":"newest",n,res[g][0][n/2],res[g][1][n/2],res[g][2][n/2],res[g][2][n/4],res[g][2][n*3/4],res[g][2][n-1]); } }
