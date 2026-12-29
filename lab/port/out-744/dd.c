/* #744: functions as shared decision diagrams with free negation. An edge is a node's number times two, plus one when the function is the opposite of what the node says.
   A node: input v+7 decides (v>=1), l when it is 0 and h when it is 1, l never an opposite; or v=0, a leaf: the table of inputs 0-7, eight words kept in w, its lowest bit 0. 64 bytes. a, b: the function's key, the same in every run. p, q: the engine's grade of the function and of its opposite (askSz), worked out when asked for. */
#ifdef __wasm_simd128__
#include <wasm_simd128.h>
#endif
#define NOG 0x80000000
typedef unsigned int u; typedef int i32;
#define E __attribute__((visibility("default")))

typedef struct { u w[8]; } L8; typedef struct { u l,h,nx,a,b,p,q; u v:8, ub:10, ok:1, mk:13; L8 w; } N; static u stp, big=1000, big2=1000;   /* 64 bytes: a cache line */
static N*nd; static u*hd; static u hm, cap, nn, fr, nfree; static u*ca; static u cm; 
E u full, lost, shown; static u at=0xFFFFFFFFu; E u R[16], I[256], KA[1024], KB[1024], K2[2]; E unsigned short O[1024]; static u rm=15, vis;

__attribute__((import_module("e"),import_name("g"))) extern i32 grade5(i32 w);
static inline u mix(u x){ x^=x>>15; x*=0x85EBCA6Bu; x^=x>>13; x*=0xC2B2AE35u; x^=x>>16; return x; }
E u setup(u base,u hl,u cl){ hd=(u*)base; hm=(1u<<hl)-1; ca=hd+hm+1; cm=(1u<<cl)-1; nn=1; fr=0; nfree=0; full=0; stp=0; lost=0; for(u q=0;q<=hm;q++)hd[q]=0; for(u q=0;q<=cm;q++)ca[q*4]=0; return (u)(ca+(cm+1)*4); }
E void room(u at,u n){ nd=(N*)at; cap=n; }   /* the nodes come last, so that the memory can grow under them */
static inline i32 lim(i32 x){ return x>1000000000?1000000000:x; } static inline i32 two(i32 a,i32 b,i32 A,i32 B){ return a<0&&b<0?(a==-1?0:1):a==-1?lim(b+4):b==-1?lim(a+5):a==-2?lim(1+B):b==-2?lim(2+A):lim(a+b+4); }
static u slot(void){ u k; if(fr){ k=fr; fr=nd[k].l; nfree--; } else if(nn<cap)k=nn++; else { full=1; return 0; } return k; }
static u mkn(u v,u l,u h){ u x=(l*0x9E3779B1u)^(h*0x85EBCA6Bu)^(v*0xC2B2AE35u); x=(x^(x>>15))&hm; for(u k=hd[x];k;k=nd[k].nx) if(nd[k].l==l&&nd[k].h==h&&nd[k].v==v)return k;
  u k=slot(); if(!k)return 1; N*n=nd+k; n->v=v; n->l=l; n->h=h; n->nx=hd[x]; hd[x]=k; n->mk=0; n->p=n->q=NOG; { u z=1u+nd[l>>1].ub+nd[h>>1].ub; n->ub=z>1023?1023:z; n->ok=0; }
  N*c=nd+(l>>1),*d=nd+(h>>1); u s=h&1; n->a=mix(c->a*31u+(d->a^(s*0x55555555u))*17u+v*0x9E3779B1u); n->b=mix((c->b*0x01000193u)^((d->b^(s*0x33333333u))+v*0x85EBCA6Bu)); return k; }
/* the leaf that says w (taken as it is, or turned over when its lowest bit is 1): an edge */
static u hash8(const u*w){ u h=2166136261u; for(u q=0;q<8;q+=2){ h=(h^w[q])*0x9E3779B1u; h^=h>>15; h=(h+w[q+1])*0x85EBCA6Bu; h^=h>>13; } return h; }
static u leafn(const L8*w){ u H=hash8(w->w), x=H&hm; for(u k=hd[x];k;k=nd[k].nx) if(nd[k].v==0&&nd[k].h==H){ const u*z=nd[k].w.w; u d=0; for(u q=0;q<8;q++)d|=z[q]^w->w[q]; if(!d)return k; }
  u k=slot(); if(!k)return 1; N*n=nd+k; n->v=0; n->l=0; n->h=H; n->nx=hd[x]; hd[x]=k; n->mk=0; n->p=n->q=NOG; n->ub=1; n->ok=1; nd[k].w=*w; n->a=mix(H^0x5bd1e995u); u g=0x1234567u; for(u q=0;q<8;q++){ g=(g^w->w[q])*0xC2B2AE35u; g^=g>>14; } n->b=mix(g); return k; }
E u leaf(u*w){ u c=w[0]&1; L8 t; for(u q=0;q<8;q++)t.w[q]=w[q]^-c; return leafn(&t)*2+c; }
/* grades */
static i32 LP,LQ; static void lz(const u*w,u n){ if(n==1){ u x=w[0]; if(x==0){ LP=-1; LQ=-2; return; } if(x==0xFFFFFFFFu){ LP=-2; LQ=-1; return; } LP=grade5(x); LQ=grade5(~x); return; } u h=n>>1, e=0; for(u q=0;q<h;q++)e|=w[q]^w[q+h]; lz(w,h); if(!e)return; i32 P=LP,Q=LQ; lz(w+h,h); i32 R=LP,T=LQ; LP=two(P,R,Q,T); LQ=two(Q,T,P,R); }
static void gr(u k){ N*n=nd+k; if(n->p!=NOG)return; if(n->v==0){ lz(nd[k].w.w,8); n->p=LP; n->q=LQ; return; } gr(n->l>>1); gr(n->h>>1); N*c=nd+(n->l>>1),*d=nd+(n->h>>1); u s=n->h&1; i32 P=c->p,Q=c->q,R=s?d->q:d->p,T=s?d->p:d->q; n->p=two(P,R,Q,T); n->q=two(Q,T,P,R); }
E i32 grade(u e){ gr(e>>1); N*n=nd+(e>>1); i32 a=n->p,b=n->q; return a<b?a:b; }
E u mk(u v,u l,u h){ if(l==h)return l; u c=l&1; return mkn(v,l^c,h^c)*2+c; }
E u and(u f,u g){ if(f==g)return f; if((f^g)==1)return 2; if(f==2||g==2)return 2; if(f==3)return g; if(g==3)return f; if(f>g){ u t=f; f=g; g=t; } N*p=nd+(f>>1),*q=nd+(g>>1); u vf=p->v, vg=q->v, cf=f&1, cg=g&1; if((vf|vg)==0){ L8 t; const L8*A=&nd[f>>1].w,*B=&nd[g>>1].w;
#ifdef __wasm_simd128__
    v128_t m=wasm_i32x4_splat(-(i32)cf), o=wasm_i32x4_splat(-(i32)cg), a0=wasm_v128_and(wasm_v128_xor(wasm_v128_load(A->w),m),wasm_v128_xor(wasm_v128_load(B->w),o)), a1=wasm_v128_and(wasm_v128_xor(wasm_v128_load(A->w+4),m),wasm_v128_xor(wasm_v128_load(B->w+4),o)); u c=wasm_i32x4_extract_lane(a0,0)&1; v128_t z=wasm_i32x4_splat(-(i32)c); wasm_v128_store(t.w,wasm_v128_xor(a0,z)); wasm_v128_store(t.w+4,wasm_v128_xor(a1,z));
#else
    u c=(A->w[0]^-cf)&(B->w[0]^-cg)&1; for(u y=0;y<8;y++)t.w[y]=((A->w[y]^-cf)&(B->w[y]^-cg))^-c;
#endif
    return leafn(&t)*2+c; }
  u x=(f*0x9E3779B1u)^(g*0x85EBCA6Bu); x=(x^(x>>15))&cm; u*c=ca+x*4; if(c[0]==f&&c[1]==g)return c[2];
  u v=vf>vg?vf:vg, f0=f,f1=f,g0=g,g1=g; if(vf==v){ f0=p->l^cf; f1=p->h^cf; } if(vg==v){ g0=q->l^cg; g1=q->h^cg; } u r0=and(f0,g0), r1=and(f1,g1), r=mk(v,r0,r1); c[0]=f; c[1]=g; c[2]=r; return r; }
E u stamp(void){ if(++stp>8000){ for(u k=1;k<nn;k++)nd[k].mk=0; stp=1; } return stp; }
/* A WORD TOO BIG TO DRAW IS LOST: more than big nodes, and the register reads 0. ub is a bound on a node's size, the exact size once it has been counted; so the answer never depends on what was there before */
static u cnt, cv[8], cl; static void cn(u k,u st){ N*n=nd+k; if(n->mk==st||cnt>big)return; n->mk=st; cnt++; if(n->v){ cv[n->v>>5]|=1u<<(n->v&31); cn(n->l>>1,st); cn(n->h>>1,st); } else for(u v=0;v<8&&cl!=255;v++) if(!((cl>>v)&1)){ const u*w=n->w.w; static const u F5[5]={0x55555555u,0x33333333u,0x0F0F0F0Fu,0x00FF00FFu,0x0000FFFFu}; for(u y=0;y<8;y++) if(v<5?(((w[y]>>(1u<<v))^w[y])&F5[v])!=0:!((y>>(v-5))&1)&&w[y]!=w[y|(1u<<(v-5))]){ cl|=1u<<v; break; } } }
static inline u fit(u e){ u k=e>>1; N*n=nd+k; if(n->ok||n->ub<=big2)return e; cnt=0; cl=0; for(u q=0;q<8;q++)cv[q]=0; cn(k,stamp()); if(cnt<=big){ n->ub=cnt; if(cnt<=big2){ n->ok=1; return e; } u m=__builtin_popcount(cl); for(u q=0;q<8;q++)m+=__builtin_popcount(cv[q]); if(m<=16){ n->ok=1; return e; } } lost++; return 2; }
E void limit(u n,u m){ big=n; big2=m; }
E void sweepat(u n){ at=n; }
static inline void key(u e,u*o){ N*n=nd+(e>>1); u s=e&1; o[0]=n->a^(s*0x5A5A5A5Au); o[1]=n->b^(s*0x3C3C3C3Cu); }
E void keyof(u e){ key(e,K2); }
/* the first n instructions of O on the registers R: IN, NAND, COPY and OUT; the key of everything shown goes to KA (32 bits) and KB (21) in turn. It stops short and says where when more nodes than at are in use: a sweep is due (askRun) */
E i32 run(i32 q,i32 n,u ni){ i32 m=q?shown:0; for(;q<n;q++){ if(nn-1-nfree>at){ shown=m; return q; } u x=O[q], op=x&15, d=(x>>4)&rm; if(op==1)R[d]=fit(and(R[(x>>8)&rm],R[(x>>12)&rm])^1); else if(op==0)R[d]=I[(ni>16?x>>8:(x>>8)&15)%ni]; else if(op==2)R[d]=R[(x>>8)&rm]; else if(op==3){ u k[2]; key(R[d],k); KA[m]=k[0]; KB[m++]=k[1]>>11; } } shown=m; return n; }
E u nand(u f,u g){ return fit(and(f,g)^1); }
E void regs(u n){ rm=n-1; }
/* the registers as one number, the same in every run */
E void state(void){ u h=2166136261u, g=0x9E3779B9u; for(u d=0;d<=rm;d++){ u k[2]; key(R[d],k); h=(h^k[0])*16777619u; h^=h>>13; g=(g^k[1])*0x85EBCA6Bu; g^=g>>15; } K2[0]=h; K2[1]=g; }
/* the table of an edge as saves up to v 4 knew it, 8<<v words, and its key then (aKey) */
static u TB[8*2048]; static void put(u e,u v,u*w){ N*n=nd+(e>>1); u c=-(e&1); if(v==0){ u*z=nd[e>>1].w.w; for(u q=0;q<8;q++)w[q]=z[q]^c; return; } u h=8u<<(v-1); if(n->v==v){ put(n->l^(e&1),v-1,w); put(n->h^(e&1),v-1,w+h); } else { put(e,v-1,w); for(u q=0;q<h;q++)w[h+q]=w[q]; } }
E void oldkey(u e){ u v=nd[e>>1].v, n=8u<<v, L[16], *w=TB; if(v>11){ K2[0]=K2[1]=0; return; } put(e,v,w); if(n>128){ for(u q=0;q<16;q++){ u h=((q+1)*0x9E3779B1u)^2166136261u, z=13+(q>>2); for(u y=q;y<n;y+=16){ h=(h^w[y])*16777619u; h^=h>>z; } L[q]=h; } w=L; n=16; } u h=2166136261u, g=0x9E3779B9u; for(u y=0;y<n;y++){ h=(h^w[y])*16777619u; h^=h>>13; g=(g^w[y])*0x85EBCA6Bu; g^=g>>15; } K2[0]=h; K2[1]=g; }
E u count(void){ return nn-1-nfree; }
E u fld(u k,u w){ return ((u*)(nd+k))[w]; }
E u seen(void){ return vis; }   /* how many nodes inputs() went through: the size of the diagram */
static u need[8], np5; static const u K5[5]={0x55555555u,0x33333333u,0x0F0F0F0Fu,0x00FF00FFu,0x0000FFFFu}; static void nw(u k,u st){ N*n=nd+k; if(n->mk==st)return; n->mk=st; vis++; if(n->v==0){ const u*w=nd[k].w.w; for(u v=0;v<5;v++) if(!((np5>>v)&1))for(u y=0;y<8;y++) if(((w[y]>>(1u<<v))^w[y])&K5[v]){ np5|=1u<<v; break; } for(u v=0;v<3;v++)for(u y=0;y<8;y++) if(!(y&(1u<<v))&&w[y]!=w[y|(1u<<v)]){ np5|=32u<<v; break; } return; } need[n->v>>5]|=1u<<(n->v&31); nw(n->l>>1,st); nw(n->h>>1,st); }
E u inputs(u e,u st){ for(u q=0;q<8;q++)need[q]=0; np5=0; vis=0; nw(e>>1,st); u c=__builtin_popcount(np5); for(u q=0;q<8;q++)c+=__builtin_popcount(need[q]); return c; }
/* what is still used is marked with st by mark(); sweep(st) frees the rest and empties the memory of ANDs done */
E void mark(u e,u st){ u k=e>>1; N*n=nd+k; if(k>=nn||n->v==0xFF){ full|=2; return; } if(n->mk==st)return; n->mk=st; if(n->v){ mark(n->l,st); mark(n->h,st); } }
E void sweep(u st){ for(u q=0;q<=hm;q++)hd[q]=0; for(u q=0;q<=cm;q++){ u*c=ca+q*4; if(c[0]&&(nd[c[0]>>1].mk!=st||nd[c[1]>>1].mk!=st||nd[c[2]>>1].mk!=st))c[0]=0; }   /* what is known of the living stays known */
  fr=0; nfree=0; for(u k=nn-1;k>=1;k--){ N*n=nd+k; if(n->mk!=st&&k>1){ n->l=fr; n->v=0xFF; fr=k; nfree++; continue; } u x=(n->l*0x9E3779B1u)^(n->h*0x85EBCA6Bu)^((u)n->v*0xC2B2AE35u); x=n->v==0?n->h&hm:(x^(x>>15))&hm; n->nx=hd[x]; hd[x]=k; } }
/* a function with one input held (cof); with its gates taken off (strip): an input that only lets it through, or turns it over, is no part of what it does */
static u cof1(u e,u v,u b){ u k=e>>1; N*n=nd+k; if(v<8){ if(n->v==0){ L8 t; static const u F5[5]={0x55555555u,0x33333333u,0x0F0F0F0Fu,0x00FF00FFu,0x0000FFFFu}; if(v<5){ u h=1u<<v; for(u q=0;q<8;q++){ u y=(b?n->w.w[q]>>h:n->w.w[q])&F5[v]; t.w[q]=y|(y<<h); } } else { u h=1u<<(v-5); for(u q=0;q<8;q++)t.w[q]=n->w.w[b?q|h:q&~h]; } return leaf(t.w)^(e&1); } }
  else { if(n->v+7u<v)return e; if(n->v+7u==v)return (b?n->h:n->l)^(e&1); } u f=e&~1u, g=0x80000000u|v<<1|b; u*c=ca+(((f*0x9E3779B1u^g*0x85EBCA6Bu)>>7)&cm)*4; if(c[0]==f&&c[1]==g)return c[2]^(e&1); u V=n->v, l=n->l, h=n->h, r=mk(V,cof1(l,v,b),cof1(h,v,b)); c[0]=f; c[1]=g; c[2]=r; return r^(e&1); }
E u cof(u e,u v,u b){ return cof1(e,v,b); }
E u hasin(u v){ return v<8?(np5>>v)&1:(need[(v-7)>>5]>>((v-7)&31))&1; }
E u strip(u e){ for(u go=1;go;){ go=0; if(e<4)return e&~1u; inputs(e,stamp()); for(u v=0;v<256&&e>=4;v++){ if(!hasin(v))continue; u a=cof1(e,v,0), b=cof1(e,v,1); if(a<4){ if(a!=b){ e=b; go=1; } } else if(b<4||a==(b^1)){ e=a; go=1; } if(go)break; } } return e&~1u; }
#ifdef RULER
/* for the ruler (ask-kindd.js) only: how often it says yes and how often each input turns it over (infl) */
#define XN (1u<<22)
static double pr[XN], rc[XN]; static u li[1<<16], nl, X1[1<<19][2]; static double X2[1<<19]; E double IF[257];
static u pc8(const u*w,const u*x,u c){ u n=0; for(u q=0;q<8;q++)n+=__builtin_popcount(w[q]^x[q]^c); return n; }
static double dx(u f,u g){ if(f==g)return 0; if(f==(g^1))return 1; u s=(f^g)&1; f&=~1u; g&=~1u; if(f>g){ u t=f; f=g; g=t; } u x=((f*0x9E3779B1u)^(g*0x85EBCA6Bu)); x=(x^(x>>13))&0x7FFFF; double d; if(X1[x][0]==f&&X1[x][1]==g)d=X2[x]; else { N*a=nd+(f>>1),*b=nd+(g>>1); if(!(a->v|b->v))d=pc8(a->w.w,b->w.w,0)/256.0; else { u v=a->v>b->v?a->v:b->v; d=(dx(a->v==v?a->l:f,b->v==v?b->l:g)+dx(a->v==v?a->h:f,b->v==v?b->h:g))*0.5; } X1[x][0]=f; X1[x][1]=g; X2[x]=d; } return s?1-d:d; }
E void forget(void){ for(u x=0;x<(1<<19);x++)X1[x][0]=0; }   /* after a sweep the numbers mean other functions */
static void li1(u k,u st){ N*n=nd+k; if(n->mk==st||nl>=(1<<16))return; n->mk=st; rc[k]=0; if(n->v){ li1(n->l>>1,st); li1(n->h>>1,st); } li[nl++]=k; }
/* IF[256]: the share of yeses; IF[v]: how often input v turns the answer over */
E void infl(u e){ for(u v=0;v<257;v++)IF[v]=0; nl=0; u k0=e>>1; li1(k0,stamp()); static const u F5[5]={0x55555555u,0x33333333u,0x0F0F0F0Fu,0x00FF00FFu,0x0000FFFFu}; static const u Z[8]; rc[k0]=1; static u by[1<<16], ct[258]; for(u q=0;q<258;q++)ct[q]=0; for(u q=0;q<nl;q++)ct[nd[li[q]].v+1]++; for(u q=1;q<258;q++)ct[q]+=ct[q-1]; for(u q=0;q<nl;q++)by[ct[nd[li[q]].v]++]=li[q];
  for(u q=nl;q-->0;){ u k=by[q]; N*n=nd+k; double r=rc[k]; if(n->v){ IF[n->v+7]+=r*dx(n->l,n->h); rc[n->l>>1]+=r*0.5; rc[n->h>>1]+=r*0.5; } else { const u*w=n->w.w; for(u v=0;v<5;v++){ u c=0; for(u y=0;y<8;y++)c+=__builtin_popcount(((w[y]>>(1u<<v))^w[y])&F5[v]); IF[v]+=r*c/128.0; } for(u v=0;v<3;v++){ u c=0; for(u y=0;y<8;y++) if(!(y&(1u<<v)))c+=__builtin_popcount(w[y]^w[y|(1u<<v)]); IF[5+v]+=r*c/128.0; } } }
  IF[256]=dx(e,2); }
#endif
