static int sz5raw(u32 F){ int best=255; for(int v=0;v<5;v++){ int p=4-v; u32 lo=cmp5(F,p), hi=cmp5(F>>(1<<p),p); int z; if(lo==hi)z=SZ4[lo]; else { z=SZ4[lo]+SZ4[hi]+4;
  #define MN(e) { int q=(e); if(q<z)z=q; }
  if(lo==0)MN(SZ4[hi]+4) else if(hi==0)MN(SZ4[lo]+5) else if(lo==0xFFFF)MN(1+SZ4[(~hi)&0xFFFF]) else if(hi==0xFFFF)MN(2+SZ4[(~lo)&0xFFFF]) } if(z<best)best=z; } return best; }
