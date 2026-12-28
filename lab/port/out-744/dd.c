/* #744: functions as shared decision diagrams, no table. clang --target=wasm32 -O3 -nostdlib -Wl,--no-entry -Wl,--export-dynamic -Wl,--import-memory ...
   a node: v (0: a leaf, l = the word of inputs 0-4; else input v+4 decides: l when it is 0, h when it is 1), two halves of a structural hash (the function's key, the same in any run), g its grade.
   Ids are ints; node 0 is never used. The caller owns the memory and its layout. */
typedef unsigned int u; typedef int i32;
#define E __attribute__((visibility("default")))
typedef struct { i32 v,l,h; u a,b; i32 nx; float g; i32 mk; } N;   /* 32 bytes: one half of a cache line */
static N*nd; static i32*hd; static u hm, cap; static u nn, fr; static i32*ca; static u cm; static u leafg; static unsigned char*lg;
E u steps,full;
static inline u mix(u x){ x^=x>>15; x*=0x85EBCA6Bu; x^=x>>13; x*=0xC2B2AE35u; x^=x>>16; return x; }
E u setup(u base,u nodes_log2,u heads_log2,u cache_log2){ nd=(N*)base; cap=1u<<nodes_log2; hd=(i32*)(base+cap*32); hm=(1u<<heads_log2)-1; ca=(i32*)((u)hd+(hm+1)*4); cm=(1u<<cache_log2)-1; nn=1; fr=0; full=0; for(u q=0;q<=hm;q++)hd[q]=0; for(u q=0;q<=cm;q++){ ca[q*4]=0; } return (u)ca+(cm+1)*16; }
E i32 mk(i32 v,i32 l,i32 h){ if(v&&l==h)return l; u x=(((u)l*0x9E3779B1u)^((u)h*0x85EBCA6Bu)^((u)v*0xC2B2AE35u)); x=(x^(x>>15))&hm; for(i32 k=hd[x];k;k=nd[k].nx) if(nd[k].l==l&&nd[k].h==h&&nd[k].v==v)return k;
  i32 k; if(fr){ k=fr; fr=nd[k].l; } else if(nn<cap)k=nn++; else { full=1; return l; } N*n=nd+k; n->v=v; n->l=l; n->h=h; n->nx=hd[x]; hd[x]=k; n->mk=0; n->g=-1;
  if(v==0){ n->a=mix((u)l^0x5bd1e995u); n->b=mix((u)l*0x9E3779B1u+7); } else { N*p=nd+l,*q=nd+h; n->a=mix(p->a*31u+q->a*17u+(u)v*0x9E3779B1u); n->b=mix(p->b*0x01000193u^(q->b+(u)v*0x85EBCA6Bu)); } return k; }
static i32 ONE,ZERO;
E i32 consts(i32 w){ ZERO=mk(0,0,0); ONE=mk(0,-1,0); return w?ONE:ZERO; }
E i32 nand(i32 f,i32 g){ if(f==ZERO||g==ZERO)return ONE; if(f>g){ i32 t=f; f=g; g=t; } N*p=nd+f,*q=nd+g; i32 vf=p->v, vg=q->v; if((vf|vg)==0)return mk(0,~(p->l&q->l),0);
  u x=(((u)f*0x9E3779B1u)^((u)g*0x85EBCA6Bu)); x=(x^(x>>15))&cm; i32*c=ca+x*4; if(c[0]==f&&c[1]==g)return c[2]; steps++;
  i32 v=vf>vg?vf:vg, f0=f,f1=f,g0=g,g1=g; if(vf==v){ f0=p->l; f1=p->h; } if(vg==v){ g0=q->l; g1=q->h; } i32 r0=nand(f0,g0), r1=nand(f1,g1), r=mk(v,r0,r1); c[0]=f; c[1]=g; c[2]=r; return r; }
/* run a circuit's instructions on 16 registers of ids; IN places are ids too; shown ids are written to out; returns how many */
E i32 run(unsigned short*o,i32 n,i32*r,i32*in,i32 ni,i32*out){ i32 m=0; for(i32 q=0;q<n;q++){ u x=o[q], op=x&15, d=(x>>4)&15, s=(x>>8)&15, t=(x>>12)&15; if(op==1)r[d]=nand(r[s],r[t]); else if(op==0)r[d]=in[s%(u)ni]; else if(op==2)r[d]=r[s]; else if(op==3)out[m++]=r[d]; } return m; }
E u count(void){ return nn; }
E i32 fld(i32 k,i32 w){ return ((i32*)(nd+k))[w]; }
/* size: nodes under k (needs a fresh stamp) */
static i32 sz(i32 k,i32 st){ N*n=nd+k; if(n->mk==st)return 0; n->mk=st; return n->v?1+sz(n->l,st)+sz(n->h,st):1; }
E i32 size(i32 k,i32 st){ return sz(k,st); }
