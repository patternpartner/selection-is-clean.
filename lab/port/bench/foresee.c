/* #789: ONE HARD QUESTION. Circuits of NAND/COPY/IN over R words are paid for how much their last K words tell (bits) about what a half-seen world does next. The world: a line of cells under RULE, every second cell hidden, a share FLIP of cells turned over each step.
   What is asked: does the circuit go on getting better, and do the steps that MATTER to its answer go on growing (a structure), or stand (a level)?
   cc -O3 -march=native -o bench-foresee foresee.c -lm;  ./bench-foresee SEED=1 RULE=110 GENS=20000 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef unsigned long long u64; typedef unsigned int u32;
#define SW 256
#define ML 12288
typedef struct{ u64 w[SW]; } W; typedef struct{ unsigned char op,d,s,t; } I; typedef struct{ I p[ML]; int len; double f; } C;
static u64 S; static double rnd(void){ S+=0x9E3779B97F4A7C15ull; u64 z=S; z=(z^z>>30)*0xBF58476D1CE4E5B9ull; z=(z^z>>27)*0x94D049BB133111EBull; return ((z^z>>31)>>11)/9007199254740992.0; } static int ri(int n){ return rnd()*n; }
static int R=16,K=3,RULE=110,HS=4,WD=9,AHEAD=3,P=600,TOUR=10,CAP=4000,FIX=1,RES=0,MODE=0; static double FLIP=.002,INS=.6,DEL=.3,MU=.3,DUP=.05,COST=0; static int NIN;
static W X[2][64], Y[2]; /* 0 what they are paid on, 1 never seen */
static int STR=2; static double LAD=0; /* STR: cells between two that are seen (2: every second one is hidden). LAD=x: when the best tells x of all there is to tell on unseen cases, what is asked is one moment further on */ static char DATA[300]; static int LAG=4,GX=32,GY=18;
/* DATA=file: a real universe as out-789/record.js wrote it. Asked: will this patch hold more AHEAD frames on than now? Seen: how many stand in it and the eight round it (four marks each), the same LAG frames ago (two marks), and whether young ones are there */
static void real(int k){ static unsigned short*a=NULL; static int F; int G=GX*GY; if(!a){ FILE*f=fopen(DATA,"rb"); fseek(f,0,SEEK_END); long z=ftell(f); rewind(f); a=malloc(z); F=fread(a,G*6,z/(G*6),f); fclose(f); } memset(&Y[k],0,sizeof(W)); memset(X[k],0,sizeof X[k]); int lo=k?F*3/4+LAG:LAG, hi=k?F-AHEAD:F*3/4-AHEAD; for(int q=0;q<SW*64;){ int f=lo+ri(hi-lo), x=ri(GX), y=ri(GY), v=0, any=0; unsigned short*A=a+(long)f*G*3,*B=a+(long)(f-LAG)*G*3; u64 in[64]={0};
    for(int dy=-1;dy<=1;dy++)for(int dx=-1;dx<=1;dx++){ int c=((y+dy+GY)%GY)*GX+(x+dx+GX)%GX, n=A[c], o=B[c]; any+=n; in[v++]=n>=1; in[v++]=n>=2; in[v++]=n>=4; in[v++]=n>=8; in[v++]=o>=2; in[v++]=o>=5; in[v++]=A[2*G+c]>0; } if(!any)continue; int c=y*GX+x; for(int i=0;i<v;i++)X[k][i].w[q>>6]|=in[i]<<(q&63); if(a[(long)(f+AHEAD)*G*3+c]>A[c])Y[k].w[q>>6]|=1ull<<(q&63); q++; } NIN=63; }
static void world(int k){ if(DATA[0]){ real(k); return; } enum{Z=512}; static unsigned char h[64][Z],n[Z]; memset(&Y[k],0,sizeof(W)); memset(X[k],0,sizeof X[k]); int T=HS+AHEAD, q=0; while(q<SW*64){ for(int i=0;i<Z;i++)h[0][i]=rnd()<.5; int burn=200+ri(100); for(int t=0;t<burn+T;t++){ int a=t%64,b=(t+1)%64; for(int i=0;i<Z;i++){ int v=h[a][(i+Z-1)%Z]*4+h[a][i]*2+h[a][(i+1)%Z]; n[i]=(RULE>>v&1)^(rnd()<FLIP); } memcpy(h[b],n,Z); }
    int now=burn+T-AHEAD; for(int c=0;c<Z&&q<SW*64;c+=8,q++){ int v=0; for(int d=0;d<HS;d++)for(int o=0;o<WD;o++,v++){ int x=(c+STR*(o-WD/2)+Z)%Z; if(h[(now-d)%64][x])X[k][v].w[q>>6]|=1ull<<(q&63); } if(h[(now+AHEAD)%64][c])Y[k].w[q>>6]|=1ull<<(q&63); } } }
static void run(const C*c,int k,W*r){ static unsigned char on[ML]; u64 L=(1ull<<K)-1; for(int i=c->len-1;i>=0;i--){ I x=c->p[i]; int d=x.d%R; on[i]=x.op<3&&(L>>d&1); if(on[i]){ L&=~(1ull<<d); if(x.op)L|=1ull<<(x.s%R); if(x.op==1)L|=1ull<<(x.t%R); } } /* what no answer reads is not run */
  memset(r,0,sizeof(W)*R); for(int i=0;i<c->len;i++){ if(!on[i])continue; I x=c->p[i]; W*d=&r[x.d%R]; if(x.op==0)*d=X[k][x.s%NIN]; else if(x.op==1){ const W*a=&r[x.s%R],*b=&r[x.t%R]; for(int j=0;j<SW;j++)d->w[j]=~(a->w[j]&b->w[j]); } else if(x.op==2)*d=r[x.s%R]; } }
static double tell(const W*r,int k){ int N=SW*64; int c[64][2]={{0}}; int m=1<<K; for(int z=0;z<m;z++){ int a=0,b=0; for(int j=0;j<SW;j++){ u64 v=~0ull; for(int q=0;q<K;q++)v&=(z>>q&1)?r[q].w[j]:~r[q].w[j]; a+=__builtin_popcountll(v); b+=__builtin_popcountll(v&Y[k].w[j]); } c[z][1]=b; c[z][0]=a-b; }
  double H=0; int o=0; for(int z=0;z<m;z++)o+=c[z][1]; double p=(double)o/N; H=-(p*log2(p+1e-12)+(1-p)*log2(1-p+1e-12)); double h=0; for(int z=0;z<m;z++){ double n=c[z][0]+c[z][1]; if(n<1)continue; for(int y=0;y<2;y++) if(c[z][y])h-=c[z][y]/(double)N*log2(c[z][y]/n); } return H-h; }
static double fit(const C*c,int k){ static W r[64]; run(c,k,r); return tell(r,k); }
static I drawI(void){ I x; double u=rnd(); x.op=u<.25?0:u<.93?1:2; x.d=ri(256); x.s=ri(256); x.t=ri(256); return x; }
static void mutate(C*c){ while(rnd()<MU&&c->len){ int i=ri(c->len),k=ri(4); if(k==0)c->p[i]=drawI(); else if(k==1)c->p[i].d=ri(256); else if(k==2)c->p[i].s=ri(256); else c->p[i].t=ri(256); }
  while(rnd()<INS&&c->len<CAP){ int a=ri(c->len+1); memmove(c->p+a+1,c->p+a,(c->len-a)*sizeof(I)); c->p[a]=drawI(); c->len++; }
  while(rnd()<DEL&&c->len>1){ int a=ri(c->len); memmove(c->p+a,c->p+a+1,(c->len-a-1)*sizeof(I)); c->len--; }
  if(rnd()<DUP&&c->len>4){ int n=1+ri(12); if(n>c->len)n=c->len; if(c->len+n<=CAP){ int a=ri(c->len-n+1),b=ri(c->len+1); I t[16]; memcpy(t,c->p+a,n*sizeof(I)); memmove(c->p+b+n,c->p+b,(c->len-b)*sizeof(I)); memcpy(c->p+b,t,n*sizeof(I)); c->len+=n; } } }
/* the steps that matter: a NAND is taken away (made a copy of either side, or nothing) if what is told on unseen cases falls by less than a hundred-thousandth of a bit; what is left, to a second pass */
static int need(const C*c0,double*left){ static C c; c=*c0; double b=fit(&c,1); for(int pass=0;pass<3;pass++){ int g=0; for(int i=c.len-1;i>=0;i--){ I o=c.p[i]; if(o.op==3)continue; I try[3]={{3,0,0,0},{2,o.d,o.s,0},{2,o.d,o.t,0}}; for(int q=0;q<(o.op==1?3:1);q++){ c.p[i]=try[q]; if(fit(&c,1)>=b-1e-5){ g++; break; } c.p[i]=o; } } if(!g)break; } int n=0; for(int i=0;i<c.len;i++)n+=c.p[i].op==1; *left=fit(&c,1); return n; }
int main(int n,char**v){ int SEED=1,GENS=20000,TEN=10; for(int i=1;i<n;i++){ char*e=strchr(v[i],'='); if(!e)continue; *e=0; if(!strcmp(v[i],"DATA")){ strcpy(DATA,e+1); continue; } double x=atof(e+1);
#define Q(N) else if(!strcmp(v[i],#N))N=x;
  if(0){} Q(SEED)Q(GENS)Q(TEN)Q(R)Q(K)Q(RULE)Q(HS)Q(WD)Q(AHEAD)Q(LAG)Q(STR)Q(LAD)Q(P)Q(TOUR)Q(CAP)Q(RES)Q(MODE)Q(FLIP)Q(INS)Q(DEL)Q(MU)Q(DUP)Q(COST) else return 1; }
  S=SEED*7919ull+13; NIN=HS*WD; world(0); world(1); C*c=calloc(P,sizeof(C)),*d=calloc(P,sizeof(C)); for(int i=0;i<P;i++){ c[i].len=8; for(int j=0;j<8;j++)c[i].p[j]=drawI(); c[i].f=fit(&c[i],0); }
  for(int z=1;z<=TEN;z++){ for(int g=0;g<GENS/TEN;g++){ if(RES>0&&g%RES==0){ world(0); for(int i=0;i<P;i++)c[i].f=fit(&c[i],0); }
      for(int i=0;i<P;i++){ int b=ri(P); if(MODE!=1)for(int q=1;q<TOUR;q++){ int j=ri(P); if(c[j].f>c[b].f||(c[j].f==c[b].f&&rnd()<.5))b=j; } memcpy(d[i].p,c[b].p,c[b].len*sizeof(I)); d[i].len=c[b].len; d[i].f=c[b].f; mutate(&d[i]); d[i].f=fit(&d[i],0)-COST*d[i].len; } C*t=c; c=d; d=t; if(LAD>0&&g%10==0){ int b=0; for(int i=0;i<P;i++) if(c[i].f>c[b].f)b=i; double y=0; for(int j=0;j<SW;j++)y+=__builtin_popcountll(Y[1].w[j]); y/=SW*64; y=-(y*log2(y)+(1-y)*log2(1-y)); if(fit(&c[b],1)>=LAD*y){ AHEAD++; world(0); world(1); for(int i=0;i<P;i++)c[i].f=fit(&c[i],0); } } }
    int b=0; for(int i=0;i<P;i++) if(c[i].f>c[b].f)b=i; double l; if(LAD>0)printf("ahead %d ",AHEAD); int m=need(&c[b],&l); printf("SEED=%d RULE=%d MODE=%d K=%d R=%d | gen %d tells %.4f unseen %.4f length %d steps that matter %d (then %.4f)\n",SEED,RULE,MODE,K,R,z*(GENS/TEN),c[b].f,fit(&c[b],1),c[b].len,m,l); fflush(stdout); } }
