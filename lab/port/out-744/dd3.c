/* #744: functions as shared decision diagrams with free negation. An edge is a node's number times two, plus one when the function is the opposite of what the node says.
   A node: input v+7 decides (v>=1), l when it is 0 and h when it is 1, l never an opposite; or v=0, a leaf: the table of inputs 0-7, eight words kept in lf, its lowest bit 0. 32 bytes. a, b: the function's key, the same in every run. p, q: the engine's grade of the function and of its opposite (askSz), worked out when asked for. */
#ifdef __wasm_simd128__
#include <wasm_simd128.h>
#endif
#define NOG 0x80000000
typedef unsigned int u; typedef int i32;
#define E __attribute__((visibility("default")))
typedef struct { u l,h,nx,a,b,p,q; unsigned short v; unsigned short mk; } N;
typedef struct { u w[8]; } L8; static L8*lf; static N*nd; static u*hd; static u hm, cap, nn, fr, nfree; static u*ca; static u cm; static unsigned char*s5;   /* s5: the grade of a five-input word is asked of the caller through imp */
E u steps,full;
__attribute__((import_module("e"),import_name("g"))) extern i32 grade5(i32 w);
static inline u mix(u x){ x^=x>>15; x*=0x85EBCA6Bu; x^=x>>13; x*=0xC2B2AE35u; x^=x>>16; return x; }
E u setup(u base,u nl,u hl,u cl){ nd=(N*)base; cap=1u<<nl; lf=(L8*)(base+cap*32); hd=(u*)(base+cap*64); hm=(1u<<hl)-1; ca=(u*)((u)hd+(hm+1)*4); cm=(1u<<cl)-1; nn=1; fr=0; nfree=0; full=0; for(u q=0;q<=hm;q++)hd[q]=0; for(u q=0;q<=cm;q++)ca[q*4]=0; return (u)ca+(cm+1)*16; }
static inline i32 two(i32 a,i32 b,i32 A,i32 B){ return a<0&&b<0?(a==-1?0:1):a==-1?b+4:b==-1?a+5:a==-2?1+B:b==-2?2+A:a+b+4; }
static u slot(void){ u k; if(fr){ k=fr; fr=nd[k].l; nfree--; } else if(nn<cap)k=nn++; else { full=1; return 0; } return k; }
static u mkn(u v,u l,u h){ u x=(l*0x9E3779B1u)^(h*0x85EBCA6Bu)^(v*0xC2B2AE35u); x=(x^(x>>15))&hm; for(u k=hd[x];k;k=nd[k].nx) if(nd[k].l==l&&nd[k].h==h&&nd[k].v==v)return k;
  u k=slot(); if(!k)return 1; N*n=nd+k; n->v=v; n->l=l; n->h=h; n->nx=hd[x]; hd[x]=k; n->mk=0; n->p=n->q=NOG;
  N*c=nd+(l>>1),*d=nd+(h>>1); u s=h&1; n->a=mix(c->a*31u+(d->a^(s*0x55555555u))*17u+v*0x9E3779B1u); n->b=mix((c->b*0x01000193u)^((d->b^(s*0x33333333u))+v*0x85EBCA6Bu)); return k; }
/* the leaf that says w (taken as it is, or turned over when its lowest bit is 1): an edge */
static u hash8(const u*w){ u h=2166136261u; for(u q=0;q<8;q+=2){ h=(h^w[q])*0x9E3779B1u; h^=h>>15; h=(h+w[q+1])*0x85EBCA6Bu; h^=h>>13; } return h; }
static u leafn(const L8*w){ u H=hash8(w->w), x=H&hm; for(u k=hd[x];k;k=nd[k].nx) if(nd[k].v==0&&nd[k].h==H){ const u*z=lf[k].w; u d=0; for(u q=0;q<8;q++)d|=z[q]^w->w[q]; if(!d)return k; }
  u k=slot(); if(!k)return 1; N*n=nd+k; n->v=0; n->l=0; n->h=H; n->nx=hd[x]; hd[x]=k; n->mk=0; n->p=n->q=NOG; lf[k]=*w; n->a=mix(H^0x5bd1e995u); u g=0x1234567u; for(u q=0;q<8;q++){ g=(g^w->w[q])*0xC2B2AE35u; g^=g>>14; } n->b=mix(g); return k; }
E u leaf(u*w){ u c=w[0]&1; L8 t; for(u q=0;q<8;q++)t.w[q]=w[q]^-c; return leafn(&t)*2+c; }
/* grades */
static i32 LP,LQ; static void lz(const u*w,u n){ if(n==1){ u x=w[0]; if(x==0){ LP=-1; LQ=-2; return; } if(x==0xFFFFFFFFu){ LP=-2; LQ=-1; return; } LP=grade5(x); LQ=grade5(~x); return; } u h=n>>1, e=0; for(u q=0;q<h;q++)e|=w[q]^w[q+h]; lz(w,h); if(!e)return; i32 P=LP,Q=LQ; lz(w+h,h); i32 R=LP,T=LQ; LP=two(P,R,Q,T); LQ=two(Q,T,P,R); }
static void gr(u k){ N*n=nd+k; if(n->p!=NOG)return; if(n->v==0){ lz(lf[k].w,8); n->p=LP; n->q=LQ; return; } gr(n->l>>1); gr(n->h>>1); N*c=nd+(n->l>>1),*d=nd+(n->h>>1); u s=n->h&1; i32 P=c->p,Q=c->q,R=s?d->q:d->p,T=s?d->p:d->q; n->p=two(P,R,Q,T); n->q=two(Q,T,P,R); }
E i32 grade(u e){ gr(e>>1); N*n=nd+(e>>1); i32 a=n->p,b=n->q; return a<b?a:b; }
E u mk(u v,u l,u h){ if(l==h)return l; u c=l&1; return mkn(v,l^c,h^c)*2+c; }
E u and(u f,u g){ if(f==g)return f; if((f^g)==1)return 2; if(f==2||g==2)return 2; if(f==3)return g; if(g==3)return f; if(f>g){ u t=f; f=g; g=t; } N*p=nd+(f>>1),*q=nd+(g>>1); u vf=p->v, vg=q->v, cf=f&1, cg=g&1; if((vf|vg)==0){ L8 t; const L8*A=lf+(f>>1),*B=lf+(g>>1);
#ifdef __wasm_simd128__
    v128_t m=wasm_i32x4_splat(-(i32)cf), o=wasm_i32x4_splat(-(i32)cg), a0=wasm_v128_and(wasm_v128_xor(wasm_v128_load(A->w),m),wasm_v128_xor(wasm_v128_load(B->w),o)), a1=wasm_v128_and(wasm_v128_xor(wasm_v128_load(A->w+4),m),wasm_v128_xor(wasm_v128_load(B->w+4),o)); u c=wasm_i32x4_extract_lane(a0,0)&1; v128_t z=wasm_i32x4_splat(-(i32)c); wasm_v128_store(t.w,wasm_v128_xor(a0,z)); wasm_v128_store(t.w+4,wasm_v128_xor(a1,z));
#else
    u c=(A->w[0]^-cf)&(B->w[0]^-cg)&1; for(u y=0;y<8;y++)t.w[y]=((A->w[y]^-cf)&(B->w[y]^-cg))^-c;
#endif
    return leafn(&t)*2+c; }
  u x=(f*0x9E3779B1u)^(g*0x85EBCA6Bu); x=(x^(x>>15))&cm; u*c=ca+x*4; if(c[0]==f&&c[1]==g)return c[2]; steps++;
  u v=vf>vg?vf:vg, f0=f,f1=f,g0=g,g1=g; if(vf==v){ f0=p->l^cf; f1=p->h^cf; } if(vg==v){ g0=q->l^cg; g1=q->h^cg; } u r0=and(f0,g0), r1=and(f1,g1), r=mk(v,r0,r1); c[0]=f; c[1]=g; c[2]=r; return r; }
E i32 run(unsigned short*o,i32 n,u*r,u*in,i32 ni,u*out){ i32 m=0; for(i32 q=0;q<n;q++){ u x=o[q], op=x&15, d=(x>>4)&15, s=(x>>8)&15, t=(x>>12)&15; if(op==1)r[d]=and(r[s],r[t])^1; else if(op==0)r[d]=in[s%(u)ni]; else if(op==2)r[d]=r[s]; else if(op==3)out[m++]=r[d]; } return m; }
E u count(void){ return nn-1-nfree; }
E u fld(u k,u w){ return ((u*)(nd+k))[w]; }
static u sz(u k,u st){ N*n=nd+k; if(n->mk==st)return 0; n->mk=st; return n->v?1+sz(n->l>>1,st)+sz(n->h>>1,st):1; }
E u size(u e,u st){ return sz(e>>1,st); }
static u need[8], np5; static const u K5[5]={0x55555555u,0x33333333u,0x0F0F0F0Fu,0x00FF00FFu,0x0000FFFFu}; static void nw(u k,u st){ N*n=nd+k; if(n->mk==st)return; n->mk=st; if(n->v==0){ const u*w=lf[k].w; for(u v=0;v<5;v++) if(!((np5>>v)&1))for(u y=0;y<8;y++) if(((w[y]>>(1u<<v))^w[y])&K5[v]){ np5|=1u<<v; break; } for(u v=0;v<3;v++)for(u y=0;y<8;y++) if(!(y&(1u<<v))&&w[y]!=w[y|(1u<<v)]){ np5|=32u<<v; break; } return; } need[n->v>>5]|=1u<<(n->v&31); nw(n->l>>1,st); nw(n->h>>1,st); }
E u inputs(u e,u st){ for(u q=0;q<8;q++)need[q]=0; np5=0; nw(e>>1,st); u c=__builtin_popcount(np5); for(u q=0;q<8;q++)c+=__builtin_popcount(need[q]); return c; }
/* what is still used is marked with st by mark(); sweep(st) frees the rest and empties the memory of ANDs done */
E void mark(u e,u st){ u k=e>>1; N*n=nd+k; if(n->mk==st)return; n->mk=st; if(n->v){ mark(n->l,st); mark(n->h,st); } }
E void sweep(u st){ for(u q=0;q<=hm;q++)hd[q]=0; for(u q=0;q<=cm;q++)ca[q*4]=0; fr=0; nfree=0; for(u k=nn-1;k>=1;k--){ N*n=nd+k; if(n->mk!=st&&k>1){ n->l=fr; n->v=0xFFFF; fr=k; nfree++; continue; } u x=(n->l*0x9E3779B1u)^(n->h*0x85EBCA6Bu)^((u)n->v*0xC2B2AE35u); x=n->v==0?n->h&hm:(x^(x>>15))&hm; n->nx=hd[x]; hd[x]=k; } }
