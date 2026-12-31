// #782: HOW MANY STEPS DOES A SKILL REALLY REST ON?   cc -O3 -march=native -o small small.c;  ./small < cones     (dump.js writes them: L the leaves of a circuit on SW*64 situations, S its skills)
// Each step behind it is replaced, wherever the answer stays the same in every situation, by never, always, an input, an earlier step, or the opposite of one of those; what is dead is dropped; again until nothing changes. What is left, different functions (a thing and its opposite one), is an UPPER bound on the least that would do.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#ifndef SW
#define SW 128
#endif
typedef uint64_t u64; typedef struct{ u64 w[SW]; } R; 
#define NI 288
static R X[NI]; static int nl=0; static R *v,*o,*sv; static int *fa,*fb; static char*lv;
#define GET(s,q) ((s)>=0?v[(s)>>1].w[q]^((s)&1?~0ull:0):(s)==-1?0ull:(s)==-2?~0ull:X[(-(s)-10)>>1].w[q]^(((-(s)-10)&1)?~0ull:0))
static int cnt(int ns){ memset(lv,0,ns); lv[ns-1]=1; for(int k=ns-1;k>=0;k--) if(lv[k]){ if(fa[k]>=0)lv[fa[k]>>1]=1; if(fb[k]>=0)lv[fb[k]>>1]=1; } u64*z=malloc(8*(ns+1)); int nz=0; for(int k=0;k<ns;k++) if(lv[k]&&fa[k]!=fb[k]){ u64 f=v[k].w[0]&1?~0ull:0,h=1; for(int q=0;q<SW;q++){ h=(h^v[k].w[q]^f)*0xBF58476D1CE4E5B9ull; h^=h>>29; } int d=0; for(int y=0;y<nz&&!d;y++)d=z[y]==h; if(!d)z[nz++]=h; } free(z); return nz; }
// what is dead leaves the array, so that a pass costs what is left
static int pack(int ns){ memset(lv,0,ns); lv[ns-1]=1; for(int k=ns-1;k>=0;k--) if(lv[k]){ if(fa[k]>=0)lv[fa[k]>>1]=1; if(fb[k]>=0)lv[fb[k]>>1]=1; } int*id=malloc(4*ns), n=0; for(int k=0;k<ns;k++) if(lv[k]){ id[k]=n; fa[n]=fa[k]>=0?id[fa[k]>>1]*2+(fa[k]&1):fa[k]; fb[n]=fb[k]>=0?id[fb[k]>>1]*2+(fb[k]&1):fb[k]; v[n]=v[k]; n++; } free(id); return n; }
static void run(int ns,int from){ for(int k=from;k<ns;k++)for(int q=0;q<SW;q++)v[k].w[q]=~(GET(fa[k],q)&GET(fb[k],q)); }
// what follows a change at k, made again only where something it reads has changed; put back, and 0, if the last one is not what it was
static char*cg; static int*lg; static int again(int ns,int k){ int n=0; memset(cg+k,0,ns-k); for(int i=k;i<ns;i++){ if(i>k&&!((fa[i]>=0&&cg[fa[i]>>1])||(fb[i]>=0&&cg[fb[i]>>1])))continue; R y; u64 d=0; for(int q=0;q<SW;q++){ y.w[q]=~(GET(fa[i],q)&GET(fb[i],q)); d|=y.w[q]^v[i].w[q]; } if(!d)continue; if(i==ns-1){ while(n-->0)v[lg[n]]=sv[n]; return 0; } cg[i]=1; lg[n]=i; sv[n++]=v[i]; v[i]=y; } return 1; }
static int cmp(const void*a,const void*b){ return *(int*)a-*(int*)b; }
// the same function (or its opposite) made twice: the first stands for both. One pass, no search
static void same(int ns){ int L=64; while(L<3*ns)L*=2; int*T=malloc(4*L); memset(T,255,4*L); int*to=malloc(4*(ns+1)); 
  for(int k=0;k<ns;k++){ if(fa[k]>=0)fa[k]=to[fa[k]>>1]^(fa[k]&1); if(fb[k]>=0)fb[k]=to[fb[k]>>1]^(fb[k]&1); u64 f=v[k].w[0]&1?~0ull:0,h=1; for(int q=0;q<SW;q++){ h=(h^v[k].w[q]^f)*0xBF58476D1CE4E5B9ull; h^=h>>29; } int y=h&(L-1); for(;T[y]>=0;y=(y+1)&(L-1)){ int j=T[y]; u64 g=v[j].w[0]&1?~0ull:0,d=0; for(int q=0;q<SW&&!d;q++)d=v[j].w[q]^g^v[k].w[q]^f; if(!d)break; } if(T[y]<0||k==ns-1){ if(T[y]<0)T[y]=k; to[k]=2*k; } else to[k]=2*T[y]+(((v[T[y]].w[0]^v[k].w[0])&1)?1:0); } free(T); free(to); }
int main(void){ char w[16]; long kd,len; int ns; static int res[2][3][4000]; int nr[2]={0};
  for(;;){ if(scanf(" %15s",w)!=1)break; if(w[0]=='L'){ int rn; if(scanf("%d",&rn)!=1)return 1; nl=16+rn; static char b[SW*16+8]; for(int i=0;i<nl;i++){ if(scanf("%2055s",b)!=1)return 1; for(int q=0;q<SW;q++){ u64 x=0; for(int k=0;k<16;k++){ char c=b[q*16+k]; x|=(u64)(c<='9'?c-'0':c-'a'+10)<<(4*k); } X[i].w[q]=x; } } continue; } if(scanf("%15s %ld %ld %d",w,&kd,&len,&ns)!=4)return 1;
     v=realloc(v,sizeof(R)*(ns+1)); o=realloc(o,sizeof(R)*(ns+1)); sv=realloc(sv,sizeof(R)*(ns+1)); fa=realloc(fa,4*(ns+1)); fb=realloc(fb,4*(ns+1)); lv=realloc(lv,ns+1); cg=realloc(cg,ns+1); lg=realloc(lg,4*(ns+1)); for(int k=0;k<ns;k++){ int a,b; if(scanf("%d %d",&a,&b)!=2)return 1; fa[k]=a>=0?a*2:-2*(a<=-101?16-101-a:-1-a)-10; fb[k]=b>=0?b*2:-2*(b<=-101?16-101-b:-1-b)-10; }
    run(ns,0); R want=v[ns-1]; same(ns); ns=pack(ns); int all=cnt(ns), was=ns, first=0; for(int pass=0;pass<30;pass++){ int ch=0; memset(o,0,sizeof(R)*ns); memset(lv,0,ns); lv[ns-1]=1; memset(&o[ns-1],255,sizeof(R));
      for(int k=ns-1;k>=0;k--){ if(!lv[k])continue; for(int e=0;e<2;e++){ int s=e?fb[k]:fa[k], t=e?fa[k]:fb[k]; if(s<0&&s>-10)continue; int j=s>=0?s>>1:0, from=-nl, tries=0; u64 z0=0,z1=0; R c; for(int q=0;q<SW;q++){ c.w[q]=o[k].w[q]&(s==t?~0ull:GET(t,q)); u64 y=GET(s,q); z0|=c.w[q]&y; z1|=c.w[q]&~y; }
          for(;tries<8;tries++){ int rep=-3; if(tries==0&&!z0)rep=-1; else if(tries==0&&!z1)rep=-2; else if(s<0||pass<2)break; else for(int i=from;i<j&&rep==-3;i++){ from=i+1; u64 d0=0,d1=0; int sc=i<0?-2*(-i-1)-10:i*2; for(int q=0;q<SW&&(!d0||!d1);q++){ u64 y=GET(s,q)^GET(sc,q); d0|=c.w[q]&y; d1|=c.w[q]&~y; } if(!d0)rep=sc; else if(!d1)rep=i<0?sc-1:sc+1; }
            if(rep==-3||rep==s)break; int of=fa[k],og=fb[k]; if(s==t)fa[k]=fb[k]=rep; else if(e)fb[k]=rep; else fa[k]=rep; if(!again(ns,k)){ fa[k]=of; fb[k]=og; } else { ch++; break; } } }
        for(int e=0;e<2;e++){ int s=e?fb[k]:fa[k], t=e?fa[k]:fb[k]; if(s<0)continue; u64 any=0; for(int q=0;q<SW;q++){ u64 z=o[k].w[q]&(s==t?~0ull:GET(t,q)); o[s>>1].w[q]|=z; any|=z; } if(any)lv[s>>1]=1; } }
      ns=pack(ns); if(pass==0)first=cnt(ns); if(pass<2){ same(ns); ns=pack(ns); } else if(!ch)break; }
    int g=w[0]=='e', small=cnt(ns); res[g][0][nr[g]]=was; res[g][1][nr[g]]=first; res[g][2][nr[g]++]=small; (void)all; }
  for(int g=0;g<2;g++) if(nr[g]){ for(int k=0;k<3;k++)qsort(res[g][k],nr[g],4,cmp); int n=nr[g]; printf("%s %d skills | behind %d | after one pass %d | left %d (%d-%d) most %d\n",g?"even":"newest",n,res[g][0][n/2],res[g][1][n/2],res[g][2][n/2],res[g][2][n/4],res[g][2][n*3/4],res[g][2][n-1]); } }
