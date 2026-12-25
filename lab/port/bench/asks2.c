// lab/port/bench/asks2.c (#705): asks.c with functions of many inputs (NI, SW) and own outputs readable (REUSE). Compile -DSW=4 for eight inputs, -DSW=16 for 1,024 points.
// lab/port/bench/asks.c (#701): A WORLD THAT ASKS. Creatures cannot hear each other: a function has to be computed by the creature's OWN program, from the bare inputs, so what they know is in what they inherit.
// The world pays for particular functions (its "asks"), each a pool shared by everyone who can compute it. When enough creatures can do two things, the world asks for the two put together (NAND of two mastered functions).
// Level of an ask = 1 + the higher level of its parts (a bare input is 0). Oldest mastered asks leave when the list is full.
//   MODE=0 as above   1 pay dealt to random creatures (drift control)   2 new asks are composed from functions nobody has shown they can do (random depth-matched, no stepping stones)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
#define MAXL 4096
#define MAXP 4096
#define MAXA 1024
typedef uint32_t u32; typedef uint64_t u64;
#ifndef SW
#define SW 4
#endif
typedef struct{ u64 w[SW]; } W;   // SW x 64 bits. SW=4 with NI<=8: the whole truth table of a function of eight inputs. Else: its values at SW x 64 points of a space of NI inputs, drawn once at random (asks2.c, #705)
static u64 rs; static inline u32 r32(void){ rs+=0x9E3779B97F4A7C15ull; u64 z=rs; z=(z^(z>>30))*0xBF58476D1CE4E5B9ull; z=(z^(z>>27))*0x94D049BB133111EBull; return (u32)(z>>32); }
static inline double rnd(void){ return r32()/4294967296.0; } static inline int ri(int n){ return (int)(((u64)r32()*n)>>32); }
static inline u64 hs(W x){ u64 h=0x243F6A8885A308D3ull; for(int i=0;i<SW;i++){ h=(h^x.w[i])*0xBF58476D1CE4E5B9ull; h^=h>>29; } h*=0x94D049BB133111EBull; return h^(h>>30); }
static inline W nnd(W x,W y){ W z; for(int i=0;i<SW;i++)z.w[i]=~(x.w[i]&y.w[i]); return z; }
enum{IN,NAND,COPY,OUT,BLANK,SELF}; static int REUSE=0;   /* REUSE=1: a sixth op reads back a function this creature has already put out in this run (by how many outputs ago), so one skill can stand on another */
typedef struct{ uint8_t op,d,s,t; } Ins; typedef struct{ Ins p[MAXL]; short len; float mu; } Prog;
typedef struct{ Prog g; u64 can[MAXA/64]; int ncan,age,tag; double inc; } Cr;
typedef struct{ u64 h; W w; int gr,lev,born,parts,on,mastAt; } Ask;
static Cr *c,*nc; static Ask A[MAXA]; static W V[256]; static int P=1000,R=8,M=64,CAPL=200,MODE=0,NI=8,STRICT=0; static double MU=.004,INS=.02,DEL=.02,DUP=.005,MAST=.1,COST=.0005,TOPLEV=0,TH=.02,B=0,TRUNC=0; static int TOUR=0; /* #706: TOUR=t: a parent is the most able of t drawn at random, no noise: the engine's askPick */ static double RAR=0; /* #706: pay for an ask = level x (its share of the living + TH)^-RAR: 0 adds up whatever others do, 1 is a pool shared by all who do it */ static int SHUFR=0; /* the control: each ask takes the share of another, dealt again every EV generations, so pay is as uneven and nothing depends on rarity */ static double SMU=0; /* #707: SMU>0: each creature inherits its own copying error, a multiple of MU, changed at each birth by exp(SMU x a normal draw), no drift up or down */ static int SMUA=0; /* the gene scales insertions, deletions and duplications too: a creature can then stop changing altogether */ static int SMUX=0; /* the control: the gene is carried and changes, and copying goes on at MU */ static int UP=0; /* #709: UP=1: the world asks only for functions of a higher grade than both of the parts it puts together; needs sz4.bin */ static int PAYG=0; /* an ask pays its grade, not its level */ static double SDN=0; /* SDN: ranking noise, the sd of log income that is not skill */ static double ZW=0; /* ZW>0: income = exp(ZW x how many standard deviations a creature's levels stand above the living mean), so skill and noise keep one ratio at any size */ static int OLDG=0; /* an ask nobody has met for OLDG generations is dropped (0: never), or the unmet ones fill the list and nothing new is asked */ static int EV=10,FOUND=1; /* TRUNC: parents drawn evenly from the best share (the engine ranks births by income); EV: generations between looks at what is mastered */ /* TH: crowding (a pool is lev/(share+TH)); B>0: pay multiplies, exp(B x sum) */ static int nMast=0,nAskEver=0,now=0;
static struct{ u64 h; int lev; } LV[1<<20]; static int *lvAt(u64 h){ u32 i=h>>44; while(LV[i].h&&LV[i].h!=h)i=(i+1)&((1<<20)-1); if(!LV[i].h)return NULL; return &LV[i].lev; } static void lvPut(u64 h,int l){ u32 i=h>>44; while(LV[i].h&&LV[i].h!=h)i=(i+1)&((1<<20)-1); if(!LV[i].h){ LV[i].h=h; LV[i].lev=l; } }
static void eval(Cr*a){ W r[16]; static W ou[MAXL]; int no=0; memset(r,0,sizeof r); memset(a->can,0,sizeof a->can); a->ncan=0; for(int i=0;i<a->g.len;i++){ Ins q=a->g.p[i]; switch(q.op){ case IN: r[q.d%R]=V[(NI>16?q.s*16+q.t:q.s)%NI]; break; case SELF: if(no>0)r[q.d%R]=ou[no-1-(q.s*16+q.t)%no]; break; case NAND: r[q.d%R]=nnd(r[q.s%R],r[q.t%R]); break; case COPY: r[q.d%R]=r[q.s%R]; break;
    case OUT:{ if(REUSE)ou[no++]=r[q.d%R]; u64 h=hs(r[q.d%R]); for(int k=0;k<M;k++) if(A[k].on&&A[k].h==h&&!(a->can[k>>6]>>(k&63)&1)){ a->can[k>>6]|=1ull<<(k&63); a->ncan++; } break; } default: break; } } }
static Ins drawI(void){ Ins q; q.op=ri(5+REUSE); q.d=ri(16); q.s=ri(16); q.t=ri(16); return q; }
static double gauss(void){ return sqrt(-2*log(rnd()+1e-12))*cos(6.2831853*rnd()); }
static void cpy(Cr*d,const Cr*s){ memcpy(d->g.p,s->g.p,s->g.len*sizeof(Ins)); d->g.len=s->g.len; d->g.mu=s->g.mu; memcpy(d->can,s->can,sizeof s->can); d->ncan=s->ncan; d->age=s->age; d->tag=s->tag; d->inc=s->inc; }
static void mutate(Prog*p){ double m=MU, e=1; if(SMU>0){ p->mu*=exp(SMU*gauss()); if(p->mu*MU>.05)p->mu=.05/MU; if(!SMUX){ m=MU*p->mu; if(SMUA)e=p->mu; } } for(int i=0;i<p->len;i++) if(rnd()<m*4){ int k=ri(4); if(k==0)p->p[i].op=ri(5+REUSE); else if(k==1)p->p[i].d=ri(16); else if(k==2)p->p[i].s=ri(16); else p->p[i].t=ri(16); }
  if(p->len<CAPL&&rnd()<INS*e){ int a=ri(p->len+1); memmove(p->p+a+1,p->p+a,(p->len-a)*sizeof(Ins)); p->p[a]=drawI(); p->len++; } if(p->len>1&&rnd()<DEL*e){ int a=ri(p->len); memmove(p->p+a,p->p+a+1,(p->len-a-1)*sizeof(Ins)); p->len--; }
  if(rnd()<DUP*e){ int l=1+ri(p->len<12?p->len:12), f=ri(p->len-l+1), a=ri(p->len+1); if(p->len+l<=CAPL){ Ins t[12]; memcpy(t,p->p+f,l*sizeof(Ins)); memmove(p->p+a+l,p->p+a,(p->len-a)*sizeof(Ins)); memcpy(p->p+a,t,l*sizeof(Ins)); p->len+=l; } } }
static int gradeW(W x); static int gradeOk(void); static int gokF=-1;
static int known(u64 h){ return lvAt(h)!=NULL; }
static W MW[1<<14]; static int ML[1<<14], MG[1<<14], nM=0;   // everything ever mastered
static int addAsk(W w,int lev){ W z; memset(&z,0,sizeof z); u64 h=hs(w); if(known(h)||!memcmp(&w,&z,sizeof w))return 0; W n=nnd(w,w); if(!memcmp(&n,&z,sizeof n))return 0; int k=-1; for(int i=0;i<M;i++) if(!A[i].on){ k=i; break; } if(k<0){ int b=-1; for(int i=0;i<M;i++) if(A[i].mastAt>0&&(b<0||A[i].mastAt<A[b].mastAt))b=i; if(b<0)return 0; k=b; }
  A[k]=(Ask){.h=h,.w=w,.gr=gokF>0?gradeW(w):0,.lev=lev,.born=now,.on=1,.mastAt=0}; lvPut(h,lev); nAskEver++; for(int i=0;i<P;i++)c[i].can[k>>6]&=~(1ull<<(k&63)); return 1; }
static void grow(void){ int cnt[MAXA]={0}; for(int i=0;i<P;i++)for(int k=0;k<M;k++)cnt[k]+=c[i].can[k>>6]>>(k&63)&1; int add=0; for(int k=0;k<M;k++) if(A[k].on&&!A[k].mastAt&&cnt[k]>=MAST*P){ A[k].mastAt=now; nMast++; if(nM<(1<<14)){ MW[nM]=A[k].w; MG[nM]=A[k].gr; ML[nM++]=A[k].lev; } if(A[k].lev>TOPLEV)TOPLEV=A[k].lev; add++; }
  if((UP||PAYG)&&gokF<0){ gokF=gradeOk(); if(!gokF){ fprintf(stderr,"sz4.bin?\n"); exit(1); } } int open=0; int ch=0;  if(OLDG>0)for(int k=0;k<M;k++) if(A[k].on&&!A[k].mastAt&&now-A[k].born>OLDG){ A[k].on=0; ch=1; for(int i=0;i<P;i++)c[i].can[k>>6]&=~(1ull<<(k&63)); } for(int k=0;k<M;k++)open+=A[k].on&&!A[k].mastAt; for(int t=0;t<(UP?6000:400)&&open<M/2;t++){ W x,y; int lx,ly,gx=0,gy=0; if(MODE==2&&nM>0){ x=V[ri(NI)]; lx=0; int d=1+ri((int)TOPLEV+1); for(int q=0;q<d;q++){ W y2=rnd()<.5?V[ri(NI)]:nnd(V[ri(NI)],V[ri(NI)]); x=nnd(x,y2); lx++; } y=V[ri(NI)]; ly=0; }
      else { int a=ri(nM+NI), b=MODE==3?ri(NI):ri(nM+NI); /* MODE 3: one step beyond: something mastered and one bare input (or, half the time, its complement) */ if(nM>40&&a>=NI&&rnd()<.7)a=NI+nM-1-ri(40); x=a<NI?V[a]:MW[a-NI]; lx=a<NI?0:ML[a-NI]; y=b<NI?V[b]:MW[b-NI]; ly=b<NI?0:ML[b-NI]; gx=a<NI?0:MG[a-NI]; gy=b<NI?0:MG[b-NI]; } if(MODE==3&&rnd()<.5)y=nnd(y,y); if(UP){ int g=gradeW(nnd(x,y)); if(g<=(gx>gy?gx:gy))continue; } if(addAsk(nnd(x,y),1+(lx>ly?lx:ly))){ open++; ch=1; } }
  if(ch||add)for(int i=0;i<P;i++)eval(&c[i]); }
static void pays(void){ int cnt[MAXA]={0}; for(int i=0;i<P;i++)for(int k=0;k<M;k++)cnt[k]+=c[i].can[k>>6]>>(k&63)&1; static double wt[MAXA]; static int pm[MAXA]; if(TOUR>0){ if(SHUFR&&(now%EV==1||EV==1)){ int on[MAXA],n=0; for(int k=0;k<M;k++){ pm[k]=k; if(A[k].on&&cnt[k]>0)on[n++]=k; } for(int q=n-1;q>0;q--){ int j=ri(q+1), t=pm[on[q]]; pm[on[q]]=pm[on[j]]; pm[on[j]]=t; } }
    for(int k=0;k<M;k++)wt[k]=A[k].on?(PAYG?A[k].gr:A[k].lev)*pow(cnt[SHUFR?pm[k]:k]/(double)P+TH,-RAR):0; for(int i=0;i<P;i++){ double g=0; for(int f=0;f<=(M-1)>>6;f++){ u64 v=c[i].can[f]; while(v){ int k=f*64+__builtin_ctzll(v); v&=v-1; g+=wt[k]; } } c[i].inc=g; } return; }
  for(int i=0;i<P;i++){ double g=0; for(int k=0;k<M;k++) if(A[k].on&&(c[i].can[k>>6]>>(k&63)&1))g+=A[k].lev/(cnt[k]/(double)P+TH)*(TH/(1+TH)>.5?TH:1); c[i].inc=B>0?exp(B*g):.05+g/100; c[i].inc*=exp(-COST*c[i].g.len); if(ZW>0)c[i].inc=g; } if(ZW>0){ double m=0,v=0; for(int i=0;i<P;i++)m+=c[i].inc; m/=P; for(int i=0;i<P;i++)v+=(c[i].inc-m)*(c[i].inc-m); v=sqrt(v/P); for(int i=0;i<P;i++)c[i].inc=exp(v>0?ZW*(c[i].inc-m)/v:0); } }
static int byInc(const void*a,const void*b){ double x=c[*(int*)a].inc,y=c[*(int*)b].inc; return x<y?1:x>y?-1:0; }
static void gen(void){ static double cum[MAXP]; double s=0; if(TOUR>0){ for(int i=0;i<P;i++){ int b=ri(P); if(MODE!=1)for(int q=1;q<TOUR;q++){ int j=ri(P); if(c[j].inc>c[b].inc)b=j; } cpy(&nc[i],&c[b]); mutate(&nc[i].g); eval(&nc[i]); } Cr*t=c; c=nc; nc=t; return; } if(TRUNC>0&&MODE!=1){ static int o[MAXP]; for(int i=0;i<P;i++){ o[i]=i; if(SDN>0)c[i].inc*=exp(SDN*sqrt(-2*log(rnd()+1e-12))*cos(6.2831853*rnd())); } for(int i=P-1;i>0;i--){ int j=ri(i+1),t=o[i]; o[i]=o[j]; o[j]=t; } qsort(o,P,sizeof(int),byInc); int k=P*TRUNC; if(k<1)k=1; for(int i=0;i<P;i++){ cpy(&nc[i],&c[o[ri(k)]]); mutate(&nc[i].g); eval(&nc[i]); } Cr*t=c; c=nc; nc=t; return; } for(int i=0;i<P;i++){ s+=MODE==1?1:c[i].inc; cum[i]=s; } for(int i=0;i<P;i++){ double x=rnd()*s; int lo=0,hi=P-1; while(lo<hi){ int m=(lo+hi)/2; if(cum[m]<x)lo=m+1; else hi=m; } cpy(&nc[i],&c[lo]); mutate(&nc[i].g); eval(&nc[i]); } Cr*t=c; c=nc; nc=t; }
// GRADE of a function of eight inputs, from its truth table alone (bench.c's copy of the engine's taskSz5Raw and oSz): how hard the FUNCTION is, where TALLEST is how much of a program one ask leans on. A coin-flip table grades 234.
#if SW==4
static uint8_t SZ4[65536];
static u32 *k5; static uint8_t *v5;
static u32 cmp5(u32 F,int p){ u32 o=0; int k=0; for(int b=0;b<32;b++) if(!((b>>p)&1)){ o|=((F>>b)&1u)<<k; k++; } return o; }
static int sz5raw(u32 F);
static inline int sz5(u32 F){ u32 h=(F*0x9E3779B1u)>>12; if(v5[h]&&k5[h]==F)return v5[h]-1; int z=sz5raw(F); k5[h]=F; v5[h]=z+1; return z; }
static int osz(const u32*f,int m,u32 neg){ if(m==5){ u32 x=f[0]^neg; return x==0?-1:x==0xFFFFFFFFu?-2:sz5(x); } int h=1<<(m-6); if(!memcmp(f,f+h,h*4))return osz(f,m-1,neg);
  int a=osz(f,m-1,neg), b=osz(f+h,m-1,neg); if(a<0&&b<0)return a==-1?0:1; if(a==-1)return b+4; if(b==-1)return a+5; if(a==-2)return 1+osz(f+h,m-1,~neg); if(b==-2)return 2+osz(f,m-1,~neg); return a+b+4; }
#include "sz5raw.h"
static int gradeW(W x){ u32 f[8]; for(int i=0;i<4;i++){ f[2*i]=(u32)x.w[i]; f[2*i+1]=(u32)(x.w[i]>>32); } int z=osz(f,8,0), n=osz(f,8,0xFFFFFFFFu); return z<n?z:n; }
static int gradeOk(void){ k5=calloc(1<<20,4); v5=calloc(1<<20,1); FILE*f=fopen("sz4.bin","rb"); int ok=f&&fread(SZ4,1,65536,f)==65536; if(f)fclose(f); return ok; }
#endif
int main(int n,char**v){ int SEED=1,GENS=20000,TEN=10; for(int i=1;i<n;i++){ char*e=strchr(v[i],'='); if(!e)continue; *e=0; double x=atof(e+1);
#define K(N) else if(!strcmp(v[i],#N))N=x;
  if(0){} K(SEED) K(P) K(R) K(M) K(CAPL) K(MODE) K(NI) K(REUSE) K(TOUR) K(UP) K(PAYG) K(SMU) K(SMUX) K(SMUA) K(RAR) K(SHUFR) K(MU) K(INS) K(DEL) K(DUP) K(MAST) K(COST) K(TH) K(B) K(TRUNC) K(EV) K(FOUND) K(SDN) K(OLDG) K(ZW) K(GENS) else return 1; }
  rs=SEED*7919ull; c=calloc(MAXP,sizeof(Cr)); nc=calloc(MAXP,sizeof(Cr)); for(int i=0;i<NI;i++){ W w; if(SW==4&&NI<=8){ for(int x=0;x<4;x++){ u64 z=0; for(int b=0;b<64;b++) if(((x*64+b)>>i)&1)z|=1ull<<b; w.w[x]=z; } } else { static u64 z=0x452821E638D01377ull; for(int x=0;x<SW;x++){ z^=z<<13; z^=z>>7; z^=z<<17; w.w[x]=z; } } V[i]=w; lvPut(hs(w),0); }
  Prog F={.len=6}; for(int i=0;i<6;i++)F.p[i]=drawI(); if(FOUND){ F.len=4; F.p[0]=(Ins){IN,0,0,0}; F.p[1]=(Ins){IN,1,1,0}; F.p[2]=(Ins){NAND,2,0,1}; F.p[3]=(Ins){OUT,2,0,0}; } for(int i=0;i<P;i++){ c[i].g=F; c[i].g.mu=1; c[i].tag=i; eval(&c[i]); } grow();
  for(int z=1;z<=TEN;z++){ for(int t=0;t<GENS/TEN;t++){ now++; pays(); gen(); if(now%EV==0)grow(); } double L=0,nc2=0; int hi=0; int cnt[MAXA]={0}; for(int i=0;i<P;i++){ L+=c[i].g.len; nc2+=c[i].ncan; for(int k=0;k<M;k++)cnt[k]+=c[i].can[k>>6]>>(k&63)&1; } double lv=0; int nl=0; for(int k=0;k<M;k++) if(cnt[k]>P*.1){ lv+=A[k].lev; nl++; if(A[k].lev>hi)hi=A[k].lev; }
    // working length: instructions whose loss changes what the best can do
    int b=0; for(int i=0;i<P;i++) if(c[i].inc>c[b].inc)b=i; static Cr q; int wk=0; static int need[MAXA]; memset(need,0,sizeof need); for(int j=0;j<c[b].g.len;j++){ q=c[b]; q.g.p[j].op=BLANK; eval(&q); int lost=0; for(int k=0;k<M;k++) if((c[b].can[k>>6]>>(k&63)&1)&&!(q.can[k>>6]>>(k&63)&1)){ need[k]++; lost=1; } wk+=lost; } eval(&c[b]); int tall=0; double nd=0; for(int k=0;k<M;k++){ if(need[k]>tall)tall=need[k]; nd+=need[k]; }
    double lm=0,wb=0; for(int i=0;i<P;i++){ lm+=log(c[i].g.mu>0?c[i].g.mu:1); wb+=c[i].g.len*4*MU*(SMU>0&&!SMUX?c[i].g.mu:1); } int gb=0; double gm=0; int gt=0; int un1=0; for(int k=0;k<M;k++)un1+=cnt[k]>=P*.01;
    /* #706: lineages: everyone was given a number at the last report; how many numbers are left (effective, 1/sum p^2), and how different are the two largest: asks a tenth of one line does and the other does not */
    double ef=0; int nt=0, t1=-1,t2=-1; static int tc[MAXP]; memset(tc,0,sizeof tc); for(int i=0;i<P;i++)tc[c[i].tag]++; for(int i=0;i<P;i++) if(tc[i]>0){ ef+=(double)tc[i]*tc[i]; nt+=tc[i]>=P*.05; if(t1<0||tc[i]>tc[t1]){ t2=t1; t1=i; } else if(t2<0||tc[i]>tc[t2])t2=i; } ef=(double)P*P/ef;
    int s1=t1>=0?tc[t1]:0, s2=t2>=0?tc[t2]:0; int o1=0,o2=0,bo=0; if(s2>=P*.05)for(int k=0;k<M;k++){ int a1=0,a2=0; for(int i=0;i<P;i++) if(c[i].can[k>>6]>>(k&63)&1){ a1+=c[i].tag==t1; a2+=c[i].tag==t2; } int x=a1*2>=s1, y=a2*2>=s2; o1+=x&&!y; o2+=y&&!x; bo+=x&&y; }
#if SW==4
    static int gok=-1; if(gok<0)gok=gokF>0?1:gradeOk(); if(gok&&NI==8){ for(int k=0;k<M;k++) if(c[b].can[k>>6]>>(k&63)&1){ int z=gradeW(A[k].w); gm+=z; if(z>gb)gb=z; } gm/=c[b].ncan>0?c[b].ncan:1; for(int k=0;k<M;k++) if(cnt[k]>P*.1){ int z=gradeW(A[k].w); if(z>gt)gt=z; } }
#endif
    printf("%7d mastered %5d top level %3.0f | now done by a tenth: %2d asks, mean level %.1f, top %d | a creature does %.1f, length %.0f, best working %d | instructions one ask needs: mean %.1f, tallest %d | done by 1%%: %d | lines left %.2f, over 5%%: %d, two largest %d %d do alone %d %d both %d | copying error x%.3f, wrong a birth %.2f | grade: mean %.1f, hardest %d, hardest done by a tenth %d\n",now,nMast,TOPLEV,nl,nl?lv/nl:0,hi,nc2/P,L/P,wk,nd/(c[b].ncan>0?c[b].ncan:1),tall,un1,ef,nt,s1,s2,o1,o2,bo,exp(lm/P),wb/P,gm,gb,gt); fflush(stdout); for(int i=0;i<P;i++)c[i].tag=i; }
  return 0; }
