/* #779: CIRCUITS THAT PLAY.  A page of C (as asks.c is): does skill at a game grow without a stop when organisms have only each other to play?
   gcc -O3 -march=native -o /tmp/play lab/port/bench/play.c -lm;  SEED=1 GENS=3000 POP=500 N=7 /tmp/play
   The game is Hex on N by N (at most 7): no draws, any empty cell may be taken, whoever joins their two sides wins. An organism is a circuit on whole boards: IN (a plane), NAND, LOOK (a register moved one cell in one of six directions), OUT.
   It sees the board turned so that it always joins top to bottom. Its OUTs are rules, the last one first: each keeps, of the cells still in the running, those it says yes to, unless that leaves none. What is left is chosen from at random.
   One event: two of the living play twice, each starting once; if one wins both, the other becomes a copy of it, with errors. A generation is POP events. Nobody is scored by anything else.
   At the end, and never seen by the organisms: earlier against later; against a stranger population bred apart (same settings, other seed); against flat Monte Carlo with K playouts a cell (a player of fixed strength). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef unsigned long long U; typedef unsigned int u; typedef unsigned short H;
static U rs; static inline u R(void){ U z=(rs+=0x9E3779B97F4A7C15ull); z=(z^(z>>30))*0xBF58476D1CE4E5B9ull; z=(z^(z>>27))*0x94D049BB133111EBull; return (u)((z^(z>>31))>>16); }
static inline double F(void){ return R()/4294967296.0; } static inline u B(u n){ return (u)(((U)R()*n)>>32); }
static double env(const char*k,double d){ char*s=getenv(k); return s?atof(s):d; }
static int N; static U M, TOP, BOT, LEF, RIG;
static inline U nb(U x){ return ((x<<1)|(x>>1)|(x<<8)|(x>>8)|(x>>7)|(x<<7))&M; }
static inline int joins(U s){ U f=s&TOP; if(!(s&BOT)||!f)return 0; for(;;){ U g=(f|nb(f))&s; if(g&BOT)return 1; if(g==f)return 0; f=g; } }
static U tr(U x){ U y=0; while(x){ int b=__builtin_ctzll(x); x&=x-1; y|=1ull<<(((b&7)<<3)|(b>>3)); } return y; }
static inline int nth(U x,u k){ while(k--)x&=x-1; return __builtin_ctzll(x); }
#define MAXL 6000
typedef struct { H*c; int n; u id; } P;
static int tail; static long long ops;
/* op 0 IN, 1 NAND, 2 LOOK, 3 OUT; D 4 bits, A 4, C 4 */
static int move(const P*p,U me,U yo,U last){ U r[16]={0}, in[8]={me,yo,M&~(me|yo),TOP,BOT,LEF,RIG,last}, o[256]; int no=0; const H*c=p->c; for(int i=0;i<p->n;i++){ u x=c[i], d=(x>>4)&15, a=(x>>8)&15, b=x>>12; switch(x&3){ case 0: r[d]=in[a&7]; break; case 1: r[d]=~(r[a]&r[b])&M; break;
    case 2: { U v=r[a]; switch(b%6){ case 0: v<<=1; break; case 1: v>>=1; break; case 2: v<<=8; break; case 3: v>>=8; break; case 4: v>>=7; break; default: v<<=7; } r[d]=v&M; break; } default: o[(no++)&255]=r[d]; } } ops+=p->n;
  U k=in[2]; int m=no>256?256:no; for(int q=0;q<m;q++){ U y=k&o[(no-1-q)&255]; if(y){ k=y; if(!(k&(k-1)))break; } } return nth(k,B(__builtin_popcountll(k))); }
static int mcK; static int mcmove(U me,U yo){ U e=M&~(me|yo); int best=-1, bw=-1; U it=e; int c[64], n=0; { U x=e; while(x){ c[n++]=__builtin_ctzll(x); x&=x-1; } } while(it){ int b=__builtin_ctzll(it); it&=it-1; int w=0; for(int k=0;k<mcK;k++){ int d[64], m=0; for(int q=0;q<n;q++) if(c[q]!=b)d[m++]=c[q]; U s=me|1ull<<b; int half=m/2; for(int q=0;q<half;q++){ int j=q+B(m-q), t=d[q]; d[q]=d[j]; d[j]=t; s|=1ull<<d[q]; } w+=joins(s); } w=w*1024+(int)B(1024); if(w>bw){ bw=w; best=b; } } return best; }
/* a starts; 1 if a wins. A null program is the Monte Carlo player */
static int OP; static U o1, o2;   /* the opening: OP stones each, at random, the same for both games of a pair, or good players would win whenever they start and nobody would learn */
static void opening(void){ o1=o2=0; for(int q=0;q<2*OP;q++){ U b; do b=1ull<<(B(N)*8+B(N)); while((o1|o2)&b); if(q&1)o2|=b; else o1|=b; } }
static int game(const P*a,const P*b){ U A=o1, Bb=o2, At=tr(A), Bt=tr(Bb), la=0, lb=0; for(;;){ int m=a?move(a,A,Bb,lb):mcmove(A,Bb), t=((m&7)<<3)|(m>>3); A|=1ull<<m; At|=1ull<<t; la=1ull<<t; if(joins(A))return 1; m=b?move(b,Bt,At,la):mcmove(Bt,At); t=((m&7)<<3)|(m>>3); Bt|=1ull<<m; Bb|=1ull<<t; lb=1ull<<t; if(joins(Bt))return 0; } }
static double MU, INS, DEL; static int PR, LD; static H rin(void){ u k=B(10); u op=k<2?0:k<7?1:2; return op|(B(16)<<4)|(B(16)<<8)|(B(16)<<12); }
static H src(const H*c,int n){ for(int t=0;t<20&&n>0;t++){ int q=n-1-(int)B(n<tail?n:tail); if((c[q]&3)!=3)return (c[q]>>4)&15; } return B(16); }
static void mut(P*d,const P*s){ static H t[MAXL+64]; int n=0; double pd=DEL/(s->n+1); int skip=F()<DEL?(int)B(s->n+1):-1, sl=1+B(8); (void)pd; for(int i=0;i<s->n;i++){ if(i>=skip&&skip>=0&&i<skip+sl)continue; H x=s->c[i]; t[n++]=x; } if(F()<MU&&n>0){ int q=B(n); u f=B(4); u sh=f==0?4:4*f; if(f==0)t[q]=(t[q]&~3)|B(4); else t[q]=(t[q]&~(15u<<sh))|(B(16)<<sh); }
  while(F()<INS&&n<MAXL-8){ int back=F()<.8?(int)B(n<tail?n+1:tail+1):(int)B(n+1), at=n-back; H w[3]; int m=0; w[m]=rin(); if((w[m]&3)==1)w[m]=1|(B(16)<<4)|(src(t,at)<<8)|((u)src(t,at)<<12); else if((w[m]&3)==2)w[m]=2|(B(16)<<4)|(src(t,at)<<8)|(B(16)<<12); m++; if(F()<.5){ w[m]=3|(((w[0]>>4)&15)<<4); m++; } memmove(t+at+m,t+at,(n-at)*sizeof(H)); memcpy(t+at,w,m*sizeof(H)); n+=m; }
  H*c=malloc((n+1)*sizeof(H)); memcpy(c,t,n*sizeof(H)); free(d->c); d->c=c; d->n=n; }
static P cp(const P*s){ P d; d.n=s->n; d.id=s->id; d.c=malloc((s->n+1)*sizeof(H)); memcpy(d.c,s->c,s->n*sizeof(H)); return d; }
/* MODE=1, the asking world's way: a list of challenges (beat this circuit, from this opening, on this side, its chances fixed), made from the living and kept after them; a child is copied from the ablest of TR at random, able being
   the sum over the challenges it meets of 1/(how many meet it). New ones come in at RATE a birth. One that nobody has met in OLD generations goes; when there is no room, one that more than EASY of the living meet, or else a random one */
typedef struct { P p; U a,b; int side; U sd; int born, n; } Q;
static Q*q; static int nq, K, TR, OLD; static double RATE, EASY; static unsigned char*W; 
static int meets(const P*x,const Q*t){ U keep=rs; rs=t->sd; o1=t->a; o2=t->b; int w=t->side?!game(&t->p,x):game(x,&t->p); rs=keep; return w; }
static void asks(P*p,int pop,int gens,int T,int L,void(*mark)(P*,int,int,int)){ q=calloc(K,sizeof(Q)); nq=0; W=calloc((long)pop*K,1); double*ab=calloc(pop,sizeof(double)), in=0; long E=(long)pop*gens, big=0;
  for(long e=0;e<E;e++){ if(e%(pop/10+1)==0){ for(int i=0;i<pop;i++){ ab[i]=0; for(int t=0;t<nq;t++) if(W[(long)i*K+t])ab[i]+=1./q[t].n; } }
    int b=-1, j=B(pop); for(int t=0;t<TR;t++){ int i=B(pop); if(b<0||ab[i]>ab[b])b=i; } if(b!=j){ mut(p+j,p+b); unsigned char*w=W+(long)j*K; ab[j]=0; for(int t=0;t<nq;t++){ int o=w[t], v=meets(p+j,q+t); w[t]=v; q[t].n+=v-o; if(v)ab[j]+=1./q[t].n; } }
    for(in+=RATE;in>=1;in--){ int g=e/pop, s=-1; if(nq<K)s=nq++; else { int o=-1, z=-1; for(int k=0;k<200;k++){ int t=B(nq); if(q[t].n==0&&g-q[t].born>OLD){ o=t; break; } if(z<0&&q[t].n>EASY*pop)z=t; } s=o>=0?o:z>=0&&F()<.9?z:(int)B(nq); free(q[s].p.c); } Q*t=q+s; t->p=cp(p+B(pop)); opening(); t->a=o1; t->b=o2; t->side=B(2); t->sd=((U)R()<<32)|R(); t->born=g; t->n=0; for(int i=0;i<pop;i++){ int v=meets(p+i,t); W[(long)i*K+s]=v; t->n+=v; } }
    if((e+1)%(E/T)==0&&big<T)mark(p,pop,L,++big); }
  if(!L){ int h[5]={0}, old=0; for(int t=0;t<nq;t++){ double f=q[t].n/(double)pop; h[f==0?0:f<.1?1:f<.5?2:f<.9?3:4]++; if(q[t].born<gens/2)old++; } fprintf(stderr,"challenges %d: nobody %d, under .1 %d, under .5 %d, under .9 %d, over %d; from the first half %d\n",nq,h[0],h[1],h[2],h[3],h[4],old); }
  for(int t=0;t<nq;t++)free(q[t].p.c); free(q); free(W); free(ab); }
static P*snap[2][64]; enum { S=40 };
static void mark(P*p,int pop,int L,int t){ snap[L][t]=malloc(S*sizeof(P)); for(int k=0;k<S;k++)snap[L][t][k]=cp(p+B(pop)); }
static double score(const P*X,int nx,const P*Y,int ny,int g){ int w=0; for(int k=0;k<g;k++){ if(!(k&1))opening(); const P*a=X?X+B(nx):0,*b=Y?Y+B(ny):0; if(k&1)w+=!game(b,a); else w+=game(a,b); } return w/(double)g; }
int main(void){ int pop=env("POP",500), gens=env("GENS",3000), T=env("TENTHS",10), seed=env("SEED",1); N=env("N",7); tail=env("TAIL",20); MU=env("MU",.2); INS=env("INS",.4); DEL=env("DEL",.1); int gm=env("GM",400); PR=env("PAIRS",1); LD=env("LEAD",1); OP=env("OPEN",1); if(N>7)N=7;
  for(int r=0;r<N;r++)for(int c=0;c<N;c++){ U b=1ull<<(r*8+c); M|=b; if(!r)TOP|=b; if(r==N-1)BOT|=b; if(!c)LEF|=b; if(c==N-1)RIG|=b; }
  int mode=env("MODE",0); K=env("K",256); TR=env("TR",8); OLD=env("OLD",5); RATE=env("RATE",.1); EASY=env("EASY",.9);
  for(int L=0;L<2;L++){ rs=seed*1000003ull+L*77777ull+5; P*p=calloc(pop,sizeof(P)); H f0[2]={0|(2<<8),3}; for(int i=0;i<pop;i++){ p[i].n=2; p[i].c=malloc(4); memcpy(p[i].c,f0,4); } snap[L][0]=malloc(S*sizeof(P)); for(int q=0;q<S;q++)snap[L][0][q]=cp(p+q);
    if(mode==1)asks(p,pop,gens,T,L,mark); else for(int t=1;t<=T;t++){ for(long e=0;e<(long)pop*gens/T;e++){ int i=B(pop), j=B(pop); if(i==j)continue; int w=0; for(int g=0;g<PR;g++){ opening(); w+=game(p+i,p+j)-1+!game(p+j,p+i); if(w>=LD||-w>=LD)break; } if(w>-LD&&w<LD&&LD>1)w=0; /* a match: pairs of games until one leads by LD, PR at most */ if(w>0)mut(p+j,p+i); else if(w<0)mut(p+i,p+j); }
      snap[L][t]=malloc(S*sizeof(P)); double ln=0; for(int i=0;i<pop;i++)ln+=p[i].n; for(int q=0;q<S;q++)snap[L][t][q]=cp(p+B(pop)); if(!L){ fprintf(stderr,"seed %d tenth %d length %.0f\n",seed,t,ln/pop); } } for(int i=0;i<pop;i++)free(p[i].c); free(p); }
  rs=seed*31ull+999; if(getenv("OPT"))OP=env("OPT",1); printf("{\"seed\":%d,\"N\":%d,\"pop\":%d,\"gens\":%d,\"len\":[",seed,N,pop,gens); for(int t=0;t<=T;t++){ double l=0; for(int q=0;q<S;q++)l+=snap[0][t][q].n; printf("%s%.0f",t?",":"",l/S); }
  printf("],\"prev\":["); for(int t=1;t<=T;t++)printf("%s%.3f",t>1?",":"",score(snap[0][t],S,snap[0][t-1],S,2000));   /* against the tenth before */
  printf("],\"strangers\":["); for(int t=0;t<=T;t++)printf("%s%.3f",t?",":"",score(snap[0][t],S,snap[1][T/2],S,2000));   /* each tenth against the strangers' middle: does strength travel? */
  int ks[]={1,4,16,64}; for(int k=0;k<4;k++){ mcK=ks[k]; printf("],\"mc%d\":[",mcK); for(int t=0;t<=T;t++)printf("%s%.3f",t?",":"",score(snap[0][t],S,0,0,mcK>=64?gm/2:gm)); } printf("]}\n"); }
