/* #748: the grade of a wide table (askGrade's words: the least of its 2^m places by halves on its last input) and the side-by-side table of askMerge, in C. The answers are the engine's own, to the last bit. bash gl.sh makes the module */
typedef unsigned int u; typedef unsigned short h16; typedef unsigned char b8; typedef int i32;
#define E __attribute__((visibility("default")))
static const u M5[5]={0x55555555,0x33333333,0x0F0F0F0F,0x00FF00FF,0x0000FFFF};
E u W[2048]; E b8 S4[65536]; static u MK[32768]; static b8 MP[32768], MQ[32768]; E h16 A[256], B[256], T[257*257]; E i32 span; static i32 run, lim, p0, q0, early; static u n8;
static inline u cmp(u x,u p){ static const u M[5]={0x55555555,0x33333333,0x0F0F0F0F,0x00FF00FF,0x0000FFFF}; x&=M[p]; for(u s=p;s<4;s++)x=(x|(x>>(1u<<s)))&M[s+1]; return x; }
static inline i32 mn(i32 a,i32 b){ return a<b?a:b; }
/* #782: a leaf, faster: the two halves on input p stand side by side after p's swaps, and a function's size and its opposite's are read together (S2, made from S4 the first time) */
static h16 S2[65536]; static i32 made;
static inline u sw(u x,u m,u s){ u t=(x^(x>>s))&m; return x^t^(t<<s); }
static inline void leaf(u x,i32*A_,i32*B_){ u lo=x&0xFFFF, hi=x>>16; u v=S2[lo], w=S2[hi]; i32 L=v&255, l=v>>8, H=w&255, h=w>>8, z, y; if(lo==hi){ z=L; y=l; } else { z=L+H+4; y=l+h+4; if(((lo+1)&0xFFFE)==0||((hi+1)&0xFFFE)==0){
  if(lo==0)z=mn(z,H+4); else if(hi==0)z=mn(z,L+5); else if(lo==0xFFFF)z=mn(z,1+h); else if(hi==0xFFFF)z=mn(z,2+l);
  u nl=lo^0xFFFF, nh=hi^0xFFFF; if(nl==0)y=mn(y,h+4); else if(nh==0)y=mn(y,l+5); else if(nl==0xFFFF)y=mn(y,1+H); else if(nh==0xFFFF)y=mn(y,2+L); } } if(z<*A_)*A_=z; if(y<*B_)*B_=y; }
static void five(u F,i32*P,i32*Q){ i32 a=255, b=255; const u m8=0x0000FF00, m4=0x00F000F0, m2=0x0C0C0C0C, m1=0x22222222; leaf(F,&a,&b); u x=sw(F,m8,8); leaf(x,&a,&b); x=sw(sw(F,m4,4),m8,8); leaf(x,&a,&b); x=sw(sw(sw(F,m2,2),m4,4),m8,8); leaf(x,&a,&b); x=sw(sw(sw(sw(F,m1,1),m2,2),m4,4),m8,8); leaf(x,&a,&b); *P=a; *Q=b; }
static inline i32 two(i32 a,i32 b,i32 A_,i32 B_){ return a<0&&b<0?(a==-1?0:1):a==-1?b+4:b==-1?a+5:a==-2?1+B_:b==-2?2+A_:a+b+4; }
static void sz(u off,u m){ if(m==5){ if(off>=n8){ n8=~0u; if(run>early)run=lim+1; } u x=W[off]; if(x==0){ p0=-1; q0=-2; return; } if(x==~0u){ p0=-2; q0=-1; return; } u k=(x*0x9E3779B1u)>>17; if(MK[k]!=x){ i32 a, b; five(x,&a,&b); MK[k]=x; MP[k]=(b8)a; MQ[k]=(b8)b; } p0=MP[k]; q0=MQ[k]; run+=mn(p0,q0)+4; return; } if(run>lim){ p0=q0=9; return; }
  u h=1u<<(m-6), a=W[off], b=W[off+h]; if(a==b){ u x=1; while(x<h&&W[off+x]==W[off+h+x])x++; if(x>=h){ sz(off,m-1); return; } } sz(off,m-1); i32 p=p0, q=q0; int c=0; if((a^b)==~0u){ u x=1; while(x<h&&(W[off+x]^W[off+h+x])==~0u)x++; c=x>=h; } if(c){ p0=q; q0=p; } else sz(off+h,m-1); i32 r=p0, s=q0; p0=two(p,r,q,s); q0=two(q,s,p,r); }
/* n words of W: how many inputs they turn on is left in span */
E void spans(u n){ i32 m=0; u V=5+__builtin_ctz(n); for(u v=0;v<V;v++){ int d=0; if(v<5){ u K=M5[v], h=1u<<v; for(u x=0;x<n&&!d;x+=4)d=((((W[x]>>h)^W[x])|((W[x+1]>>h)^W[x+1])|((W[x+2]>>h)^W[x+2])|((W[x+3]>>h)^W[x+3]))&K)!=0; } else { u h=1u<<(v-5); for(u y=0;y<n&&!d;y+=2*h)for(u x=y;x<y+h;x++) if(W[x]!=W[x+h]){ d=1; break; } } m+=d; } span=m; }
/* e: refused at once when the first eighth of the table has cost more than this */
E i32 grade(u n,i32 l,i32 e){ early=e; n8=n>=64?n>>3:~0u; if(!made){ made=1; for(u x=0;x<65536;x++)S2[x]=(h16)(S4[x]|S4[x^0xFFFF]<<8); } run=0; lim=l; sz(0,5+__builtin_ctz(n)); return run>lim?-9:mn(p0,q0); }   /* -9: past the limit */
E void side(u n,u m){ u w=m+1; for(u y=0;y<=m;y++)T[n*w+y]=0; for(u x=n;x-->0;){ h16*t=T+x*w, *d=t+w; t[m]=0; h16 r=0; u a=A[x]; for(u y=m;y-->0;){ h16 g=d[y]>r?d[y]:r; r=a==B[y]?(h16)(d[y+1]+1):g; t[y]=r; } } }
