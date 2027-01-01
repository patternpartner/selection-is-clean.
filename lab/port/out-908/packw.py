import sys
s=open('sim.worker.js').read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a); s=s.replace(a,b)
rep("if(tSeen[T+k])","if(tSeen[(T+k)*48])")
rep("if(tN[T]>0){fns++;if(__inst.hN[T]===0)nf++;}tot+=tE[T]-__inst.hE[T];}","if(tN[T*12]>0){fns++;if(__inst.hN[T]===0)nf++;}tot+=tE[T*6]-__inst.hE[T];}")   # #908
rep("var x=tE[T2]-__inst.hE[T2];","var x=tE[T2*6]-__inst.hE[T2];")
rep("'__inst.hN.set(tN);__inst.hE.set(tE);}'","'for(var T3=0;T3<TASK_NF;T3++){__inst.hN[T3]=tN[T3*12];__inst.hE[T3]=tE[T3*6];}}'")
rep("(typeof TASK_SZ!==\"undefined\"?TASK_SZ:TASK_SZ4)[+k]","TASK_SZ[+k*48]",2)
open(sys.argv[1],'w').write(s)
