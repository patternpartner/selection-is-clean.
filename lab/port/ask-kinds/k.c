/* The table work of lab/port/ask-kinds.js, in C: halves, gates taken off, keys, counts of flips. The same answers as the page's own words (KSLOW=1 runs those). A table is n words, n a power of two from 8 on. */
typedef unsigned int u; typedef unsigned long long U; 
#define E __attribute__((visibility("default")))
static const u M5[5]={0x55555555,0x33333333,0x0F0F0F0F,0x00FF00FF,0x0000FFFF};
E u IN[4096], TM[4096], CT[40]; static u nt; E u len(void){ return nt; }
static inline u mm(u n){ return 5+__builtin_ctz(n); }
static u shr(const u*w,u n){ while(n>8){ u h=n>>1, d=0; for(u x=0;x<h&&!d;x+=4)d=(w[x]^w[x+h])|(w[x+1]^w[x+1+h])|(w[x+2]^w[x+2+h])|(w[x+3]^w[x+3+h]); if(d)break; n=h; } return n; }
static int turns(const u*w,u n,u v){ if(v<5){ u K=M5[v], h=1u<<v; for(u x=0;x<n;x+=4) if((((w[x]>>h)^w[x])|((w[x+1]>>h)^w[x+1])|((w[x+2]>>h)^w[x+2])|((w[x+3]>>h)^w[x+3]))&K)return 1; } else { u h=1u<<(v-5); for(u y=0;y<n;y+=2*h)for(u x=y;x<y+h;x++) if(w[x]!=w[x+h])return 1; } return 0; }
/* what the halves of w by input v are: bit 0 the first is constant, 1 the second is, 2 they are opposites */
static int look(const u*w,u n,u v){ u a=0, b=0, c=0, A, B; if(v<5){ u K=M5[v], h=1u<<v; A=w[0]&K; B=(w[0]>>h)&K; if(A!=0&&A!=K)a=1; if(B!=0&&B!=K)b=1; for(u i=1;i<64&&i<n;i++){ u x=(i*0x9E3779B1u>>8)&(n-1), p=w[x]&K, q=(w[x]>>h)&K; a|=p^A; b|=q^B; c|=p^q^K; } if(a&&b&&c)return 0; for(u y=0;y<n;y+=8){ for(u x=y;x<y+8;x++){ u p=w[x]&K, q=(w[x]>>h)&K; a|=p^A; b|=q^B; c|=p^q^K; } if(a&&b&&c)return 0; } } else { u h=1u<<(v-5); A=w[0]; B=w[h]; if(A!=0&&A!=~0u)a=1; if(B!=0&&B!=~0u)b=1; for(u i=1;i<64&&i<n;i++){ u x=((i*0x9E3779B1u>>8)&(n-1))&~h; a|=w[x]^A; b|=w[x+h]^B; c|=~(w[x]^w[x+h]); } if(a&&b&&c)return 0; for(u y=0;y<n;y+=2*h)for(u z=y;z<y+h;z+=8){ u e=z+8<y+h?z+8:y+h; for(u x=z;x<e;x++){ a|=w[x]^A; b|=w[x+h]^B; c|=~(w[x]^w[x+h]); } if(a&&b&&c)return 0; } } return (a==0)|(b==0)<<1|(c==0)<<2; }
static u take(u*o,const u*w,u n,u v,u b){ if(v==mm(n)-1&&n>8){ u h=n>>1, f=b?h:0; for(u x=0;x<h;x++)o[x]=w[x+f]; return h; } if(v<5){ u K=M5[v], h=1u<<v; if(b)for(u x=0;x<n;x++){ u y=(w[x]>>h)&K; o[x]=y|(y<<h); } else for(u x=0;x<n;x++){ u y=w[x]&K; o[x]=y|(y<<h); } } else { u h=1u<<(v-5), f=b?h:0; for(u y=0;y<n;y+=2*h)for(u x=y;x<y+h;x++){ u z=w[x+f]; o[x]=o[x+h]=z; } } return n; }
static u MK;   /* the inputs the table in IN turns on: a half of it turns on no others, so none is looked for there */
E void msk(u n){ MK=0; for(u v=0;v<mm(n);v++) if(turns(IN,n,v))MK|=1u<<v; }
static u strp(u*w,u n,u K){ n=shr(w,n); for(int go=1;go;){ go=0; for(u v=0;v<mm(n);v++){ if(!((K>>v)&1)||!turns(w,n,v))continue; int k=look(w,n,v); if(!k)continue; n=take(w,w,n,v,(k&1)?1:0); n=shr(w,n); go=1; } } if(w[0]&1)for(u x=0;x<n;x++)w[x]=~w[x]; return n; }
static double key(const u*w,u n){ u h=2166136261u, g=0x9E3779B9u; for(u x=0;x<n;x++){ u v=w[x]; h=(h^v)*16777619u; h^=h>>13; g=(g^v)*0x85EBCA6Bu; g^=g>>15; } return (double)h*2097152.0+(double)(g>>11); }
static int cst(const u*w,u n){ u a=w[0]; if(a!=0&&a!=~0u)return 0; for(u x=1;x<n;x++) if(w[x]!=a)return 0; return 1; }
E u strip(u n){ return strp(IN,n,MK); }  E double ky(u n){ return key(IN,n); }  E int turn(u n,u v){ return (MK>>v)&1; }
E double hk(u n,u v,u b){ nt=strp(TM,take(TM,IN,n,v,b),MK&~(1u<<v)); return cst(TM,nt)?-1.0:key(TM,nt); }   /* the key of a half with its gates off, left in TM; -1 a constant */
E u count(u t,u n){ const u*w=t?TM:IN; u m=mm(n), s=0; for(u x=0;x<n;x++)s+=__builtin_popcount(w[x]); for(u v=0;v<m;v++){ u c=0; if(!((MK>>v)&1)){ CT[v]=0; continue; } if(v<5){ u K=M5[v], h=1u<<v; for(u x=0;x<n;x++)c+=__builtin_popcount(((w[x]>>h)^w[x])&K); } else { u h=1u<<(v-5); for(u y=0;y<n;y+=2*h)for(u x=y;x<y+h;x++)c+=__builtin_popcount(w[x]^w[x+h]); } CT[v]=c; } return s; }
