// lab/port/bench: THE PHONE WORLD ON A PAGE (#700). Creatures = programs of six task ops on four words of 2^8 bits; they read a neighbour or the ground, output words, are paid by the engine's grade under
// ZTENT for what no pool has paid lately, and the best earners fill the places of the dead. No amplitude, cosmos, entrainment, other opcodes (they are blanks here).
//   gcc -O3 -march=native -o bench bench.c -lm ; ./bench SEED=1 P=400 TICKS=2000 LIFE=16 ...      prints a line per tenth, then time-shift contests between its own ages
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
#define NW 8
#define MAXL 64
#define MAXP 2048
typedef uint32_t u32; typedef uint64_t u64;
static u64 rs; static inline u32 r32(void){ rs+=0x9E3779B97F4A7C15ull; u64 z=rs; z=(z^(z>>30))*0xBF58476D1CE4E5B9ull; z=(z^(z>>27))*0x94D049BB133111EBull; return (u32)(z>>32); }
static inline double rnd(void){ return r32()/4294967296.0; } static inline int ri(int n){ return (int)(((u64)r32()*n)>>32); }
enum{IN,NAND,COPY,READ,OUT,LOOP,BLANK}; static const char OPC[]="INCROLx";
typedef struct{ uint8_t op,d,s; } Ins; typedef struct{ Ins p[MAXL]; int len; } Prog;
typedef struct{ Prog g; u32 w[4][NW]; u32 last[NW]; int has,cx,cy,age,tag,ic,cool; double inc,tot; u64 rd[4]; int rdi; int64_t ticks; } Cr;
static Cr c[MAXP]; static int P=400,G=20; static u32 gr[64*64][NW]; static uint8_t gh[64*64]; static int head[64*64], nxt[MAXP];
static uint8_t SZ4[65536]; static int LIFE=16, STEPX=8, CAPL=40, DEAF=0, EQS=0, LEAN=0; static double MUT=.06, MIND=.2, DRAWP=.25;
static u32 inw[8][NW];
// grade: the engine's taskSz5Raw and oSz
static u32 *k5; static uint8_t *v5;
static u32 cmp5(u32 F,int p){ u32 o=0; int k=0; for(int b=0;b<32;b++) if(!((b>>p)&1)){ o|=((F>>b)&1u)<<k; k++; } return o; }
static int sz5raw(u32 F);
static inline int sz5(u32 F){ u32 h=(F*0x9E3779B1u)>>12; if(v5[h]&&k5[h]==F)return v5[h]-1; int z=sz5raw(F); k5[h]=F; v5[h]=z+1; return z; }
static int osz(const u32*f,int m,u32 neg){ if(m==5){ u32 x=f[0]^neg; return x==0?-1:x==0xFFFFFFFFu?-2:sz5(x); } int h=1<<(m-6); if(!memcmp(f,f+h,h*4))return osz(f,m-1,neg);
  int a=osz(f,m-1,neg), b=osz(f+h,m-1,neg); if(a<0&&b<0)return a==-1?0:1; if(a==-1)return b+4; if(b==-1)return a+5; if(a==-2)return 1+osz(f+h,m-1,~neg); if(b==-2)return 2+osz(f,m-1,~neg); return a+b+4; }
#include "sz5raw.h"
static const double ZN[9]={26,26,26,26,26,26,56,114,234};
static const u32 VM[5]={0xAAAAAAAAu,0xCCCCCCCCu,0xF0F0F0F0u,0xFF00FF00u,0xFFFF0000u};
// drop the inputs a word does not depend on; returns the span (at least 5)
static int span(const u32*w,u32*f){ int dep=0; for(int v=0;v<5;v++){ int s=1<<v; for(int x=0;x<NW;x++) if(((w[x]&VM[v])>>s)^(w[x]&~VM[v])){ dep|=1<<v; break; } } for(int v=5;v<8;v++){ int s=1<<(v-5); for(int x=0;x<NW;x++) if(!(x&s)&&w[x]!=w[x|s]){ dep|=1<<v; break; } }
  int n=__builtin_popcount(dep); if(dep==255){ memcpy(f,w,NW*4); return 8; } int vs[8],k=0; for(int v=0;v<8;v++) if(dep>>v&1)vs[k++]=v; int m=n<5?5:n; memset(f,0,NW*4); for(int r=0;r<(1<<m);r++){ int q=0; for(int j=0;j<n;j++) if(r>>j&1)q|=1<<vs[j]; if(w[q>>5]>>(q&31)&1)f[r>>5]|=1u<<(r&31); } return m; }
static inline u64 hsh(const u32*w,int n,u32 neg){ u64 h=1469598103934665603ull^n; for(int x=0;x<n;x++){ h=(h^(w[x]^neg))*0x9E3779B97F4A7C15ull; h^=h>>29; } return h|1; }
// pools: open table of words lately paid (engine: 2^20 slots, a fifth of the pool a payment, 2% refill a tick; REF .4 = 25 of its ticks, since a life is 16 ticks here and 400 there)
#define TB 21
typedef struct{ u64 k; float res,cap; int t; } Pool; static Pool *T; static double FR=.2, REF=.4; static int64_t nNew,nPaid,nOut,nDeep,nRef,nTriv,nStep,nRun; static double zE=12,sumPay,sumCap; static int now; static int *seen; static int64_t nFull;
static int64_t D0[12];
static double judge(int i,int r,double*zz){ Cr*a=&c[i]; u32*w=a->w[r],f[NW]; nOut++; memcpy(a->last,w,NW*4); a->has=1; u64 h=hsh(w,NW,0),hn=hsh(w,NW,~0u); for(int q=0;q<4;q++) if(a->rd[q]==h||a->rd[q]==hn){ nRef++; return 0; }
  int m=span(w,f); int one=1,z0=1; for(int x=0;x<(1<<(m-5));x++){ if(f[x])z0=0; if(f[x]!=~0u)one=0; } if(z0||one){ nTriv++; return 0; } if(m==5&&(f[0]==VM[0]||f[0]==(u32)~VM[0])){ nTriv++; return 0; }
  u64 k=hsh(f,1<<(m-5),0)^((u64)m<<57); k|=1; u32 at=(k>>20)&((1u<<TB)-1); int j=0; for(;j<8;j++){ Pool*p=&T[(at+j)&((1u<<TB)-1)]; if(!p->k||p->k==k)break; } if(j==8){ int o=0; for(int q=1;q<8;q++) if(T[(at+q)&((1u<<TB)-1)].t<T[(at+o)&((1u<<TB)-1)].t)o=q; j=o; T[(at+j)&((1u<<TB)-1)].k=0; nFull++; }
  Pool*p=&T[(at+j)&((1u<<TB)-1)]; if(!p->k){ double thr=floor(ZN[m]/2); int g=osz(f,m,0); if(m>5||1){ if(m>5&&g>=thr){ nRef++; return 0; } } double z=g<1?1:g>255?255:g; if(m>5){ double q=thr/2; if(g>q)z=fmax(1,round(z*(thr-g)/(thr-q))); if(g<ZN[m]/4)nDeep++; } p->k=k; p->cap=.4*z*(zE>12?12/zE:1); p->res=p->cap; p->t=now; nNew++; *zz=z; }
  else { double d=now-p->t; if(d>0){ p->res=p->cap-(p->cap-p->res)*pow(1-REF,d); p->t=now; } *zz=-1; }
  double g=p->res*FR; p->res-=g; nPaid++; if(*zz>0)zE+=(*zz-zE)/500; int cell=a->cy*G+a->cx; memcpy(gr[cell],w,NW*4); gh[cell]=1; return g; }
static void run(int i){ Cr*a=&c[i]; int n=a->g.len, left=EQS?EQS:STEPX*n, ip=0, pass=0; static const int dx[8]={1,1,0,-1,-1,-1,0,1},dy[8]={0,1,1,1,0,-1,-1,-1}; nRun++; a->ticks++; double got=0;
  while(left-->0&&ip<n){ Ins q=a->g.p[ip++]; nStep++; u32*D=a->w[q.d&3],*S=a->w[q.s&3]; switch(q.op){ case IN: memcpy(D,inw[a->ic],NW*4); a->ic=(a->ic+1)&7; break; case NAND: for(int x=0;x<NW;x++)D[x]=~(D[x]&S[x]); break; case COPY: if(D!=S)memcpy(D,S,NW*4); break;
      case READ:{ if(DEAF==2)break; int s=(q.s+pass)&7, x=(a->cx+dx[s]+G)%G, y=(a->cy+dy[s]+G)%G, j=DEAF?-1:head[y*G+x]; while(j>=0&&(j==i||!c[j].has))j=nxt[j]; const u32*v=NULL; if(j>=0)v=c[j].last; else if(gh[a->cy*G+a->cx])v=gr[a->cy*G+a->cx]; if(v){ memcpy(D,v,NW*4); a->rd[a->rdi]=hsh(D,NW,0); a->rdi=(a->rdi+1)&3; } break; }
      case OUT:{ double z=0; got+=judge(i,q.d&3,&z); break; } case LOOP: ip=0; pass++; break; default: break; } }
  a->inc=a->inc*.8+got; a->tot+=got; sumPay+=got; }
static Ins drawIns(void){ Ins q; q.op=rnd()<DRAWP?ri(6):BLANK; q.d=ri(4); q.s=ri(8); return q; }
static void mutate(Prog*p){ for(int i=0;i<p->len;i++){ if(rnd()<MUT*1.2){ if(rnd()<MUT)p->p[i].op=rnd()<DRAWP?ri(6):BLANK; if(rnd()<MUT*.2)p->p[i].d=ri(4); if(rnd()<MUT*.2)p->p[i].s=ri(8); } if(rnd()<MUT*.2)p->p[i].d=ri(4); if(rnd()<MUT*.2)p->p[i].s=ri(8); }
  if(p->len<CAPL&&rnd()<MUT*.15){ int a=ri(p->len+1); memmove(p->p+a+1,p->p+a,(p->len-a)*sizeof(Ins)); p->p[a]=drawIns(); p->len++; } if(p->len>1&&rnd()<MUT*.08){ int a=ri(p->len); memmove(p->p+a,p->p+a+1,(p->len-a-1)*sizeof(Ins)); p->len--; }
  if(rnd()<MIND)p->p[ri(p->len)].op=rnd()<DRAWP?ri(6):BLANK; }
static void born(int i,const Prog*g,int cx,int cy,int tag){ Cr*a=&c[i]; memset(a,0,sizeof*a); a->g=*g; a->cx=(cx+G)%G; a->cy=(cy+G)%G; a->tag=tag; a->ic=0; }
static int cmpi(const void*a,const void*b){ double x=c[*(int*)a].inc,y=c[*(int*)b].inc; return x<y?1:x>y?-1:0; }
static void tick(int births){ now++; memset(head,-1,sizeof head); for(int i=0;i<P;i++){ if(rnd()<.1){ c[i].cx=(c[i].cx+ri(3)-1+G)%G; c[i].cy=(c[i].cy+ri(3)-1+G)%G; } int k=c[i].cy*G+c[i].cx; nxt[i]=head[k]; head[k]=i; } int o0=ri(P); for(int q=0;q<P;q++){ int i=(q+o0)%P; run(i); c[i].age++; }
  if(!births)return; static int ord[MAXP]; int n=0,dead[MAXP],nd=0,on=(LIFE*3)/8; double hz=1.0/(LIFE-on); for(int i=0;i<P;i++) if(c[i].age>on&&rnd()<hz)dead[nd++]=i; for(int i=0;i<P;i++){ if(c[i].cool>0)c[i].cool--; int d=0; for(int q=0;q<nd;q++) if(dead[q]==i)d=1; if(!d&&c[i].age>=2&&c[i].cool==0)ord[n++]=i; }
  qsort(ord,n,sizeof(int),cmpi); for(int q=0;q<nd&&q<n;q++){ Prog g=c[ord[q]].g; mutate(&g); int p=ord[q]; c[p].cool=LIFE/4; born(dead[q],&g,c[p].cx+ri(3)-1,c[p].cy+ri(3)-1,c[p].tag); } }
static void fresh(void){ memset(T,0,sizeof(Pool)<<TB); memset(gh,0,sizeof gh); now=0; zE=12; nNew=nPaid=nOut=nDeep=nRef=nTriv=nStep=nRun=nFull=0; sumPay=0; }
static double contest(const Prog*A,const Prog*B,int eq,int ticks){ fresh(); int e0=EQS; EQS=eq; for(int i=0;i<P;i++)born(i,(i&1)?&B[ri(P)]:&A[ri(P)],ri(G),ri(G),i&1); for(int t=0;t<8;t++)tick(0); for(int i=0;i<P;i++)c[i].tot=0; for(int t=0;t<ticks;t++)tick(0); double s[2]={0,0}; for(int i=0;i<P;i++)s[c[i].tag]+=c[i].tot; EQS=e0; return s[1]/s[0]; }
static void show(const Prog*g){ for(int i=0;i<g->len;i++)putchar(OPC[g->p[i].op]); }
int main(int n,char**v){ int SEED=1,TICKS=2000,TEN=10,CT=1,KNOCK=0; for(int i=1;i<n;i++){ char*e=strchr(v[i],'='); if(!e)continue; *e=0; double x=atof(e+1);
#define K(N) else if(!strcmp(v[i],#N))N=x;
  if(0){} K(SEED) K(P) K(G) K(TICKS) K(LIFE) K(STEPX) K(CAPL) K(DEAF) K(EQS) K(MUT) K(MIND) K(DRAWP) K(CT) K(FR) K(REF) K(KNOCK) else { fprintf(stderr,"? %s\n",v[i]); return 1; } }
  rs=SEED*7919ull; T=calloc(1u<<TB,sizeof(Pool)); k5=calloc(1<<20,4); v5=calloc(1<<20,1); FILE*f=fopen("sz4.bin","rb"); if(!f||fread(SZ4,1,65536,f)!=65536){ fprintf(stderr,"sz4.bin\n"); return 1; } fclose(f);
  for(int v0=0;v0<8;v0++)for(int x=0;x<NW;x++)inw[v0][x]=v0<5?VM[v0]:((x>>(v0-5))&1?~0u:0);
  { double s=0; for(int q=0;q<300;q++){ u32 w[8]; for(int x=0;x<8;x++)w[x]=r32(); s+=osz(w,8,0); } fprintf(stderr,"random 8-input table grades %.0f (engine 234)\n",s/300); }
  Prog F={.len=8}; Ins f0[8]={{IN,0,0},{COPY,0,1},{IN,0,0},{READ,0,1},{NAND,1,0},{OUT,1,0},{NAND,0,1},{OUT,0,0}}; memcpy(F.p,f0,sizeof f0); fresh(); for(int i=0;i<P;i++)born(i,&F,ri(G),ri(G),0);
  static Prog S[11][MAXP]; for(int i=0;i<P;i++)S[0][i]=c[i].g; for(int z=1;z<=TEN;z++){ for(int t=0;t<TICKS/TEN;t++)tick(1); double L=0; int best=0; for(int i=0;i<P;i++){ L+=c[i].g.len; S[z][i]=c[i].g; if(c[i].inc>c[best].inc)best=i; }
    printf("%5d len %4.1f paid/step %.3f payE %.1f new/run %5.1f deep/run %5.1f new/paid %.2f out %.2f ref %.2f  ",now,L/P,(double)nPaid/nStep,zE,(double)nNew/nRun,(double)nDeep/nRun,(double)nNew/nPaid,(double)nOut/nStep,(double)nRef/nOut); show(&c[best].g); putchar('\n'); fflush(stdout); nNew=nPaid=nOut=nDeep=nRef=nTriv=nStep=nRun=0; }
  if(CT){ printf("over the tenth before (own steps):"); for(int z=2;z<=TEN;z++)printf(" %.2f",contest(S[z-1],S[z],0,12)); printf("\nover the tenth before (160 steps): "); for(int z=2;z<=TEN;z++)printf(" %.2f",contest(S[z-1],S[z],160,12)); printf("\nlast over each (160 steps):        "); for(int z=0;z<TEN;z++)printf(" %.2f",contest(S[z],S[TEN],160,12)); putchar('\n'); }
  return 0; }
