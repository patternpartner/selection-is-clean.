// #739: THE PREDICTION GAME OF #694 (model2.js) AT THE CIRCUITS' HORIZON. Matching pennies between programs whose one-bit registers last through a match; 32 lanes. Two lines are bred apart in one run; each is also played against 160 strangers never bred on.
//   gcc -O3 -march=native -o bench-penny penny.c ; SEED=1 P=200 GENS=6000 REG=16 CAP=400 HOF=.5 ./bench-penny
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint8_t u8; typedef uint32_t u32; typedef struct { int n, ref; u8 *c; } Pr;
static u32 h; static double rnd(void){ h+=0x6D2B79F5u; u32 t=(h^(h>>15))*(1|h); t=(t+((t^(t>>7))*(61|t)))^t; return ((t^(t>>14)))/4294967296.0; } static int ri(int n){ return (int)(rnd()*n); }
static u32 s0=1; static inline u32 r32(void){ s0^=s0<<13; s0^=s0>>17; s0^=s0<<5; return s0*2654435761u; } static inline u32 noise(void){ return r32()&r32()&r32()&r32()&r32()&r32(); }
static double ev(const char*k,double d){ const char*s=getenv(k); return s?atof(s):d; } static int REG, CAP, R, P, G; static double HOF;
static Pr* mk(int n){ Pr*p=malloc(sizeof(Pr)); p->n=n; p->ref=1; p->c=malloc(3*n+3); return p; } static Pr* keep(Pr*p){ p->ref++; return p; } static void drop(Pr*p){ if(p&&--p->ref==0){ free(p->c); free(p); } }
static void ins(u8*c){ c[0]=ri(4); c[1]=ri(REG); c[2]=ri(REG); }
static inline u32 run(const Pr*p,u32*g,u32 role,u32 pm,u32 om){ u32 mv=0; const u32 in[4]={role,pm,om,~0u}; const u8*c=p->c,*e=c+3*p->n; for(;c<e;c+=3){ const int d=c[1], s=c[2]; switch(c[0]){ case 0: g[d]=~(g[d]&g[s]); break; case 1: g[d]=g[s]; break; case 2: g[d]=in[s&3]; break; default: mv=g[s]; } } return mv; }
static double match(const Pr*a,const Pr*b){ u32 ga[32]={0}, gb[32]={0}, x=r32(), y=r32(); int w=0; for(int r=0;r<R;r++){ u32 nx=run(a,ga,0,y,x)^noise(), ny=run(b,gb,~0u,x,y)^noise(); x=nx; y=ny; if(r>=8)w+=__builtin_popcount(~(x^y)); } return w/(32.0*(R-8)); }
static Pr* mut(const Pr*p){ double u=rnd(); int n=p->n; if(u<.5){ Pr*q=mk(n); memcpy(q->c,p->c,3*n); int i=ri(n), k=ri(3); q->c[3*i+k]=k?ri(REG):ri(4); return q; }
  if(u<.7&&n<CAP){ Pr*q=mk(n+1); int i=ri(n+1); memcpy(q->c,p->c,3*i); ins(q->c+3*i); memcpy(q->c+3*i+3,p->c+3*i,3*(n-i)); return q; }
  if(u<.88&&n>2){ Pr*q=mk(n-1); int i=ri(n); memcpy(q->c,p->c,3*i); memcpy(q->c+3*i,p->c+3*i+3,3*(n-i-1)); return q; }
  int l=1+ri(6), a=ri(n); if(a+l>n)l=n-a; if(n+l>CAP)l=0; Pr*q=mk(n+l); int i=ri(n+1); memcpy(q->c,p->c,3*i); memcpy(q->c+3*i,p->c+3*a,3*l); memcpy(q->c+3*i+3*l,p->c+3*i,3*(n-i)); return q; }
#define NS 100
static Pr *panel[160], *snap[2][10][NS]; static double vs(Pr**A,int na,Pr**B,int nb,int n){ double w=0; for(int q=0;q<n;q++){ Pr*x=A[ri(na)],*y=B[ri(nb)]; w+=q&1?match(x,y):1-match(y,x); } return w/n; }
static double *key; static int cmp(const void*a,const void*b){ double x=key[*(int*)a], y=key[*(int*)b]; return x<y?1:x>y?-1:0; }
static void line(int L){ Pr**pop=malloc(P*sizeof(Pr*)); double*sc=malloc(P*sizeof(double)),*age=malloc(P*sizeof(double)); int*ord=malloc(P*sizeof(int)), na=0, ca=1024, D=P/10; Pr**arch=malloc(ca*sizeof(Pr*)); for(int i=0;i<P;i++){ pop[i]=mk(6); for(int k=0;k<6;k++)ins(pop[i]->c+3*k); sc[i]=.5; age[i]=0; }
  for(int g=1;g<=G;g++){ for(int t=0;t<10;t++){ for(int i=0;i<P;i++){ if(HOF>0&&na&&rnd()<HOF){ Pr*o=arch[ri(na)]; double m=rnd()<.5?match(pop[i],o):1-match(o,pop[i]); sc[i]=sc[i]*.8+.2*m; age[i]++; continue; } int j=ri(P); if(j==i)continue; double m=match(pop[i],pop[j]); sc[i]=sc[i]*.8+.2*m; sc[j]=sc[j]*.8+.2*(1-m); age[i]++; }
      int m=0; for(int i=0;i<P;i++)if(age[i]>=3)ord[m++]=i; key=sc; qsort(ord,m,sizeof(int),cmp); if(m>D)m=D; if(!m)continue; for(int q=0;q<D;q++){ Pr*p=pop[ord[q%m]]; int d=ri(P); keep(p); if(HOF>0&&rnd()<.02){ if(na==ca)arch=realloc(arch,(ca*=2)*sizeof(Pr*)); arch[na++]=keep(p); } Pr*c=rnd()<.3?mut(p):keep(p); drop(pop[d]); pop[d]=c; sc[d]=.5; age[d]=0; drop(p); } }
    if(g%(G/10)==0)for(int q=0;q<NS;q++)snap[L][g/(G/10)-1][q]=keep(pop[ri(P)]); } }
int main(){ int SEED=ev("SEED",1); P=ev("P",200); G=ev("GENS",6000); REG=ev("REG",16); CAP=ev("CAP",400); R=ev("ROUNDS",48); HOF=ev("HOF",.5); h=SEED*2654435761u; s0=SEED*7919u+1;
  for(int q=0;q<100;q++){ panel[q]=mk(20); for(int k=0;k<20;k++)ins(panel[q]->c+3*k); } for(int q=100;q<160;q++){ int l=1+ri(4), n=0; Pr*p=mk(l+3); for(int k=l;k>0;k--){ p->c[3*n]=1; p->c[3*n+1]=k; p->c[3*n+2]=k-1; n++; } p->c[3*n]=2; p->c[3*n+1]=0; p->c[3*n+2]=1+ri(2); n++; if(rnd()<.5){ memset(p->c+3*n,0,3); n++; } p->c[3*n]=3; p->c[3*n+1]=0; p->c[3*n+2]=l<REG-1?l:REG-1; n++; p->n=n; panel[q]=p; }
  line(0); line(1); printf("SEED %d HOF %g GENS %d REG %d CAP %d\n",SEED,HOF,G,REG,CAP); for(int L=0;L<2;L++){ printf(" line %d length",L); for(int t=0;t<10;t++){ double a=0; for(int q=0;q<NS;q++)a+=snap[L][t][q]->n; printf(" %.0f",a/NS); } printf("\n  strangers"); for(int t=0;t<10;t++)printf(" %.3f",vs(snap[L][t],NS,panel,160,4000)); printf("\n  the other line's tenths 4-6"); for(int t=0;t<10;t++){ double w=0; for(int k=3;k<6;k++)w+=vs(snap[L][t],NS,snap[1-L][k],NS,2000)/3; printf(" %.3f",w); } printf("\n"); } return 0; }
