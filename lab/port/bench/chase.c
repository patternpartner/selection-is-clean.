// #783: BODIES STEERED BY EVOLVED FUNCTIONS, WHERE ONE KIND CAN CATCH ANOTHER.   gcc -O3 -march=native -o bench-chase chase.c -lm;  ./bench-chase SEED=1 T=2000000
// N creatures on a torus. Each is steered by its own circuit (NANDs, inherited with errors): 16 inputs in (what is near and where, five bits of its own memory), 8 bits out (left, right, go, five of memory). A takes B when B, of another kind, is close in front of A and A is not in front of B: from behind or the side, never face to face.
// B dies and A has a point. Everyone dies of age too. The dead are replaced at once by a child of the best of K living by points a tick of life, born beside its parent. A kind is a tag, passed on, drawn anew once in 1/TM births.
// ANY=1: tags give no safety, anyone can take anyone (with ANY=0 the commonest tag takes the world and nobody is taken any more).
// Prints: takes a tick, kinds, circuit length, gates that matter; then the contests: a sample of the living at each tenth, against each earlier tenth's and against a separately bred line's (strangers), no births by merit, takes by one over takes by the other.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
typedef uint32_t u32; typedef uint64_t u64; typedef uint16_t u16;
#define MN 2048
#define GM 400
static double SEED=1,T=1000000,N=900,K=3,MU=2,INS=.4,TM=.01,AGE=1500,RS=70,RC=11,SHUF=0,CTR=4000,TEN=10,CAP=300,TURN=.35,V=1.6,MEM=5,ANY=0,OTH=0,KINS=1;
typedef struct{ const char*n; double*v; } Kn; static Kn ks[]={{"SEED",&SEED},{"T",&T},{"N",&N},{"K",&K},{"MU",&MU},{"INS",&INS},{"TM",&TM},{"AGE",&AGE},{"RS",&RS},{"RC",&RC},{"SHUF",&SHUF},{"CTR",&CTR},{"TEN",&TEN},{"CAP",&CAP},{"TURN",&TURN},{"V",&V},{"MEM",&MEM},{"ANY",&ANY},{0,0}};
static u64 S; static inline u64 r64(void){ S+=0x9E3779B97F4A7C15ull; u64 z=S; z=(z^(z>>30))*0xBF58476D1CE4E5B9ull; z=(z^(z>>27))*0x94D049BB133111EBull; return z^(z>>31); } static inline double rnd(void){ return (r64()>>11)*0x1p-53; } static inline int ri(int n){ return (int)(rnd()*n); }
typedef struct{ u16 a[GM],b[GM]; u16 o[8]; int n; } G;   // gate g reads a and b: under 16 an input, else gate a-16 (earlier ones only); o the same for the outputs
typedef struct{ G g; float x,y,h; int tag,born,mem,pts,lab; u64 id; } C; static C A[MN];
static const float WX=1280,WY=720;
static inline int run(const G*g,int in){ static uint8_t v[GM+16]; for(int i=0;i<16;i++)v[i]=in>>i&1; for(int i=0;i<g->n;i++)v[16+i]=!(v[g->a[i]]&v[g->b[i]]); int o=0; for(int i=0;i<8;i++)o|=v[g->o[i]]<<i; return o; }
static void fresh(G*g){ g->n=12; for(int i=0;i<g->n;i++){ g->a[i]=ri(16+i); g->b[i]=ri(16+i); } for(int i=0;i<8;i++)g->o[i]=ri(16+g->n); }
static void mutate(G*g){ int m=0; for(double e=MU;e>0;e-=1) if(rnd()<e)m++; while(m-->0){ int q=ri(g->n*2+8); if(q<g->n)g->a[q]=ri(16+q); else if(q<2*g->n)g->b[q-g->n]=ri(16+q-g->n); else g->o[q-2*g->n]=ri(16+g->n); }
  if(rnd()<INS&&g->n<CAP){ int at=ri(g->n+1); /* a new gate in the wire of something: it reads what that read, and one thing more */ for(int i=g->n;i>at;i--){ g->a[i]=g->a[i-1]; g->b[i]=g->b[i-1]; } g->n++; for(int i=at+1;i<g->n;i++){ if(g->a[i]>=16+at)g->a[i]++; if(g->b[i]>=16+at)g->b[i]++; } for(int i=0;i<8;i++) if(g->o[i]>=16+at)g->o[i]++; g->a[at]=ri(16+at); g->b[at]=ri(16+at); int q=ri((g->n-at-1)*2+8); if(q<8)g->o[q]=16+at; else { q-=8; int i=at+1+q/2; if(q&1)g->a[i]=16+at; else g->b[i]=16+at; } }
  if(rnd()<INS*.8&&g->n>4){ int at=ri(g->n), to=rnd()<.5?g->a[at]:g->b[at]; for(int i=at+1;i<g->n;i++){ if(g->a[i]==16+at)g->a[i]=to; if(g->b[i]==16+at)g->b[i]=to; if(g->a[i]>16+at)g->a[i]--; if(g->b[i]>16+at)g->b[i]--; } for(int i=0;i<8;i++){ if(g->o[i]==16+at)g->o[i]=to; if(g->o[i]>16+at)g->o[i]--; } for(int i=at;i<g->n-1;i++){ g->a[i]=g->a[i+1]; g->b[i]=g->b[i+1]; } g->n--; } }
#define CX 18
#define CY 10
static int hd[CX*CY],nx[MN]; static long tk; static long takes, byLab[2]; static double ages; static long deaths; static u64 ids;
static void place(C*c,const C*p){ if(p){ c->x=fmodf(p->x+(rnd()-.5)*30+WX,WX); c->y=fmodf(p->y+(rnd()-.5)*30+WY,WY); } else { c->x=rnd()*WX; c->y=rnd()*WY; } c->h=rnd()*6.2831853f; c->born=tk; c->mem=0; c->pts=0; c->id=++ids; }
static void birth(int i,int n,int free_){ if(free_){ int b=ri(n); while(b==i)b=ri(n); /* a contest: the dead one comes back elsewhere as it was */ place(&A[i],0); return; } int b=-1; double w=-1; for(int k=0;k<(SHUF?1:K);k++){ int j=ri(n); if(j==i)continue; double f=A[j].pts/(tk-A[j].born+300.); if(b<0||f>w){ b=j; w=f; } } if(b<0)b=(i+1)%n; int t=A[b].tag; A[i].g=A[b].g; mutate(&A[i].g); A[i].tag=rnd()<TM?(int)(r64()>>40):t; A[i].lab=A[b].lab; place(&A[i],&A[b]); }
// one tick. free_: a contest (nobody is born by merit)
static void tick(int n,int free_){ static int out[MN]; memset(hd,255,sizeof hd); for(int i=0;i<n;i++){ int c=(int)(A[i].x/WX*CX)%CX+(int)(A[i].y/WY*CY)%CY*CX; nx[i]=hd[c]; hd[c]=i; } static int dead[MN]; int nd=0; static char gone[MN]; memset(gone,0,n);
  for(int i=0;i<n;i++){ C*a=&A[i]; int cx=(int)(a->x/WX*CX)%CX, cy=(int)(a->y/WY*CY)%CY; float bd=RS*RS, kd=RS*RS; int b=-1,k=-1; float bx=0,by=0,kx=0,ky=0; int crowd=0; for(int q=-1;q<=1;q++)for(int w=-1;w<=1;w++)for(int j=hd[(cx+w+CX)%CX+(cy+q+CY)%CY*CX];j>=0;j=nx[j]){ if(j==i)continue; float dx=A[j].x-a->x, dy=A[j].y-a->y; if(dx>WX/2)dx-=WX; if(dx<-WX/2)dx+=WX; if(dy>WY/2)dy-=WY; if(dy<-WY/2)dy+=WY; float d=dx*dx+dy*dy; if(free_?A[j].tag==a->tag:(!ANY&&A[j].tag==a->tag)){ if(d<kd){ kd=d; k=j; kx=dx; ky=dy; } } else { if(d<RS*RS)crowd++; if(d<bd){ bd=d; b=j; bx=dx; by=dy; } } }
    int in=0; float c=cosf(a->h), s=sinf(a->h); if(b>=0){ float f=bx*c+by*s, l=-bx*s+by*c; in|=1; if(f>0)in|=2; if(l>0)in|=4; if(fabsf(l)<fabsf(f))in|=8; if(bd<900)in|=16; float cb=cosf(A[b].h), sb=sinf(A[b].h), fb=-bx*cb-by*sb, lb=bx*sb-by*cb; if(fb>0)in|=32; if(lb>0)in|=64; if(fabsf(lb)<fabsf(fb))in|=128;
      if(!free_||a->lab!=A[b].lab) if(bd<RC*RC&&f>0&&fabsf(l)<f&&!(fb>0&&fabsf(lb)<fb)&&!gone[b]&&!gone[i]){ gone[b]=1; dead[nd++]=b; a->pts++; takes++; byLab[a->lab&1]++; } }
    if(k>=0){ in|=256; if(kx*c+ky*s>0)in|=512; } if(crowd>=2)in|=1024; int m=(int)MEM; in|=(a->mem&((1<<m)-1))<<11; out[i]=run(&a->g,in&0xFFFF); }
  for(int i=0;i<n;i++){ C*a=&A[i]; int o=out[i]; a->mem=o>>3; if((o&1)!=(o>>1&1))a->h+=o&1?TURN:-TURN; float v=o&4?V:V*.35f; a->x+=cosf(a->h)*v; a->y+=sinf(a->h)*v; if(a->x<0)a->x+=WX; if(a->x>=WX)a->x-=WX; if(a->y<0)a->y+=WY; if(a->y>=WY)a->y-=WY; }
  tk++; for(int q=0;q<nd;q++){ ages+=tk-A[dead[q]].born; deaths++; birth(dead[q],n,free_); } if(!free_)for(int i=0;i<n;i++) if(tk-A[i].born>AGE*(1+.2*((A[i].id*2654435761u>>20)&7)/7.)){ ages+=tk-A[i].born; deaths++; birth(i,n,0); } }
#define SM 60
static G smp[2][24][SM];   // line, tenth, creatures
// takes of X by Y over takes of Y by X, half and half
static double contest(const G*x,const G*y){ int n=(int)N; static C keep[MN]; memcpy(keep,A,sizeof A); long k0=tk; tk=0; byLab[0]=byLab[1]=0; for(int i=0;i<n;i++){ A[i].g=(i&1?y:x)[(i>>1)%SM]; A[i].lab=i&1; A[i].tag=1+(i&1); place(&A[i],0); } for(int t=0;t<CTR;t++)tick(n,1); memcpy(A,keep,sizeof A); tk=k0; return (byLab[0]+1.)/(byLab[1]+1.); }
static int live(const G*g){ char v[GM+16]={0}; for(int i=0;i<8-(5-(int)MEM);i++)v[g->o[i]]=1; int c=0; for(int i=g->n-1;i>=0;i--) if(v[16+i]){ c++; v[g->a[i]]=v[g->b[i]]=1; } return c; }
static int cmpi(const void*a,const void*b){ return *(int*)a-*(int*)b; }
int main(int ac,char**av){ for(int i=1;i<ac;i++)for(Kn*k=ks;k->n;k++){ size_t l=strlen(k->n); if(!strncmp(av[i],k->n,l)&&av[i][l]=='=')*k->v=atof(av[i]+l+1); } int n=(int)N, te=(int)TEN; setvbuf(stdout,0,_IOLBF,0);
  for(int L=0;L<2;L++){ S=(u64)(SEED*1000+L*77+1)*0x9E3779B97F4A7C15ull; tk=0; ids=0; for(int i=0;i<n;i++){ fresh(&A[i].g); A[i].tag=(int)(r64()>>40); A[i].lab=0; place(&A[i],0); A[i].born=-ri((int)AGE); } takes=deaths=0; ages=0; for(int d=0;d<te;d++){ takes=deaths=0; ages=0; for(long t=0;t<(long)(T/te);t++)tick(n,0); int tg[MN]; double len=0,lv=0; for(int i=0;i<n;i++){ tg[i]=A[i].tag; len+=A[i].g.n; lv+=live(&A[i].g); } qsort(tg,n,4,cmpi); double e=0; int big=0; for(int i=0,j;i<n;i=j){ for(j=i;j<n&&tg[j]==tg[i];j++); double p=(j-i)/(double)n; e-=p*log(p); if(j-i>=.02*n)big++; }
      for(int q=0;q<SM;q++)smp[L][d][q]=A[ri(n)].g; printf("line %d tenth %d: takes a tick %.3f, a life %.0f, kinds %.1f (%d of 2%%), gates %.0f, used %.0f\n",L,d+1,takes/(T/te),ages/deaths,exp(e),big,len/n,lv/n); } }
  printf("the last against each earlier tenth:"); for(int d=0;d<te-1;d++)printf(" %.2f",contest(smp[0][te-1],smp[0][d])); printf("\neach against the tenth before it:"); for(int d=1;d<te;d++)printf(" %.2f",contest(smp[0][d],smp[0][d-1])); printf("\neach tenth against the strangers' middle one:"); for(int d=0;d<te;d++)printf(" %.2f",contest(smp[0][d],smp[1][te/2-1])); printf("\nstrangers' each against line 0's middle one:"); for(int d=0;d<te;d++)printf(" %.2f",contest(smp[1][d],smp[0][te/2-1])); printf("\n"); }
