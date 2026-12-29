/* #744: functions as shared decision diagrams with free negation. An edge is a node's number times two, plus one when the function is the opposite of what the node says.
   A node: input v+4 decides (v>=1), l when it is 0 and h when it is 1, l never an opposite; or v=0, a leaf: l is the word of inputs 0-4, its lowest bit 0. 32 bytes. a, b: the function's key, the same in every run. p, q: the engine's grade of the function and of its opposite (askSz). */
typedef unsigned int u; typedef int i32;
#define E __attribute__((visibility("default")))
typedef struct { u l,h,nx,a,b,p,q; unsigned short v; unsigned short mk; } N;
static N*nd; static u*hd; static u hm, cap, nn, fr, nfree; static u*ca; static u cm; static unsigned char*s5;   /* s5: the grade of a five-input word is asked of the caller through imp */
E u steps,full;
__attribute__((import_module("e"),import_name("g"))) extern i32 grade5(i32 w);
static inline u mix(u x){ x^=x>>15; x*=0x85EBCA6Bu; x^=x>>13; x*=0xC2B2AE35u; x^=x>>16; return x; }
E u setup(u base,u nl,u hl,u cl){ nd=(N*)base; cap=1u<<nl; hd=(u*)(base+cap*32); hm=(1u<<hl)-1; ca=(u*)((u)hd+(hm+1)*4); cm=(1u<<cl)-1; nn=1; fr=0; nfree=0; full=0; for(u q=0;q<=hm;q++)hd[q]=0; for(u q=0;q<=cm;q++)ca[q*4]=0; return (u)ca+(cm+1)*16; }
static inline i32 two(i32 a,i32 b,i32 A,i32 B){ return a<0&&b<0?(a==-1?0:1):a==-1?b+4:b==-1?a+5:a==-2?1+B:b==-2?2+A:a+b+4; }
static u mkn(u v,u l,u h){ u x=(l*0x9E3779B1u)^(h*0x85EBCA6Bu)^(v*0xC2B2AE35u); x=(x^(x>>15))&hm; for(u k=hd[x];k;k=nd[k].nx) if(nd[k].l==l&&nd[k].h==h&&nd[k].v==v)return k;
  u k; if(fr){ k=fr; fr=nd[k].l; nfree--; } else if(nn<cap)k=nn++; else { full=1; return 1; } N*n=nd+k; n->v=v; n->l=l; n->h=h; n->nx=hd[x]; hd[x]=k; n->mk=0;
  if(v==0){ n->a=mix(l^0x5bd1e995u); n->b=mix(l*0x9E3779B1u+7); if(l==0){ n->p=-1; n->q=-2; } else { n->p=grade5(l); n->q=grade5(~l); } }
  else { N*c=nd+(l>>1),*d=nd+(h>>1); u s=h&1; n->a=mix(c->a*31u+(d->a^(s*0x55555555u))*17u+v*0x9E3779B1u); n->b=mix((c->b*0x01000193u)^((d->b^(s*0x33333333u))+v*0x85EBCA6Bu)); i32 P=c->p,Q=c->q,R=s?d->q:d->p,T=s?d->p:d->q; n->p=two(P,R,Q,T); n->q=two(Q,T,P,R); } return k; }
E u mk(u v,u l,u h){ if(v==0){ u c=l&1; return mkn(0,c?~l:l,0)*2+c; } if(l==h)return l; u c=l&1; return mkn(v,l^c,h^c)*2+c; }
E u and(u f,u g){ if(f==g)return f; if((f^g)==1)return 2; if(f==2||g==2)return 2; if(f==3)return g; if(g==3)return f; if(f>g){ u t=f; f=g; g=t; } N*p=nd+(f>>1),*q=nd+(g>>1); u vf=p->v, vg=q->v, cf=f&1, cg=g&1; if((vf|vg)==0)return mk(0,(p->l^-cf)&(q->l^-cg),0);
  u x=(f*0x9E3779B1u)^(g*0x85EBCA6Bu); x=(x^(x>>15))&cm; u*c=ca+x*4; if(c[0]==f&&c[1]==g)return c[2]; steps++;
  u v=vf>vg?vf:vg, f0=f,f1=f,g0=g,g1=g; if(vf==v){ f0=p->l^cf; f1=p->h^cf; } if(vg==v){ g0=q->l^cg; g1=q->h^cg; } u r0=and(f0,g0), r1=and(f1,g1), r=mk(v,r0,r1); c[0]=f; c[1]=g; c[2]=r; return r; }
E i32 run(unsigned short*o,i32 n,u*r,u*in,i32 ni,u*out){ i32 m=0; for(i32 q=0;q<n;q++){ u x=o[q], op=x&15, d=(x>>4)&15, s=(x>>8)&15, t=(x>>12)&15; if(op==1)r[d]=and(r[s],r[t])^1; else if(op==0)r[d]=in[s%(u)ni]; else if(op==2)r[d]=r[s]; else if(op==3)out[m++]=r[d]; } return m; }
E u count(void){ return nn-1-nfree; }
E u fld(u k,u w){ return ((u*)(nd+k))[w]; }
static u sz(u k,u st){ N*n=nd+k; if(n->mk==st)return 0; n->mk=st; return n->v?1+sz(n->l>>1,st)+sz(n->h>>1,st):1; }
E u size(u e,u st){ return sz(e>>1,st); }
static u need[8], np5; static void nw(u k,u st){ N*n=nd+k; if(n->mk==st)return; n->mk=st; if(n->v==0){ u w=n->l; static const u K[5]={0x55555555u,0x33333333u,0x0F0F0F0Fu,0x00FF00FFu,0x0000FFFFu}; for(u v=0;v<5;v++) if(((w>>(1u<<v))^w)&K[v])np5|=1u<<v; return; } need[n->v>>5]|=1u<<(n->v&31); nw(n->l>>1,st); nw(n->h>>1,st); }
E u inputs(u e,u st){ for(u q=0;q<8;q++)need[q]=0; np5=0; nw(e>>1,st); u c=__builtin_popcount(np5); for(u q=0;q<8;q++)c+=__builtin_popcount(need[q]); return c; }
/* what is still used is marked with st by mark(); sweep(st) frees the rest and empties the memory of ANDs done */
E void mark(u e,u st){ u k=e>>1; N*n=nd+k; if(n->mk==st)return; n->mk=st; if(n->v){ mark(n->l,st); mark(n->h,st); } }
E void sweep(u st){ for(u q=0;q<=hm;q++)hd[q]=0; for(u q=0;q<=cm;q++)ca[q*4]=0; fr=0; nfree=0; for(u k=nn-1;k>=1;k--){ N*n=nd+k; if(n->mk!=st&&k>1){ n->l=fr; n->v=0xFFFF; fr=k; nfree++; continue; } u x=(n->l*0x9E3779B1u)^(n->h*0x85EBCA6Bu)^((u)n->v*0xC2B2AE35u); x=(x^(x>>15))&hm; n->nx=hd[x]; hd[x]=k; } }
